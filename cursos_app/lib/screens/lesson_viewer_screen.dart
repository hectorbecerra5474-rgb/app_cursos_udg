import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:webview_flutter/webview_flutter.dart';

import '../l10n/app_localizations.dart';
import '../models/evaluacion.dart';
import '../models/modulo.dart';
import '../providers/locale_provider.dart';
import '../widgets/language_selector.dart';
import 'quiz_screen.dart';

class LessonViewerScreen extends StatefulWidget {
  final Modulo modulo;
  final Evaluacion? evaluacion;
  final int? inscripcionId;

  const LessonViewerScreen({
    super.key,
    required this.modulo,
    this.evaluacion,
    this.inscripcionId,
  });

  @override
  State<LessonViewerScreen> createState() => _LessonViewerScreenState();
}

class _LessonViewerScreenState extends State<LessonViewerScreen> {
  late final WebViewController _controller;
  bool _pageLoaded = false;

  @override
  void initState() {
    super.initState();
    final initialLang = context.read<LocaleProvider>().languageCode;

    _controller = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..addJavaScriptChannel(
        'FlutterBridge',
        onMessageReceived: _handleBridgeMessage,
      )
      ..setNavigationDelegate(
        NavigationDelegate(
          onPageFinished: (_) {
            _pageLoaded = true;
            _injectLanguage(context.read<LocaleProvider>().languageCode);
          },
        ),
      )
      ..loadFlutterAsset('assets/lessons/${widget.modulo.assetHtml}');

    if (initialLang != 'es') {
      // Language will be injected once page finishes loading
    }
  }

  void _injectLanguage(String lang) {
    if (!_pageLoaded) return;
    _controller.runJavaScript(
      "if (window.setLanguage) { window.setLanguage('$lang'); }",
    );
  }

  void _handleBridgeMessage(JavaScriptMessage message) {
    try {
      final decoded = jsonDecode(message.message);
      if (decoded is Map && decoded['action'] == 'complete_lesson') {
        if (!mounted) return;
        if (widget.evaluacion != null && widget.inscripcionId != null) {
          Navigator.of(context).pushReplacement(
            MaterialPageRoute<void>(
              builder: (_) => QuizScreen(
                evaluacion: widget.evaluacion!,
                inscripcionId: widget.inscripcionId!,
              ),
            ),
          );
        } else {
          Navigator.of(context).pop(true);
        }
      }
    } catch (_) {
      // Ignore malformed bridge payloads
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final lang = context.watch<LocaleProvider>().languageCode;
    _injectLanguage(lang);

    return Scaffold(
      appBar: AppBar(
        title: Text('${l10n.lessonTitle}: ${widget.modulo.orden}'),
        actions: [
          LanguageSelector(onChanged: _injectLanguage),
        ],
      ),
      body: WebViewWidget(controller: _controller),
    );
  }
}
