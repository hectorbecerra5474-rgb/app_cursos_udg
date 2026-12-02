# ESPECIFICACIÓN TÉCNICA DE ARQUITECTURA Y DESARROLLO
**Proyecto:** Plataforma Global de Cursos Asíncronos con Certificación Inmutable en Blockchain  
**Repositorio:** `udg_backend` (`backend/` + `cursos_app/`)  
**Stack Tecnológico:** Flutter (Dart) · Node.js + Express · Sequelize ORM · PostgreSQL · Ethereum Sepolia  

---

## 0. Alcance, Principio de Parsimonia y Despliegue "Zero-Config"

* **0.1 Objetivo del Sistema:** Construir una aplicación móvil nativa para Android (`.apk`) que resuelva de extremo a extremo: autenticación JWT, catálogo multi-país y multi-idioma dinámico, pasarela de pagos multi-método, aprendizaje modular interactivo (Lean 4 / Mathlib4), evaluación autocalificable, analíticas visuales, emisión/verificación autónoma de certificados en Blockchain y difusión social[cite: 1, 2].
* **0.2 Principio de Parsimonia (Compactación del Modelo ER):** El modelo conceptual inicial de 22 entidades se consolida en **9 entidades esenciales** en PostgreSQL para eliminar redundancia operacional en el cliente móvil, manteniendo intactas la desvinculación normativa por país (`Institucion` ↔ `Curso`) y la trazabilidad financiera y criptográfica[cite: 2].
* **0.3 Exclusiones Explícitas:** Se excluyen paneles administrativos web, creación/edición de cursos desde móvil, revisión manual por instructores y autenticación biométrica nativa[cite: 1, 2].
* **0.4 Estrategia de Ejecución "Zero-Config" para Evaluación:**
  * El backend Express y la base de datos PostgreSQL estarán desplegados en la nube con datos pre-poblados (*seeding*) mediante `demo.seeder.js`.
  * El `.apk` contendrá la URL HTTPS de producción en `ApiConfig.baseUrl` y un botón de **"Acceso Rápido (Cuenta Evaluador)"** en el Login que autentica con JWT real contra un usuario con progreso, pagos y certificados listos para interactuar[cite: 1, 5].

---

## 1. Proposiciones Arquitectónicas (Sintaxis Tractatus)

### 1. Persistencia Relacional y Modelado Multi-País
Usar **PostgreSQL**, implementado con **Sequelize ORM** en **Node.js/Express**, para persistir el esquema compactado de 9 entidades con integridad referencial[cite: 1, 2].
* **1.1** Se usa Sequelize porque gestiona asociaciones relacionales (`hasMany`, `belongsTo`) y consultas parametrizadas que mitigan inyección SQL[cite: 1, 4].
  * **1.1.1 Restricción de almacenamiento:** No se almacenan archivos binarios (videos/PDFs) ni datos sensibles de tarjetas (`pci_compliant = true`); únicamente rutas de assets, metadatos y hashes[cite: 2].
* **1.2** Se desvincula el contenido académico de su respaldo legal mediante las entidades `Institucion` y `Curso`.
  * **1.2.1 Restricción de dominio:** Un `Curso` es agnóstico al idioma; su respaldo normativo (RVOE, Acreditación, Registro Calificado) y país de validez se definen por su relación con `Institucion`, mientras que sus textos localizados residen en un atributo `JSONB` (`traducciones`)[cite: 2].
* **1.3 Contrato de Respuesta HTTP:** Todos los endpoints de Express retornan estrictamente `{ "ok": boolean, "mensaje": string, "datos": object | array | null }` acompañados de códigos HTTP semánticos (`200`, `201`, `400`, `401`, `404`, `500`)[cite: 5].
* **1.4 Criterio de éxito:** Al iniciar el servidor, Sequelize sincroniza las 9 tablas y ejecuta el *seeder* idempotente sin errores.

### 2. Autenticación, Autorización y Acceso Demo
Usar **JWT (JSON Web Tokens)**, implementado con `jsonwebtoken` y `bcrypt` en Express + `flutter_secure_storage` en Flutter, para asegurar la comunicación API[cite: 1, 5].
* **2.1** Se usa JWT *stateless* con expiración de 24 horas para autenticar cada petición privada sin depender de sesiones en memoria del servidor[cite: 1].
  * **2.1.1 Restricción de seguridad:** Las contraseñas se almacenan exclusivamente como hashes `bcrypt` (cost factor = 10)[cite: 2, 4].
