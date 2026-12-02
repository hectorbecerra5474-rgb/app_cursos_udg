import '../models/inscripcion.dart';
import '../models/json_parsers.dart';
import '../models/transaccion_pago.dart';
import 'api_service.dart';

class PaymentResult {
  final TransaccionPago transaccion;
  final Inscripcion inscripcion;

  const PaymentResult({
    required this.transaccion,
    required this.inscripcion,
  });
}

class PaymentService {
  final ApiService _api;

  PaymentService(this._api);

  Future<PaymentResult> procesarPago({
    required int cursoId,
    required String gateway,
    required String metodoPago,
    required String moneda,
    String? ultimosDigitos,
  }) async {
    final data = await _api.post('/pagos/procesar', body: {
      'curso_id': cursoId,
      'gateway': gateway,
      'metodo_pago': metodoPago,
      'moneda': moneda,
      if (ultimosDigitos != null && ultimosDigitos.isNotEmpty)
        'ultimos_digitos': ultimosDigitos,
    });

    final map = parseSafeMap(data);
    return PaymentResult(
      transaccion: TransaccionPago.fromJson(parseSafeMap(map['transaccion'])),
      inscripcion: Inscripcion.fromJson(parseSafeMap(map['inscripcion'])),
    );
  }
}
