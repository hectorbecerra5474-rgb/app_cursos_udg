import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:provider/provider.dart';

import 'l10n/app_localizations.dart';
import 'providers/auth_provider.dart';
import 'providers/course_provider.dart';
import 'providers/locale_provider.dart';
import 'screens/home_shell_screen.dart';
import 'screens/login_screen.dart';
import 'services/analytics_service.dart';
import 'services/api_service.dart';
import 'services/auth_service.dart';
import 'services/blockchain_verifier_service.dart';
import 'services/course_service.dart';
import 'services/evaluation_service.dart';
import 'services/payment_service.dart';
import 'services/pdf_certificate_service.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();

  final apiService = ApiService();
  final authService = AuthService(apiService);
  final courseService = CourseService(apiService);
  final paymentService = PaymentService(apiService);
  final evaluationService = EvaluationService(apiService);
  final analyticsService = AnalyticsService(apiService);
  final pdfService = PdfCertificateService();
  final blockchainVerifier = BlockchainVerifierService();

  runApp(
    MultiProvider(
      providers: [
        Provider<ApiService>.value(value: apiService),
        Provider<CourseService>.value(value: courseService),
        Provider<PaymentService>.value(value: paymentService),
        Provider<EvaluationService>.value(value: evaluationService),
        Provider<AnalyticsService>.value(value: analyticsService),
        Provider<PdfCertificateService>.value(value: pdfService),
        Provider<BlockchainVerifierService>.value(value: blockchainVerifier),
        ChangeNotifierProvider<LocaleProvider>(
          create: (_) => LocaleProvider(),
        ),
        ChangeNotifierProvider<AuthProvider>(
          create: (_) => AuthProvider(authService)..init(),
        ),
        ChangeNotifierProvider<CourseProvider>(
          create: (_) => CourseProvider(courseService, analyticsService),
        ),
      ],
      child: const CursosApp(),
    ),
  );
}

class CursosApp extends StatelessWidget {
  const CursosApp({super.key});

  @override
  Widget build(BuildContext context) {
    final localeProvider = context.watch<LocaleProvider>();
    final authProvider = context.watch<AuthProvider>();

    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Cursos Formales Blockchain',
      theme: ThemeData(
        colorSchemeSeed: const Color(0xFF0284C7),
        useMaterial3: true,
      ),
      locale: localeProvider.locale,
      supportedLocales: LocaleProvider.supportedLocales,
      localizationsDelegates: const [
        AppLocalizations.delegate,
        GlobalMaterialLocalizations.delegate,
        GlobalWidgetsLocalizations.delegate,
        GlobalCupertinoLocalizations.delegate,
      ],
      home: !authProvider.isInitialized
          ? const Scaffold(
              body: Center(child: CircularProgressIndicator()),
            )
          : authProvider.isAuthenticated
              ? const HomeShellScreen()
              : const LoginScreen(),
    );
  }
}
