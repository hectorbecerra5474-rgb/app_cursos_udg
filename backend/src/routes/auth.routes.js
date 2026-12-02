const express = require('express');
const { login, register, demo } = require('../controllers/auth.controller');

const router = express.Router();

router.post('/login', login);
router.post('/register', register);
router.post('/demo', demo);

module.exports = router;
