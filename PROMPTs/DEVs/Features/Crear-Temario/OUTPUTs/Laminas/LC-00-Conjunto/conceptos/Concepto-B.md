# Concepto B · La obra

Concepto §3.1, ángulo B, 2026-12-08. Fuentes: `insumos/` («inv.»), LD-01 y las preguntas de `Bitacoras/Nucleos/`.

## 1. La metáfora

**Un edificio en corte que dos equipos levantan sobre el terreno del caso.**
- **El edificio es la arquitectura Clean (foco A, guía 1),** con las capas como pisos. Las cargas bajan a los cimientos, así que la regla de dependencia se ve como estructura.
- **Dos grúas levantan el mismo edificio:** la izquierda es el equipo tradicional (foco B, guía 3) y la derecha, el de SDD (foco C, guía 5). Entre los ganchos cuelga la placa de ID-2 y PdC-6 (`Comparacion.md`).
- **El mástil de cada grúa es su escalera de preguntas;** el de B baja el mapa-simple, con la vuelta «se realimenta».
- **Las instalaciones** son la IA (guía 6, que sale del taller de agentes de la guía 4) y la unidad móvil de campo (guía 7). **El andamio** son las pruebas (guía 2): un nivel por piso.

**Por qué representa el conjunto:**
- los tres focos son las tres siluetas;
- cada pieza tiene papel físico: contenedores (Docker), libro de obra (Git), portón (CI), topógrafo (GIS);
- el método N10 es la forma de la obra: cada piso y cada peldaño llevan su pregunta, y la respuesta sostiene el nivel siguiente.

**AJ-7 tiene lugar propio:** en el piso de la interfaz, el panel V2 (AJ-6) a la izquierda y la consola conversacional dentro del mismo panel a la derecha, encendida por el montante de IA. Sin nombrar el producto de origen.

## 2. La composición

**Formato:** A2 apaisado, 594 × 420 mm: el corte con dos grúas y el frente del camino piden ancho. Impresión a 300 ppp: 7016 × 4961 px. Pantalla: 2.400 px.

**Grilla:** 12 columnas × 10 filas, con celdas de 49,5 × 42 mm. Las filas 1 a 7 son el dibujo y las 8 a 10, el tablero de fichas.

| Zona | Columnas y filas | Contenido |
| --- | --- | --- |
| Z0 Título | c1–8 · f1 | título y las insignias de foco A, B y C |
| Z1 Cartel de obra | c9–12 · f1 | qué es el conjunto, el método N10 y las cuentas: 7 guías, 2 complementos, 76 unidades |
| Z2 Equipo B | c1–3 · f2–5 | grúa y mástil de 8 peldaños |
| Z3 Equipo C | c10–12 · f2–5 | grúa y mástil de 6 peldaños |
| Z4 Azotea | c4–9 · f2 | plano viejo (U-N1.9), placa ID-2 y sala de máquinas de IA |
| Z5 Edificio | c4–9 · f3–6 | f3 interfaz; f4 persistencia y Web API; f5 Application; f6 Domain, en la platea |
| Z5a Andamio · Z5b Montante | bordes de c4 y c9 · f2–6 | guías 2 y 6 |
| Z6 Obrador · Z7 Taller | c1–3 · c10–12, f6 | N6 · guía 4 y Ollama local |
| Z8 Frente: el caso | c1–12 · f7 | camino y puente, E1 a E7, topógrafo (N9) y camioneta (guía 7) |
| Z9 Recorridos | c1–4 · f8–9 | RL-1 a RL-5 |
| Z10 Plan de obra | c5–8 · f8–9 | etapas, I0 a I7, PdC |
| Z11 Materiales y legajo | c9–12 · f8–9 | el stack y las piezas del repo |
| Z12 Leyenda · Z13 Rótulo | c1–8 · c9–12, f10 | rótulo: 2026-12-08, «borrador para la revisión de quien pidió» |

**Jerarquía:**
1. Las tres siluetas, con la placa ID-2, en trazo grueso. Las insignias G1–G7, N6 y N9 van en círculos de 18 mm.
2. Los pisos con su pregunta, los cables de IA, la consola encendida, la camioneta y el andamio.
3. Los temas, los sellos PdC, los mojones, las fichas y la leyenda.

## 3. La ubicación del inventario

Los temas son títulos de `inventario-unidades.md`, recortados y sin texto nuevo.

