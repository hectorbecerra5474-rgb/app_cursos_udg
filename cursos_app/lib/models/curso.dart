import 'package:flutter/foundation.dart';
import 'institucion.dart';
import 'json_parsers.dart';

@immutable
class CursoInscripcionResumen {
  final int id;
  final String estado;
  final int progresoPorcentaje;

  const CursoInscripcionResumen({
    required this.id,
    required this.estado,
    required this.progresoPorcentaje,
  });

  factory CursoInscripcionResumen.fromJson(Map<String, dynamic> json) {
    return CursoInscripcionResumen(
      id: parseSafeInt(json['id']),
      estado: (json['estado'] ?? 'Pendiente').toString(),
      progresoPorcentaje: parseSafeInt(json['progreso_porcentaje']),
    );
  }
}

@immutable
class Curso {
  final int id;
  final String codigo;
  final String titulo;
  final String descripcion;
  final String nivel;
  final int duracionHoras;
  final double precioUsd;
  final Map<String, dynamic> traducciones;
  final Institucion? institucion;
  final CursoInscripcionResumen? inscripcion;

  const Curso({
    required this.id,
    required this.codigo,
    required this.titulo,
    required this.descripcion,
    required this.nivel,
    required this.duracionHoras,
    required this.precioUsd,
    required this.traducciones,
    this.institucion,
    this.inscripcion,
  });

  String localizedTitle(String lang) {
    final map = parseSafeMap(traducciones[lang]);
    return (map['titulo'] ?? titulo).toString();
  }

  String localizedDescription(String lang) {
    final map = parseSafeMap(traducciones[lang]);
    return (map['descripcion'] ?? descripcion).toString();
  }

  factory Curso.fromJson(Map<String, dynamic> json) {
    final instMap = parseSafeMap(json['institucion']);
    final inscMap = parseSafeMap(json['inscripcion']);
    return Curso(
      id: parseSafeInt(json['id']),
      codigo: (json['codigo'] ?? '').toString(),
      titulo: (json['titulo'] ?? '').toString(),
      descripcion: (json['descripcion'] ?? '').toString(),
      nivel: (json['nivel'] ?? '').toString(),
      duracionHoras: parseSafeInt(json['duracion_horas']),
      precioUsd: parseSafeDouble(json['precio_usd']),
      traducciones: parseSafeMap(json['traducciones']),
      institucion: instMap.isNotEmpty ? Institucion.fromJson(instMap) : null,
      inscripcion: inscMap.isNotEmpty ? CursoInscripcionResumen.fromJson(inscMap) : null,
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'codigo': codigo,
        'titulo': titulo,
        'descripcion': descripcion,
        'nivel': nivel,
        'duracion_horas': duracionHoras,
        'precio_usd': precioUsd,
        'traducciones': traducciones,
        'institucion': institucion?.toJson(),
      };
}