* **2.2** Se habilita un endpoint público `POST /api/v1/auth/demo` vinculado al botón **"Acceso Rápido (Evaluador)"** en Flutter.
  * **2.2.1 Restricción de flujo:** El acceso demo utiliza el mismo mecanismo de firma JWT que un usuario estándar, garantizando pruebas inmediatas sin credenciales manuales[cite: 1].
* **2.3 Contrato de Seguridad:** Toda ruta protegida exige la cabecera `Authorization: Bearer <token>`[cite: 1, 5].
* **2.4 Criterio de éxito:** Peticiones sin token válido reciben HTTP `401`; el login estándar y el acceso demo almacenan el token de forma segura en el dispositivo.

### 3. Traducción Dinámica de Interfaz y Contenidos
Usar **Flutter Localization (`flutter_localizations` + archivos `.arb`)** combinado con **atributos `JSONB` multi-idioma** en PostgreSQL, implementado con `Provider`, para traducir interfaz y contenidos en tiempo real[cite: 1].
* **3.1** Se usan archivos `.arb` (`es`, `en`, `pt`) para traducir etiquetas, botones y mensajes del sistema en caliente sin reiniciar la app[cite: 1].
  * **3.1.1 Restricción de sincronización:** Al cambiar el idioma en el selector global (`AppBar`), Flutter actualiza su `Locale` y notifica el idioma activo a las vistas de catálogo y lecciones HTML (`window.setLanguage(lang)`) para renderizar títulos, descripciones, monedas locales y contenido pedagógico en el idioma seleccionado[cite: 1].
* **3.2 Criterio de éxito:** Alternar entre Español, Inglés y Portugués actualiza inmediatamente tanto los widgets de Flutter como los títulos/descripciones de los cursos y lecciones.

### 4. Pasarela de Pagos Multi-Método
Usar **Stripe SDK (`flutter_stripe`) + Procesador Regional Simulado**, implementado sobre `TransaccionPago`, para habilitar inscripciones con diversos métodos de pago[cite: 1, 2].
* **4.1** Se integra Stripe en *Test Mode* (tarjetas Visa/Mastercard) junto con métodos regionales simulados (Transferencia SPEI / PIX / OXXO) seleccionables por el usuario[cite: 1, 2].
  * **4.1.1 Restricción PCI-DSS:** El backend jamás recibe ni persiste números completos de tarjeta ni códigos CVV; únicamente registra `gateway`, `metodo_pago`, `id_transaccion_gateway` y `ultimos_digitos`[cite: 2].
* **4.2 Contrato de Interfaz:** `POST /api/v1/pagos/procesar` recibe `{ "curso_id": int, "gateway": string, "metodo_pago": string, "moneda": string }` y retorna `{ "ok": true, "mensaje": string, "datos": { "transaccion": object, "inscripcion": object } }`[cite: 2, 5].
* **4.3 Criterio de éxito:** Al aprobarse el pago, se crea el registro en `TransaccionPago` (`estado: 'Completado'`) y `Inscripcion` (`estado: 'Activo'`).

### 5. Contenidos Interactivos (Lean 4 / Mathlib4) y Evaluación Autocalificable
Usar **WebViews locales (`webview_flutter`)** y **Cuestionarios JSON**, implementado sobre `Modulo` y `Evaluacion`, para impartir cursos asíncronos[cite: 2].
* **5.1** El contenido académico se estructura siguiendo el grafo de dependencias topológicas de **Mathlib4** (*Módulo 1: Axiomas de Espacio Vectorial -> Módulo 2: Subespacios -> Módulo 3: Combinaciones Lineales -> Módulo 4: Independencia Lineal -> Módulo 5: Bases y Dimensión*), renderizado mediante HTML autocontenido con KaTeX y puente `JavascriptChannel` (`FlutterBridge`)[cite: 2].
  * **5.1.1 Restricción de evaluación:** Todas las evaluaciones (de módulo y evaluación final) son cuestionarios de opción múltiple calificados determinísticamente por el backend[cite: 2].
* **5.2 Contrato de Interfaz:** `POST /api/v1/evaluaciones/:id/intento` recibe `{ "inscripcion_id": int, "respuestas": [int] }` y retorna `{ "ok": true, "datos": { "puntaje": number, "aprobado": boolean, "progreso_porcentaje": int, "certificado": object | null } }`[cite: 2, 5].
* **5.3 Criterio de éxito:** Aprobar cada módulo desbloquea el siguiente; aprobar la evaluación final (`puntaje >= 70`) emite automáticamente el certificado en Blockchain[cite: 2].

