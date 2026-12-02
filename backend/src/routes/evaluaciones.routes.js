const express = require('express');
const { authMiddleware } = require('../middlewares/auth.middleware');
const { enviarIntento } = require('../controllers/evaluaciones.controller');

const router = express.Router();

router.use(authMiddleware);
router.post('/:id/intento', enviarIntento);

module.exports = router;
