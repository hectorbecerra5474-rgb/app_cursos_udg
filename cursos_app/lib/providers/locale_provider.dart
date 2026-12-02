import 'package:flutter/material.dart';

class LocaleProvider extends ChangeNotifier {
  Locale _locale = const Locale('es');

  Locale get locale => _locale;
  String get languageCode => _locale.languageCode;

  static const List<Locale> supportedLocales = [
    Locale('es'),
    Locale('en'),
    Locale('pt'),
  ];

  void setLocale(String languageCode) {
    final normalized = languageCode.toLowerCase();
    if (!['es', 'en', 'pt'].contains(normalized)) return;
    if (_locale.languageCode == normalized) return;
    _locale = Locale(normalized);
    notifyListeners();
  }
}
