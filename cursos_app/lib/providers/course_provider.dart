import 'package:flutter/material.dart';

import '../models/analiticas.dart';
import '../models/certificado.dart';
import '../models/curso.dart';
import '../models/inscripcion.dart';
import '../services/analytics_service.dart';
import '../services/course_service.dart';

class CourseProvider extends ChangeNotifier {
  final CourseService _courseService;
  final AnalyticsService _analyticsService;

  CourseProvider(this._courseService, this._analyticsService);

  List<Curso> _cursos = const [];
  List<Inscripcion> _inscripciones = const [];
  List<Certificado> _certificados = const [];
  Analiticas? _analiticas;
  String? _selectedCountry;
  bool _loading = false;
  String? _error;

  List<Curso> get cursos => _cursos;
  List<Inscripcion> get inscripciones => _inscripciones;
  List<Certificado> get certificados => _certificados;
  Analiticas? get analiticas => _analiticas;
  String? get selectedCountry => _selectedCountry;
  bool get isLoading => _loading;
  String? get error => _error;

  void setCountryFilter(String? countryCode, String lang) {
    _selectedCountry = countryCode;
    loadCatalog(lang: lang);
  }

  Future<void> loadCatalog({required String lang}) async {
    _loading = true;
    _error = null;
    notifyListeners();
    try {
      _cursos = await _courseService.getCursos(
        lang: lang,
        pais: _selectedCountry,
      );
    } catch (e) {
      _error = e.toString();
    } finally {
      _loading = false;
      notifyListeners();
    }
  }

  Future<void> loadMyCourses({required String lang}) async {
    _loading = true;
    _error = null;
    notifyListeners();
    try {
      _inscripciones = await _courseService.getMisInscripciones(lang: lang);
    } catch (e) {
      _error = e.toString();
    } finally {
      _loading = false;
      notifyListeners();
    }
  }

  Future<void> loadAnalytics() async {
    _loading = true;
    _error = null;
    notifyListeners();
    try {
      _analiticas = await _analyticsService.getAnaliticas();
    } catch (e) {
      _error = e.toString();
    } finally {
      _loading = false;
      notifyListeners();
    }
  }

  Future<void> loadCertificates() async {
    _loading = true;
    _error = null;
    notifyListeners();
    try {
      _certificados = await _courseService.getCertificados();
    } catch (e) {
      _error = e.toString();
    } finally {
      _loading = false;
      notifyListeners();
    }
  }

  Future<void> refreshAll({required String lang}) async {
    await Future.wait([
      loadCatalog(lang: lang),
      loadMyCourses(lang: lang),
      loadAnalytics(),
      loadCertificates(),
    ]);
  }
}
