import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:intl/intl.dart' as intl;

import 'app_localizations_en.dart';
import 'app_localizations_es.dart';
import 'app_localizations_pt.dart';

// ignore_for_file: type=lint

/// Callers can lookup localized strings with an instance of AppLocalizations
/// returned by `AppLocalizations.of(context)`.
///
/// Applications need to include `AppLocalizations.delegate()` in their app's
/// `localizationDelegates` list, and the locales they support in the app's
/// `supportedLocales` list. For example:
///
/// ```dart
/// import 'l10n/app_localizations.dart';
///
/// return MaterialApp(
///   localizationsDelegates: AppLocalizations.localizationsDelegates,
///   supportedLocales: AppLocalizations.supportedLocales,
///   home: MyApplicationHome(),
/// );
/// ```
///
/// ## Update pubspec.yaml
///
/// Please make sure to update your pubspec.yaml to include the following
/// packages:
///
/// ```yaml
/// dependencies:
///   # Internationalization support.
///   flutter_localizations:
///     sdk: flutter
///   intl: any # Use the pinned version from flutter_localizations
///
///   # Rest of dependencies
/// ```
///
/// ## iOS Applications
///
/// iOS applications define key application metadata, including supported
/// locales, in an Info.plist file that is built into the application bundle.
/// To configure the locales supported by your app, you’ll need to edit this
/// file.
///
/// First, open your project’s ios/Runner.xcworkspace Xcode workspace file.
/// Then, in the Project Navigator, open the Info.plist file under the Runner
/// project’s Runner folder.
///
/// Next, select the Information Property List item, select Add Item from the
/// Editor menu, then select Localizations from the pop-up menu.
///
/// Select and expand the newly-created Localizations item then, for each
/// locale your application supports, add a new item and select the locale
/// you wish to add from the pop-up menu in the Value field. This list should
/// be consistent with the languages listed in the AppLocalizations.supportedLocales
/// property.
abstract class AppLocalizations {
  AppLocalizations(String locale)
      : localeName = intl.Intl.canonicalizedLocale(locale.toString());

