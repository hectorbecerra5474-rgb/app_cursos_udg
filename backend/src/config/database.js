const path = require('path');
require('dotenv').config({ path: path.resolve(__dirname, '../../.env') });
require('dotenv').config();

const { Sequelize } = require('sequelize');

const databaseUrl =
  process.env.DATABASE_URL ||
  'postgres://postgres:postgres@localhost:5432/app_cursos';

const isLocalhost =
  databaseUrl.includes('localhost') || databaseUrl.includes('127.0.0.1');
const useSsl =
  process.env.DB_SSL === 'true' ||
  databaseUrl.includes('neon.tech') ||
  databaseUrl.includes('sslmode=require') ||
  (!isLocalhost && process.env.NODE_ENV === 'production');

const sequelize = new Sequelize(databaseUrl, {
  dialect: 'postgres',
  logging: false,
  dialectOptions: useSsl
    ? {
        ssl: {
          require: true,
          rejectUnauthorized: false,
        },
      }
    : {},
});

module.exports = { sequelize, Sequelize };
