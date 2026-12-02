const express = require('express');
const { authMiddleware } = require('../middlewares/auth.middleware');
const { misInscripciones } = require('../controllers/inscripciones.controller');

const router = express.Router();

router.use(authMiddleware);
router.get('/mias', misInscripciones);

module.exports = router;
