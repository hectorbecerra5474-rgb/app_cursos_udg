const express = require('express');
const { authMiddleware } = require('../middlewares/auth.middleware');
const { procesarPago } = require('../controllers/pagos.controller');

const router = express.Router();

router.use(authMiddleware);
router.post('/procesar', procesarPago);

module.exports = router;
