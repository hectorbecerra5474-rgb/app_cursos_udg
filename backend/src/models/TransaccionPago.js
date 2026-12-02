const { DataTypes } = require('sequelize');

module.exports = (sequelize) =>
  sequelize.define(
    'TransaccionPago',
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
      gateway: {
        type: DataTypes.ENUM('Stripe', 'PayPal', 'SPEI', 'PIX'),
        allowNull: false,
      },
      metodo_pago: {
        type: DataTypes.STRING(80),
        allowNull: false,
      },
      monto: {
        type: DataTypes.DECIMAL(10, 2),
        allowNull: false,
      },
      moneda: {
        type: DataTypes.STRING(8),
        allowNull: false,
        defaultValue: 'USD',
      },
      ultimos_digitos: {
        type: DataTypes.STRING(4),
        allowNull: true,
      },
      id_transaccion_gateway: {
        type: DataTypes.STRING(120),
        allowNull: false,
      },
      estado: {
        type: DataTypes.STRING(30),
        allowNull: false,
        defaultValue: 'Completado',
      },
      pci_compliant: {
        type: DataTypes.BOOLEAN,
        allowNull: false,
        defaultValue: true,
        validate: {
          isTrue(value) {
            if (value !== true) {
              throw new Error('pci_compliant debe ser estrictamente true');
            }
          },
        },
      },
    },
    {
      tableName: 'transacciones_pago',
      timestamps: true,
    }
  );
