import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../models/evaluacion.dart';
import '../providers/course_provider.dart';
import '../providers/locale_provider.dart';
import '../services/evaluation_service.dart';
import 'certificate_detail_screen.dart';

class QuizScreen extends StatefulWidget {
  final Evaluacion evaluacion;
  final int inscripcionId;

  const QuizScreen({
    super.key,
    required this.evaluacion,
    required this.inscripcionId,
  });

  @override
  State<QuizScreen> createState() => _QuizScreenState();
}

class _QuizScreenState extends State<QuizScreen> {
  final Map<int, int> _answers = {};
  bool _submitting = false;
  EvaluationAttemptResult? _result;

  Future<void> _submit() async {
    final preguntas = widget.evaluacion.preguntas;
    final respuestas = List<int>.generate(
      preguntas.length,
      (i) => _answers[i] ?? -1,
    );

    setState(() => _submitting = true);
    try {
      final res = await context.read<EvaluationService>().enviarIntento(
            evaluacionId: widget.evaluacion.id,
            inscripcionId: widget.inscripcionId,
            respuestas: respuestas,
          );
      if (!mounted) return;
      final lang = context.read<LocaleProvider>().languageCode;
      await context.read<CourseProvider>().refreshAll(lang: lang);
      if (!mounted) return;

      setState(() => _result = res);

      if (res.aprobado && res.certificado != null) {
        Navigator.of(context).pushReplacement(
          MaterialPageRoute<void>(
            builder: (_) =>
                CertificateDetailScreen(certificado: res.certificado!),
          ),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('$e')),
        );
      }
    } finally {
      if (mounted) {
        setState(() => _submitting = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final preguntas = widget.evaluacion.preguntas;

    return Scaffold(
      appBar: AppBar(title: Text(widget.evaluacion.titulo)),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          if (_result != null)
            Card(
              color: _result!.aprobado
                  ? Colors.green.shade50
                  : Colors.red.shade50,
              margin: const EdgeInsets.only(bottom: 16),
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      _result!.aprobado ? l10n.quizPassed : l10n.quizFailed,
                      style: Theme.of(context).textTheme.titleMedium?.copyWith(
                            fontWeight: FontWeight.bold,
                            color: _result!.aprobado ? Colors.green : Colors.red,
                          ),
                    ),
                    const SizedBox(height: 6),
                    Text(
                      '${l10n.scoreLabel}: ${_result!.puntaje.toStringAsFixed(0)}%',
                    ),
                  ],
                ),
              ),
            ),
          ...List.generate(preguntas.length, (qIndex) {
            final p = preguntas[qIndex];
            return Card(
              margin: const EdgeInsets.only(bottom: 14),
              child: Padding(
                padding: const EdgeInsets.all(14),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      '${qIndex + 1}. ${p.pregunta}',
                      style: Theme.of(context)
                          .textTheme
                          .titleSmall
                          ?.copyWith(fontWeight: FontWeight.bold),
                    ),
                    const SizedBox(height: 8),
                    RadioGroup<int>(
                      groupValue: _answers[qIndex],
                      onChanged: (val) {
                        if (val != null) setState(() => _answers[qIndex] = val);
                      },
                      child: Column(
                        children: List.generate(p.opciones.length, (oIndex) {
                          return RadioListTile<int>(
                            value: oIndex,
                            title: Text(p.opciones[oIndex]),
                            contentPadding: EdgeInsets.zero,
                          );
                        }),
                      ),
                    ),
                  ],
                ),
              ),
            );
          }),
          const SizedBox(height: 8),
          FilledButton(
            onPressed: _submitting ? null : _submit,
            child: Padding(
              padding: const EdgeInsets.symmetric(vertical: 14),
              child: _submitting
                  ? Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        const SizedBox(
                          width: 18,
                          height: 18,
                          child: CircularProgressIndicator(
                            strokeWidth: 2,
                            color: Colors.white,
                          ),
                        ),
                        if (widget.evaluacion.esFinal) ...[
                          const SizedBox(width: 10),
                          Text(l10n.issuingCertificate),
                        ],
                      ],
                    )
                  : Text(l10n.submitQuiz),
            ),
          ),
        ],
      ),
    );
  }
}
