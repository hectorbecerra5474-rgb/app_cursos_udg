import 'package:flutter/foundation.dart';
import 'json_parsers.dart';

@immutable
class Modulo {
  final int id;
  final int cursoId;
  final int orden;
  final String titulo;
  final String descripcion;
  final String assetHtml;
  final Map<String, dynamic> traducciones;

  const Modulo({
    required this.id,
    required this.cursoId,
    required this.orden,
    required this.titulo,
    required this.descripcion,
    required this.assetHtml,
    required this.traducciones,
  });

  String localizedTitle(String lang) {
    final map = parseSafeMap(traducciones[lang]);
    return (map['titulo'] ?? titulo).toString();
  }

  factory Modulo.fromJson(Map<String, dynamic> json) {
    return Modulo(
      id: parseSafeInt(json['id']),
      cursoId: parseSafeInt(json['curso_id']),
      orden: parseSafeInt(json['orden'], fallback: 1),
      titulo: (json['titulo'] ?? '').toString(),
      descripcion: (json['descripcion'] ?? '').toString(),
      assetHtml: (json['asset_html'] ?? 'modulo_1.html').toString(),
      traducciones: parseSafeMap(json['traducciones']),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'curso_id': cursoId,
        'orden': orden,
        'titulo': titulo,
        'descripcion': descripcion,
        'asset_html': assetHtml,
        'traducciones': traducciones,
      };
}
