const express = require('express');
const { authMiddleware } = require('../middlewares/auth.middleware');
const { obtenerAnaliticas } = require('../controllers/analiticas.controller');

const router = express.Router();

router.use(authMiddleware);
router.get('/', obtenerAnaliticas);

module.exports = router;
