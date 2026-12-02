import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:qr_flutter/qr_flutter.dart';
import 'package:share_plus/share_plus.dart';

import '../l10n/app_localizations.dart';
import '../models/certificado.dart';
import '../services/pdf_certificate_service.dart';
import 'verify_certificate_screen.dart';

class CertificateDetailScreen extends StatefulWidget {
  final Certificado certificado;

  const CertificateDetailScreen({super.key, required this.certificado});

  @override
  State<CertificateDetailScreen> createState() =>
      _CertificateDetailScreenState();
}

class _CertificateDetailScreenState extends State<CertificateDetailScreen> {
  bool _generating = false;

  Future<void> _downloadPdf() async {
    setState(() => _generating = true);
    try {
      final file = await context
          .read<PdfCertificateService>()
          .generateCertificatePdf(widget.certificado);
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('PDF: ${file.path}')),
      );
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('$e')),
        );
      }
    } finally {
      if (mounted) setState(() => _generating = false);
    }
  }

  Future<void> _shareAchievement() async {
    setState(() => _generating = true);
    try {
      final cert = widget.certificado;
      final file = await context
          .read<PdfCertificateService>()
          .generateCertificatePdf(cert);
      await Share.shareXFiles(
        [XFile(file.path)],
        text:
            'Certificado oficial "${cert.cursoTitulo}" (${cert.numeroCertificado})\nSHA-256: ${cert.hashSha256}\nSepolia Tx: ${cert.blockchainTxId}',
      );
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('$e')),
        );
      }
    } finally {
      if (mounted) setState(() => _generating = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final cert = widget.certificado;
    final qrJson = jsonEncode(cert.qrPayload);

    return Scaffold(
      appBar: AppBar(title: Text(l10n.certificateDetailTitle)),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  children: [
                    Text(
                      cert.institucion?.nombre ?? '',
                      textAlign: TextAlign.center,
                      style: Theme.of(context)
                          .textTheme
                          .titleMedium
                          ?.copyWith(fontWeight: FontWeight.bold),
                    ),
                    const SizedBox(height: 6),
                    Text(cert.estudianteNombre,
                        style: Theme.of(context).textTheme.titleLarge),
                    const SizedBox(height: 6),
                    Text(
                      cert.cursoTitulo,
                      textAlign: TextAlign.center,
                      style: Theme.of(context).textTheme.bodyLarge,
                    ),
                    const SizedBox(height: 12),
                    QrImageView(
                      data: qrJson,
                      version: QrVersions.auto,
                      size: 180,
                      backgroundColor: Colors.white,
                    ),
                    const SizedBox(height: 12),
                    Text('Folio: ${cert.numeroCertificado}'),
                    if (cert.calificacionFinal != null)
                      Text(
                        '${l10n.scoreLabel}: ${cert.calificacionFinal!.toStringAsFixed(0)}%',
                      ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 12),
            Card(
              child: Padding(
                padding: const EdgeInsets.all(14),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      l10n.viewSepolia,
                      style: const TextStyle(fontWeight: FontWeight.bold),
                    ),
                    const SizedBox(height: 6),
                    SelectableText(
                      'SHA-256: ${cert.hashSha256}',
                      style: const TextStyle(fontFamily: 'monospace', fontSize: 12),
                    ),
                    const SizedBox(height: 4),
                    SelectableText(
                      'Tx ID: ${cert.blockchainTxId}',
                      style: const TextStyle(fontFamily: 'monospace', fontSize: 12),
                    ),
                    const SizedBox(height: 8),
                    TextButton.icon(
                      onPressed: () {
                        Navigator.of(context).push(
                          MaterialPageRoute<void>(
                            builder: (_) =>
                                VerifyCertificateScreen(initialPayload: qrJson),
                          ),
                        );
                      },
                      icon: const Icon(Icons.verified_outlined),
                      label: Text(l10n.verifyAction),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 16),
            Row(
              children: [
                Expanded(
                  child: OutlinedButton.icon(
                    onPressed: _generating ? null : _downloadPdf,
                    icon: const Icon(Icons.picture_as_pdf_rounded),
                    label: Padding(
                      padding: const EdgeInsets.symmetric(vertical: 12),
                      child: Text(l10n.downloadPdf),
                    ),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: FilledButton.icon(
                    onPressed: _generating ? null : _shareAchievement,
                    icon: const Icon(Icons.share_rounded),
                    label: Padding(
                      padding: const EdgeInsets.symmetric(vertical: 12),
                      child: Text(l10n.shareAchievement),
                    ),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
