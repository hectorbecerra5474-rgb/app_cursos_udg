const fs = require('fs');
const path = require('path');
const bcrypt = require('bcryptjs');
const {
  Usuario,
  Institucion,
  Curso,
  Modulo,
  Evaluacion,
  Inscripcion,
  EntregaEvaluacion,
  TransaccionPago,
  Certificado,
} = require('../models');
const { anchorCertificateOnSepolia } = require('../services/blockchain.service');

const BCRYPT_ROUNDS = 10;
const COURSE_JSON_PATH = path.resolve(__dirname, 'data/modulos_curso.json');

function buildExtraCourseDefinitions() {
  return [
    {
      codigo: 'MAT-ANA-302',
      titulo: 'Análisis Real Formal y Convergencia en Mathlib4',
      descripcion:
        'Sucesiones de Cauchy, límites ε-δ, completitud de ℝ y continuidad uniforme verificados en Lean 4.',
      nivel: 'Intermedio',
      duracion_horas: 18,
      precio_usd: 49.0,
      institucionPais: 'US',
      traducciones: {
        es: {
          titulo: 'Análisis Real Formal y Convergencia en Mathlib4',
          descripcion:
            'Sucesiones de Cauchy, límites ε-δ, completitud de ℝ y continuidad uniforme verificados en Lean 4.',
        },
        en: {
          titulo: 'Formal Real Analysis & Convergence in Mathlib4',
          descripcion:
            'Cauchy sequences, ε-δ limits, completeness of ℝ, and uniform continuity verified in Lean 4.',
        },
        pt: {
          titulo: 'Análise Real Formal e Convergência no Mathlib4',
          descripcion:
            'Sequências de Cauchy, limites ε-δ, completude de ℝ e continuidade uniforme verificados no Lean 4.',
        },
      },
      modulos: [
        {
          orden: 1,
          titulo: 'Módulo 1: Filtros y Límites (Filter.Tendsto)',
          asset_html: 'modulo_1.html',
          traducciones: {
            es: { titulo: 'Módulo 1: Filtros y Límites (Filter.Tendsto)' },
            en: { titulo: 'Module 1: Filters and Limits (Filter.Tendsto)' },
            pt: { titulo: 'Módulo 1: Filtros e Limites (Filter.Tendsto)' },
          },
          preguntas_json: [
            {
              id: 1,
              pregunta: {
                es: '¿Qué abstracción unifica límites de sucesiones y funciones en Mathlib4?',
                en: 'Which abstraction unifies sequence and function limits in Mathlib4?',
                pt: 'Qual abstração unifica limites de sequências e funções no Mathlib4?',
              },
              opciones: {
                es: ['Filter.Tendsto', 'LinearMap.ker', 'Submodule.span', 'Basis.extend'],
                en: ['Filter.Tendsto', 'LinearMap.ker', 'Submodule.span', 'Basis.extend'],
                pt: ['Filter.Tendsto', 'LinearMap.ker', 'Submodule.span', 'Basis.extend'],
              },
              indice_correcto: 0,
            },
          ],
        },
        {
          orden: 2,
          titulo: 'Módulo 2: Sucesiones de Cauchy y Completitud',
          asset_html: 'modulo_2.html',
          traducciones: {
            es: { titulo: 'Módulo 2: Sucesiones de Cauchy y Completitud' },
            en: { titulo: 'Module 2: Cauchy Sequences and Completeness' },
            pt: { titulo: 'Módulo 2: Sequências de Cauchy e Completude' },
          },
          preguntas_json: [
            {
              id: 1,
              pregunta: {
                es: 'En un espacio métrico completo, toda sucesión de Cauchy es:',
                en: 'In a complete metric space, every Cauchy sequence is:',
                pt: 'Em um espaço métrico completo, toda sequência de Cauchy é:',
              },
              opciones: {
                es: ['Convergente', 'No acotada', 'Divergente', 'Constante'],
                en: ['Convergent', 'Unbounded', 'Divergent', 'Constant'],
                pt: ['Convergente', 'Não limitada', 'Divergente', 'Constante'],
              },
              indice_correcto: 0,
            },
          ],
        },
      ],
    },
    {
      codigo: 'MAT-TOP-405',
      titulo: 'Topología General y Espacios Métricos en Lean 4',
      descripcion:
        'Espacios topológicos, compacidad, conexidad y teoremas de Tychonoff y Heine-Borel formalizados.',
      nivel: 'Avanzado',
      duracion_horas: 20,
      precio_usd: 59.0,
      institucionPais: 'BR',
      traducciones: {
        es: {
          titulo: 'Topología General y Espacios Métricos en Lean 4',
          descripcion:
            'Espacios topológicos, compacidad, conexidad y teoremas de Tychonoff y Heine-Borel formalizados.',
        },
        en: {
          titulo: 'General Topology and Metric Spaces in Lean 4',
          descripcion:
            'Topological spaces, compactness, connectedness, and formalized Tychonoff & Heine-Borel theorems.',
        },
        pt: {
          titulo: 'Topologia Geral e Espaços Métricos no Lean 4',
          descripcion:
            'Espaços topológicos, compacidade, conexidade e teoremas de Tychonoff e Heine-Borel formalizados.',
        },
      },
      modulos: [
        {
          orden: 1,
          titulo: 'Módulo 1: Abiertos y Continuidad (TopologicalSpace)',
          asset_html: 'modulo_1.html',
          traducciones: {
            es: { titulo: 'Módulo 1: Abiertos y Continuidad (TopologicalSpace)' },
            en: { titulo: 'Module 1: Open Sets and Continuity (TopologicalSpace)' },
            pt: { titulo: 'Módulo 1: Abertos e Continuidade (TopologicalSpace)' },
          },
          preguntas_json: [
            {
              id: 1,
              pregunta: {
                es: '¿Cómo se caracteriza la continuidad de f entre espacios topológicos?',
                en: 'How is continuity of f between topological spaces characterized?',
                pt: 'Como se caracteriza a continuidade de f entre espaços topológicos?',
              },
              opciones: {
                es: [
                  'La preimagen de todo abierto es abierta',
                  'La imagen de todo abierto es cerrada',
                  'f es siempre lineal',
                  'El dominio es finito',
                ],
                en: [
                  'The preimage of every open set is open',
                  'The image of every open set is closed',
                  'f is always linear',
                  'The domain is finite',
                ],
                pt: [
                  'A pré-imagem de todo aberto é aberta',
                  'A imagem de todo aberto é fechada',
                  'f é sempre linear',
                  'O domínio é finito',
                ],
              },
              indice_correcto: 0,
            },
          ],
        },
      ],
    },
  ];
}

