const {
  Inscripcion,
  Curso,
  Institucion,
  Certificado,
} = require('../models');
const {
  sendResponse,
  normalizeLang,
  localizeText,
} = require('../utils/response');

async function misInscripciones(req, res, next) {
  try {
    const lang = normalizeLang(req.query.lang);
    const inscripciones = await Inscripcion.findAll({
      where: { usuario_id: req.usuario.id },
      include: [
        {
          model: Curso,
          as: 'curso',
          include: [{ model: Institucion, as: 'institucion' }],
        },
        { model: Certificado, as: 'certificado' },
      ],
      order: [['updatedAt', 'DESC']],
    });

    const payload = inscripciones.map((insc) => {
      const curso = insc.curso;
      return {
        id: insc.id,
        usuario_id: insc.usuario_id,
        curso_id: insc.curso_id,
        estado: insc.estado,
        progreso_porcentaje: insc.progreso_porcentaje,
        calificacion_final:
          insc.calificacion_final !== null
            ? Number(insc.calificacion_final)
            : null,
        fecha_completado: insc.fecha_completado,
        curso: curso
          ? {
              id: curso.id,
              codigo: curso.codigo,
              titulo: localizeText(
                curso.traducciones,
                lang,
                'titulo',
                curso.titulo
              ),
              descripcion: localizeText(
                curso.traducciones,
                lang,
                'descripcion',
                curso.descripcion
              ),
              nivel: curso.nivel,
              duracion_horas: curso.duracion_horas,
              institucion: curso.institucion,
            }
          : null,
        certificado: insc.certificado || null,
      };
    });

    return sendResponse(
      res,
      200,
      true,
      'Inscripciones obtenidas exitosamente',
      payload
    );
  } catch (err) {
    return next(err);
  }
}

module.exports = { misInscripciones };
