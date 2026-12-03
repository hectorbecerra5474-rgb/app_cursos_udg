import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../providers/course_provider.dart';
import '../providers/locale_provider.dart';
import 'course_detail_screen.dart';

class CatalogScreen extends StatelessWidget {
  const CatalogScreen({super.key});

  String _formatLocalPrice(double usd, String lang) {
    if (lang == 'es') {
      return 'MXN \$${(usd * 20).toStringAsFixed(0)}';
    }
    if (lang == 'pt') {
      return 'BRL R\$ ${(usd * 5.8).toStringAsFixed(0)}';
    }
    return 'USD \$${usd.toStringAsFixed(0)}';
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);
    final lang = context.watch<LocaleProvider>().languageCode;
    final provider = context.watch<CourseProvider>();

    final filters = <String?, String>{
      null: l10n.filterAllCountries,
      'MX': 'MX · México',
      'US': 'US · USA',
      'BR': 'BR · Brasil',
    };

    return Column(
      children: [
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
          child: Row(
            children: filters.entries.map((entry) {
              final selected = provider.selectedCountry == entry.key;
              return Padding(
                padding: const EdgeInsets.only(right: 8),
                child: ChoiceChip(
                  label: Text(entry.value),
                  selected: selected,
                  onSelected: (_) => provider.setCountryFilter(entry.key, lang),
                ),
              );
            }).toList(),
          ),
        ),
        Expanded(
          child: RefreshIndicator(
            onRefresh: () => provider.loadCatalog(lang: lang),
            child: provider.isLoading && provider.cursos.isEmpty
                ? const Center(child: CircularProgressIndicator())
                : ListView.builder(
                    padding: const EdgeInsets.all(12),
                    itemCount: provider.cursos.length,
                    itemBuilder: (context, index) {
                      final curso = provider.cursos[index];
                      final inst = curso.institucion;
                      return Card(
                        margin: const EdgeInsets.only(bottom: 12),
                        child: InkWell(
                          borderRadius: BorderRadius.circular(12),
                          onTap: () {
                            Navigator.of(context).push(
                              MaterialPageRoute<void>(
                                builder: (_) => CourseDetailScreen(curso: curso),
                              ),
                            );
                          },
                          child: Padding(
                            padding: const EdgeInsets.all(16),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Row(
                                  mainAxisAlignment:
                                      MainAxisAlignment.spaceBetween,
                                  children: [
                                    if (inst != null)
                                      Chip(
                                        label: Text(
                                          '${inst.paisCodigo} · ${inst.acuerdoTipo}',
                                          style: const TextStyle(fontSize: 12),
                                        ),
                                        visualDensity: VisualDensity.compact,
                                      ),
                                    Text(
                                      _formatLocalPrice(curso.precioUsd, lang),
                                      style: Theme.of(context)
                                          .textTheme
                                          .titleMedium
                                          ?.copyWith(
                                            fontWeight: FontWeight.bold,
                                            color: Theme.of(context)
                                                .colorScheme
                                                .primary,
                                          ),
                                    ),
                                  ],
                                ),
                                const SizedBox(height: 6),
                                Text(
                                  curso.localizedTitle(lang),
                                  style: Theme.of(context)
                                      .textTheme
                                      .titleMedium
                                      ?.copyWith(fontWeight: FontWeight.bold),
                                ),
                                const SizedBox(height: 6),
                                Text(
                                  curso.localizedDescription(lang),
                                  maxLines: 2,
                                  overflow: TextOverflow.ellipsis,
                                ),
                                const SizedBox(height: 10),
                                Row(
                                  mainAxisAlignment:
                                      MainAxisAlignment.spaceBetween,
                                  children: [
                                    Expanded(
                                      child: Text(
                                        '${curso.duracionHoras} ${l10n.durationHours} · ${curso.nivel}',
                                        style: Theme.of(context).textTheme.bodySmall,
                                        overflow: TextOverflow.ellipsis,
                                      ),
                                    ),
                                    if (curso.inscripcion != null) ...[
                                      const SizedBox(width: 8),
                                      Text(
                                        '${curso.inscripcion!.estado} (${curso.inscripcion!.progresoPorcentaje}%)',
                                        style: const TextStyle(
                                          fontWeight: FontWeight.bold,
                                          color: Colors.green,
                                        ),
                                      ),
                                    ],
                                  ],
                                ),
                              ],
                            ),
                          ),
                        ),
                      );
                    },
                  ),
          ),
        ),
      ],
    );
  }
}
