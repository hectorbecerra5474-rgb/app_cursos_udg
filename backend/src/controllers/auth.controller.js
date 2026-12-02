const bcrypt = require('bcryptjs');
const { Usuario } = require('../models');
const { signToken } = require('../middlewares/auth.middleware');
const { sendResponse } = require('../utils/response');

const BCRYPT_ROUNDS = 10;

function formatUserPayload(usuario) {
  return {
    id: usuario.id,
    nombre: usuario.nombre,
    email: usuario.email,
    pais_codigo: usuario.pais_codigo,
    idioma_preferido: usuario.idioma_preferido,
    es_demo: Boolean(usuario.es_demo),
  };
}

async function login(req, res, next) {
  try {
    const { email, password } = req.body || {};
    if (!email || !password) {
      return sendResponse(res, 400, false, 'Email y contraseña requeridos');
    }

    const usuario = await Usuario.findOne({
      where: { email: String(email).trim().toLowerCase() },
    });
    if (!usuario) {
      return sendResponse(res, 401, false, 'Credenciales inválidas');
    }

    const validPassword = await bcrypt.compare(
      String(password),
      usuario.hash_contrasena
    );
    if (!validPassword) {
      return sendResponse(res, 401, false, 'Credenciales inválidas');
    }

    const token = signToken(usuario);
    return sendResponse(res, 200, true, 'Inicio de sesión exitoso', {
      token,
      usuario: formatUserPayload(usuario),
    });
  } catch (err) {
    return next(err);
  }
}

async function register(req, res, next) {
  try {
    const { nombre, email, password, pais_codigo, idioma_preferido } =
      req.body || {};
    if (!nombre || !email || !password) {
      return sendResponse(
        res,
        400,
        false,
        'Nombre, email y contraseña requeridos'
      );
    }

    const normalizedEmail = String(email).trim().toLowerCase();
    const existing = await Usuario.findOne({ where: { email: normalizedEmail } });
    if (existing) {
      return sendResponse(res, 400, false, 'El correo ya está registrado');
    }

    const hash_contrasena = await bcrypt.hash(String(password), BCRYPT_ROUNDS);
    const usuario = await Usuario.create({
      nombre: String(nombre).trim(),
      email: normalizedEmail,
      hash_contrasena,
      pais_codigo: String(pais_codigo || 'MX').toUpperCase().slice(0, 4),
      idioma_preferido: ['es', 'en', 'pt'].includes(
        String(idioma_preferido || 'es').toLowerCase()
      )
        ? String(idioma_preferido).toLowerCase()
        : 'es',
      es_demo: false,
    });

    const token = signToken(usuario);
    return sendResponse(res, 201, true, 'Usuario registrado exitosamente', {
      token,
      usuario: formatUserPayload(usuario),
    });
  } catch (err) {
    return next(err);
  }
}

async function demo(req, res, next) {
  try {
    let usuario = await Usuario.findOne({
      where: { email: 'demo@udg.edu.mx' },
    });
    if (!usuario) {
      usuario = await Usuario.findOne({ where: { es_demo: true } });
    }
    if (!usuario) {
      return sendResponse(res, 404, false, 'Cuenta demo no disponible');
    }

    const token = signToken(usuario);
    return sendResponse(res, 200, true, 'Acceso rápido demo concedido', {
      token,
      usuario: formatUserPayload(usuario),
    });
  } catch (err) {
    return next(err);
  }
}

module.exports = { login, register, demo };
