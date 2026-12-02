const jwt = require('jsonwebtoken');

const JWT_SECRET = process.env.JWT_SECRET || 'udg_app_cursos_jwt_secret_2026';
const JWT_EXPIRES_IN = '24h';

function signToken(usuario) {
  return jwt.sign(
    {
      id: usuario.id,
      email: usuario.email,
      nombre: usuario.nombre,
      pais_codigo: usuario.pais_codigo,
      idioma_preferido: usuario.idioma_preferido,
      es_demo: Boolean(usuario.es_demo),
    },
    JWT_SECRET,
    { expiresIn: JWT_EXPIRES_IN }
  );
}

function authMiddleware(req, res, next) {
  const authHeader = req.headers.authorization || '';
  if (!authHeader.startsWith('Bearer ')) {
    return res.status(401).json({
      ok: false,
      mensaje: 'Token de autenticación requerido',
      datos: null,
    });
  }

  const token = authHeader.slice(7).trim();
  try {
    const decoded = jwt.verify(token, JWT_SECRET);
    req.usuario = decoded;
    return next();
  } catch (_err) {
    return res.status(401).json({
      ok: false,
      mensaje: 'Token inválido o expirado',
      datos: null,
    });
  }
}

module.exports = {
  authMiddleware,
  signToken,
};
