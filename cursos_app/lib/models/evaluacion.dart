import 'package:flutter/foundation.dart';
import 'json_parsers.dart';

@immutable
class PreguntaEvaluacion {
  final int id;
  final String pregunta;
  final List<String> opciones;

  const PreguntaEvaluacion({
    required this.id,
    required this.pregunta,
    required this.opciones,
  });

  factory PreguntaEvaluacion.fromJson(Map<String, dynamic> json) {
    final rawOpts = json['opciones'];
    final opts = rawOpts is List
        ? rawOpts.map((e) => e.toString()).toList()
        : const <String>[];
    return PreguntaEvaluacion(
      id: parseSafeInt(json['id']),
      pregunta: (json['pregunta'] ?? '').toString(),
      opciones: opts,
    );
  }
}

@immutable
class Evaluacion {
  final int id;
  final int cursoId;
  final int? moduloId;
  final String titulo;
  final int puntajeMinimo;
  final List<PreguntaEvaluacion> preguntas;

  const Evaluacion({
    required this.id,
    required this.cursoId,
    this.moduloId,
    required this.titulo,
    required this.puntajeMinimo,
    required this.preguntas,
  });

  bool get esFinal => moduloId == null;

  factory Evaluacion.fromJson(Map<String, dynamic> json) {
    final rawPreguntas = json['preguntas'] ?? json['preguntas_json'];
    final list = rawPreguntas is List
        ? rawPreguntas
            .map((item) => PreguntaEvaluacion.fromJson(parseSafeMap(item)))
            .toList()
        : const <PreguntaEvaluacion>[];

    return Evaluacion(
      id: parseSafeInt(json['id']),
      cursoId: parseSafeInt(json['curso_id']),
      moduloId: json['modulo_id'] != null ? parseSafeInt(json['modulo_id']) : null,
      titulo: (json['titulo'] ?? '').toString(),
      puntajeMinimo: parseSafeInt(json['puntaje_minimo'], fallback: 70),
      preguntas: list,
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'curso_id': cursoId,
        'modulo_id': moduloId,
        'titulo': titulo,
        'puntaje_minimo': puntajeMinimo,
      };
}
