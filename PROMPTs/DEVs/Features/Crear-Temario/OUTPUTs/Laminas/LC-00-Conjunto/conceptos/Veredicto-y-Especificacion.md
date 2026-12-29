Método: veredicto del jurado (carta 040, §3.2) · 2026-12-08 · jurado
Insumos: Conceptos A, B y C; `insumos/` («inv.»); el mapa-simple; fila AJ-7 de `Bitacoras/Revision-PO-2026-12-08.md`; `Knowledge-AI-Layer-Chat-Console-Interface` §2.1, §3.3, 3.7; `Bitacoras/Nucleos/`.

# Veredicto y especificación de LC-00

## 1. Puntajes

| Criterio | A · Mapa de rutas | B · La obra | C · El descenso |
| --- | --- | --- | --- |
| 1. Cobertura | 5 | 5 | 5 |
| 2. En 30 s | 4: ciudades y líneas | 3: 13 zonas | 4: pide aviso de lectura |
| 3. Legible | 4: 11 pt en A2 | 3: denso | 3: 9 pt |
| 4. Método del mapa-simple | 3: descenso chico | 4: preguntas literales | 5: es su forma |
| 5. Artístico | 5: idioma vial | 4: recargado | 3: diagrama |
| 6. SVG desde código | 4 | 3: grúas, camioneta | 4 |
| 7. Nada privado | 5 | 5 | 5 |
| **Total** | **30** | **27** | **29** |

R2: una lámina atiborrada pasa el 1; el 2 y el 3 se juzgan en el PNG.

## 2. Elección e injertos

**Se elige A** (lectura rápida, valor artístico); su criterio 4 lo cubren los injertos.

- **De C, el descenso propio (Z4):** mapa-simple (guía 3) y spec (guía 5), pregunta a la izquierda, artefacto en el eje, vuelta «se realimenta»; U-N8.0 las une.
- **De B, las preguntas literales:** mapa-simple (imagen) y N8 P3–P12 con sus artefactos; los carteles de ciudad, de los núcleos. Se descartan las redactadas por A, salvo «Estoy acá → ¿qué aplico?» (inv. §6) y la de la guía 2 (inv. §2).
- **De C y B, la viñeta AJ-7 completa,** pedido de quien pidió («incluir la experiencia de integración conversacional en el diseño de interfaz»). La fila AJ-7 da como fuente `AI-Layer-Chat-Console-Interface`: **entran con rótulo** sus seis piezas (§2.1), tres superficies (§3.3) y la regla 3.7 (decisión que los conceptos dejaron al jurado). Sin nombrar el producto de origen; el `LEEME.md` lo anota como apartamiento.
- **De C, contraste WCAG medido** por el verificador; **de B, patrón además de color** y etapas **sin avance**.

**Se rechazan:** los caminos de servicio de A (cruzarían ciudades), el camino vecinal de G7 y E y PdC por nivel de C (el inventario no lo da).

## 3. Especificación

### 3.1 Lienzo, letra y medidas

A2 apaisado, **7016 × 4961 px** (300 ppp), margen 120 px, fondo `#FAF7F0`. PNG de impresión de 7016 px; pantalla de 2400 px. 1 pt = 4,17 px. DejaVu Sans (Book y Bold); DejaVu Sans Condensed para el detalle denso; DejaVu Sans Mono sólo en nombres de código (`Ejemplos.sln`, `spec.md`…).

Niveles: **T0** 48 pt Bold (título) · **T1** 20 pt Bold (zonas) · **T2** 16 pt Bold (guías) · **T3** 14 pt Bold (carteles, barrios) · **T4** 12 pt (descenso, E, I, PdC) · **T5** 11 pt = 46 px, **mínimo absoluto**.

Ancho de carácter del verificador [SIN MEDIR; se confirma en el PNG]: Book 0,60 em, Bold 0,66, Condensed 0,54, Mono 0,602; interlínea 1,2 em; relleno 20 px. **Ajuste permitido:** rectángulos ±10 % y Condensed; nunca bajo T5 ni otro orden de zonas; lo que no entre, al `LEEME.md`.

