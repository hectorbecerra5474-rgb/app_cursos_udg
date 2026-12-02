const {
  Evaluacion,
  Inscripcion,
  EntregaEvaluacion,
  Curso,
  Institucion,
  Usuario,
  Certificado,
} = require('../models');
const { anchorCertificateOnSepolia } = require('../services/blockchain.service');
const { sendResponse } = require('../utils/response');

async function enviarIntento(req, res, next) {
  try {
    const evaluacionId = Number(req.params.id);
    const { inscripcion_id, respuestas } = req.body || {};

    if (!inscripcion_id || !Array.isArray(respuestas)) {
      return sendResponse(
        res,
        400,
        false,
        'inscripcion_id y respuestas (arreglo) son requeridos'
      );
    }

    const evaluacion = await Evaluacion.findByPk(evaluacionId);
    if (!evaluacion) {
      return sendResponse(res, 404, false, 'Evaluación no encontrada');
    }

    const inscripcion = await Inscripcion.findOne({
      where: {
        id: Number(inscripcion_id),
        usuario_id: req.usuario.id,
        curso_id: evaluacion.curso_id,
      },
      include: [
        { model: Usuario, as: 'usuario' },
        {
          model: Curso,
          as: 'curso',
          include: [{ model: Institucion, as: 'institucion' }],
        },
        { model: Certificado, as: 'certificado' },
      ],
    });

    if (!inscripcion) {
      return sendResponse(
        res,
        404,
        false,
        'Inscripción no encontrada para este curso'
      );
    }

    if (inscripcion.estado === 'Pendiente') {
      return sendResponse(
        res,
        400,
        false,
        'La inscripción debe estar activa para presentar evaluaciones'
      );
    }

    const preguntas = Array.isArray(evaluacion.preguntas_json)
      ? evaluacion.preguntas_json
      : [];
    const totalPreguntas = preguntas.length;
    if (totalPreguntas === 0) {
      return sendResponse(
        res,
        400,
        false,
        'La evaluación no contiene preguntas configuradas'
      );
    }

    let correctas = 0;
    for (let i = 0; i < totalPreguntas; i += 1) {
      if (Number(respuestas[i]) === Number(preguntas[i].indice_correcto)) {
        correctas += 1;
      }
    }

    const puntaje = Number(((correctas / totalPreguntas) * 100).toFixed(2));
    const aprobado = puntaje >= Number(evaluacion.puntaje_minimo || 70);

    await EntregaEvaluacion.create({
      inscripcion_id: inscripcion.id,
      evaluacion_id: evaluacion.id,
      puntaje_obtenido: puntaje,
      aprobado,
      fecha_entrega: new Date(),
    });

    const allCursoEvaluations = await Evaluacion.findAll({
      where: { curso_id: evaluacion.curso_id },
    });
    const moduleEvals = allCursoEvaluations.filter(
      (ev) => ev.modulo_id !== null
    );
    const totalTrackable =
      moduleEvals.length > 0 ? moduleEvals.length : allCursoEvaluations.length;

    const entregasAprobadas = await EntregaEvaluacion.findAll({
      where: { inscripcion_id: inscripcion.id, aprobado: true },
    });
    const approvedIds = new Set(entregasAprobadas.map((e) => e.evaluacion_id));
    const approvedModulesCount = moduleEvals.filter((ev) =>
      approvedIds.has(ev.id)
    ).length;

    let progreso_porcentaje = Math.min(
      100,
      Math.round((approvedModulesCount / Math.max(1, totalTrackable)) * 100)
    );

    let certificado = inscripcion.certificado || null;
    const isFinalExam = evaluacion.modulo_id === null;

    if (isFinalExam && aprobado) {
      progreso_porcentaje = 100;
      const now = new Date();
      inscripcion.estado = 'Completado';
      inscripcion.progreso_porcentaje = 100;
      inscripcion.calificacion_final = puntaje;
      inscripcion.fecha_completado = now;
      await inscripcion.save();

      if (!certificado) {
        const folio = `CERT-UDG-${now.getUTCFullYear()}-${String(
          inscripcion.id
        ).padStart(4, '0')}`;
        const anchor = await anchorCertificateOnSepolia({
          folio,
          estudiante: inscripcion.usuario.nombre,
          curso: inscripcion.curso.titulo,
          institucion: inscripcion.curso.institucion.nombre,
          registro_oficial: inscripcion.curso.institucion.registro_oficial,
          calificacion: puntaje,
          fecha_iso: now.toISOString(),
        });

        certificado = await Certificado.create({
          inscripcion_id: inscripcion.id,
          numero_certificado: folio,
          hash_sha256: anchor.hash_sha256,
          blockchain_tx_id: anchor.blockchain_tx_id,
          blockchain_red: anchor.blockchain_red,
          firma_digital: anchor.firma_digital,
          fecha_emision: now,
        });
      }
    } else {
      inscripcion.progreso_porcentaje = Math.max(
        inscripcion.progreso_porcentaje,
        progreso_porcentaje
      );
      await inscripcion.save();
    }

    return sendResponse(res, 200, true, 'Evaluación calificada', {
      puntaje,
      aprobado,
      progreso_porcentaje: inscripcion.progreso_porcentaje,
      certificado,
    });
  } catch (err) {
    return next(err);
  }
}

module.exports = { enviarIntento };
