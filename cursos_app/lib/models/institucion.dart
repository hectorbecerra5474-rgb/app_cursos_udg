import 'package:flutter/foundation.dart';
import 'json_parsers.dart';

@immutable
class Institucion {
  final int id;
  final String nombre;
  final String paisCodigo;
  final String paisNombre;
  final String registroOficial;
  final String acuerdoTipo;
  final String sitioWeb;

  const Institucion({
    required this.id,
    required this.nombre,
    required this.paisCodigo,
    required this.paisNombre,
    required this.registroOficial,
    required this.acuerdoTipo,
    required this.sitioWeb,
  });

  factory Institucion.fromJson(Map<String, dynamic> json) {
    return Institucion(
      id: parseSafeInt(json['id']),
      nombre: (json['nombre'] ?? '').toString(),
      paisCodigo: (json['pais_codigo'] ?? '').toString(),
      paisNombre: (json['pais_nombre'] ?? '').toString(),
      registroOficial: (json['registro_oficial'] ?? '').toString(),
      acuerdoTipo: (json['acuerdo_tipo'] ?? '').toString(),
      sitioWeb: (json['sitio_web'] ?? '').toString(),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'nombre': nombre,
        'pais_codigo': paisCodigo,
        'pais_nombre': paisNombre,
        'registro_oficial': registroOficial,
        'acuerdo_tipo': acuerdoTipo,
        'sitio_web': sitioWeb,
      };
}
