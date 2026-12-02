import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../models/curso.dart';
import '../providers/course_provider.dart';
import '../providers/locale_provider.dart';
import '../services/payment_service.dart';
import 'course_roadmap_screen.dart';

class PaymentScreen extends StatefulWidget {
  final Curso curso;

  const PaymentScreen({super.key, required this.curso});

  @override
  State<PaymentScreen> createState() => _PaymentScreenState();
}

class _PaymentScreenState extends State<PaymentScreen> {
  String _selectedMethod = 'Stripe';
  final _last4Ctrl = TextEditingController(text: '4242');
  bool _processing = false;

  @override
  void dispose() {
    _last4Ctrl.dispose();
    super.dispose();
  }

  (String currency, double amount) _localAmount(String lang) {
    if (lang == 'es') {
      return ('MXN', widget.curso.precioUsd * 20.0);
    }
    if (lang == 'pt') {
      return ('BRL', widget.curso.precioUsd * 5.8);
    }
    return ('USD', widget.curso.precioUsd);
  }

  Future<void> _submitPayment() async {
    final l10n = AppLocalizations.of(context);
    final lang = context.read<LocaleProvider>().languageCode;
    final (currency, _) = _localAmount(lang);

    String gateway = _selectedMethod;
    String methodName = l10n.paymentMethodCard;
    if (_selectedMethod == 'REGIONAL') {
      gateway = lang == 'pt' ? 'PIX' : 'SPEI';
      methodName = l10n.paymentMethodRegional;
    } else if (_selectedMethod == 'PayPal') {
      gateway = 'PayPal';
      methodName = l10n.paymentMethodPaypal;
    }

    setState(() => _processing = true);
    try {
      await context.read<PaymentService>().procesarPago(
            cursoId: widget.curso.id,
            gateway: gateway,
            metodoPago: methodName,
            moneda: currency,
            ultimosDigitos:
                _selectedMethod == 'Stripe' ? _last4Ctrl.text.trim() : null,
          );
      if (!mounted) return;
      await context.read<CourseProvider>().refreshAll(lang: lang);
      if (!mounted) return;

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text(l10n.paymentSuccess)),
      );
      Navigator.of(context).pushReplacement(
        MaterialPageRoute<void>(
          builder: (_) => CourseRoadmapScreen(cursoId: widget.curso.id),
        ),
      );
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('$e')),
        );
      }
    } finally {
      if (mounted) {
        setState(() => _processing = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final lang = context.watch<LocaleProvider>().languageCode;
    final (currency, amount) = _localAmount(lang);

    return Scaffold(
      appBar: AppBar(title: Text(l10n.paymentTitle)),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      widget.curso.localizedTitle(lang),
                      style: Theme.of(context)
                          .textTheme
                          .titleMedium
                          ?.copyWith(fontWeight: FontWeight.bold),
                    ),
                    const SizedBox(height: 8),
                    Text(
                      '$currency ${amount.toStringAsFixed(2)}',
                      style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                            fontWeight: FontWeight.bold,
                            color: Theme.of(context).colorScheme.primary,
                          ),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 16),
            RadioGroup<String>(
              groupValue: _selectedMethod,
              onChanged: (v) {
                if (v != null) setState(() => _selectedMethod = v);
              },
              child: Column(
                children: [
                  RadioListTile<String>(
                    value: 'Stripe',
                    title: Text(l10n.paymentMethodCard),
                    secondary: const Icon(Icons.credit_card_rounded),
                  ),
                  RadioListTile<String>(
                    value: 'REGIONAL',
                    title: Text(l10n.paymentMethodRegional),
                    secondary: const Icon(Icons.account_balance_rounded),
                  ),
                  RadioListTile<String>(
                    value: 'PayPal',
                    title: Text(l10n.paymentMethodPaypal),
                    secondary: const Icon(Icons.account_balance_wallet_rounded),
                  ),
                ],
              ),
            ),
            if (_selectedMethod == 'Stripe') ...[
              const SizedBox(height: 10),
              TextField(
                controller: _last4Ctrl,
                maxLength: 4,
                keyboardType: TextInputType.number,
                decoration: InputDecoration(
                  labelText: l10n.cardLastFour,
                  border: const OutlineInputBorder(),
                ),
              ),
            ],
            const SizedBox(height: 20),
            FilledButton.icon(
              onPressed: _processing ? null : _submitPayment,
              icon: const Icon(Icons.lock_outline_rounded),
              label: Padding(
                padding: const EdgeInsets.symmetric(vertical: 14),
                child: _processing
                    ? const SizedBox(
                        width: 20,
                        height: 20,
                        child: CircularProgressIndicator(
                          strokeWidth: 2,
                          color: Colors.white,
                        ),
                      )
                    : Text(l10n.confirmPayment),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
