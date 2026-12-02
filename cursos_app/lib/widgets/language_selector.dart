import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../providers/locale_provider.dart';

class LanguageSelector extends StatelessWidget {
  final ValueChanged<String>? onChanged;

  const LanguageSelector({super.key, this.onChanged});

  @override
  Widget build(BuildContext context) {
    final localeProvider = context.watch<LocaleProvider>();
    final current = localeProvider.languageCode;

    return PopupMenuButton<String>(
      tooltip: 'ES / EN / PT',
      onSelected: (lang) {
        localeProvider.setLocale(lang);
        onChanged?.call(lang);
      },
      itemBuilder: (context) => const [
        PopupMenuItem(value: 'es', child: Text('ES · Español')),
        PopupMenuItem(value: 'en', child: Text('EN · English')),
        PopupMenuItem(value: 'pt', child: Text('PT · Português')),
      ],
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Icon(Icons.language, size: 18),
            const SizedBox(width: 4),
            Text(
              current.toUpperCase(),
              style: const TextStyle(fontWeight: FontWeight.bold),
            ),
          ],
        ),
      ),
    );
  }
}
