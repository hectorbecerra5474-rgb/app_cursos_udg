import '../models/certificado.dart';
import '../models/curso.dart';
import '../models/evaluacion.dart';
import '../models/inscripcion.dart';
import '../models/institucion.dart';
import '../models/json_parsers.dart';
import '../models/modulo.dart';
import 'api_service.dart';

class CursoDetalleData {
  final Curso curso;
  final Institucion? institucion;
  final List<Modulo> modulos;
  final List<Evaluacion> evaluaciones;
  final Inscripcion? inscripcion;

  const CursoDetalleData({
    required this.curso,
    this.institucion,
    required this.modulos,
    required this.evaluaciones,
    this.inscripcion,
  });
}

class CourseService {
  final ApiService _api;

  CourseService(this._api);

  Future<List<Curso>> getCursos({
    required String lang,
    String? pais,
  }) async {
    final query = <String, String>{'lang': lang};
    if (pais != null && pais.isNotEmpty) {
      query['pais'] = pais;
    }
    final data = await _api.get('/cursos', query: query);
    if (data is! List) return const [];
    return data.map((item) => Curso.fromJson(parseSafeMap(item))).toList();
  }

  Future<CursoDetalleData> getCursoDetalle({
    required int cursoId,
    required String lang,
  }) async {
    final data = await _api.get('/cursos/$cursoId', query: {'lang': lang});
    final map = parseSafeMap(data);

    final cursoMap = parseSafeMap(map['curso']);
    final instMap = parseSafeMap(map['institucion']);
    final rawModulos = map['modulos'];
    final rawEvals = map['evaluaciones'];
    final inscMap = parseSafeMap(map['inscripcion']);

    return CursoDetalleData(
      curso: Curso.fromJson(cursoMap),
      institucion: instMap.isNotEmpty ? Institucion.fromJson(instMap) : null,
      modulos: rawModulos is List
          ? rawModulos.map((m) => Modulo.fromJson(parseSafeMap(m))).toList()
          : const [],
      evaluaciones: rawEvals is List
          ? rawEvals.map((e) => Evaluacion.fromJson(parseSafeMap(e))).toList()
          : const [],
      inscripcion: inscMap.isNotEmpty ? Inscripcion.fromJson(inscMap) : null,
    );
  }

  Future<List<Inscripcion>> getMisInscripciones({required String lang}) async {
    final data = await _api.get('/inscripciones/mias', query: {'lang': lang});
    if (data is! List) return const [];
    return data.map((item) => Inscripcion.fromJson(parseSafeMap(item))).toList();
  }

  Future<List<Certificado>> getCertificados() async {
    final data = await _api.get('/certificados');
    if (data is! List) return const [];
    return data.map((item) => Certificado.fromJson(parseSafeMap(item))).toList();
  }

  Future<Certificado> getCertificadoDetalle(int id) async {
    final data = await _api.get('/certificados/$id');
    return Certificado.fromJson(parseSafeMap(data));
  }
}
