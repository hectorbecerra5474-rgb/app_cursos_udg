const { sequelize } = require('../config/database');

const Usuario = require('./Usuario')(sequelize);
const Institucion = require('./Institucion')(sequelize);
const Curso = require('./Curso')(sequelize);
const Modulo = require('./Modulo')(sequelize);
const Evaluacion = require('./Evaluacion')(sequelize);
const Inscripcion = require('./Inscripcion')(sequelize);
const EntregaEvaluacion = require('./EntregaEvaluacion')(sequelize);
const TransaccionPago = require('./TransaccionPago')(sequelize);
const Certificado = require('./Certificado')(sequelize);

// Relaciones institucionales y académicas
Institucion.hasMany(Curso, { foreignKey: 'institucion_id', as: 'cursos' });
Curso.belongsTo(Institucion, { foreignKey: 'institucion_id', as: 'institucion' });

Curso.hasMany(Modulo, { foreignKey: 'curso_id', as: 'modulos' });
Modulo.belongsTo(Curso, { foreignKey: 'curso_id', as: 'curso' });

Curso.hasMany(Evaluacion, { foreignKey: 'curso_id', as: 'evaluaciones' });
Evaluacion.belongsTo(Curso, { foreignKey: 'curso_id', as: 'curso' });

Modulo.hasOne(Evaluacion, { foreignKey: 'modulo_id', as: 'evaluacion' });
Evaluacion.belongsTo(Modulo, { foreignKey: 'modulo_id', as: 'modulo' });

// Relaciones de inscripción, entregas, pagos y certificación
Usuario.hasMany(Inscripcion, { foreignKey: 'usuario_id', as: 'inscripciones' });
Inscripcion.belongsTo(Usuario, { foreignKey: 'usuario_id', as: 'usuario' });

Curso.hasMany(Inscripcion, { foreignKey: 'curso_id', as: 'inscripciones' });
Inscripcion.belongsTo(Curso, { foreignKey: 'curso_id', as: 'curso' });

Inscripcion.hasMany(EntregaEvaluacion, {
  foreignKey: 'inscripcion_id',
  as: 'entregas',
});
EntregaEvaluacion.belongsTo(Inscripcion, {
  foreignKey: 'inscripcion_id',
  as: 'inscripcion',
});

Evaluacion.hasMany(EntregaEvaluacion, {
  foreignKey: 'evaluacion_id',
  as: 'entregas',
});
EntregaEvaluacion.belongsTo(Evaluacion, {
  foreignKey: 'evaluacion_id',
  as: 'evaluacion',
});

Inscripcion.hasMany(TransaccionPago, {
  foreignKey: 'inscripcion_id',
  as: 'transacciones',
});
TransaccionPago.belongsTo(Inscripcion, {
  foreignKey: 'inscripcion_id',
  as: 'inscripcion',
});

Inscripcion.hasOne(Certificado, {
  foreignKey: 'inscripcion_id',
  as: 'certificado',
});
Certificado.belongsTo(Inscripcion, {
  foreignKey: 'inscripcion_id',
  as: 'inscripcion',
});

module.exports = {
  sequelize,
  Usuario,
  Institucion,
  Curso,
  Modulo,
  Evaluacion,
  Inscripcion,
  EntregaEvaluacion,
  TransaccionPago,
  Certificado,
};
