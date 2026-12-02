const {
  Curso,
  Institucion,
  Modulo,
  Evaluacion,
  Inscripcion,
  EntregaEvaluacion,
  Certificado,
} = require('../models');
const {
  sendResponse,
  normalizeLang,
  localizeText,
  sanitizeEvaluacion,
} = require('../utils/response');

async function listarCursos(req, res, next) {
  try {
    const lang = normalizeLang(req.query.lang);
    const paisFiltro = req.query.pais
      ? String(req.query.pais).toUpperCase()
      : null;

    const institucionWhere = paisFiltro ? { pais_codigo: paisFiltro } : undefined;
    const cursos = await Curso.findAll({
      include: [
        {
          model: Institucion,
          as: 'institucion',
          where: institucionWhere,
          required: Boolean(paisFiltro),
        },
      ],
      order: [['id', 'ASC']],
    });

    const inscripciones = await Inscripcion.findAll({
      where: { usuario_id: req.usuario.id },
    });
    const inscripcionPorCurso = new Map(
      inscripciones.map((i) => [i.curso_id, i])
    );

    const payload = cursos.map((c) => {
      const insc = inscripcionPorCurso.get(c.id);
      return {
        id: c.id,
        codigo: c.codigo,
        titulo: localizeText(c.traducciones, lang, 'titulo', c.titulo),
        descripcion: localizeText(
          c.traducciones,
          lang,
          'descripcion',
          c.descripcion
        ),
        nivel: c.nivel,
        duracion_horas: c.duracion_horas,
        precio_usd: Number(c.precio_usd),
        traducciones: c.traducciones,
        institucion: c.institucion,
        inscripcion: insc
          ? {
              id: insc.id,
              estado: insc.estado,
              progreso_porcentaje: insc.progreso_porcentaje,
            }
          : null,
      };
    });

    return sendResponse(res, 200, true, 'Catálogo de cursos obtenido', payload);
  } catch (err) {
    return next(err);
  }
}

async function obtenerCurso(req, res, next) {
  try {
    const lang = normalizeLang(req.query.lang);
    const cursoId = Number(req.params.id);

    const curso = await Curso.findByPk(cursoId, {
      include: [
        { model: Institucion, as: 'institucion' },
        { model: Modulo, as: 'modulos' },
        { model: Evaluacion, as: 'evaluaciones' },
      ],
      order: [[{ model: Modulo, as: 'modulos' }, 'orden', 'ASC']],
    });

    if (!curso) {
      return sendResponse(res, 404, false, 'Curso no encontrado');
    }

    const inscripcion = await Inscripcion.findOne({
      where: { usuario_id: req.usuario.id, curso_id: curso.id },
      include: [
        { model: EntregaEvaluacion, as: 'entregas' },
        { model: Certificado, as: 'certificado' },
      ],
    });

    const modulos = (curso.modulos || [])
      .slice()
      .sort((a, b) => a.orden - b.orden)
      .map((m) => ({
        id: m.id,
        curso_id: m.curso_id,
        orden: m.orden,
        titulo: localizeText(m.traducciones, lang, 'titulo', m.titulo),
        descripcion: localizeText(m.traducciones, lang, 'descripcion', ''),
        asset_html: m.asset_html,
        traducciones: m.traducciones,
      }));

    const evaluaciones = (curso.evaluaciones || []).map((ev) =>
      sanitizeEvaluacion(ev, lang)
    );

    return sendResponse(res, 200, true, 'Detalle del curso obtenido', {
      curso: {
        id: curso.id,
        codigo: curso.codigo,
        titulo: localizeText(curso.traducciones, lang, 'titulo', curso.titulo),
        descripcion: localizeText(
          curso.traducciones,
          lang,
          'descripcion',
          curso.descripcion
        ),
        nivel: curso.nivel,
        duracion_horas: curso.duracion_horas,
        precio_usd: Number(curso.precio_usd),
        traducciones: curso.traducciones,
      },
      institucion: curso.institucion,
      modulos,
      evaluaciones,
      inscripcion: inscripcion || null,
    });
  } catch (err) {
    return next(err);
  }
}

module.exports = { listarCursos, obtenerCurso };
