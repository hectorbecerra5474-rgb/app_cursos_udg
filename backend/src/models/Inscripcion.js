const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'Inscripcion',
    {
      id: {
        type: DataTypes.INTEGER,
        primaryKey: true,
        autoIncrement: true,
      },
      usuario_id: {
        type: DataTypes.INTEGER,
        allowNull: false,
        references: {
          model: 'usuarios',
          key: 'id',
        },
      },
      curso_id: {
        type: DataTypes.INTEGER,
        allowNull: false,
        references: {
          model: 'cursos',
          key: 'id',
        },
      },
      estado: {
        type: DataTypes.ENUM('Pendiente', 'Activo', 'Completado'),
        allowNull: false,
        defaultValue: 'Pendiente',
      },
      progreso_porcentaje: {
        type: DataTypes.INTEGER,
        allowNull: false,
        defaultValue: 0,
      },
      calificacion_final: {
        type: DataTypes.DECIMAL(5, 2),
        allowNull: true,
      },
      fecha_completado: {
        type: DataTypes.DATE,
        allowNull: true,
      },
    },
    {
      tableName: 'inscripciones',
      timestamps: true,
      indexes: [
        {
          unique: true,
          fields: ['usuario_id', 'curso_id'],
        },
      ],
    }
  );
