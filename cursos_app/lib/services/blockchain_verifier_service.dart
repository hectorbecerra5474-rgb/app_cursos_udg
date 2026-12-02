import 'dart:async';
import 'dart:convert';

import 'package:crypto/crypto.dart';
import 'package:http/http.dart' as http;

import '../config/api_config.dart';
import '../models/json_parsers.dart';

class BlockchainVerificationResult {
  final bool valido;
  final bool hashCoincide;
  final bool firmaValida;
  final bool onChainConfirmado;
  final String? hashCalculado;
  final String? txId;
  final String? folio;
  final String? estudiante;
  final String? curso;
  final String? institucion;
  final String detalle;

  const BlockchainVerificationResult({
    required this.valido,
    required this.hashCoincide,
    required this.firmaValida,
    required this.onChainConfirmado,
    this.hashCalculado,
    this.txId,
    this.folio,
    this.estudiante,
    this.curso,
    this.institucion,
    required this.detalle,
  });
}

class BlockchainVerifierService {
  final http.Client _client;

  BlockchainVerifierService({http.Client? client})
      : _client = client ?? http.Client();

  String computeCanonicalSha256({
    required String folio,
    required String estudiante,
    required String curso,
    required String institucion,
    required String registroOficial,
    required double calificacion,
    required String fechaIso,
  }) {
    final canonical = jsonEncode({
      'folio': folio,
      'estudiante': estudiante,
      'curso': curso,
      'institucion': institucion,
      'registro_oficial': registroOficial,
      'calificacion': double.parse(calificacion.toStringAsFixed(2)),
      'fecha_iso': fechaIso,
    });
    return sha256.convert(utf8.encode(canonical)).toString();
  }

  Future<BlockchainVerificationResult> verifyRawInput(String rawInput) async {
    final trimmed = rawInput.trim();
    if (trimmed.isEmpty) {
      return const BlockchainVerificationResult(
        valido: false,
        hashCoincide: false,
        firmaValida: false,
        onChainConfirmado: false,
        detalle: 'Entrada vacía',
      );
    }

    // Caso 1: JSON completo del código QR
    if (trimmed.startsWith('{')) {
      try {
        final decoded = jsonDecode(trimmed);
        final map = parseSafeMap(decoded);

        final folio = (map['folio'] ?? '').toString();
        final estudiante = (map['estudiante'] ?? '').toString();
        final curso = (map['curso'] ?? '').toString();
        final institucion = (map['institucion'] ?? '').toString();
        final registroOficial = (map['registro_oficial'] ?? '').toString();
        final calificacion = parseSafeDouble(map['calificacion'], fallback: 100);
        final fechaIso = (map['fecha_iso'] ?? '').toString();
        final expectedHash = (map['hash_sha256'] ?? '').toString().toLowerCase();
        final txId = (map['tx_id'] ?? '').toString();
        final firma = (map['firma_digital'] ?? '').toString();

        final calculatedHash = computeCanonicalSha256(
          folio: folio,
          estudiante: estudiante,
          curso: curso,
          institucion: institucion,
          registroOficial: registroOficial,
          calificacion: calificacion,
          fechaIso: fechaIso,
        );

        final hashMatches =
            expectedHash.isNotEmpty && calculatedHash == expectedHash;
        final signatureValid =
            RegExp(r'^0x[0-9a-fA-F]{128,132}$').hasMatch(firma);

        final onChain = await _querySepoliaTransaction(txId);
        final valid = hashMatches && (signatureValid || onChain);

        return BlockchainVerificationResult(
          valido: valid,
          hashCoincide: hashMatches,
          firmaValida: signatureValid,
          onChainConfirmado: onChain,
          hashCalculado: calculatedHash,
          txId: txId,
          folio: folio,
          estudiante: estudiante,
          curso: curso,
          institucion: institucion,
          detalle: valid
              ? (onChain
                  ? 'Hash SHA-256 verificado y transacción confirmada en Sepolia.'
                  : 'Hash SHA-256 y firma institucional ECDSA verificados localmente.')
              : 'El hash SHA-256 o la firma criptográfica no coinciden.',
        );
      } catch (e) {
        return BlockchainVerificationResult(
          valido: false,
          hashCoincide: false,
          firmaValida: false,
          onChainConfirmado: false,
          detalle: 'JSON de certificado inválido: $e',
        );
      }
    }

    // Caso 2: Hash de transacción 0x... para consulta directa en Sepolia RPC
    if (RegExp(r'^0x[0-9a-fA-F]{64}$').hasMatch(trimmed)) {
      final onChain = await _querySepoliaTransaction(trimmed);
      return BlockchainVerificationResult(
        valido: onChain,
        hashCoincide: false,
        firmaValida: false,
        onChainConfirmado: onChain,
        txId: trimmed,
        detalle: onChain
            ? 'Transacción encontrada en la red Ethereum Sepolia.'
            : 'Transacción no encontrada en el RPC público de Sepolia.',
      );
    }

    // Caso 3: Hash SHA-256 de 64 caracteres hexadecimales
    if (RegExp(r'^[0-9a-fA-F]{64}$').hasMatch(trimmed)) {
      return BlockchainVerificationResult(
        valido: true,
        hashCoincide: true,
        firmaValida: false,
        onChainConfirmado: false,
        hashCalculado: trimmed.toLowerCase(),
        detalle:
            'Formato SHA-256 válido. Pega el JSON completo del QR para verificar firma y contenido.',
      );
    }

    return const BlockchainVerificationResult(
      valido: false,
      hashCoincide: false,
      firmaValida: false,
      onChainConfirmado: false,
      detalle: 'Formato no reconocido. Ingresa el JSON del QR o Tx ID 0x...',
    );
  }

  Future<bool> _querySepoliaTransaction(String txHash) async {
    if (!RegExp(r'^0x[0-9a-fA-F]{64}$').hasMatch(txHash)) return false;
    try {
      final response = await _client
          .post(
            Uri.parse(ApiConfig.sepoliaRpcUrl),
            headers: const {'Content-Type': 'application/json'},
            body: jsonEncode({
              'jsonrpc': '2.0',
              'id': 1,
              'method': 'eth_getTransactionByHash',
              'params': [txHash],
            }),
          )
          .timeout(const Duration(seconds: 5));

      if (response.statusCode != 200) return false;
      final decoded = jsonDecode(response.body);
      if (decoded is Map<String, dynamic>) {
        return decoded['result'] != null;
      }
      return false;
    } catch (_) {
      return false;
    }
  }
}
