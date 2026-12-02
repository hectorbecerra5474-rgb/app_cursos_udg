import 'package:flutter/foundation.dart';
import 'json_parsers.dart';

@immutable
class RendimientoModulo {
  final String modulo;
  final double puntaje;

  const RendimientoModulo({
    required this.modulo,
    required this.puntaje,
  });

  factory RendimientoModulo.fromJson(Map<String, dynamic> json) {
    return RendimientoModulo(
      modulo: (json['modulo'] ?? '').toString(),
      puntaje: parseSafeDouble(json['puntaje']),
    );
  }
}

@immutable
class Analiticas {
  final double progresoPromedio;
  final int cursosCompletados;
  final int horasAcreditadas;
  final List<RendimientoModulo> rendimientoModulos;

  const Analiticas({
    required this.progresoPromedio,
    required this.cursosCompletados,
    required this.horasAcreditadas,
    required this.rendimientoModulos,
  });

  factory Analiticas.fromJson(Map<String, dynamic> json) {
    final rawList = json['rendimiento_modulos'];
    final modulos = rawList is List
        ? rawList
            .map((e) => RendimientoModulo.fromJson(parseSafeMap(e)))
            .toList()
        : const <RendimientoModulo>[];

    return Analiticas(
      progresoPromedio: parseSafeDouble(json['progreso_promedio']),
      cursosCompletados: parseSafeInt(json['cursos_completados']),
      horasAcreditadas: parseSafeInt(json['horas_acreditadas']),
      rendimientoModulos: modulos,
    );
  }

  Map<String, dynamic> toJson() => {
        'progreso_promedio': progresoPromedio,
        'cursos_completados': cursosCompletados,
        'horas_acreditadas': horasAcreditadas,
      };
}