| Elemento | Zona | Cómo se muestra |
| --- | --- | --- |
| Guía 1, Clean (31 unidades) | Z5 | el edificio con G1. Platea: «Domain: lo que es verdad del tramo». Estructura: regla de dependencia, inversión e inyección, estructura física. «Escalera, ADR y dependencias» se dibuja como la escalera |
| U-N1.9, comparativo | Z4 | plano viejo en gris: la casa vista, servicio y DAL, con la flecha «→ Clean» |
| N2 + AJ-1 + AJ-3 | Z5, f4, a la izquierda | EF Core (`DbContext`, seguimiento de cambios, relaciones, consulta); migraciones, CLI y *scaffold*; PostGIS. AJ-3: tres estanterías, TPH, TPT y TPC. AJ-1: «contraste: DAO y transacción propagada» y la ficha «anexo de mapeos 1:1 · 1:N · N:N» |
| N3, Web API | Z5, f4, a la derecha | puerta de entrada: OpenAPI, autenticación, autorización por niveles, secretos |
| N4 + AJ-6 | Z5, f3, a la izquierda | panel V2 en miniatura: menú lateral, barra superior, botones, grilla con filtros, orden y paginado, ABM, asistente. Encastrado, el módulo «bundle JS (mapa Leaflet)». La captura sin conexión (U-N4.8) apunta a la camioneta |
| AJ-7, consola | Z5, f3, a la derecha | «Consola conversacional dentro del panel · guía 6 · diseño de interfaz», encendida por el montante; ver la nota |
| Guía 2, pruebas (8) | Z5a | andamio con G2: unitarias y dobles (f5–f6), integración en proceso y contra PostGIS real (f4), E2E (f3). Al pie: «Prueba en CI y como verificación de la spec» |
| Guía 3, tradicional (7) | Z2 | grúa B con G3 y Scrum: los 8 peldaños (§5) y la vuelta. Bandera: «Hitos, dependencias y riesgos por horas» |
| Guía 5, SDD (5) | Z3 | grúa C con G5. En la base, U-N8.0 «el mapa en dos niveles»; los 6 peldaños (§5); «parte 1: diseño · parte 2: pruebas» |
| Guía 4, agentes (6) | Z7 | taller con G4 y sus siete conceptos (modelo… memoria). Dos puertas (N11 P9). «Vive en mi aplicación»: LangChain, OpenAI Agents SDK, Semantic Kernel → Microsoft Agent Framework, con flecha al montante. «Trabaja sobre mi proyecto»: BMAD Method, Agent OS, Agent Skills, con flecha a la grúa C. En el banco: «asistente de inspección de tramos» |
| Guía 6, capa de IA (8) | Z4 y Z5b | sala de máquinas con G6 y `Microsoft.Extensions.AI`: diseño conversacional, escalera de conocimiento, probar y medir, asegurar. El montante baja a la consola y a Application («herramientas y aprobación»); U-N12.8 sube del taller |
| AJ-4 | Z7 y Z4 | dos acometidas al mismo tablero: «servidor Ollama local (lo monta cada pasante)» y la nube |
| Guía 7, móvil (AJ-2) | Z8, c10–12 | camioneta con G7 y antena tachada: MAUI + Blazor WebAssembly en `HybridWebView`, OTA firmada, outbox, cámara, audio y GPS, «RelevamientoVial». Punteado «outbox → API» hasta el ala de la API. «Unidades por definir» |
| N6 (6) | Z6 | contenedores (imágenes, volúmenes, Compose «desde cero»), libro de obra (Git, ramas cortas), portón (CI), entorno fijado. «Lo usan las guías 1, 2, 3 y 5» |
| N9 (5) | Z8, c1–4 | topógrafo sobre su plano: QGIS, PostGIS, Leaflet con OSM, el tramo en el mapa. «Lo usan las guías 3 y 5» |
| Método N10 | Z1 y todo el dibujo | «cada concepto es una pregunta; la respuesta deja el artefacto que lleva a la siguiente»; un «¿…?» por piso y por peldaño |
| El caso | Z8 | el camino con su puente y la frase literal del inv. §1 |
| E1 a E7 | Z8 | siete mojones con número y título corto |
| ID-1, ID-2, ID-3 | Z10, Z4, Z8 | regla de avance «I0→I7, el compromiso desde cero»; la placa; el plano del topógrafo |
| PdC-1 a PdC-8 | sellos en el dibujo y en Z10 | 1 obrador; 2 en la escalera panel→API; 3 puerta de la API; 4 flechas de carga; 5 topógrafo; 6 placa; 7 portón de CI; 8 camioneta |
| Material práctico | Z11 | acopio: «unos 170 ejemplos; 80 se construyen en `Ejemplos.sln`; integraciones; plantillas» |
| Stack · piezas del repo | Z11 | materiales: los 10 renglones del inv. §5 · legajo: 7 carpetas |
| RL-1 a RL-5 | Z9 | directorio de ascensor, una fila por ruta. |
| Etapas 0 a 6 | Z10 | franja de 7 tramos, sin avance |

