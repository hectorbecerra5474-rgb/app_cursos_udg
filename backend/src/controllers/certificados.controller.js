const {
  Certificado,
  Inscripcion,
  Usuario,
  Curso,
  Institucion,
} = require('../models');
const { sendResponse } = require('../utils/response');

function formatCertificateDetail(cert) {
  const insc = cert.inscripcion;
  const usuario = insc ? insc.usuario : null;
  const curso = insc ? insc.curso : null;
  const institucion = curso ? curso.institucion : null;
  const fechaIso = cert.fecha_emision
    ? new Date(cert.fecha_emision).toISOString()
    : null;

  const qr_payload = {
    folio: cert.numero_certificado,
    estudiante: usuario ? usuario.nombre : '',
    curso: curso ? curso.titulo : '',
    institucion: institucion ? institucion.nombre : '',
    registro_oficial: institucion ? institucion.registro_oficial : '',
    calificacion:
      insc && insc.calificacion_final !== null
        ? Number(insc.calificacion_final)
        : 100,
    fecha_iso: fechaIso,
    hash_sha256: cert.hash_sha256,
    tx_id: cert.blockchain_tx_id,
    firma_digital: cert.firma_digital,
  };

  return {
    id: cert.id,
    inscripcion_id: cert.inscripcion_id,
    numero_certificado: cert.numero_certificado,
    hash_sha256: cert.hash_sha256,
    blockchain_tx_id: cert.blockchain_tx_id,
    blockchain_red: cert.blockchain_red,
    firma_digital: cert.firma_digital,
    fecha_emision: fechaIso,
    calificacion_final:
      insc && insc.calificacion_final !== null
        ? Number(insc.calificacion_final)
        : null,
    estudiante: usuario ? { id: usuario.id, nombre: usuario.nombre, email: usuario.email } : null,
    curso: curso ? { id: curso.id, codigo: curso.codigo, titulo: curso.titulo, duracion_horas: curso.duracion_horas } : null,
    institucion: institucion || null,
    qr_payload,
  };
}

async function listarCertificados(req, res, next) {
  try {
    const certificados = await Certificado.findAll({
      include: [
        {
          model: Inscripcion,
          as: 'inscripcion',
          where: { usuario_id: req.usuario.id },
          required: true,
          include: [
            { model: Usuario, as: 'usuario' },
            {
              model: Curso,
              as: 'curso',
              include: [{ model: Institucion, as: 'institucion' }],
            },
          ],
        },
      ],
      order: [['fecha_emision', 'DESC']],
    });

    return sendResponse(
      res,
      200,
      true,
      'Certificados obtenidos',
      certificados.map(formatCertificateDetail)
    );
  } catch (err) {
    return next(err);
  }
}

async function obtenerCertificado(req, res, next) {
  try {
    const certId = Number(req.params.id);
    const cert = await Certificado.findByPk(certId, {
      include: [
        {
          model: Inscripcion,
          as: 'inscripcion',
          where: { usuario_id: req.usuario.id },
          required: true,
          include: [
            { model: Usuario, as: 'usuario' },
            {
              model: Curso,
              as: 'curso',
              include: [{ model: Institucion, as: 'institucion' }],
            },
          ],
        },
      ],
    });

    if (!cert) {
      return sendResponse(res, 404, false, 'Certificado no encontrado');
    }

    return sendResponse(
      res,
      200,
      true,
      'Detalle del certificado obtenido',
      formatCertificateDetail(cert)
    );
  } catch (err) {
    return next(err);
  }
}

module.exports = { listarCertificados, obtenerCertificado };
