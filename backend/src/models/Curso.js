const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'Curso',
    {
      id: {
        type: DataTypes.INTEGER,
        primaryKey: true,
        autoIncrement: true,
      },
      codigo: {
        type: DataTypes.STRING(40),
        allowNull: false,
        unique: true,
      },
      titulo: {
        type: DataTypes.STRING(200),
        allowNull: false,
      },
      descripcion: {
        type: DataTypes.TEXT,
        allowNull: false,
      },
      nivel: {
        type: DataTypes.STRING(60),
        allowNull: false,
      },
      duracion_horas: {
        type: DataTypes.INTEGER,
        allowNull: false,
      },
      precio_usd: {
        type: DataTypes.DECIMAL(10, 2),
        allowNull: false,
      },
      traducciones: {
        type: DataTypes.JSONB,
        allowNull: false,
        defaultValue: {},
      },
      institucion_id: {
        type: DataTypes.INTEGER,
        allowNull: false,
        references: {
          model: 'instituciones',
          key: 'id',
        },
      },
    },
    {
      tableName: 'cursos',
      timestamps: true,
    }
  );