  final String localeName;

  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations)!;
  }

  static const LocalizationsDelegate<AppLocalizations> delegate =
      _AppLocalizationsDelegate();

  /// A list of this localizations delegate along with the default localizations
  /// delegates.
  ///
  /// Returns a list of localizations delegates containing this delegate along with
  /// GlobalMaterialLocalizations.delegate, GlobalCupertinoLocalizations.delegate,
  /// and GlobalWidgetsLocalizations.delegate.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates =
      <LocalizationsDelegate<dynamic>>[
    delegate,
    GlobalMaterialLocalizations.delegate,
    GlobalCupertinoLocalizations.delegate,
    GlobalWidgetsLocalizations.delegate,
  ];

  /// A list of this localizations delegate's supported locales.
  static const List<Locale> supportedLocales = <Locale>[
    Locale('en'),
    Locale('es'),
    Locale('pt')
  ];

  /// No description provided for @appTitle.
  ///
  /// In es, this message translates to:
  /// **'Cursos Formales Blockchain'**
  String get appTitle;

  /// No description provided for @loginTitle.
  ///
  /// In es, this message translates to:
  /// **'Iniciar Sesión'**
  String get loginTitle;

  /// No description provided for @loginSubtitle.
  ///
  /// In es, this message translates to:
  /// **'Plataforma Global de Matemáticas Formales en Lean 4'**
  String get loginSubtitle;

  /// No description provided for @emailLabel.
  ///
  /// In es, this message translates to:
  /// **'Correo electrónico'**
  String get emailLabel;

  /// No description provided for @passwordLabel.
  ///
  /// In es, this message translates to:
  /// **'Contraseña'**
  String get passwordLabel;

  /// No description provided for @loginButton.
  ///
  /// In es, this message translates to:
  /// **'Ingresar'**
  String get loginButton;

  /// No description provided for @registerToggle.
  ///
  /// In es, this message translates to:
  /// **'¿No tienes cuenta? Regístrate'**
  String get registerToggle;

  /// No description provided for @loginToggle.
  ///
  /// In es, this message translates to:
  /// **'¿Ya tienes cuenta? Inicia sesión'**
  String get loginToggle;

  /// No description provided for @nameLabel.
  ///
  /// In es, this message translates to:
  /// **'Nombre completo'**
  String get nameLabel;

  /// No description provided for @countryLabel.
  ///
  /// In es, this message translates to:
  /// **'País'**
  String get countryLabel;

  /// No description provided for @registerButton.
  ///
  /// In es, this message translates to:
  /// **'Crear cuenta'**
  String get registerButton;

  /// No description provided for @quickDemoButton.
  ///
  /// In es, this message translates to:
  /// **'Acceso Rápido (Cuenta Evaluador)'**
  String get quickDemoButton;

  /// No description provided for @verifyPublicButton.
  ///
  /// In es, this message translates to:
  /// **'Verificar un Certificado (Público)'**
  String get verifyPublicButton;

  /// No description provided for @coldStartNotice.
  ///
  /// In es, this message translates to:
  /// **'Despertando servidor en la nube, por favor espera...'**
  String get coldStartNotice;

  /// No description provided for @tabCatalog.
  ///
  /// In es, this message translates to:
  /// **'Catálogo'**
  String get tabCatalog;

  /// No description provided for @tabMyCourses.
  ///
  /// In es, this message translates to:
  /// **'Mis Cursos'**
  String get tabMyCourses;

  /// No description provided for @tabAnalytics.
  ///
  /// In es, this message translates to:
  /// **'Analíticas'**
  String get tabAnalytics;

  /// No description provided for @tabCertificates.
  ///
  /// In es, this message translates to:
  /// **'Certificados'**
  String get tabCertificates;

  /// No description provided for @logoutTooltip.
  ///
  /// In es, this message translates to:
  /// **'Cerrar sesión'**
  String get logoutTooltip;

  /// No description provided for @filterAllCountries.
  ///
  /// In es, this message translates to:
  /// **'Todos'**
  String get filterAllCountries;

  /// No description provided for @enrollNow.
  ///
  /// In es, this message translates to:
  /// **'Inscribirse Ahora'**
  String get enrollNow;

  /// No description provided for @continueCourse.
  ///
  /// In es, this message translates to:
  /// **'Continuar Curso'**
  String get continueCourse;

  /// No description provided for @syllabusTitle.
  ///
  /// In es, this message translates to:
  /// **'Temario Modular (Mathlib4)'**
  String get syllabusTitle;

  /// No description provided for @institutionBacking.
  ///
  /// In es, this message translates to:
  /// **'Respaldo Institucional'**
  String get institutionBacking;

  /// No description provided for @officialRecord.
  ///
  /// In es, this message translates to:
  /// **'Registro Oficial'**
  String get officialRecord;

  /// No description provided for @durationHours.
  ///
  /// In es, this message translates to:
  /// **'horas'**
  String get durationHours;

  /// No description provided for @paymentTitle.
  ///
  /// In es, this message translates to:
  /// **'Pasarela de Pago'**
  String get paymentTitle;

  /// No description provided for @paymentMethodCard.
  ///
  /// In es, this message translates to:
  /// **'Tarjeta Visa / Mastercard (Stripe Test)'**
  String get paymentMethodCard;

  /// No description provided for @paymentMethodRegional.
  ///
  /// In es, this message translates to:
  /// **'Transferencia Regional (SPEI / PIX)'**
  String get paymentMethodRegional;

  /// No description provided for @paymentMethodPaypal.
  ///
  /// In es, this message translates to:
  /// **'PayPal Simulado'**
  String get paymentMethodPaypal;

  /// No description provided for @cardLastFour.
  ///
  /// In es, this message translates to:
  /// **'Últimos 4 dígitos (Test)'**
  String get cardLastFour;

  /// No description provided for @confirmPayment.
  ///
  /// In es, this message translates to:
  /// **'Confirmar Pago PCI-Compliant'**
  String get confirmPayment;

  /// No description provided for @paymentSuccess.
  ///
  /// In es, this message translates to:
  /// **'Pago aprobado. ¡Inscripción activada!'**
  String get paymentSuccess;

  /// No description provided for @myCoursesTitle.
  ///
  /// In es, this message translates to:
  /// **'Mis Cursos'**
  String get myCoursesTitle;

  /// No description provided for @emptyMyCourses.
  ///
  /// In es, this message translates to:
  /// **'Aún no tienes cursos inscritos. Explora el catálogo.'**
  String get emptyMyCourses;

  /// No description provided for @progressLabel.
  ///
  /// In es, this message translates to:
  /// **'Progreso'**
  String get progressLabel;

  /// No description provided for @completedStatus.
  ///
  /// In es, this message translates to:
  /// **'Completado'**
  String get completedStatus;

  /// No description provided for @activeStatus.
  ///
  /// In es, this message translates to:
  /// **'Activo'**
  String get activeStatus;

  /// No description provided for @roadmapTitle.
  ///
  /// In es, this message translates to:
  /// **'Mapa del Curso'**
  String get roadmapTitle;

  /// No description provided for @openLesson.
  ///
  /// In es, this message translates to:
  /// **'Abrir Lección'**
  String get openLesson;

  /// No description provided for @takeQuiz.
  ///
  /// In es, this message translates to:
  /// **'Presentar Quiz'**
  String get takeQuiz;

  /// No description provided for @finalExamButton.
  ///
  /// In es, this message translates to:
  /// **'Evaluación Final del Curso'**
  String get finalExamButton;

  /// No description provided for @lockedModuleHint.
  ///
  /// In es, this message translates to:
  /// **'Aprueba el módulo anterior para desbloquear'**
  String get lockedModuleHint;

  /// No description provided for @lessonTitle.
  ///
  /// In es, this message translates to:
  /// **'Lección Interactiva'**
  String get lessonTitle;

  /// No description provided for @quizTitle.
  ///
  /// In es, this message translates to:
  /// **'Evaluación'**
  String get quizTitle;

  /// No description provided for @submitQuiz.
  ///
  /// In es, this message translates to:
  /// **'Enviar Respuestas'**
  String get submitQuiz;

  /// No description provided for @quizPassed.
  ///
  /// In es, this message translates to:
  /// **'¡Aprobado!'**
  String get quizPassed;

  /// No description provided for @quizFailed.
  ///
  /// In es, this message translates to:
  /// **'No aprobado (mínimo 70%)'**
  String get quizFailed;

  /// No description provided for @scoreLabel.
  ///
  /// In es, this message translates to:
  /// **'Puntaje'**
  String get scoreLabel;

  /// No description provided for @issuingCertificate.
  ///
  /// In es, this message translates to:
  /// **'Anclando certificado en Ethereum Sepolia...'**
  String get issuingCertificate;

  /// No description provided for @analyticsTitle.
  ///
  /// In es, this message translates to:
  /// **'Analíticas de Aprendizaje'**
  String get analyticsTitle;

  /// No description provided for @avgProgress.
  ///
  /// In es, this message translates to:
  /// **'Progreso Promedio'**
  String get avgProgress;

  /// No description provided for @completedCourses.
  ///
  /// In es, this message translates to:
  /// **'Cursos Completados'**
  String get completedCourses;

  /// No description provided for @accreditedHours.
  ///
  /// In es, this message translates to:
  /// **'Horas Acreditadas'**
  String get accreditedHours;

  /// No description provided for @modulePerformance.
  ///
  /// In es, this message translates to:
  /// **'Calificaciones por Módulo'**
  String get modulePerformance;

  /// No description provided for @noAnalyticsData.
  ///
  /// In es, this message translates to:
  /// **'Completa evaluaciones para ver tus métricas.'**
  String get noAnalyticsData;

  /// No description provided for @certificatesTitle.
  ///
  /// In es, this message translates to:
  /// **'Mis Certificados'**
  String get certificatesTitle;

  /// No description provided for @emptyCertificates.
  ///
  /// In es, this message translates to:
  /// **'Aún no tienes certificados emitidos.'**
  String get emptyCertificates;

  /// No description provided for @certificateDetailTitle.
  ///
  /// In es, this message translates to:
  /// **'Certificado Oficial'**
  String get certificateDetailTitle;

  /// No description provided for @downloadPdf.
  ///
  /// In es, this message translates to:
  /// **'Descargar PDF'**
  String get downloadPdf;

  /// No description provided for @shareAchievement.
  ///
  /// In es, this message translates to:
  /// **'Compartir Logro'**
  String get shareAchievement;

  /// No description provided for @viewSepolia.
  ///
  /// In es, this message translates to:
  /// **'Tx Ethereum Sepolia'**
  String get viewSepolia;

  /// No description provided for @verifyTitle.
  ///
  /// In es, this message translates to:
  /// **'Verificar Certificado'**
  String get verifyTitle;

  /// No description provided for @verifySubtitle.
  ///
  /// In es, this message translates to:
  /// **'Validación criptográfica autónoma sin base de datos'**
  String get verifySubtitle;

  /// No description provided for @pasteQrJson.
  ///
  /// In es, this message translates to:
  /// **'Pega el JSON del QR o Hash SHA-256'**
  String get pasteQrJson;

  /// No description provided for @verifyAction.
  ///
  /// In es, this message translates to:
  /// **'Verificar Autenticidad'**
  String get verifyAction;

  /// No description provided for @verifyValid.
  ///
  /// In es, this message translates to:
  /// **'Certificado Auténtico y Válido'**
  String get verifyValid;

  /// No description provided for @verifyInvalid.
  ///
  /// In es, this message translates to:
  /// **'No se pudo validar el certificado'**
  String get verifyInvalid;

  /// No description provided for @retry.
  ///
  /// In es, this message translates to:
  /// **'Reintentar'**
  String get retry;

  /// No description provided for @languageLabel.
  ///
  /// In es, this message translates to:
  /// **'Idioma'**
  String get languageLabel;
}

class _AppLocalizationsDelegate
    extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  Future<AppLocalizations> load(Locale locale) {
    return SynchronousFuture<AppLocalizations>(lookupAppLocalizations(locale));
  }

  @override
  bool isSupported(Locale locale) =>
      <String>['en', 'es', 'pt'].contains(locale.languageCode);

  @override
  bool shouldReload(_AppLocalizationsDelegate old) => false;
}

AppLocalizations lookupAppLocalizations(Locale locale) {
  // Lookup logic when only language code is specified.
  switch (locale.languageCode) {
    case 'en':
      return AppLocalizationsEn();
    case 'es':
      return AppLocalizationsEs();
    case 'pt':
      return AppLocalizationsPt();
  }

  throw FlutterError(
      'AppLocalizations.delegate failed to load unsupported locale "$locale". This is likely '
      'an issue with the localizations generation tool. Please file an issue '
      'on GitHub with a reproducible sample app and the gen-l10n configuration '
      'that was used.');
}