**Nota AJ-7 (decide el jurado).** El inv. sólo dice «consola o asistente conversacional dentro del panel, como diseño de interfaz»; AJ-7 (`Revision-PO-2026-12-08.md` L29) da como fuente `AI-Layer-Chat-Console-Interface`. Propongo la versión ampliada [FUERA DEL INV.: fuente AJ-7]: la miniatura con las seis piezas de su §2.1 (cabecera, chip de contexto, diálogo, tarjeta de respuesta, sugerencias, compositor). La mínima es el panel rotulado.

## 4. El lenguaje gráfico

**Paleta.** Okabe e Ito y dos neutros. Fuerte en bordes y bandas, relleno al tinte 78 %, texto en tinta. L* medido con un guion (sRGB → CIE):

| Uso | Fuerte (L*) | Relleno (L*) | Tinta sobre relleno |
| --- | --- | --- | --- |
| tinta y estructura | #1F2328 (13,5) · #3B4150 (27,5) | #D4D5D8 (85,3) | 10,8:1 |
| C, SDD | #0072B2 (46,0) | #C7E0EE (87,8) | 11,5:1 |
| terreno | #7A5C36 (41,3) | #E2DBD3 (87,7) | 11,5:1 |
| IA | #009E73 (57,7) | #C7EAE0 (90,0) | 12,2:1 |
| móvil | #CC79A7 (61,0) | #F4E2EC (91,5) | 12,7:1 |
| B, tradicional | #E69F00 (70,6) | #FAEAC7 (93,1) | 13,3:1 |
| andamio | #F0E442 (89,1) | #FCF9D5 (97,3) | 14,8:1 |

Papel #FAF7F0: tinta sobre papel, 14,8:1.

**En gris quedan cerca** terreno y C (ΔL* 4,7) e IA y móvil (ΔL* 3,3). Por eso cada uno lleva un patrón: B rayado a 45°, C punteado, IA cable doble a trazos, móvil puntos y antena, andamio celosía, terreno estratos. Los rellenos (L* 85 a 97) no cargan significado.

