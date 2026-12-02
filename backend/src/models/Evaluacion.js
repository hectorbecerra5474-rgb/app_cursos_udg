const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'Evaluacion',
    {
      id: {
        type: DataTypes.INTEGER,
        primaryKey: true,
        autoIncrement: true,
      },
      curso_id: {
        type: DataTypes.INTEGER,
        allowNull: false,
        references: {
          model: 'cursos',
          key: 'id',
        },
      },
      modulo_id: {
        type: DataTypes.INTEGER,
        allowNull: true,
        references: {
          model: 'modulos',
          key: 'id',
        },
      },
      titulo: {
        type: DataTypes.STRING(200),
        allowNull: false,
      },
      puntaje_minimo: {
        type: DataTypes.INTEGER,
        allowNull: false,
        defaultValue: 70,
      },
      preguntas_json: {
        type: DataTypes.JSONB,
        allowNull: false,
        defaultValue: [],
      },
      traducciones: {
        type: DataTypes.JSONB,
        allowNull: false,
        defaultValue: {},
      },
    },
    {
      tableName: 'evaluaciones',
      timestamps: true,
    }
  );