### 3.2 Paleta

- Tinta `#1F2328`; secundario `#3B4150`. Ciudad: `#EDEBE6`, borde `#3A3A3A` 6 px, radio 40. Barrio: blanco, borde `#BDB8AE` 3 px. Insignia de guía: círculo de 160 px de tinta, número blanco 40 pt Bold.
- Cartel de pregunta: `#2D6A4F`, texto blanco, poste de 20 px. Etiqueta 2.1: `#FFF4C7`, borde `#C99700` 4 px, rombo de 70 px `#F2C230` con «2.1» T5 Bold.
- RL-1 `#B03A2E` continuo; RL-2 `#E3A33B` a trazos; RL-3 `#2F6DB5` trazo y punto; 18 px.
- Parador e insignia de servicio (90 × 70, «N6»/«N9»): `#1D3F6E`, texto blanco.
- IA y consola: borde `#009E73` 8 px, relleno `#E6F5EF`. «Mismo ejemplo»: doble línea `#009E73` 5 px.
- Carril B: franja izquierda de 24 px `#8A5A12` rayada; carril C: `#0072B2` punteada.
- En obra (G7): contorno de tinta a trazos y cabecera con franjas `#F2C230`/tinta a 45°; texto en placa blanca, nunca sobre franjas.
- Tramo: asfalto `#3A3A3A`, eje blanco a trazos. Señal E: círculo blanco, borde `#9C3D26` 6 px. Peaje: casilla `#EDEBE6`, barrera rayada `#B03A2E`. Mojón: blanco, tapa semicircular. Puente: arco `#3B4150` 8 px.

### 3.3 Zonas

Rectángulos (x0,y0 – x1,y1) en px.

Z0 Título 120,120 – 4520,700 · Z1 Construcción 4600,120 – 6896,700 · Z2 La red 120,740 – 4520,3460 · Z3 El tramo 120,3500 – 4520,4841 · Z4 El método 4600,740 – 6896,2960 · Z5 Corte de la calzada 4600,3000 – 6896,3980 · Z6 Leyenda y rótulo 4600,4020 – 6896,4841.

**Subzonas de Z2** (pasillos para líneas: x 680–780, 2180–2260, 3340–3420): RUT 140,800 – 680,1280 · ENT 140,1320 – 680,2060 · INF 140,2200 – 580,2700 · G1 780,800 – 2180,2540 · PAN 780,2580 – 2180,3440 · G2 2260,800 – 3340,1380 · G4 2260,1440 – 3340,2440 · G6 2260,2500 – 3340,3440 · G3 3420,800 – 4500,1360 · N6 3420,1400 – 3940,1760 · N9 3980,1400 – 4500,1760 · G5 3420,1800 – 4500,2320 · ID2 3420,2360 – 4500,2500 · G7 3420,2540 – 4500,3440.

**Jerarquía:** 1.º insignias, líneas y título; 2.º carteles, panel con consola y tramo; 3.º barrios, etiquetas 2.1, corte, descenso y leyenda.

### 3.4 Z0 y Z1

**Z0:** T1 «Guías de estudio · Activos viales»; T0 «El mapa de las guías»; T2 Book «Material teórico y práctico para desarrolladores que recién empiezan, sobre un caso de estudio vial»; placas T3 con la letra en círculo: «A · Arquitectura .NET Clean», «B · Desarrollo tradicional», «C · Desarrollo con SDD asistido por IA»; T4: «7 guías · 2 complementos · 76 unidades en el temario 2.0 · la guía 7 se suma en la 2.1».