**Letra:** DejaVu Sans.
- **Las fuentes.** Knight ADRC (https://knightadrc.wustl.edu/professionals-clinicians/poster-printing/fonts-posters/), literal: «8 points» a 0,35 m («typical reading distance for a book»), «16 points» a 0,7 m, «32 points» a 1,5 m. York (https://subjectguides.york.ac.uk/posters/text), para A0: «>72pt» títulos, «>30pt» cuerpo.
- **Los mínimos que propongo:** 11 pt para el tercer nivel (≈ 0,5 m); 16 pt para preguntas y peldaños; 32 pt para pisos y zonas; 72 pt para el título.
- **Falta medir.** 11 pt son 46 px a 7016 px. La interpolación es mía [SIN MEDIR en impresión]: la valida el compositor con un recorte.

**Íconos con trazados:** grúa (mástil en zigzag, pluma, contrapeso, gancho); edificio (losas y columnas); escalera (diagonal con peldaños); contenedor (rectángulo con nervaduras); portón (dos hojas y sello); camioneta (dos rectángulos y dos círculos); antena tachada; generador (caja y rayo); nube (tres arcos); teodolito (trípode); mojón (pentágono numerado); sello PdC (círculo doble); insignia (círculo de tinta con «G1»…«G7» en blanco). Las flechas de carga son triángulos hacia abajo.

**Trazos:** continuo grueso para la estructura, continuo fino para las relaciones, a trazos para la IA y punteado para la sincronización y las vueltas.

## 5. Las preguntas guía

Son literales de las fuentes, salvo la marcada.
- **Grúa B** (mapa-simple y N7): ¿Qué problema queremos resolver? · ¿Qué producto imaginamos para resolverlo? · ¿Cuál es el gran objetivo del producto en esta etapa? · ¿Qué grandes capacidades necesita el producto? · ¿Qué puede hacer un usuario concreto? · ¿Qué trabajo de implementación hace falta? · ¿Qué trabajo conocido existe para hacer evolucionar el producto? · ¿Qué subconjunto de ese trabajo vamos a completar ahora?
- **Grúa C** (N8: P3, P5, P7, P8, P10 y P12): ¿Qué reglas del proyecto tiene que respetar el asistente en toda sesión? · ¿Qué debe hacer el sistema, y por qué, sin decir cómo? · ¿Cómo se aborda esta spec con nuestro stack y nuestras capas? · ¿En qué orden se construye, y qué criterio cierra cada paso? · ¿Cómo sé que lo que produjo el asistente hace lo que la spec pide? · ¿Qué pasa con la spec cuando el código descubre un caso que nadie previó? (es la vuelta)
- **Pisos:**
  - Domain: ¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía?
  - Application: ¿Qué quiere hacer el usuario de carga?
  - Persistencia: ¿Dónde queda el tramo cuando se apaga el servidor?
  - API: ¿Cómo usa otro programa un caso de uso sin pasar por la pantalla?
  - Interfaz: ¿Qué ve la persona mientras espera, si no hay datos o si algo falla?
  - Consola: ¿Qué va a preguntar, con qué palabras, y qué queda afuera?
  - Sala de máquinas: ¿Dónde vive la llamada al modelo sin que el dominio dependa de él?
  - Estructura: ¿Hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base?
- **Andamio:** «¿Qué prueba lleva cada capa?» [ADAPTADA del inv. §2].
- **Taller:** ¿El agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto?
- **Obrador:** ¿Cómo levanto base, API y panel juntos con un solo comando en una computadora que nunca los tuvo?
- **Topógrafo:** ¿Necesito sólo mostrar dónde está algo, o también gestionarlo y analizarlo por su ubicación?
- **Camioneta:** ¿Cómo se registra un hallazgo sin señal y sin detenerse?

## 6. Boceto

```
 c1  c2  c3 |c4  c5  c6  c7  c8  c9 |c10 c11 c12
+-----------------------------------+------------+
| LC-00 · UNA OBRA   [A][B][C]      | CARTEL N10 | f1
|==pluma B==> [vista|DAL] [ID-2] [IA ☁]<==pluma C==| f2
|#¿Problema?# +---------------------+ ¦ ¿Reglas?  ·| f3
|#¿Visión?  # | INTERFAZ [V2][CONSOLA]¦ ¿Spec?    ·|
|#¿P.Goal?  # +----------+----------+ ¦ ¿Plan?    ·| f4
|#¿Épicas?  # |PERSIST.  | WEB API  | ¦ ¿Tareas?  ·|
|#¿Historia?# +---------------------+ ¦ ¿Verifica?·| f5
|#¿Tarea?   # | APPLICATION         | ¦ ↺ U-N8.0  ·|
|#¿Backlog?↺# +=====================+   G5         | f6
| G3 [N6 ▤▤ CI] | DOMAIN platea ▼▼▼ | [G4][⚡Ollama]|
|N9 ①─②─③─④─⑤─⑥─⑦ ═puente═ [camioneta G7 ⊘red]   | f7
+----------+-----------+------------+------------+
|RECORRIDOS|PLAN 0…6   |MATERIALES  |LEGAJO      | f8-9
|RL-1…5    |I0→I7 PdC  |stack·acopio|7 piezas    |
| LEYENDA                          | RÓTULO      | f10
+-----------------------------------+------------+
```

Claves: `#` es B, `·` es C, `¦` es el montante y el andamio va al borde izquierdo de c4.

## 7. Riesgos de legibilidad

1. **Saturación:** de 3 a 6 temas por guía, siluetas en trazo grueso y tercer nivel en tinta al 75 %.
2. **La metáfora tapa el contenido:** cada objeto lleva su nombre real.
3. **Sugiere falsedades:** el andamio «queda: corre en cada cambio (CI)» (U-N5.8); las dos alas apoyan en Application, sin flecha entre ellas.
4. **Los equipos parecen competir:** placa «el mismo edificio por dos métodos», grúas de igual altura.
5. **El gris colapsa pares:** patrón y posición; prueba con `magick … -colorspace Gray`.
6. **La consola se pierde:** borde IA a 1,5×, cable visible y título a 16 pt.
7. **Cifras y privacidad:** sólo las del inventario (guía 7 «por definir»); sin hosts ni producto de origen.
8. **Pantalla a 2.400 px:** 11 pt dan 15,7 px; si el recorte no se lee, sube a 12 pt.
