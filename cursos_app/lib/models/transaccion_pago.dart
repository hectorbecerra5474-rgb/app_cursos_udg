import 'package:flutter/foundation.dart';
import 'json_parsers.dart';

@immutable
class TransaccionPago {
  final int id;
  final int inscripcionId;
  final String gateway;
  final String metodoPago;
  final double monto;
  final String moneda;
  final String? ultimosDigitos;
  final String idTransaccionGateway;
  final String estado;
  final bool pciCompliant;

  const TransaccionPago({
    required this.id,
    required this.inscripcionId,
    required this.gateway,
    required this.metodoPago,
    required this.monto,
    required this.moneda,
    this.ultimosDigitos,
    required this.idTransaccionGateway,
    required this.estado,
    required this.pciCompliant,
  });

  factory TransaccionPago.fromJson(Map<String, dynamic> json) {
    return TransaccionPago(
      id: parseSafeInt(json['id']),
      inscripcionId: parseSafeInt(json['inscripcion_id']),
      gateway: (json['gateway'] ?? '').toString(),
      metodoPago: (json['metodo_pago'] ?? '').toString(),
      monto: parseSafeDouble(json['monto']),
      moneda: (json['moneda'] ?? 'USD').toString(),
      ultimosDigitos: json['ultimos_digitos']?.toString(),
      idTransaccionGateway: (json['id_transaccion_gateway'] ?? '').toString(),
      estado: (json['estado'] ?? 'Completado').toString(),
      pciCompliant: parseSafeBool(json['pci_compliant'], fallback: true),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'inscripcion_id': inscripcionId,
        'gateway': gateway,
        'metodo_pago': metodoPago,
        'monto': monto,
        'moneda': moneda,
        'ultimos_digitos': ultimosDigitos,
        'id_transaccion_gateway': idTransaccionGateway,
        'estado': estado,
        'pci_compliant': pciCompliant,
      };
}
