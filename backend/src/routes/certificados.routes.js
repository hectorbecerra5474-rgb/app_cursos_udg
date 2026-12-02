const express = require('express');
const { authMiddleware } = require('../middlewares/auth.middleware');
const {
  listarCertificados,
  obtenerCertificado,
} = require('../controllers/certificados.controller');

const router = express.Router();

router.use(authMiddleware);
router.get('/', listarCertificados);
router.get('/:id', obtenerCertificado);

module.exports = router;
