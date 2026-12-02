const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'Modulo',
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
      orden: {
        type: DataTypes.INTEGER,
        allowNull: false,
      },
      titulo: {
        type: DataTypes.STRING(200),
        allowNull: false,
      },
      asset_html: {
        type: DataTypes.STRING(120),
        allowNull: false,
      },
      traducciones: {
        type: DataTypes.JSONB,
        allowNull: false,
        defaultValue: {},
      },
    },
    {
      tableName: 'modulos',
      timestamps: true,
    }
  );
