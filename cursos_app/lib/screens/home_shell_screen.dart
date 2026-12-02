import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../providers/auth_provider.dart';
import '../providers/course_provider.dart';
import '../providers/locale_provider.dart';
import '../widgets/language_selector.dart';
import 'analytics_screen.dart';
import 'catalog_screen.dart';
import 'certificates_list_screen.dart';
import 'my_courses_screen.dart';

class HomeShellScreen extends StatefulWidget {
  const HomeShellScreen({super.key});

  @override
  State<HomeShellScreen> createState() => _HomeShellScreenState();
}

class _HomeShellScreenState extends State<HomeShellScreen> {
  int _currentIndex = 0;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final lang = context.read<LocaleProvider>().languageCode;
      context.read<CourseProvider>().refreshAll(lang: lang);
    });
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final auth = context.read<AuthProvider>();
    final courses = context.read<CourseProvider>();

    final tabs = const [
      CatalogScreen(),
      MyCoursesScreen(),
      AnalyticsScreen(),
      CertificatesListScreen(),
    ];

    final titles = [
      l10n.tabCatalog,
      l10n.tabMyCourses,
      l10n.tabAnalytics,
      l10n.tabCertificates,
    ];

    return Scaffold(
      appBar: AppBar(
        title: Text(titles[_currentIndex]),
        actions: [
          LanguageSelector(
            onChanged: (lang) => courses.refreshAll(lang: lang),
          ),
          IconButton(
            tooltip: l10n.logoutTooltip,
            onPressed: () => auth.logout(),
            icon: const Icon(Icons.logout_rounded),
          ),
        ],
      ),
      body: IndexedStack(
        index: _currentIndex,
        children: tabs,
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _currentIndex,
        onDestinationSelected: (index) {
          setState(() => _currentIndex = index);
          final lang = context.read<LocaleProvider>().languageCode;
          if (index == 0) courses.loadCatalog(lang: lang);
          if (index == 1) courses.loadMyCourses(lang: lang);
          if (index == 2) courses.loadAnalytics();
          if (index == 3) courses.loadCertificates();
        },
        destinations: [
          NavigationDestination(
            icon: const Icon(Icons.explore_outlined),
            selectedIcon: const Icon(Icons.explore),
            label: l10n.tabCatalog,
          ),
          NavigationDestination(
            icon: const Icon(Icons.menu_book_outlined),
            selectedIcon: const Icon(Icons.menu_book),
            label: l10n.tabMyCourses,
          ),
          NavigationDestination(
            icon: const Icon(Icons.bar_chart_outlined),
            selectedIcon: const Icon(Icons.bar_chart),
            label: l10n.tabAnalytics,
          ),
          NavigationDestination(
            icon: const Icon(Icons.workspace_premium_outlined),
            selectedIcon: const Icon(Icons.workspace_premium),
            label: l10n.tabCertificates,
          ),
        ],
      ),
    );
  }
}