**Z1, fila 1,** T3 «Cómo se construye»: siete tramos sin avance, T5: «0 · Trazado y láminas», «1 · Piloto», «2 · Escritura», «3 · Revisión por capítulo», «4 · Integración del caso», «5 · Piezas transversales», «6 · Cohesión final».
**Fila 2,** T3 «Las piezas del repo»; la 2.ª pestaña, doble: «Marco de referencia», «Mapa conceptual: estoy acá → qué aplico · preguntas de consulta · mapa-simple · mapa en dos niveles», «Métodos y marcos», «Guías», «Ejemplos», «Integración», «Anexos».

### 3.5 Z2, la red

Ciudad: insignia, nombre T2, línea T5, cartel y temas T5 Condensed.

| Id | Nombre · línea T5 | Cartel (fuente) | Temas y etiquetas 2.1 |
| --- | --- | --- | --- |
| G1 | «Arquitectura .NET Clean» · «31 unidades · foco A» | «¿Hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base?» (N1) | Franja «Puerta U-N1.9 · del esquema vista, servicio y DAL a Clean (comparativo)». Barrios: filas 1300–1990 y 2010–2520. **N1 · Clean y dependencias:** «Regla de dependencia y Clean», «Inversión e inyección», «Domain: lo que es verdad del tramo», «Application: caso de uso y prueba», «Escalera, ADR y dependencias». **N2 · Persistencia y esquema versionado:** «PostgreSQL con PostGIS desde .NET», «Evolución versionada del esquema»; «AJ-1 · EF Core: DbContext, cambios, relaciones y consulta · migraciones, CLI y scaffold · contraste con DAO y transacción propagada · anexo de mapeos (1:1, 1:N, N:N)»; «AJ-3 · Herencia en el mapeo: TPH, TPT y TPC». **N3 · Web API, identidad y autorización:** «La API como adaptador de entrada», «El contrato: OpenAPI», «Autenticación y autorización por niveles», «Secretos y configuración». **N4 · Interfaz Blazor y flujo de usuario:** «Página Interactive Server», «Formularios, validación y ABM», «Interop con JavaScript», «Captura sin conexión»; «AJ-6 · Sistema de diseño V2 del panel · proyectos no .NET por bundle JS (Leaflet) ↓ ver el panel». Insignia N6 |
| G2 | «Pruebas: unitarias, de integración y E2E» · «8 unidades» | «¿Qué prueba lleva cada capa?» (inv. §2) | «Unitarias y dobles», «Integración en proceso de la API», «Integración contra PostGIS real», «E2E y componentes», «Del criterio al caso», «Prueba en CI y como verificación de la spec». Insignia N6 |
| G4 | «Agentes, orquestación, skills y memoria» · «6 unidades» | «¿El agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto?» (N11) | «Modelo, contexto y herramienta», «Agente, subagente y orquestación», «Skills y memoria». Dos placas: «Construir con código: LangChain · OpenAI Agents SDK · Semantic Kernel → Microsoft Agent Framework» y «Organizar agentes de desarrollo: BMAD Method · Agent OS · Agent Skills». Monumento: «Ejemplo común: el asistente de inspección de tramos» |
| G6 | «Capa de IA y aplicaciones conversacionales» · «8 unidades» | «¿Hace falta un modelo, y dónde vive la capa de IA?» (U-N12.1) | Borde IA. «Diseño conversacional: frontera, vocabulario y forma», «¿Qué sabe el modelo? La escalera de conocimiento», «¿Qué puede hacer el modelo? Herramientas y aprobación», «Probar y medir», «Integración: el asistente de inspección en la aplicación vial». Placa: «AJ-4 · IA en un servidor Ollama local o en la nube». «AJ-7 · El asistente conversacional dentro del panel, como diseño de interfaz ← ver el panel» |
| G3 | «Desarrollo tradicional» · «7 unidades · foco B · Scrum» | «¿Qué problema queremos resolver?» (mapa-simple) | Carril B. «Del problema al Product Goal», «Épicas e historias», «De la historia a la tarea», «Backlog e incrementos», «El Sprint», «Hitos, dependencias y riesgos». Insignias N6 y N9 |
| G5 | «Desarrollo con SDD» · «5 unidades · foco C» | «¿Qué debe hacer el sistema, y por qué, sin decir cómo?» (N8, P5) | Carril C. «U-N8.0 · el mapa en dos niveles», «Qué es SDD», «Constitución y especificación», «Del plan al código sobre Clean», «Verificar contra la spec», «Parte 1: diseño · parte 2: pruebas». Insignias N6 y N9 |
| G7 | «Aplicaciones móviles con UICascaron» · «unidades por definir» | «¿Cómo se registra un hallazgo sin señal y sin detenerse?» (N4, U-N4.8) | En obra. «AJ-2 · entra en la versión 2.1». «MAUI + Blazor WebAssembly en HybridWebView», «OTA firmada», «Trabajo sin red y outbox», «Cámara, audio y GPS», «Ejemplo integrador: RelevamientoVial». Pie T5: «Escenario E5 · PdC-8 · fuera de las rutas RL-1 a RL-3» |
| N6 | «Complemento · Entorno, contenedores, Git y CI» | — | «Git · contenedores · Compose desde cero · CI» · «Lo usan las guías 1, 2, 3 y 5» |
| N9 | «Complemento · Mapas y GIS» | — | «QGIS · PostGIS · Leaflet · el tramo en el mapa» · «Lo usan las guías 3 y 5 · ID-3» |
| ID2 | placa con arco: «ID-2 · el caso completo por las dos líneas, B y C · Comparacion.md · PdC-6» | — | — |