### 6. Certificación Inmutable en Blockchain y Verificación Autónoma
Usar **SHA-256 + Ethereum Sepolia Testnet**, implementado con `crypto` y `ethers.js` en Node.js + `pdf` y `qr_flutter` en Flutter, para garantizar validez independiente de la base de datos[cite: 1, 2, 3, 4].
* **6.1** Al aprobarse la evaluación final, Express serializa los datos canónicos del diploma (Folio, Estudiante, Curso, Institución, Registro Oficial, Calificación, Fecha ISO), calcula su `hash_sha256` y lo ancla en una transacción de **Ethereum Sepolia** (`blockchain_tx_id`)[cite: 2, 3].
  * **6.1.1 Restricción de resiliencia:** Si el nodo RPC público de Sepolia no responde en 5 segundos o carece de fondos de prueba, el servicio genera un anclaje determinístico firmado con llave privada institucional (`firma_digital` ECDSA/HMAC) para evitar fallos en tiempo real.
* **6.2** El código QR del certificado contiene un JSON autocontenido (`folio`, `estudiante`, `curso`, `institucion`, `hash_sha256`, `tx_id`, `firma_digital`)[cite: 2, 4].
* **6.3 Contrato de Verificación Autónoma:** La pantalla pública **"Verificar Certificado"** valida la firma criptográfica y/o consulta el `tx_id` directamente contra un RPC público de Ethereum Sepolia sin realizar peticiones a la base de datos PostgreSQL[cite: 3, 4].
* **6.4 Criterio de éxito:** El usuario descarga el certificado en PDF con su QR y la verificación pública confirma autenticidad incluso sin sesión activa[cite: 3, 4].

### 7. Analíticas de Aprendizaje
Usar **Gráficas Nativas (`fl_chart`)**, implementado sobre métricas consolidadas en Express, para visualizar el rendimiento académico[cite: 1].
* **7.1** Se usa `fl_chart` para renderizar un gráfico circular de progreso global y un gráfico de barras con las calificaciones por módulo[cite: 1].
  * **7.1.1 Restricción de rendimiento:** Los cálculos de promedios y porcentajes se ejecutan en el backend; Flutter únicamente renderiza los datos recibidos[cite: 5].
* **7.2 Contrato de Interfaz:** `GET /api/v1/analiticas` retorna `{ "ok": true, "datos": { "progreso_promedio": number, "cursos_completados": int, "horas_acreditadas": int, "rendimiento_modulos": [{ "modulo": string, "puntaje": number }] } }`[cite: 5].
* **7.3 Criterio de éxito:** Las gráficas se actualizan dinámicamente tras completar cualquier evaluación.

### 8. Difusión Social de Logros
Usar **Native Share Sheet (`share_plus`)**, implementado en `certificate_detail_screen.dart`, para compartir logros en redes sociales[cite: 1].
* **8.1** Se usa `share_plus` para invocar el menú nativo de Android adjuntando el archivo PDF del certificado generado localmente junto con el texto de logro y el hash de verificación[cite: 1].
  * **8.1.1 Restricción de dependencias:** No se integran SDKs propietarios de redes sociales.
* **8.2 Criterio de éxito:** Al pulsar "Compartir en Redes", Android despliega las apps instaladas (WhatsApp, LinkedIn, X, etc.) con el PDF adjunto[cite: 1].

---

## 2. Modelo de Datos Compactado (9 Entidades en PostgreSQL)

