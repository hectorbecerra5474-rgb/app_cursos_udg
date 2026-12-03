import 'dart:math' as math;

import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../models/analiticas.dart';
import '../providers/course_provider.dart';
import '../providers/locale_provider.dart';

class AnalyticsScreen extends StatefulWidget {
  const AnalyticsScreen({super.key});

  @override
  State<AnalyticsScreen> createState() => _AnalyticsScreenState();
}

class _AnalyticsScreenState extends State<AnalyticsScreen> {
  int? _selectedCursoId;

  List<RendimientoModulo> _aggregateByModule(
    List<RendimientoModulo> items,
    int? cursoId,
  ) {
    final filtered = cursoId == null
        ? items
        : items.where((e) => e.cursoId == cursoId).toList();

    final maxByLabel = <String, double>{};
    for (final item in filtered) {
      final raw = item.modulo.trim();
      final shortLabel = raw.toLowerCase().contains('final')
          ? 'Final'
          : (raw.startsWith('M') ? raw.split(' ').first : raw);
      final current = maxByLabel[shortLabel] ?? -1;
      maxByLabel[shortLabel] = math.max(current, item.puntaje);
    }

    return maxByLabel.entries
        .map((e) => RendimientoModulo(modulo: e.key, puntaje: e.value))
        .toList();
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final lang = context.watch<LocaleProvider>().languageCode;
    final provider = context.watch<CourseProvider>();
    final data = provider.analiticas;

    if (provider.isLoading && data == null) {
      return const Center(child: CircularProgressIndicator());
    }

    if (data == null) {
      return Center(child: Text(l10n.noAnalyticsData));
    }

    final enrolledCourses = provider.inscripciones
        .where((i) => i.curso != null)
        .map((i) => i.curso!)
        .toList();

    final validSelectedId = enrolledCourses.any((c) => c.id == _selectedCursoId)
        ? _selectedCursoId
        : (enrolledCourses.isNotEmpty ? enrolledCourses.first.id : null);

    final progress = data.progresoPromedio.clamp(0, 100).toDouble();
    final remaining = (100.0 - progress).clamp(0, 100).toDouble();
    final modulos = _aggregateByModule(data.rendimientoModulos, validSelectedId);

    return RefreshIndicator(
      onRefresh: () => provider.loadAnalytics(),
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Row(
            children: [
              Expanded(
                child: _StatCard(
                  title: l10n.completedCourses,
                  value: '${data.cursosCompletados}',
                  icon: Icons.check_circle_outline,
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: _StatCard(
                  title: l10n.accreditedHours,
                  value: '${data.horasAcreditadas}h',
                  icon: Icons.schedule_rounded,
                ),
              ),
            ],
          ),
          const SizedBox(height: 16),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                children: [
                  Text(
                    '${l10n.avgProgress}: ${progress.toStringAsFixed(0)}%',
                    style: Theme.of(context)
                        .textTheme
                        .titleMedium
                        ?.copyWith(fontWeight: FontWeight.bold),
                  ),
                  const SizedBox(height: 16),
                  SizedBox(
                    height: 180,
                    child: PieChart(
                      PieChartData(
                        centerSpaceRadius: 48,
                        sectionsSpace: 2,
                        sections: [
                          PieChartSectionData(
                            value: progress == 0 ? 0.1 : progress,
                            color: Theme.of(context).colorScheme.primary,
                            title: '${progress.toStringAsFixed(0)}%',
                            radius: 32,
                            titleStyle: const TextStyle(
                              color: Colors.white,
                              fontWeight: FontWeight.bold,
                              fontSize: 12,
                            ),
                          ),
                          PieChartSectionData(
                            value: remaining,
                            color: Colors.grey.shade300,
                            title: '',
                            radius: 28,
                          ),
                        ],
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 16),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    l10n.modulePerformance,
                    style: Theme.of(context)
                        .textTheme
                        .titleMedium
                        ?.copyWith(fontWeight: FontWeight.bold),
                  ),
                  if (enrolledCourses.isNotEmpty) ...[
                    const SizedBox(height: 12),
                    DropdownButtonFormField<int>(
                      initialValue: validSelectedId,
                      isExpanded: true,
                      decoration: const InputDecoration(
                        border: OutlineInputBorder(),
                        contentPadding: EdgeInsets.symmetric(
                          horizontal: 12,
                          vertical: 10,
                        ),
                      ),
                      items: enrolledCourses
                          .map(
                            (c) => DropdownMenuItem<int>(
                              value: c.id,
                              child: Text(
                                c.localizedTitle(lang),
                                overflow: TextOverflow.ellipsis,
                              ),
                            ),
                          )
                          .toList(),
                      onChanged: (val) => setState(() => _selectedCursoId = val),
                    ),
                  ],
                  const SizedBox(height: 16),
                  if (modulos.isEmpty)
                    Text(l10n.noAnalyticsData)
                  else
                    SizedBox(
                      height: 220,
                      child: BarChart(
                        BarChartData(
                          maxY: 100,
                          borderData: FlBorderData(show: false),
                          titlesData: FlTitlesData(
                            topTitles: const AxisTitles(
                              sideTitles: SideTitles(showTitles: false),
                            ),
                            rightTitles: const AxisTitles(
                              sideTitles: SideTitles(showTitles: false),
                            ),
                            bottomTitles: AxisTitles(
                              sideTitles: SideTitles(
                                showTitles: true,
                                reservedSize: 32,
                                getTitlesWidget: (value, meta) {
                                  final idx = value.toInt();
                                  if (idx < 0 || idx >= modulos.length) {
                                    return const SizedBox.shrink();
                                  }
                                  return Padding(
                                    padding: const EdgeInsets.only(top: 8),
                                    child: Text(
                                      modulos[idx].modulo,
                                      style: const TextStyle(fontSize: 11),
                                    ),
                                  );
                                },
                              ),
                            ),
                          ),
                          barGroups: List.generate(modulos.length, (i) {
                            return BarChartGroupData(
                              x: i,
                              barRods: [
                                BarChartRodData(
                                  toY: modulos[i].puntaje.clamp(0, 100),
                                  width: 22,
                                  color: Theme.of(context).colorScheme.primary,
                                  borderRadius: const BorderRadius.vertical(
                                    top: Radius.circular(6),
                                  ),
                                ),
                              ],
                            );
                          }),
                        ),
                      ),
                    ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}

class _StatCard extends StatelessWidget {
  final String title;
  final String value;
  final IconData icon;

  const _StatCard({
    required this.title,
    required this.value,
    required this.icon,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(icon, color: Theme.of(context).colorScheme.primary),
            const SizedBox(height: 8),
            Text(
              value,
              style: Theme.of(context)
                  .textTheme
                  .headlineSmall
                  ?.copyWith(fontWeight: FontWeight.bold),
            ),
            Text(title, style: Theme.of(context).textTheme.bodySmall),
          ],
        ),
      ),
    );
  }
}