**RUT:** T3 «Rutas de lectura»; renglones T5 con muestra de línea: «RL-1 · el novato: entra por el caso; 1, 2 y 3, después 4 y 5», «RL-2 · de tradicional a SDD: 1, 2, 4 y 5», «RL-3 · quien integra IA: 1, 2, 4 y 6».
**ENT:** cartel verde T3, «Estoy acá → ¿qué aplico?»; T5 «La entrada del mapa conceptual».
**INF:** círculo «i» y T5 «RL-5 · quien consulta un tema: por pregunta, a la sección dueña».

**PAN (AJ-6 + AJ-7),** foco del pedido, con borde IA a 1,5×.
- T3 «El panel V2 y su asistente conversacional · AJ-6 (guía 1) + AJ-7 (guía 6)». Cartel T4: «¿Qué va a preguntar, con qué palabras, y qué queda afuera?» (N12).
- Marco del panel en 800,2770 – 2160,3300: menú lateral de 220 px «Menú lateral»; barra superior «Barra superior · filtros · orden»; grilla de seis filas «Grilla de tramos · ABM · paginado»; placa chica con alfiler «bundle JS: mapa Leaflet»; **consola acoplada a la derecha** (600 px), seis bloques T5 Bold: «Cabecera · Solo lectura», «Chip de contexto: Tramos», «Lista del diálogo» (dos burbujas sin texto), «Tarjeta de respuesta · rótulo de origen», «Sugerencias» (tres píldoras vacías), «Compositor · Enter envía».
- Pie en 800,3310 – 2160,3430: tres miniaturas, «Una conversación, tres superficies: lateral · hoja inferior · pantalla completa» y, en T5 Bold, «Lo irreversible no se confirma en la consola».

### 3.6 Z3, el tramo

