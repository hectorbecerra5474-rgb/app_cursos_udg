const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'Usuario',
    {
      id: {
        type: DataTypes.INTEGER,
        primaryKey: true,
        autoIncrement: true,
      },
      nombre: {
        type: DataTypes.STRING(120),
        allowNull: false,
      },
      email: {
        type: DataTypes.STRING(180),
        allowNull: false,
        unique: true,
      },
      hash_contrasena: {
        type: DataTypes.STRING(255),
        allowNull: false,
      },
      pais_codigo: {
        type: DataTypes.STRING(4),
        allowNull: false,
        defaultValue: 'MX',
      },
      idioma_preferido: {
        type: DataTypes.STRING(4),
        allowNull: false,
        defaultValue: 'es',
      },
      es_demo: {
        type: DataTypes.BOOLEAN,
        allowNull: false,
        defaultValue: false,
      },
    },
    {
      tableName: 'usuarios',
      timestamps: true,
    }
  );
