import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../providers/course_provider.dart';
import '../providers/locale_provider.dart';
import 'course_roadmap_screen.dart';

class MyCoursesScreen extends StatelessWidget {
  const MyCoursesScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final lang = context.watch<LocaleProvider>().languageCode;
    final provider = context.watch<CourseProvider>();

    if (provider.isLoading && provider.inscripciones.isEmpty) {
      return const Center(child: CircularProgressIndicator());
    }

    if (provider.inscripciones.isEmpty) {
      return Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Text(
            l10n.emptyMyCourses,
            textAlign: TextAlign.center,
          ),
        ),
      );
    }

    return RefreshIndicator(
      onRefresh: () => provider.loadMyCourses(lang: lang),
      child: ListView.builder(
        padding: const EdgeInsets.all(12),
        itemCount: provider.inscripciones.length,
        itemBuilder: (context, index) {
          final insc = provider.inscripciones[index];
          final curso = insc.curso;
          final isDone = insc.estado == 'Completado';

          return Card(
            margin: const EdgeInsets.only(bottom: 12),
            child: InkWell(
              borderRadius: BorderRadius.circular(12),
              onTap: curso == null
                  ? null
                  : () {
                      Navigator.of(context).push(
                        MaterialPageRoute<void>(
                          builder: (_) => CourseRoadmapScreen(cursoId: curso.id),
                        ),
                      );
                    },
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Expanded(
                          child: Text(
                            curso?.localizedTitle(lang) ?? 'Curso #${insc.cursoId}',
                            style: Theme.of(context)
                                .textTheme
                                .titleMedium
                                ?.copyWith(fontWeight: FontWeight.bold),
                          ),
                        ),
                        Chip(
                          label: Text(
                            isDone ? l10n.completedStatus : l10n.activeStatus,
                            style: const TextStyle(fontSize: 12),
                          ),
                          visualDensity: VisualDensity.compact,
                        ),
                      ],
                    ),
                    const SizedBox(height: 10),
                    LinearProgressIndicator(
                      value: (insc.progresoPorcentaje.clamp(0, 100)) / 100.0,
                      minHeight: 8,
                      borderRadius: BorderRadius.circular(4),
                    ),
                    const SizedBox(height: 6),
                    Text('${l10n.progressLabel}: ${insc.progresoPorcentaje}%'),
                  ],
                ),
              ),
            ),
          );
        },
      ),
    );
  }
}
