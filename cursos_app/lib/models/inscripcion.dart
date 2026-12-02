import 'package:flutter/foundation.dart';
import 'certificado.dart';
import 'curso.dart';
import 'json_parsers.dart';

@immutable
class EntregaResumen {
  final int id;
  final int evaluacionId;
  final double puntajeObtenido;
  final bool aprobado;

  const EntregaResumen({
    required this.id,
    required this.evaluacionId,
    required this.puntajeObtenido,
    required this.aprobado,
  });

  factory EntregaResumen.fromJson(Map<String, dynamic> json) {
    return EntregaResumen(
      id: parseSafeInt(json['id']),
      evaluacionId: parseSafeInt(json['evaluacion_id']),
      puntajeObtenido: parseSafeDouble(json['puntaje_obtenido']),
      aprobado: parseSafeBool(json['aprobado']),
    );
  }
}

@immutable
class Inscripcion {
  final int id;
  final int usuarioId;
  final int cursoId;
  final String estado;
  final int progresoPorcentaje;
  final double? calificacionFinal;
  final String? fechaCompletado;
  final Curso? curso;
  final Certificado? certificado;
  final List<EntregaResumen> entregas;

  const Inscripcion({
    required this.id,
    required this.usuarioId,
    required this.cursoId,
    required this.estado,
    required this.progresoPorcentaje,
    this.calificacionFinal,
    this.fechaCompletado,
    this.curso,
    this.certificado,
    this.entregas = const [],
  });

  factory Inscripcion.fromJson(Map<String, dynamic> json) {
    final cursoMap = parseSafeMap(json['curso']);
    final certMap = parseSafeMap(json['certificado']);
    final rawEntregas = json['entregas'];
    final entregasList = rawEntregas is List
        ? rawEntregas
            .map((e) => EntregaResumen.fromJson(parseSafeMap(e)))
            .toList()
        : const <EntregaResumen>[];

    return Inscripcion(
      id: parseSafeInt(json['id']),
      usuarioId: parseSafeInt(json['usuario_id']),
      cursoId: parseSafeInt(json['curso_id']),
      estado: (json['estado'] ?? 'Pendiente').toString(),
      progresoPorcentaje: parseSafeInt(json['progreso_porcentaje']),
      calificacionFinal: json['calificacion_final'] != null
          ? parseSafeDouble(json['calificacion_final'])
          : null,
      fechaCompletado: json['fecha_completado']?.toString(),
      curso: cursoMap.isNotEmpty ? Curso.fromJson(cursoMap) : null,
      certificado: certMap.isNotEmpty ? Certificado.fromJson(certMap) : null,
      entregas: entregasList,
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'usuario_id': usuarioId,
        'curso_id': cursoId,
        'estado': estado,
        'progreso_porcentaje': progresoPorcentaje,
        'calificacion_final': calificacionFinal,
        'fecha_completado': fechaCompletado,
      };
}
