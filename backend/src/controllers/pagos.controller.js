const crypto = require('crypto');
const { Curso, Inscripcion, TransaccionPago } = require('../models');
const { sendResponse } = require('../utils/response');

const ALLOWED_GATEWAYS = new Set(['Stripe', 'PayPal', 'SPEI', 'PIX']);
const CURRENCY_RATES = {
  USD: 1,
  MXN: 20.0,
  BRL: 5.8,
};

async function procesarPago(req, res, next) {
  try {
    const { curso_id, gateway, metodo_pago, moneda, ultimos_digitos } =
      req.body || {};

    if (!curso_id || !gateway || !metodo_pago || !moneda) {
      return sendResponse(
        res,
        400,
        false,
        'curso_id, gateway, metodo_pago y moneda son requeridos'
      );
    }

    if (!ALLOWED_GATEWAYS.has(gateway)) {
      return sendResponse(
        res,
        400,
        false,
        'Gateway inválido. Permitidos: Stripe, PayPal, SPEI, PIX'
      );
    }

    const curso = await Curso.findByPk(Number(curso_id));
    if (!curso) {
      return sendResponse(res, 404, false, 'Curso no encontrado');
    }

    const upperCurrency = String(moneda).toUpperCase();
    const rate = CURRENCY_RATES[upperCurrency] || 1;
    const monto = Number((Number(curso.precio_usd) * rate).toFixed(2));

    let inscripcion = await Inscripcion.findOne({
      where: { usuario_id: req.usuario.id, curso_id: curso.id },
    });

    if (!inscripcion) {
      inscripcion = await Inscripcion.create({
        usuario_id: req.usuario.id,
        curso_id: curso.id,
        estado: 'Activo',
        progreso_porcentaje: 0,
      });
    } else if (inscripcion.estado === 'Pendiente') {
      inscripcion.estado = 'Activo';
      await inscripcion.save();
    }

    const sanitizedDigits = ultimos_digitos
      ? String(ultimos_digitos).replace(/\D/g, '').slice(-4) || null
      : null;

    const gatewayTxId = `${gateway.toLowerCase()}_${crypto
      .randomBytes(8)
      .toString('hex')}`;

    const transaccion = await TransaccionPago.create({
      inscripcion_id: inscripcion.id,
      gateway,
      metodo_pago: String(metodo_pago).slice(0, 80),
      monto,
      moneda: upperCurrency.slice(0, 8),
      ultimos_digitos: sanitizedDigits,
      id_transaccion_gateway: gatewayTxId,
      estado: 'Completado',
      pci_compliant: true,
    });

    return sendResponse(res, 200, true, 'Pago procesado e inscripción activada', {
      transaccion,
      inscripcion,
    });
  } catch (err) {
    return next(err);
  }
}

module.exports = { procesarPago };
