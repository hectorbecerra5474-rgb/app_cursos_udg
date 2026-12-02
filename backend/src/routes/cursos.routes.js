const express = require('express');
const { authMiddleware } = require('../middlewares/auth.middleware');
const { listarCursos, obtenerCurso } = require('../controllers/cursos.controller');

const router = express.Router();

router.use(authMiddleware);
router.get('/', listarCursos);
router.get('/:id', obtenerCurso);

module.exports = router;
