const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'Certificado',
    {
      id: {
        type: DataTypes.INTEGER,
        primaryKey: true,
        autoIncrement: true,
      },
      inscripcion_id: {
        type: DataTypes.INTEGER,
        allowNull: false,
        unique: true,
        references: {
          model: 'inscripciones',
          key: 'id',
        },
      },
      numero_certificado: {
        type: DataTypes.STRING(80),
        allowNull: false,
        unique: true,
      },
      hash_sha256: {
        type: DataTypes.STRING(64),
        allowNull: false,
      },
      blockchain_tx_id: {
        type: DataTypes.STRING(100),
        allowNull: false,
      },
      blockchain_red: {
        type: DataTypes.STRING(30),
        allowNull: false,
        defaultValue: 'Sepolia',
      },
      firma_digital: {
        type: DataTypes.TEXT,
        allowNull: false,
      },
      fecha_emision: {
        type: DataTypes.DATE,
        allowNull: false,
        defaultValue: DataTypes.NOW,
      },
    },
    {
      tableName: 'certificados',
      timestamps: true,
    }
  );