- Origen de RL-1: nodo rojo de 60 px en (640,3540), con T5 «RL-1 entra por el caso».
- Cabecera en 720,3520 – 4480,3660: T1 «El caso de estudio» y, en T3 Book: «Un organismo vial que "tiene que conocer el estado de sus caminos y puentes para planificar su mantenimiento"».
- ID-1: arco en 760,3670 – 3240,3770, T4 «ID-1 · el compromiso desde cero, por incrementos». Mojones en 760,3780 – 3240,3940: ocho de 140 px, paso 310, «I0»…«I7» T4 Bold. ID-3: puente en 3320,3700 – 3700,3940, «ID-3 · el tramo en el mapa». Calzada: 160,3960 – 3700,4060.
- Señales en 160,4080 – 3700,4440 (siete de 505 px; código T4 Bold, texto T5): «E1 · Alta de un tramo con superficie y consulta», «E2 · Alta de un activo (bacheo) con catálogo», «E3 · Edición de geometría desde QGIS», «E4 · Demostración en otra computadora, desde cero», «E5 · Relevamiento sin señal», «E6 · Revisión en oficina», «E7 · Del problema a las tareas del equipo».
- Peajes en 160,4460 – 3700,4820 (ocho de 442): «PdC-1 · Desde cero», «PdC-2 · El panel pasa por la API», «PdC-3 · Autor sin suplantación», «PdC-4 · Dirección de dependencias», «PdC-5 · Tramo en el mapa», «PdC-6 · Dos métodos», «PdC-7 · CI condicionada», «PdC-8 · Captura sin conexión».
- Obrador en 3780,3680 – 4480,4820: T3 «Material práctico»; «Unos 170 ejemplos puntuales», «80 se construyen, uno por carpeta, en Ejemplos.sln», «Las integraciones demostrativas», «Las plantillas de cada guía».

### 3.7 Z4, el método (injertos de C y B)

Cabecera en 4620,760 – 6876,1000: rotonda de 140 px; T1 «El método: cada concepto es una pregunta»; T5 «La respuesta deja el artefacto que lleva a la pregunta siguiente · N10 no es una guía: es el método con que se escriben todas».

**Columna B** en 4620,1020 – 5720,2860, cabecera T3 franja B: «Guía 3 · el mapa-simple». Ocho pasos de 220 px: pregunta T4 en 700 px; artefacto en pastilla de tinta (T5 Bold blanco, 340 px) sobre el eje, con flechas.

| # | Pregunta | Artefacto |
| --- | --- | --- |
| 1 | ¿Qué problema queremos resolver? | Problema / Necesidad |
| 2 | ¿Qué producto imaginamos para resolverlo? | Visión del negocio |
| 3 | ¿Cuál es el gran objetivo del producto en esta etapa? | Product Goal |
| 4 | ¿Qué grandes capacidades necesita el producto? | Épicas |
| 5 | ¿Qué puede hacer un usuario concreto? | Historias de usuario |
| 6 | ¿Qué trabajo de implementación hace falta? | Tareas técnicas |
| 7 | ¿Qué trabajo conocido existe para hacer evolucionar el producto? | Product Backlog |
| 8 | ¿Qué subconjunto de ese trabajo vamos a completar ahora? | Sprint Backlog |

Vuelta de 8 a 7 por x 5720–5780, 6 px: «se realimenta».

**Columna C** en 5780,1020 – 6876,2860, franja C: «Guía 5 · la spec (SDD)»; seis pasos de 293 px (pregunta 680 px, pastilla 370).

| # | Pregunta (N8) | Artefacto |
| --- | --- | --- |
| 1 | ¿Qué reglas del proyecto tiene que respetar el asistente en toda sesión, sin que se las repitan? | Constitución |
| 2 | ¿Qué debe hacer el sistema, y por qué, sin decir cómo? | Especificación · spec.md |
| 3 | ¿Cómo se aborda esta spec con nuestro stack y nuestras capas? | Plan · plan.md |
| 4 | ¿En qué orden se construye, y qué criterio cierra cada paso? | Tareas · tasks.md |
| 5 | ¿Cómo sé que lo que produjo el asistente hace lo que la spec pide? | Verificación de conformidad |
| 6 | ¿Qué pasa con la spec cuando el código descubre un caso que nadie previó? | Spec actualizada |

Vuelta de 6 a 2: «deriva: vuelve a la spec». Franja en 4620,2870 – 6876,2940, T5 Bold: «U-N8.0 une los dos descensos: el mapa en dos niveles».

### 3.8 Z5, el corte de la calzada

