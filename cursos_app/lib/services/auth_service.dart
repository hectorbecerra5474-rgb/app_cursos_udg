import '../models/json_parsers.dart';
import '../models/usuario.dart';
import 'api_service.dart';

class AuthResult {
  final String token;
  final Usuario usuario;

  const AuthResult({required this.token, required this.usuario});
}

class AuthService {
  final ApiService _api;

  AuthService(this._api);

  Future<AuthResult> login({
    required String email,
    required String password,
  }) async {
    final data = await _api.post(
      '/auth/login',
      body: {'email': email.trim(), 'password': password},
      requiresAuth: false,
    );
    return _persistAuthResponse(data);
  }

  Future<AuthResult> register({
    required String nombre,
    required String email,
    required String password,
    required String paisCodigo,
    required String idiomaPreferido,
  }) async {
    final data = await _api.post(
      '/auth/register',
      body: {
        'nombre': nombre.trim(),
        'email': email.trim(),
        'password': password,
        'pais_codigo': paisCodigo,
        'idioma_preferido': idiomaPreferido,
      },
      requiresAuth: false,
    );
    return _persistAuthResponse(data);
  }

  Future<AuthResult> demoLogin() async {
    final data = await _api.post('/auth/demo', requiresAuth: false);
    return _persistAuthResponse(data);
  }

  Future<Usuario?> restoreSession() async {
    final token = await _api.getToken();
    if (token == null || token.isEmpty) return null;
    final userMap = await _api.getSavedUserJson();
    if (userMap == null) return null;
    return Usuario.fromJson(userMap);
  }

  Future<void> logout() => _api.clearSession();

  Future<AuthResult> _persistAuthResponse(dynamic data) async {
    final map = parseSafeMap(data);
    final token = (map['token'] ?? '').toString();
    final userMap = parseSafeMap(map['usuario']);
    if (token.isEmpty || userMap.isEmpty) {
      throw const ApiException('Credenciales o respuesta incompleta');
    }
    await _api.saveSession(token, userMap);
    return AuthResult(token: token, usuario: Usuario.fromJson(userMap));
  }
}
