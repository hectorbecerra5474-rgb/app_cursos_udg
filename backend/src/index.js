const path = require('path');
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });
require('dotenv').config();

const express = require('express');
const cors = require('cors');
const { sequelize } = require('./models');
const { runDemoSeeder } = require('./seeders/demo.seeder');
const { sendResponse } = require('./utils/response');

const authRoutes = require('./routes/auth.routes');
const cursosRoutes = require('./routes/cursos.routes');
const pagosRoutes = require('./routes/pagos.routes');
const inscripcionesRoutes = require('./routes/inscripciones.routes');
const evaluacionesRoutes = require('./routes/evaluaciones.routes');
const analiticasRoutes = require('./routes/analiticas.routes');
const certificadosRoutes = require('./routes/certificados.routes');

const app = express();
const PORT = Number(process.env.PORT || 3000);

// Middlewares globales antes de las rutas
app.use(cors());
app.use(express.json());

// Endpoint público de salud (UptimeRobot)
app.get('/health', (_req, res) => {
  return sendResponse(res, 200, true, 'Servicio operativo', {
    status: 'ok',
    uptime: Math.floor(process.uptime()),
    timestamp: new Date().toISOString(),
  });
});

// Rutas REST API v1
app.use('/api/v1/auth', authRoutes);
app.use('/api/v1/cursos', cursosRoutes);
app.use('/api/v1/pagos', pagosRoutes);
app.use('/api/v1/inscripciones', inscripcionesRoutes);
app.use('/api/v1/evaluaciones', evaluacionesRoutes);
app.use('/api/v1/analiticas', analiticasRoutes);
app.use('/api/v1/certificados', certificadosRoutes);

// Manejo uniforme de rutas no encontradas y errores
app.use((_req, res) => {
  return sendResponse(res, 404, false, 'Recurso no encontrado');
});

app.use((err, _req, res, _next) => {
  const status = err.status || 500;
  return sendResponse(
    res,
    status,
    false,
    err.message || 'Error interno del servidor'
  );
});

async function startServer() {
  await sequelize.authenticate();
  await sequelize.sync({ alter: true });
  await runDemoSeeder();

  return app.listen(PORT, '0.0.0.0', () => {
    console.log(`API escuchando en http://0.0.0.0:${PORT}`);
  });
}

if (require.main === module) {
  startServer().catch((err) => {
    console.error('Error al iniciar el servidor:', err);
    process.exit(1);
  });
}

module.exports = { app, startServer };
