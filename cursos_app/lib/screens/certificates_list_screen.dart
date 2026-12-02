import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../providers/course_provider.dart';
import 'certificate_detail_screen.dart';

class CertificatesListScreen extends StatelessWidget {
  const CertificatesListScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final provider = context.watch<CourseProvider>();

    if (provider.isLoading && provider.certificados.isEmpty) {
      return const Center(child: CircularProgressIndicator());
    }

    if (provider.certificados.isEmpty) {
      return Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Text(
            l10n.emptyCertificates,
            textAlign: TextAlign.center,
          ),
        ),
      );
    }

    return RefreshIndicator(
      onRefresh: () => provider.loadCertificates(),
      child: ListView.builder(
        padding: const EdgeInsets.all(12),
        itemCount: provider.certificados.length,
        itemBuilder: (context, index) {
          final cert = provider.certificados[index];
          return Card(
            margin: const EdgeInsets.only(bottom: 12),
            child: ListTile(
              leading: const CircleAvatar(
                child: Icon(Icons.workspace_premium_rounded),
              ),
              title: Text(
                cert.cursoTitulo,
                style: const TextStyle(fontWeight: FontWeight.bold),
              ),
              subtitle: Text(
                '${cert.numeroCertificado} · ${cert.blockchainRed}',
              ),
              trailing: const Icon(Icons.chevron_right_rounded),
              onTap: () {
                Navigator.of(context).push(
                  MaterialPageRoute<void>(
                    builder: (_) => CertificateDetailScreen(certificado: cert),
                  ),
                );
              },
            ),
          );
        },
      ),
    );
  }
}