async function runDemoSeeder() {
  const existingUsers = await Usuario.count();
  if (existingUsers > 0) {
    return { seeded: false };
  }

  // 1. Tres instituciones internacionales
  const instMx = await Institucion.create({
    nombre: 'Universidad de Guadalajara (UDG Virtual)',
    pais_codigo: 'MX',
    pais_nombre: 'México',
    registro_oficial: 'RVOE-SEP-2026-0418',
    acuerdo_tipo: 'RVOE Federal SEP',
    sitio_web: 'https://www.udg.mx',
  });

  const instUs = await Institucion.create({
    nombre: 'Pacific Institute of Formal Mathematics',
    pais_codigo: 'US',
    pais_nombre: 'Estados Unidos',
    registro_oficial: 'DEAC-ACCRED-2026-881',
    acuerdo_tipo: 'DEAC National Accreditation',
    sitio_web: 'https://www.pifm.edu',
  });

  const instBr = await Institucion.create({
    nombre: 'Instituto Paulista de Ciência Formal',
    pais_codigo: 'BR',
    pais_nombre: 'Brasil',
    registro_oficial: 'MEC-PORTARIA-2026-312',
    acuerdo_tipo: 'Credenciamento MEC',
    sitio_web: 'https://www.ipcf.edu.br',
  });

  const instByCountry = { MX: instMx, US: instUs, BR: instBr };

  // 2. Curso principal de Álgebra Lineal en Lean 4 / Mathlib4 desde modulos_curso.json
  const courseData = JSON.parse(fs.readFileSync(COURSE_JSON_PATH, 'utf8'));
  const mainCourse = await Curso.create({
    codigo: courseData.curso.codigo,
    titulo: courseData.curso.titulo,
    descripcion: courseData.curso.traducciones.es.descripcion,
    nivel: courseData.curso.nivel || 'Intermedio-Avanzado',
    duracion_horas: courseData.curso.duracion_horas || 24,
    precio_usd: 65.0,
    traducciones: courseData.curso.traducciones,
    institucion_id: instMx.id,
  });

  const mainModules = [];
  const mainModuleEvals = [];
  for (const modDef of courseData.modulos) {
    const modRecord = await Modulo.create({
      curso_id: mainCourse.id,
      orden: modDef.orden,
      titulo: modDef.titulo,
      asset_html: modDef.asset_html,
      traducciones: {
        ...modDef.traducciones,
        objetos: modDef.objetos,
      },
    });
    mainModules.push(modRecord);

    const evalRecord = await Evaluacion.create({
      curso_id: mainCourse.id,
      modulo_id: modRecord.id,
      titulo: modDef.evaluacion.titulo,
      puntaje_minimo: modDef.evaluacion.puntaje_minimo || 70,
      preguntas_json: modDef.evaluacion.preguntas_json,
      traducciones: modDef.evaluacion.traducciones,
    });
    mainModuleEvals.push(evalRecord);
  }

  await Evaluacion.create({
    curso_id: mainCourse.id,
    modulo_id: null,
    titulo: courseData.evaluacion_final.titulo,
    puntaje_minimo: courseData.evaluacion_final.puntaje_minimo || 70,
    preguntas_json: courseData.evaluacion_final.preguntas_json,
    traducciones: courseData.evaluacion_final.traducciones,
  });

  // 3. Dos cursos adicionales (Análisis Real y Topología)
  const extraCourses = [];
  for (const extraDef of buildExtraCourseDefinitions()) {
    const cursoRecord = await Curso.create({
      codigo: extraDef.codigo,
      titulo: extraDef.titulo,
      descripcion: extraDef.descripcion,
      nivel: extraDef.nivel,
      duracion_horas: extraDef.duracion_horas,
      precio_usd: extraDef.precio_usd,
      traducciones: extraDef.traducciones,
      institucion_id: instByCountry[extraDef.institucionPais].id,
    });

    const evals = [];
    for (const modDef of extraDef.modulos) {
      const modRecord = await Modulo.create({
        curso_id: cursoRecord.id,
        orden: modDef.orden,
        titulo: modDef.titulo,
        asset_html: modDef.asset_html,
        traducciones: modDef.traducciones,
      });
      const modEval = await Evaluacion.create({
        curso_id: cursoRecord.id,
        modulo_id: modRecord.id,
        titulo: `Evaluación ${modDef.titulo}`,
        puntaje_minimo: 70,
        preguntas_json: modDef.preguntas_json,
        traducciones: modDef.traducciones,
      });
      evals.push(modEval);
    }

    const finalEval = await Evaluacion.create({
      curso_id: cursoRecord.id,
      modulo_id: null,
      titulo: `Evaluación Final: ${extraDef.titulo}`,
      puntaje_minimo: 70,
      preguntas_json: extraDef.modulos[0].preguntas_json,
      traducciones: extraDef.traducciones,
    });

    extraCourses.push({ curso: cursoRecord, evals, finalEval });
  }

  // 4. Usuario evaluador demo + cuenta nueva limpia
  const demoHash = await bcrypt.hash('Demo2026!', BCRYPT_ROUNDS);
  const demoUser = await Usuario.create({
    nombre: 'Evaluador UDG',
    email: 'demo@udg.edu.mx',
    hash_contrasena: demoHash,
    pais_codigo: 'MX',
    idioma_preferido: 'es',
    es_demo: true,
  });

  const cleanHash = await bcrypt.hash('Nuevo2026!', BCRYPT_ROUNDS);
  await Usuario.create({
    nombre: 'Estudiante Nuevo',
    email: 'nuevo@udg.edu.mx',
    hash_contrasena: cleanHash,
    pais_codigo: 'MX',
    idioma_preferido: 'es',
    es_demo: false,
  });

  // 5. Curso completado + certificado emitido para demo@udg.edu.mx
  const completedTarget = extraCourses[0];
  const completedDate = new Date('2026-11-20T18:30:00.000Z');
  const completedEnrollment = await Inscripcion.create({
    usuario_id: demoUser.id,
    curso_id: completedTarget.curso.id,
    estado: 'Completado',
    progreso_porcentaje: 100,
    calificacion_final: 95.0,
    fecha_completado: completedDate,
  });

  await TransaccionPago.create({
    inscripcion_id: completedEnrollment.id,
    gateway: 'Stripe',
    metodo_pago: 'Tarjeta Visa Test',
    monto: 49.0,
    moneda: 'USD',
    ultimos_digitos: '4242',
    id_transaccion_gateway: 'pi_demo_completed_001',
    estado: 'Completado',
    pci_compliant: true,
  });

  for (const modEval of completedTarget.evals) {
    await EntregaEvaluacion.create({
      inscripcion_id: completedEnrollment.id,
      evaluacion_id: modEval.id,
      puntaje_obtenido: 94.0,
      aprobado: true,
      fecha_entrega: completedDate,
    });
  }

  await EntregaEvaluacion.create({
    inscripcion_id: completedEnrollment.id,
    evaluacion_id: completedTarget.finalEval.id,
    puntaje_obtenido: 96.0,
    aprobado: true,
    fecha_entrega: completedDate,
  });

  const folio = 'CERT-UDG-2026-0001';
  const anchor = await anchorCertificateOnSepolia(
    {
      folio,
      estudiante: demoUser.nombre,
      curso: completedTarget.curso.titulo,
      institucion: instUs.nombre,
      registro_oficial: instUs.registro_oficial,
      calificacion: 95.0,
      fecha_iso: completedDate.toISOString(),
    },
    { skipNetwork: true }
  );

  await Certificado.create({
    inscripcion_id: completedEnrollment.id,
    numero_certificado: folio,
    hash_sha256: anchor.hash_sha256,
    blockchain_tx_id: anchor.blockchain_tx_id,
    blockchain_red: anchor.blockchain_red,
    firma_digital: anchor.firma_digital,
    fecha_emision: completedDate,
  });

  // 6. Curso principal de Álgebra Lineal en progreso (40%, Módulos 1 y 2 aprobados)
  const activeEnrollment = await Inscripcion.create({
    usuario_id: demoUser.id,
    curso_id: mainCourse.id,
    estado: 'Activo',
    progreso_porcentaje: 40,
    calificacion_final: null,
    fecha_completado: null,
  });

  await TransaccionPago.create({
    inscripcion_id: activeEnrollment.id,
    gateway: 'SPEI',
    metodo_pago: 'Transferencia SPEI',
    monto: 1299.0,
    moneda: 'MXN',
    ultimos_digitos: null,
    id_transaccion_gateway: 'spei_demo_active_002',
    estado: 'Completado',
    pci_compliant: true,
  });

  for (let i = 0; i < 2 && i < mainModuleEvals.length; i += 1) {
    await EntregaEvaluacion.create({
      inscripcion_id: activeEnrollment.id,
      evaluacion_id: mainModuleEvals[i].id,
      puntaje_obtenido: i === 0 ? 100.0 : 85.0,
      aprobado: true,
      fecha_entrega: new Date('2026-11-28T15:00:00.000Z'),
    });
  }

  return { seeded: true };
}

module.exports = { runDemoSeeder };
