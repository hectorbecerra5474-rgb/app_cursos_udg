import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:http/http.dart' as http;

import '../config/api_config.dart';

class ApiException implements Exception {
  final String message;
  final int? statusCode;

  const ApiException(this.message, {this.statusCode});

  @override
  String toString() => message;
}

class ApiService {
  static const String _tokenKey = 'jwt_token';
  static const String _userKey = 'user_json';

  final FlutterSecureStorage _storage;
  final http.Client _client;

  ApiService({FlutterSecureStorage? storage, http.Client? client})
      : _storage = storage ?? const FlutterSecureStorage(),
        _client = client ?? http.Client();

  Future<void> saveSession(String token, Map<String, dynamic> userJson) async {
    await _storage.write(key: _tokenKey, value: token);
    await _storage.write(key: _userKey, value: jsonEncode(userJson));
  }

  Future<String?> getToken() => _storage.read(key: _tokenKey);

  Future<Map<String, dynamic>?> getSavedUserJson() async {
    final raw = await _storage.read(key: _userKey);
    if (raw == null || raw.isEmpty) return null;
    try {
      final decoded = jsonDecode(raw);
      return decoded is Map<String, dynamic> ? decoded : null;
    } catch (_) {
      return null;
    }
  }

  Future<void> clearSession() async {
    await _storage.delete(key: _tokenKey);
    await _storage.delete(key: _userKey);
  }

  Future<dynamic> get(String path, {Map<String, String>? query}) async {
    return _request('GET', path, query: query);
  }

  Future<dynamic> post(
    String path, {
    Map<String, dynamic>? body,
    bool requiresAuth = true,
  }) async {
    return _request(
      'POST',
      path,
      body: body,
      requiresAuth: requiresAuth,
    );
  }

  Future<dynamic> _request(
    String method,
    String path, {
    Map<String, String>? query,
    Map<String, dynamic>? body,
    bool requiresAuth = true,
  }) async {
    try {
      final baseUri = Uri.parse('${ApiConfig.baseUrl}$path');
      final uri = query != null && query.isNotEmpty
          ? baseUri.replace(queryParameters: query)
          : baseUri;

      final headers = <String, String>{
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      };

      if (requiresAuth) {
        final token = await getToken();
        if (token != null && token.isNotEmpty) {
          headers['Authorization'] = 'Bearer $token';
        }
      }

      late http.Response response;
      if (method == 'GET') {
        response = await _client
            .get(uri, headers: headers)
            .timeout(ApiConfig.requestTimeout);
      } else {
        response = await _client
            .post(
              uri,
              headers: headers,
              body: jsonEncode(body ?? const <String, dynamic>{}),
            )
            .timeout(ApiConfig.requestTimeout);
      }

      Map<String, dynamic> decoded;
      try {
        final raw = jsonDecode(response.body);
        decoded = raw is Map<String, dynamic>
            ? raw
            : <String, dynamic>{'ok': false, 'mensaje': 'Respuesta inválida'};
      } catch (_) {
        throw ApiException(
          'Respuesta no válida del servidor (HTTP ${response.statusCode})',
          statusCode: response.statusCode,
        );
      }

      final ok = decoded['ok'] == true;
      final mensaje = (decoded['mensaje'] ?? 'Error de servidor').toString();

      if (response.statusCode >= 200 && response.statusCode < 300 && ok) {
        return decoded['datos'];
      }

      throw ApiException(mensaje, statusCode: response.statusCode);
    } on TimeoutException {
      throw const ApiException(
        'Tiempo de espera agotado (60s). El servidor podría estar iniciando.',
      );
    } on SocketException {
      throw const ApiException(
        'Sin conexión de red. Verifica tu acceso a internet.',
      );
    } on ApiException {
      rethrow;
    } catch (e) {
      throw ApiException('Error inesperado: $e');
    }
  }
}
