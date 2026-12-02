import '../models/certificado.dart';
import '../models/json_parsers.dart';
import 'api_service.dart';

class EvaluationAttemptResult {
  final double puntaje;
  final bool aprobado;
  final int progresoPorcentaje;
  final Certificado? certificado;

  const EvaluationAttemptResult({
    required this.puntaje,
    required this.aprobado,
    required this.progresoPorcentaje,
    this.certificado,
  });
}

class EvaluationService {
  final ApiService _api;

  EvaluationService(this._api);

  Future<EvaluationAttemptResult> enviarIntento({
    required int evaluacionId,
    required int inscripcionId,
    required List<int> respuestas,
  }) async {
    final data = await _api.post(
      '/evaluaciones/$evaluacionId/intento',
      body: {
        'inscripcion_id': inscripcionId,
        'respuestas': respuestas,
      },
    );

    final map = parseSafeMap(data);
    final certMap = parseSafeMap(map['certificado']);

    return EvaluationAttemptResult(
      puntaje: parseSafeDouble(map['puntaje']),
      aprobado: parseSafeBool(map['aprobado']),
      progresoPorcentaje: parseSafeInt(map['progreso_porcentaje']),
      certificado: certMap.isNotEmpty ? Certificado.fromJson(certMap) : null,
    );
  }
}
