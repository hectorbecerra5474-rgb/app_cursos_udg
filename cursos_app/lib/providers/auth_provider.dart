import 'package:flutter/material.dart';

import '../models/usuario.dart';
import '../services/auth_service.dart';

class AuthProvider extends ChangeNotifier {
  final AuthService _authService;

  Usuario? _usuario;
  bool _loading = false;
  bool _initialized = false;
  String? _error;

  AuthProvider(this._authService);

  Usuario? get usuario => _usuario;
  bool get isAuthenticated => _usuario != null;
  bool get isLoading => _loading;
  bool get isInitialized => _initialized;
  String? get error => _error;

  Future<void> init() async {
    try {
      _usuario = await _authService.restoreSession();
    } catch (_) {
      _usuario = null;
    } finally {
      _initialized = true;
      notifyListeners();
    }
  }

  Future<bool> login(String email, String password) async {
    return _runAuth(() => _authService.login(email: email, password: password));
  }

  Future<bool> register({
    required String nombre,
    required String email,
    required String password,
    required String paisCodigo,
    required String idiomaPreferido,
  }) async {
    return _runAuth(
      () => _authService.register(
        nombre: nombre,
        email: email,
        password: password,
        paisCodigo: paisCodigo,
        idiomaPreferido: idiomaPreferido,
      ),
    );
  }

  Future<bool> demoLogin() async {
    return _runAuth(() => _authService.demoLogin());
  }

  Future<void> logout() async {
    await _authService.logout();
    _usuario = null;
    _error = null;
    notifyListeners();
  }

  Future<bool> _runAuth(Future<AuthResult> Function() action) async {
    _loading = true;
    _error = null;
    notifyListeners();
    try {
      final res = await action();
      _usuario = res.usuario;
      return true;
    } catch (e) {
      _error = e.toString();
      return false;
    } finally {
      _loading = false;
      notifyListeners();
    }
  }
}