| # | Tabla Sequelize | Atributos Principales | Relaciones (FK) |
| :--- | :--- | :--- | :--- |
| **1** | `usuarios` | `id`, `nombre`, `email` (unique), `hash_contrasena`, `pais_codigo` (`MX`/`US`/`BR`), `idioma_preferido` (`es`/`en`/`pt`), `es_demo` (bool) | — |
| **2** | `instituciones` | `id`, `nombre`, `pais_codigo`, `pais_nombre`, `registro_oficial` (ej. RVOE), `acuerdo_tipo`, `sitio_web` | — |
| **3** | `cursos` | `id`, `codigo`, `titulo`, `descripcion`, `nivel`, `duracion_horas`, `precio_usd`, `traducciones` (`JSONB`: `{en:{...}, pt:{...}}`), `institucion_id` | `institucion_id` → `instituciones.id` |
| **4** | `modulos` | `id`, `curso_id`, `orden` (1..5), `titulo`, `asset_html` (ej. `modulo_1.html`), `traducciones` (`JSONB`) | `curso_id` → `cursos.id` |
| **5** | `evaluaciones` | `id`, `curso_id`, `modulo_id` (`NULL` si es Evaluación Final), `titulo`, `puntaje_minimo` (70), `preguntas_json` (`JSONB`), `traducciones` (`JSONB`) | `curso_id` → `cursos.id`<br>`modulo_id` → `modulos.id` |
| **6** | `inscripciones` | `id`, `usuario_id`, `curso_id`, `estado` (`Pendiente`/`Activo`/`Completado`), `progreso_porcentaje` (0..100), `calificacion_final`, `fecha_completado` | `usuario_id` → `usuarios.id`<br>`curso_id` → `cursos.id` |
| **7** | `entregas_evaluacion` | `id`, `inscripcion_id`, `evaluacion_id`, `puntaje_obtenido`, `aprobado` (bool), `fecha_entrega` | `inscripcion_id` → `inscripciones.id`<br>`evaluacion_id` → `evaluaciones.id` |
| **8** | `transacciones_pago` | `id`, `inscripcion_id`, `gateway` (`Stripe`/`PayPal`/`SPEI`/`PIX`), `metodo_pago`, `monto`, `moneda`, `ultimos_digitos`, `id_transaccion_gateway`, `estado`, `pci_compliant` (true) | `inscripcion_id` → `inscripciones.id` |
| **9** | `certificados` | `id`, `inscripcion_id` (unique), `numero_certificado`, `hash_sha256`, `blockchain_tx_id`, `blockchain_red` (`Sepolia`), `firma_digital`, `fecha_emision` | `inscripcion_id` → `inscripciones.id` |

---

## 3. Contratos de Interfaz REST API (`/api/v1`)

Todos los endpoints siguen las convenciones de `udg_backend`: middlewares globales `cors()` y `express.json()`, rutas modulares y respuesta uniforme `{ ok, mensaje, datos }`[cite: 5].

