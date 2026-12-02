const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'EntregaEvaluacion',
    {
      id: {
        type: DataTypes.INTEGER,
        primaryKey: true,
        autoIncrement: true,
      },
      inscripcion_id: {
        type: DataTypes.INTEGER,
        allowNull: false,
        references: {
          model: 'inscripciones',
          key: 'id',
        },
      },
      evaluacion_id: {
        type: DataTypes.INTEGER,
        allowNull: false,
        references: {
          model: 'evaluaciones',
          key: 'id',
        },
      },
      puntaje_obtenido: {
        type: DataTypes.DECIMAL(5, 2),
        allowNull: false,
      },
      aprobado: {
        type: DataTypes.BOOLEAN,
        allowNull: false,
        defaultValue: false,
      },
      fecha_entrega: {
        type: DataTypes.DATE,
        allowNull: false,
        defaultValue: DataTypes.NOW,
      },
    },
    {
      tableName: 'entregas_evaluacion',
      timestamps: true,
    }
  );
