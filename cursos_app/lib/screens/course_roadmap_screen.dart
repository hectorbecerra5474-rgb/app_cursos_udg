import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../models/evaluacion.dart';
import '../providers/locale_provider.dart';
import '../services/course_service.dart';
import 'lesson_viewer_screen.dart';
import 'quiz_screen.dart';

class CourseRoadmapScreen extends StatefulWidget {
  final int cursoId;

  const CourseRoadmapScreen({super.key, required this.cursoId});

  @override
  State<CourseRoadmapScreen> createState() => _CourseRoadmapScreenState();
}

class _CourseRoadmapScreenState extends State<CourseRoadmapScreen> {
  Future<CursoDetalleData>? _detailFuture;
  String? _loadedLang;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final lang = context.watch<LocaleProvider>().languageCode;
    if (_loadedLang != lang) {
      _reload(lang);
    }
  }

  void _reload(String lang) {
    _loadedLang = lang;
    _detailFuture = context
        .read<CourseService>()
        .getCursoDetalle(cursoId: widget.cursoId, lang: lang);
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final lang = context.watch<LocaleProvider>().languageCode;

    return Scaffold(
      appBar: AppBar(title: Text(l10n.roadmapTitle)),
      body: FutureBuilder<CursoDetalleData>(
        future: _detailFuture,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }
          if (snapshot.hasError) {
            return Center(
              child: ElevatedButton(
                onPressed: () => setState(() => _reload(lang)),
                child: Text(l10n.retry),
              ),
            );
          }

          final detail = snapshot.data!;
          final inscripcion = detail.inscripcion;
          final approvedEvalIds = <int>{
            for (final entrega in inscripcion?.entregas ?? const [])
              if (entrega.aprobado) entrega.evaluacionId,
          };

          final evalByModuleId = <int, Evaluacion>{
            for (final ev in detail.evaluaciones)
              if (ev.moduloId != null) ev.moduloId!: ev,
          };
          Evaluacion? finalEval;
          for (final ev in detail.evaluaciones) {
            if (ev.esFinal) {
              finalEval = ev;
              break;
            }
          }

          bool previousPassed = true;
          final moduleWidgets = <Widget>[];

          for (final modulo in detail.modulos) {
            final modEval = evalByModuleId[modulo.id];
            final passed = modEval != null && approvedEvalIds.contains(modEval.id);
            final unlocked = previousPassed;
            previousPassed = passed;

            moduleWidgets.add(
              Card(
                margin: const EdgeInsets.only(bottom: 12),
                child: Padding(
                  padding: const EdgeInsets.all(14),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          CircleAvatar(
                            backgroundColor: passed
                                ? Colors.green
                                : unlocked
                                    ? Theme.of(context).colorScheme.primary
                                    : Colors.grey,
                            foregroundColor: Colors.white,
                            child: Icon(
                              passed
                                  ? Icons.check
                                  : unlocked
                                      ? Icons.play_arrow
                                      : Icons.lock,
                            ),
                          ),
                          const SizedBox(width: 12),
                          Expanded(
                            child: Text(
                              modulo.localizedTitle(lang),
                              style: Theme.of(context)
                                  .textTheme
                                  .titleMedium
                                  ?.copyWith(fontWeight: FontWeight.bold),
                            ),
                          ),
                        ],
                      ),
                      if (!unlocked) ...[
                        const SizedBox(height: 8),
                        Text(
                          l10n.lockedModuleHint,
                          style: Theme.of(context).textTheme.bodySmall,
                        ),
                      ],
                      if (unlocked) ...[
                        const SizedBox(height: 12),
                        Row(
                          children: [
                            Expanded(
                              child: OutlinedButton(
                                onPressed: () async {
                                  await Navigator.of(context).push(
                                    MaterialPageRoute<void>(
                                      builder: (_) => LessonViewerScreen(
                                        modulo: modulo,
                                        evaluacion: modEval,
                                        inscripcionId: inscripcion?.id,
                                      ),
                                    ),
                                  );
                                  if (mounted) setState(() => _reload(lang));
                                },
                                child: Text(l10n.openLesson),
                              ),
                            ),
                            if (modEval != null && inscripcion != null) ...[
                              const SizedBox(width: 8),
                              Expanded(
                                child: FilledButton(
                                  onPressed: () async {
                                    await Navigator.of(context).push(
                                      MaterialPageRoute<void>(
                                        builder: (_) => QuizScreen(
                                          evaluacion: modEval,
                                          inscripcionId: inscripcion.id,
                                        ),
                                      ),
                                    );
                                    if (mounted) setState(() => _reload(lang));
                                  },
                                  child: Text(l10n.takeQuiz),
                                ),
                              ),
                            ],
                          ],
                        ),
                      ],
                    ],
                  ),
                ),
              ),
            );
          }

          return ListView(
            padding: const EdgeInsets.all(16),
            children: [
              Text(
                detail.curso.localizedTitle(lang),
                style: Theme.of(context)
                    .textTheme
                    .titleLarge
                    ?.copyWith(fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 12),
              ...moduleWidgets,
              if (finalEval != null && inscripcion != null) ...[
                const SizedBox(height: 8),
                FilledButton.icon(
                  onPressed: previousPassed
                      ? () async {
                          await Navigator.of(context).push(
                            MaterialPageRoute<void>(
                              builder: (_) => QuizScreen(
                                evaluacion: finalEval!,
                                inscripcionId: inscripcion.id,
                              ),
                            ),
                          );
                          if (mounted) setState(() => _reload(lang));
                        }
                      : null,
                  icon: const Icon(Icons.workspace_premium_rounded),
                  label: Padding(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    child: Text(l10n.finalExamButton),
                  ),
                ),
              ],
            ],
          );
        },
      ),
    );
  }
}