| Método | Endpoint | Auth | Payload / Query | Respuesta (`datos`) |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/auth/login` | Pública | `{ email, password }` | `{ token, usuario }` |
| `POST` | `/api/v1/auth/register` | Pública | `{ nombre, email, password, pais_codigo, idioma_preferido }` | `{ token, usuario }` |
| `POST` | `/api/v1/auth/demo` | Pública | — | `{ token, usuario }` (Cuenta pre-poblada) |
| `GET` | `/api/v1/cursos` | JWT | `?lang=es&pais=MX` | Lista de `Curso` con `Institucion` y estado de inscripción |
| `GET` | `/api/v1/cursos/:id` | JWT | `?lang=es` | Detalle de `Curso`, `Institucion`, `Modulos` y `Evaluaciones` |
| `POST` | `/api/v1/pagos/procesar` | JWT | `{ curso_id, gateway, metodo_pago, moneda }` | `{ transaccion, inscripcion }` (`estado: 'Activo'`) |
| `GET` | `/api/v1/inscripciones/mias` | JWT | `?lang=es` | Cursos inscritos con `progreso_porcentaje` y `certificado` |
| `POST` | `/api/v1/evaluaciones/:id/intento` | JWT | `{ inscripcion_id, respuestas: [int] }` | `{ puntaje, aprobado, progreso_porcentaje, certificado? }` |
| `GET` | `/api/v1/analiticas` | JWT | — | `{ progreso_promedio, cursos_completados, horas_acreditadas, rendimiento_modulos }` |
| `GET` | `/api/v1/certificados/:id` | JWT | — | Detalle completo del `Certificado` + datos institucionales |

---

## 4. Arquitectura de Pantallas y Flujos en Flutter (`cursos_app`)

### Mapa de Pantallas (10 Vistas Totales)
1. **`login_screen.dart` (Acceso):** Formulario Email/Password, botón destacado **"Acceso Rápido (Cuenta Evaluador)"**, selector de idioma (`ES | EN | PT`) y botón secundario **"Verificar un Certificado (Público)"**.
2. **`verify_certificate_screen.dart` (Verificación Autónoma sin Login):** Permite escanear QR con cámara o pegar el JSON/Hash del certificado. Recalcula el SHA-256 y consulta el `tx_id` en el explorador/RPC de Sepolia sin llamar a la base de datos PostgreSQL[cite: 3, 4].
3. **`home_shell_screen.dart` (Contenedor Principal):** `BottomNavigationBar` con 4 pestañas (*Catálogo*, *Mis Cursos*, *Analíticas*, *Certificados*) y selector global de idioma en el `AppBar`[cite: 1].
4. **`catalog_screen.dart` (Tab 1 - Catálogo):** Lista de cursos con filtro por país/institución, conversión dinámica de moneda local y badge del acuerdo oficial (RVOE/Acreditación)[cite: 2, 4].
5. **`course_detail_screen.dart` (Detalle e Inscripción):** Muestra objetivos, temario modular de Mathlib4, datos legales de la institución avaladora y botón **"Inscribirse Ahora"** (o **"Continuar Curso"** si ya está inscrito)[cite: 2].
6. **`payment_screen.dart` (Pasarela Multi-Método):** Selector de método (*Tarjeta vía Stripe Test Mode*, *Transferencia SPEI/PIX*, *PayPal Simulado*), resumen en moneda local y confirmación de pago PCI-compliant[cite: 1, 2].
7. **`my_courses_screen.dart` (Tab 2 - Mis Cursos):** Tarjetas de cursos activos/completados con barra de progreso lineal.
8. **`course_roadmap_screen.dart` (Mapa del Curso):** Lista ordenada de los 5 módulos de Mathlib4 con desbloqueo secuencial, botones para abrir la lección HTML o presentar el quiz, y acceso a la **Evaluación Final**[cite: 2].
9. **`lesson_viewer_screen.dart` (Visor Interactivo HTML):** `WebViewWidget` que carga `assets/lessons/modulo_X.html` con KaTeX, sincroniza el idioma activo y escucha el `JavascriptChannel` (`FlutterBridge`) para marcar la lección vista y abrir el quiz[cite: 5].
10. **`quiz_screen.dart` (Evaluación Autocalificable):** Renderiza las preguntas de opción múltiple del módulo o evaluación final. Si aprueba la evaluación final, muestra animación de emisión en Blockchain y navega directo a `certificate_detail_screen.dart`.
11. **`analytics_screen.dart` (Tab 3 - Analíticas):** Dashboard con `fl_chart` (gráfica circular de avance global + barras de calificación por módulo)[cite: 1].
12. **`certificates_list_screen.dart` & `certificate_detail_screen.dart` (Tab 4 - Logros y Diploma):** Lista de diplomas obtenidos y vista oficial con QR, Hash SHA-256, enlace a Sepolia Etherscan, descarga en PDF y botón **"Compartir Logro" (`share_plus`)**[cite: 1, 2, 4].

---

## 5. Estructura de Carpetas del Repositorio (`udg_backend`)

```text
udg_backend/
├── .gitignore                   # Ignora node_modules/, .env, content_pipeline/data/, *.apk
├── SPEC.md                      # Este documento de especificación técnica
├── content_pipeline/            # Scripts Python aislados para extracción Mathlib4
│   ├── build_course.py          # Extracción y ordenamiento topológico (Kahn)
│   └── generate_assets.py       # Genera modulos_curso.json y HTMLs interactivos
├── backend/                     # API REST Node.js + Express + Sequelize
│   ├── package.json
│   └── src/
│       ├── index.js             # App Express, cors(), express.json() y arranque Sequelize
│       ├── config/
│       │   └── database.js      # Conexión PostgreSQL (DATABASE_URL)
│       ├── models/              # 9 modelos Sequelize y asociaciones
│       ├── seeders/
│       │   ├── data/
│       │   │   └── modulos_curso.json
│       │   └── demo.seeder.js   # Poblado inicial idempotente (Usuario Demo, Cursos, Certificados)
│       ├── middlewares/
│       │   └── auth.middleware.js
│       ├── routes/              # auth, cursos, pagos, evaluaciones, analiticas, certificados
│       ├── controllers/         # Controladores con respuesta estándar { ok, mensaje, datos }
│       └── services/
│           └── blockchain.service.js
└── cursos_app/                  # Aplicación Móvil Flutter
    ├── pubspec.yaml
    ├── assets/
    │   └── lessons/             # modulo_1.html ... modulo_5.html (KaTeX + FlutterBridge)
    └── lib/
        ├── main.dart
        ├── config/
        │   └── api_config.dart  # URL base de producción en la nube
        ├── l10n/                # app_es.arb, app_en.arb, app_pt.arb
        ├── providers/           # AuthProvider, LocaleProvider, CourseProvider
        ├── models/              # Clases inmutables con factory fromJson() seguro y toJson()
        ├── services/            # ApiService, AuthService, BlockchainVerifierService, PdfService
        └── screens/             # Las 12 pantallas definidas en la Sección 4
```[cite: 5]