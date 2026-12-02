import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../models/curso.dart';
import '../providers/locale_provider.dart';
import '../services/course_service.dart';
import 'course_roadmap_screen.dart';
import 'payment_screen.dart';

class CourseDetailScreen extends StatefulWidget {
  final Curso curso;

  const CourseDetailScreen({super.key, required this.curso});

  @override
  State<CourseDetailScreen> createState() => _CourseDetailScreenState();
}

class _CourseDetailScreenState extends State<CourseDetailScreen> {
  Future<CursoDetalleData>? _detailFuture;
  String? _loadedLang;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final lang = context.watch<LocaleProvider>().languageCode;
    if (_loadedLang != lang) {
      _loadedLang = lang;
      _detailFuture = context
          .read<CourseService>()
          .getCursoDetalle(cursoId: widget.curso.id, lang: lang);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final lang = context.watch<LocaleProvider>().languageCode;

    return Scaffold(
      appBar: AppBar(title: Text(widget.curso.localizedTitle(lang))),
      body: FutureBuilder<CursoDetalleData>(
        future: _detailFuture,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }
          if (snapshot.hasError) {
            return Center(
              child: Padding(
                padding: const EdgeInsets.all(20),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Text('${snapshot.error}'),
                    const SizedBox(height: 12),
                    ElevatedButton(
                      onPressed: () {
                        setState(() {
                          _detailFuture = context
                              .read<CourseService>()
                              .getCursoDetalle(
                                cursoId: widget.curso.id,
                                lang: lang,
                              );
                        });
                      },
                      child: Text(l10n.retry),
                    ),
                  ],
                ),
              ),
            );
          }

          final detail = snapshot.data!;
          final isEnrolled = detail.inscripcion != null &&
              detail.inscripcion!.estado != 'Pendiente';

          return SingleChildScrollView(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  detail.curso.localizedTitle(lang),
                  style: Theme.of(context)
                      .textTheme
                      .headlineSmall
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
                const SizedBox(height: 8),
                Text(detail.curso.localizedDescription(lang)),
                const SizedBox(height: 16),
                if (detail.institucion != null)
                  Card(
                    child: ListTile(
                      leading: const Icon(Icons.account_balance_rounded),
                      title: Text(detail.institucion!.nombre),
                      subtitle: Text(
                        '${l10n.officialRecord}: ${detail.institucion!.registroOficial} (${detail.institucion!.acuerdoTipo})',
                      ),
                    ),
                  ),
                const SizedBox(height: 16),
                Text(
                  l10n.syllabusTitle,
                  style: Theme.of(context)
                      .textTheme
                      .titleMedium
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
                const SizedBox(height: 8),
                ...detail.modulos.map(
                  (m) => Card(
                    child: ListTile(
                      leading: CircleAvatar(child: Text('${m.orden}')),
                      title: Text(m.localizedTitle(lang)),
                      subtitle: Text(m.assetHtml),
                    ),
                  ),
                ),
                const SizedBox(height: 20),
                FilledButton.icon(
                  onPressed: () {
                    if (isEnrolled) {
                      Navigator.of(context).push(
                        MaterialPageRoute<void>(
                          builder: (_) =>
                              CourseRoadmapScreen(cursoId: detail.curso.id),
                        ),
                      );
                    } else {
                      Navigator.of(context).push(
                        MaterialPageRoute<void>(
                          builder: (_) => PaymentScreen(curso: detail.curso),
                        ),
                      );
                    }
                  },
                  icon: Icon(
                    isEnrolled ? Icons.play_arrow_rounded : Icons.payment_rounded,
                  ),
                  label: Padding(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    child: Text(
                      isEnrolled ? l10n.continueCourse : l10n.enrollNow,
                    ),
                  ),
                ),
              ],
            ),
          );
        },
      ),
    );
  }
}
