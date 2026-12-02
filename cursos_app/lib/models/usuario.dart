import 'package:flutter/foundation.dart';
import 'json_parsers.dart';

@immutable
class Usuario {
  final int id;
  final String nombre;
  final String email;
  final String paisCodigo;
  final String idiomaPreferido;
  final bool esDemo;

  const Usuario({
    required this.id,
    required this.nombre,
    required this.email,
    required this.paisCodigo,
    required this.idiomaPreferido,
    required this.esDemo,
  });

  factory Usuario.fromJson(Map<String, dynamic> json) {
    return Usuario(
      id: parseSafeInt(json['id']),
      nombre: (json['nombre'] ?? '').toString(),
      email: (json['email'] ?? '').toString(),
      paisCodigo: (json['pais_codigo'] ?? 'MX').toString(),
      idiomaPreferido: (json['idioma_preferido'] ?? 'es').toString(),
      esDemo: parseSafeBool(json['es_demo']),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'nombre': nombre,
        'email': email,
        'pais_codigo': paisCodigo,
        'idioma_preferido': idiomaPreferido,
        'es_demo': esDemo,
      };
}