T1 «El stack, en corte». Señal con borde IA: «IA: Microsoft.Extensions.AI · modelos locales (Ollama) o en la nube». Centro (x 4900–6596), capas de 110 px: «Blazor Interactive Server para el panel» (`#3A3A3A`, texto blanco), «Web API REST con OpenAPI» (`#5F5F5F`, blanco), «EF Core · PostgreSQL con PostGIS» (`#A8A39A`, tinta), «.NET 10 y C#» (`#D9D3C7`, tinta). Banquinas de 260 px: izquierda «Contenedores: Docker Engine y Compose · Git y CI»; derecha «QGIS · Leaflet con OpenStreetMap». Calzada auxiliar a trazos: «Móvil (guía 7): MAUI y Blazor WebAssembly». Pie T5: «Lo fija el Plan de Trabajo y las guías lo usan».

### 3.9 Conexiones

Octilineales; puerto: círculo blanco de 36 px con borde de tinta; paralelas a 28 px.

- C1 origen Z3 → ENT: x 640, y 3540 → 2060 (RL-1). C2 ENT → G1: y 1700, x 680 → 780 (RL-1).
- C3 G1 → G2: y 1100 / 1128 / 1156, x 2180 → 2260 (RL-1 / 2 / 3). C4 G2 → G3: y 1100, x 3340 → 3420 (RL-1).
- C5 G3 → G4: (3420,1250) → (3380,1250) → (3380,1800) → (3340,1800) (RL-1).
- C6 G2 → G4: x 2700 / 2728, y 1380 → 1440 (RL-2 / 3). C7 G4 → G5: y 2000 / 2028, x 3340 → 3420 (RL-1 / 2). C8 G4 → G6: x 2700, y 2440 → 2500 (RL-3).
- C9 monumento G4 → G6: x 3000, y 2440 → 2500; C10 G6 → consola: y 3000, x 2260 → 2180 (mismo ejemplo).
- C11 G3 y G5 → ID2: franjas B y C prolongadas por x 4480. C12 AJ-6 → PAN: x 1700, y 2520 → 2580 (flecha de tinta).

Placa de sigla RL (T5 Bold, fondo del color de la línea) en el primer y el último puerto. Ningún texto cruza una línea.

### 3.10 Leyenda y rótulo (Z6)

**Símbolos:** «RL-4 · la PPS: según su plan, con las marcas PPS (no se traza)»; «i · RL-5»; ciudad = guía; parador = complemento; insignia N6/N9 = lo usa; cartel verde = pregunta; etiqueta 2.1 = ajuste de la 2.1; franjas = en obra; mojón = incremento; señal = escenario; peaje = prueba de concepto; puente = integración demostrativa; doble línea verde = mismo ejemplo.

**Siglas** (dos columnas): AJ ajuste de la revisión · RL ruta de lectura · E escenario · I incremento · ID integración demostrativa · PdC prueba de concepto · N núcleo · U unidad · SDD desarrollo guiado por especificaciones · ADR registro de decisión de arquitectura · ABM alta, baja y modificación · DAL capa de acceso a datos · DAO objeto de acceso a datos · TPH, TPT, TPC tabla por jerarquía, por tipo y por tipo concreto · E2E de punta a punta · CI integración continua · CLI línea de comandos · OTA actualización por aire · GIS sistema de información geográfica · PPS práctica profesional supervisada · API interfaz de programación.

**Rótulo** en 4600,4721 – 6896,4841, T5: «LC-00 · Lámina del conjunto · 2026-12-08 · borrador para la revisión de quien pidió · A2 apaisado · generada desde LC-00.def.json».

### 3.11 Para el verificador

Además de los cuatro de la carta: contraste WCAG ≥ 4,5:1, ningún texto bajo 46 px y ninguna línea sobre un texto. Cada id de §3.4–§3.10 (también los 6 marcos y las 6 piezas de la consola) debe estar en la definición. AJ-5 no está en el inventario y no se dibuja.
