const {
  Inscripcion,
  Curso,
  EntregaEvaluacion,
  Evaluacion,
  Modulo,
} = require('../models');
const { sendResponse } = require('../utils/response');

async function obtenerAnaliticas(req, res, next) {
  try {
    const inscripciones = await Inscripcion.findAll({
      where: { usuario_id: req.usuario.id },
      include: [
        { model: Curso, as: 'curso' },
        {
          model: EntregaEvaluacion,
          as: 'entregas',
          include: [
            {
              model: Evaluacion,
              as: 'evaluacion',
              include: [{ model: Modulo, as: 'modulo' }],
            },
          ],
        },
      ],
    });

    const totalInscripciones = inscripciones.length;
    const progreso_promedio =
      totalInscripciones > 0
        ? Math.round(
            inscripciones.reduce(
              (acc, item) => acc + Number(item.progreso_porcentaje || 0),
              0
            ) / totalInscripciones
          )
        : 0;

    const completadas = inscripciones.filter((i) => i.estado === 'Completado');
    const cursos_completados = completadas.length;
    const horas_acreditadas = completadas.reduce(
      (acc, i) => acc + (i.curso ? Number(i.curso.duracion_horas || 0) : 0),
      0
    );

    const bestScoreByModule = new Map();
    for (const insc of inscripciones) {
      for (const entrega of insc.entregas || []) {
        const ev = entrega.evaluacion;
        if (!ev) continue;
        const label = ev.modulo
          ? `M${ev.modulo.orden}`
          : `${insc.curso ? insc.curso.codigo : 'Curso'} Final`;
        const key = `${ev.id}:${label}`;
        const score = Number(entrega.puntaje_obtenido || 0);
        const existing = bestScoreByModule.get(key);
        if (!existing || score > existing.puntaje) {
          bestScoreByModule.set(key, { modulo: label, puntaje: score });
        }
      }
    }

    const rendimiento_modulos = Array.from(bestScoreByModule.values());

    return sendResponse(res, 200, true, 'Analíticas de aprendizaje obtenidas', {
      progreso_promedio,
      cursos_completados,
      horas_acreditadas,
      rendimiento_modulos,
    });
  } catch (err) {
    return next(err);
  }
}

module.exports = { obtenerAnaliticas };
