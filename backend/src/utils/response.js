function sendResponse(res, status, ok, mensaje, datos = null) {
  return res.status(status).json({
    ok: Boolean(ok),
    mensaje: String(mensaje),
    datos: datos === undefined ? null : datos,
  });
}

function normalizeLang(rawLang) {
  const lang = String(rawLang || 'es').toLowerCase();
  return ['es', 'en', 'pt'].includes(lang) ? lang : 'es';
}

function localizeText(traducciones, lang, field, fallback) {
  if (traducciones && traducciones[lang] && traducciones[lang][field]) {
    return traducciones[lang][field];
  }
  if (traducciones && traducciones.es && traducciones.es[field]) {
    return traducciones.es[field];
  }
  return fallback;
}

function sanitizeEvaluacion(evaluacion, lang) {
  const plain = evaluacion.toJSON ? evaluacion.toJSON() : { ...evaluacion };
  const preguntas = Array.isArray(plain.preguntas_json)
    ? plain.preguntas_json.map((p, index) => ({
        id: p.id || index + 1,
        pregunta:
          typeof p.pregunta === 'object'
            ? p.pregunta[lang] || p.pregunta.es || ''
            : String(p.pregunta || ''),
        opciones:
          p.opciones && typeof p.opciones === 'object' && !Array.isArray(p.opciones)
            ? p.opciones[lang] || p.opciones.es || []
            : Array.isArray(p.opciones)
            ? p.opciones
            : [],
      }))
    : [];

  return {
    id: plain.id,
    curso_id: plain.curso_id,
    modulo_id: plain.modulo_id,
    titulo: localizeText(plain.traducciones, lang, 'titulo', plain.titulo),
    puntaje_minimo: plain.puntaje_minimo,
    preguntas,
  };
}

module.exports = {
  sendResponse,
  normalizeLang,
  localizeText,
  sanitizeEvaluacion,
};
