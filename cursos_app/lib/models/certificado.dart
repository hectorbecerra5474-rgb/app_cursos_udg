import 'package:flutter/foundation.dart';
import 'institucion.dart';
import 'json_parsers.dart';

@immutable
class Certificado {
  final int id;
  final int inscripcionId;
  final String numeroCertificado;
  final String hashSha256;
  final String blockchainTxId;
  final String blockchainRed;
  final String firmaDigital;
  final String fechaEmision;
  final double? calificacionFinal;
  final String estudianteNombre;
  final String cursoTitulo;
  final Institucion? institucion;
  final Map<String, dynamic> qrPayload;

  const Certificado({
    required this.id,
    required this.inscripcionId,
    required this.numeroCertificado,
    required this.hashSha256,
    required this.blockchainTxId,
    required this.blockchainRed,
    required this.firmaDigital,
    required this.fechaEmision,
    this.calificacionFinal,
    required this.estudianteNombre,
    required this.cursoTitulo,
    this.institucion,
    required this.qrPayload,
  });

  factory Certificado.fromJson(Map<String, dynamic> json) {
    final estMap = parseSafeMap(json['estudiante']);
    final cursoMap = parseSafeMap(json['curso']);
    final instMap = parseSafeMap(json['institucion']);
    final qrMap = parseSafeMap(json['qr_payload']);

    return Certificado(
      id: parseSafeInt(json['id']),
      inscripcionId: parseSafeInt(json['inscripcion_id']),
      numeroCertificado: (json['numero_certificado'] ?? '').toString(),
      hashSha256: (json['hash_sha256'] ?? '').toString(),
      blockchainTxId: (json['blockchain_tx_id'] ?? '').toString(),
      blockchainRed: (json['blockchain_red'] ?? 'Sepolia').toString(),
      firmaDigital: (json['firma_digital'] ?? '').toString(),
      fechaEmision: (json['fecha_emision'] ?? '').toString(),
      calificacionFinal: json['calificacion_final'] != null
          ? parseSafeDouble(json['calificacion_final'])
          : null,
      estudianteNombre:
          (estMap['nombre'] ?? qrMap['estudiante'] ?? '').toString(),
      cursoTitulo: (cursoMap['titulo'] ?? qrMap['curso'] ?? '').toString(),
      institucion: instMap.isNotEmpty ? Institucion.fromJson(instMap) : null,
      qrPayload: qrMap.isNotEmpty
          ? qrMap
          : {
              'folio': (json['numero_certificado'] ?? '').toString(),
              'hash_sha256': (json['hash_sha256'] ?? '').toString(),
              'tx_id': (json['blockchain_tx_id'] ?? '').toString(),
              'firma_digital': (json['firma_digital'] ?? '').toString(),
            },
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'inscripcion_id': inscripcionId,
        'numero_certificado': numeroCertificado,
        'hash_sha256': hashSha256,
        'blockchain_tx_id': blockchainTxId,
        'blockchain_red': blockchainRed,
        'firma_digital': firmaDigital,
        'fecha_emision': fechaEmision,
        'calificacion_final': calificacionFinal,
        'qr_payload': qrPayload,
      };
}
