const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'Institucion',
    {
      id: {
        type: DataTypes.INTEGER,
        primaryKey: true,
        autoIncrement: true,
      },
      nombre: {
        type: DataTypes.STRING(180),
        allowNull: false,
      },
      pais_codigo: {
        type: DataTypes.STRING(4),
        allowNull: false,
      },
      pais_nombre: {
        type: DataTypes.STRING(80),
        allowNull: false,
      },
      registro_oficial: {
        type: DataTypes.STRING(120),
        allowNull: false,
      },
      acuerdo_tipo: {
        type: DataTypes.STRING(120),
        allowNull: false,
      },
      sitio_web: {
        type: DataTypes.STRING(255),
        allowNull: false,
      },
    },
    {
      tableName: 'instituciones',
      timestamps: true,
    }
  );
