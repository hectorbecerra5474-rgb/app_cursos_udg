import '../models/analiticas.dart';
import '../models/json_parsers.dart';
import 'api_service.dart';

class AnalyticsService {
  final ApiService _api;

  AnalyticsService(this._api);

  Future<Analiticas> getAnaliticas() async {
    final data = await _api.get('/analiticas');
    return Analiticas.fromJson(parseSafeMap(data));
  }
}
