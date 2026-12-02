import 'dart:async';

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../providers/auth_provider.dart';
import '../providers/locale_provider.dart';
import '../widgets/language_selector.dart';
import 'verify_certificate_screen.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _nameCtrl = TextEditingController();
  final _emailCtrl = TextEditingController();
  final _passwordCtrl = TextEditingController();

  bool _isRegister = false;
  String _selectedCountry = 'MX';
  bool _showColdStartNotice = false;
  Timer? _coldStartTimer;

  @override
  void dispose() {
    _coldStartTimer?.cancel();
    _nameCtrl.dispose();
    _emailCtrl.dispose();
    _passwordCtrl.dispose();
    super.dispose();
  }

  Future<void> _executeWithColdStartWatch(Future<bool> Function() task) async {
    _coldStartTimer?.cancel();
    if (mounted) {
      setState(() => _showColdStartNotice = false);
    }
    _coldStartTimer = Timer(const Duration(seconds: 4), () {
      if (mounted) {
        setState(() => _showColdStartNotice = true);
      }
    });

    final ok = await task();
    _coldStartTimer?.cancel();
    if (mounted) {
      setState(() => _showColdStartNotice = false);
      if (!ok) {
        final err = context.read<AuthProvider>().error;
        if (err != null && err.isNotEmpty) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text(err)),
          );
        }
      }
    }
  }

  Future<void> _submitForm() async {
    if (!_formKey.currentState!.validate()) return;
    final auth = context.read<AuthProvider>();
    final lang = context.read<LocaleProvider>().languageCode;

    if (_isRegister) {
      await _executeWithColdStartWatch(
        () => auth.register(
          nombre: _nameCtrl.text,
          email: _emailCtrl.text,
          password: _passwordCtrl.text,
          paisCodigo: _selectedCountry,
          idiomaPreferido: lang,
        ),
      );
    } else {
      await _executeWithColdStartWatch(
        () => auth.login(_emailCtrl.text, _passwordCtrl.text),
      );
    }
  }

  Future<void> _quickDemoLogin() async {
    final auth = context.read<AuthProvider>();
    await _executeWithColdStartWatch(auth.demoLogin);
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final auth = context.watch<AuthProvider>();

    return Scaffold(
      appBar: AppBar(
        title: Text(l10n.appTitle),
        actions: const [LanguageSelector()],
      ),
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(20),
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 440),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Icon(
                    Icons.school_rounded,
                    size: 56,
                    color: Theme.of(context).colorScheme.primary,
                  ),
                  const SizedBox(height: 12),
                  Text(
                    l10n.loginTitle,
                    textAlign: TextAlign.center,
                    style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                          fontWeight: FontWeight.bold,
                        ),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    l10n.loginSubtitle,
                    textAlign: TextAlign.center,
                    style: Theme.of(context).textTheme.bodyMedium,
                  ),
                  const SizedBox(height: 20),
                  if (_showColdStartNotice)
                    Container(
                      padding: const EdgeInsets.all(12),
                      margin: const EdgeInsets.only(bottom: 14),
                      decoration: BoxDecoration(
                        color: Colors.amber.shade100,
                        borderRadius: BorderRadius.circular(10),
                      ),
                      child: Row(
                        children: [
                          const SizedBox(
                            width: 18,
                            height: 18,
                            child: CircularProgressIndicator(strokeWidth: 2),
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: Text(
                              l10n.coldStartNotice,
                              style: TextStyle(color: Colors.amber.shade900),
                            ),
                          ),
                        ],
                      ),
                    ),
                  FilledButton.tonalIcon(
                    onPressed: auth.isLoading ? null : _quickDemoLogin,
                    icon: const Icon(Icons.bolt_rounded),
                    label: Padding(
                      padding: const EdgeInsets.symmetric(vertical: 12),
                      child: Text(l10n.quickDemoButton),
                    ),
                  ),
                  const SizedBox(height: 18),
                  Form(
                    key: _formKey,
                    child: Column(
                      children: [
                        if (_isRegister) ...[
                          TextFormField(
                            controller: _nameCtrl,
                            decoration: InputDecoration(
                              labelText: l10n.nameLabel,
                              border: const OutlineInputBorder(),
                            ),
                            validator: (v) =>
                                (v == null || v.trim().isEmpty) ? l10n.nameLabel : null,
                          ),
                          const SizedBox(height: 12),
                          DropdownButtonFormField<String>(
                            initialValue: _selectedCountry,
                            decoration: InputDecoration(
                              labelText: l10n.countryLabel,
                              border: const OutlineInputBorder(),
                            ),
                            items: const [
                              DropdownMenuItem(value: 'MX', child: Text('México (MX)')),
                              DropdownMenuItem(value: 'US', child: Text('United States (US)')),
                              DropdownMenuItem(value: 'BR', child: Text('Brasil (BR)')),
                            ],
                            onChanged: (v) {
                              if (v != null) setState(() => _selectedCountry = v);
                            },
                          ),
                          const SizedBox(height: 12),
                        ],
                        TextFormField(
                          controller: _emailCtrl,
                          keyboardType: TextInputType.emailAddress,
                          decoration: InputDecoration(
                            labelText: l10n.emailLabel,
                            border: const OutlineInputBorder(),
                          ),
                          validator: (v) =>
                              (v == null || !v.contains('@')) ? l10n.emailLabel : null,
                        ),
                        const SizedBox(height: 12),
                        TextFormField(
                          controller: _passwordCtrl,
                          obscureText: true,
                          decoration: InputDecoration(
                            labelText: l10n.passwordLabel,
                            border: const OutlineInputBorder(),
                          ),
                          validator: (v) =>
                              (v == null || v.length < 6) ? l10n.passwordLabel : null,
                        ),
                        const SizedBox(height: 16),
                        SizedBox(
                          width: double.infinity,
                          child: FilledButton(
                            onPressed: auth.isLoading ? null : _submitForm,
                            child: Padding(
                              padding: const EdgeInsets.symmetric(vertical: 12),
                              child: auth.isLoading
                                  ? const SizedBox(
                                      width: 20,
                                      height: 20,
                                      child: CircularProgressIndicator(
                                        strokeWidth: 2,
                                        color: Colors.white,
                                      ),
                                    )
                                  : Text(_isRegister ? l10n.registerButton : l10n.loginButton),
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(height: 8),
                  TextButton(
                    onPressed: auth.isLoading
                        ? null
                        : () => setState(() => _isRegister = !_isRegister),
                    child: Text(_isRegister ? l10n.loginToggle : l10n.registerToggle),
                  ),
                  const Divider(height: 28),
                  OutlinedButton.icon(
                    onPressed: () {
                      Navigator.of(context).push(
                        MaterialPageRoute<void>(
                          builder: (_) => const VerifyCertificateScreen(),
                        ),
                      );
                    },
                    icon: const Icon(Icons.verified_user_outlined),
                    label: Padding(
                      padding: const EdgeInsets.symmetric(vertical: 12),
                      child: Text(l10n.verifyPublicButton),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
