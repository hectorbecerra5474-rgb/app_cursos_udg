import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../services/blockchain_verifier_service.dart';
import '../widgets/language_selector.dart';

class VerifyCertificateScreen extends StatefulWidget {
  final String? initialPayload;

  const VerifyCertificateScreen({super.key, this.initialPayload});

  @override
  State<VerifyCertificateScreen> createState() =>
      _VerifyCertificateScreenState();
}

class _VerifyCertificateScreenState extends State<VerifyCertificateScreen> {
  late final TextEditingController _inputCtrl;
  bool _verifying = false;
  BlockchainVerificationResult? _result;

  @override
  void initState() {
    super.initState();
    _inputCtrl = TextEditingController(text: widget.initialPayload ?? '');
    if (widget.initialPayload != null && widget.initialPayload!.isNotEmpty) {
      WidgetsBinding.instance.addPostFrameCallback((_) => _verify());
    }
  }

  @override
  void dispose() {
    _inputCtrl.dispose();
    super.dispose();
  }

  Future<void> _verify() async {
    setState(() {
      _verifying = true;
      _result = null;
    });
    final verifier = context.read<BlockchainVerifierService>();
    final res = await verifier.verifyRawInput(_inputCtrl.text);
    if (mounted) {
      setState(() {
        _verifying = false;
        _result = res;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);

    return Scaffold(
      appBar: AppBar(
        title: Text(l10n.verifyTitle),
        actions: const [LanguageSelector()],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              l10n.verifySubtitle,
              style: Theme.of(context).textTheme.bodyMedium,
            ),
            const SizedBox(height: 14),
            TextField(
              controller: _inputCtrl,
              maxLines: 6,
              decoration: InputDecoration(
                labelText: l10n.pasteQrJson,
                border: const OutlineInputBorder(),
                alignLabelWithHint: true,
              ),
            ),
            const SizedBox(height: 12),
            FilledButton.icon(
              onPressed: _verifying ? null : _verify,
              icon: const Icon(Icons.qr_code_scanner_rounded),
              label: Padding(
                padding: const EdgeInsets.symmetric(vertical: 12),
                child: _verifying
                    ? const SizedBox(
                        width: 18,
                        height: 18,
                        child: CircularProgressIndicator(
                          strokeWidth: 2,
                          color: Colors.white,
                        ),
                      )
                    : Text(l10n.verifyAction),
              ),
            ),
            const SizedBox(height: 20),
            if (_result != null)
              Card(
                color: _result!.valido
                    ? Colors.green.shade50
                    : Colors.red.shade50,
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          Icon(
                            _result!.valido
                                ? Icons.verified_rounded
                                : Icons.error_outline_rounded,
                            color: _result!.valido ? Colors.green : Colors.red,
                            size: 28,
                          ),
                          const SizedBox(width: 8),
                          Expanded(
                            child: Text(
                              _result!.valido
                                  ? l10n.verifyValid
                                  : l10n.verifyInvalid,
                              style: Theme.of(context)
                                  .textTheme
                                  .titleMedium
                                  ?.copyWith(fontWeight: FontWeight.bold),
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 10),
                      Text(_result!.detalle),
                      if (_result!.folio != null && _result!.folio!.isNotEmpty)
                        Padding(
                          padding: const EdgeInsets.only(top: 10),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text('Folio: ${_result!.folio}'),
                              if (_result!.estudiante != null)
                                Text('Estudiante: ${_result!.estudiante}'),
                              if (_result!.curso != null)
                                Text('Curso: ${_result!.curso}'),
                              if (_result!.institucion != null)
                                Text('Institución: ${_result!.institucion}'),
                            ],
                          ),
                        ),
                      if (_result!.hashCalculado != null) ...[
                        const SizedBox(height: 8),
                        SelectableText(
                          'SHA-256: ${_result!.hashCalculado}',
                          style: const TextStyle(
                            fontFamily: 'monospace',
                            fontSize: 12,
                          ),
                        ),
                      ],
                      if (_result!.txId != null && _result!.txId!.isNotEmpty) ...[
                        const SizedBox(height: 4),
                        SelectableText(
                          'Sepolia Tx: ${_result!.txId} (${_result!.onChainConfirmado ? 'On-chain' : 'Offline/Signed'})',
                          style: const TextStyle(
                            fontFamily: 'monospace',
                            fontSize: 12,
                          ),
                        ),
                      ],
                    ],
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}
