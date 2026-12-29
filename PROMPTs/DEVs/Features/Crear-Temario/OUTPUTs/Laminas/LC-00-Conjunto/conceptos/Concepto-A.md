# Concepto A — El mapa de rutas

Ángulo A (carta 040, §3.1), 2026-12-08. Insumos: `LC/insumos/`, LD-01 y `Knowledge-Estilo-ilustracion-Lamina` §2, §3 y §8. Pedido de quien pidió: incluir la experiencia de integración conversacional en el diseño de interfaz (§3.1).

## 1. La metáfora

La lámina es **el mapa de la red vial de estudio**, dibujado como un plano de transporte esquemático: cada **guía es una ciudad** con 3 a 6 barrios (sus temas); cada **ruta de lectura, una línea de color**; los **complementos, paradores de servicio** con caminos hacia las guías que los usan; el **método (N10), la señalización** (un cartel con la pregunta en cada ciudad y la rotonda pregunta → artefacto → pregunta); **el caso, el tramo** que se recorre al pie, con mojones, señales, peajes y puentes; **el stack, el corte de la calzada**, y **las etapas, el plan de obra.**

Por qué representa el conjunto: el lector trabaja para un organismo que «tiene que conocer el estado de sus caminos y puentes», y el mapa le habla en su idioma. Los focos se ven sin texto extra: A es la capital (guía 1, por donde pasan todas las líneas), y B y C, los dos carriles de una variante (guías 3 y 5) que se reúnen en `Comparacion.md` (ID-2).

## 2. La composición

**Formato:** A2 apaisado (594 × 420 mm). A 300 ppp: **7016 × 4961 px**; versión de pantalla de 2400 px. A2 porque en A3 el detalle bajaría de 9 pt.

**Grilla de 12 × 8** (celda ≈ 585 × 620 px):

| Zona | Columnas × filas | Contenido |
| --- | --- | --- |
| Z0 Título | 1–8 × 1 | título, bajada y las tres marcas de foco A, B y C |
| Z1 Plan de obra | 9–12 × 1 | etapas 0 a 6 como barra de avance de obra |
| Z2 La red | 1–9 × 2–6 | ciudades, líneas RL, paradores, cartel de entrada y viñeta del panel |
| Z3 El tramo | 1–9 × 7–8 | el caso: mojones, señales, puestos, puentes y obrador |
| Z4 Señalización (método) | 10–12 × 2–4 | la rotonda de preguntas, el descenso del mapa-simple y las piezas del repo |
| Z5 Corte de la calzada | 10–12 × 5–6 | el stack |
| Z6 Leyenda y rótulo | 10–12 × 7–8 | símbolos, siglas y rótulo |

Dentro de Z2 (indicativo, lo fija el jurado): entrada en la columna 1; G1 en 2–4 × 2–5; G2 en 5–6 × 2–3 y G4 en 5–6 × 4–5; la variante con G3 (7–9 × 2–3) arriba y G5 (7–9 × 4–5) abajo, unidas a la derecha por ID-2; en la fila 6, G6 (5–6), pegada a la viñeta del panel de G1, y G7 (7–9); paradores N6 (6–7 × 3–4) y N9 (8 × 3–4).

**Jerarquía visual:**

1. Primero, la red: siete ciudades y tres líneas de color sobre fondo claro, con el título. En 5 s se lee «siete guías y caminos para recorrerlas».
2. Segundo, los carteles de pregunta de cada ciudad y el tramo del caso al pie.
3. Tercero, los barrios, el corte de la calzada, el plan de obra, la leyenda y las marcas 2.1.

## 3. La ubicación de todo el inventario

| Elemento | Zona | Cómo se muestra |
| --- | --- | --- |
| G1 Arquitectura .NET Clean (31 u.) | Z2, capital | barrios N1 «Dependencia e inyección», «Domain y Application», N2 persistencia, N3 «Web API, OpenAPI e identidad», N4 interfaz; puerta U-N1.9 «de vista, servicio y DAL a Clean» |
| AJ-1 | G1, barrio N2 | rombo 2.1: «EF Core: DbContext, cambios, relaciones, consulta · Migraciones, CLI, scaffold · Contraste con DAO · Anexo de mapeos» |
| AJ-3 | G1, barrio N2 | rombo 2.1: «Herencia: TPH, TPT, TPC» |
| AJ-6 | G1, barrio N4 | rombo 2.1 en la viñeta (§3.1): «Sistema de diseño V2 · bundle JS (Leaflet)» |
| G2 Pruebas (8 u.) | Z2 | «Unitarias y dobles», «Integración (API y PostGIS real)», «E2E», «Del criterio al caso», «CI y spec» |
| G3 Desarrollo tradicional (7 u.) | Z2, carril B | «Problema → Product Goal», «Épicas e historias», «Historia → tarea», «Backlog», «Sprint», «Hitos y riesgos» |
| G4 Agentes (6 u.) | Z2 | «Modelo, contexto, herramienta», «Agente y orquestación», «Skills y memoria»; placas «Construir: LangChain · OpenAI Agents SDK · Semantic Kernel → Microsoft Agent Framework» y «Organizar: BMAD Method · Agent OS · Agent Skills»; monumento «asistente de inspección de tramos» |
| G5 SDD (5 u.) | Z2, carril C | puente U-N8.0 «mapa en dos niveles»; «Qué es SDD», «Constitución y spec», «Plan → código sobre Clean», «Verificar contra la spec»; partes 1 diseño y 2 pruebas |
| G6 Capa de IA (8 u.) | Z2 | «Diseño conversacional», «¿Qué sabe el modelo?», «¿Qué puede hacer?», «Probar y medir», «Integración: asistente de inspección» |
| AJ-4 | G6 | placa: «IA: servidor Ollama local o nube» |
| AJ-7 | G6 + viñeta del panel | consola dentro del panel (§3.1), rombo 2.1 «Asistente conversacional en el panel» |
| G7 Móvil con UICascaron (AJ-2) | Z2, «en obra 2.1» | contorno a trazos, franjas de obra, rombo 2.1, «unidades por definir»; «MAUI + Blazor WebAssembly en HybridWebView», «OTA firmada», «Sin red y outbox», «Cámara, audio, GPS», «RelevamientoVial» |
| N6 Entorno, contenedores, Git y CI | Z2, parador | ícono de surtidor; caminos de servicio grises a G1, G2, G3 y G5 |
| N9 Mapas y GIS | Z2, parador | ícono de alfiler; «QGIS · PostGIS · Leaflet · el tramo en el mapa»; caminos a G3 y G5 |
| N10 método | Z4 | la rotonda (§5) y el cartel de cada ciudad; «No es una guía: es el método con que se escriben todas» |
| Focos A, B y C | Z0 y Z2 | tres marcas en la bajada; A en la capital, B y C en los carriles |
| Escenarios E1–E7 | Z3 | señales a la vera, con su texto corto |
| Incrementos I0–I7 | Z3 | ocho mojones kilométricos |
| ID-1, ID-2 e ID-3 | Z3 y Z2 | puentes: ID-1 sobre los mojones; ID-2 unión B / C; ID-3 hacia N9 |
| PdC-1 a PdC-8 | Z3 | ocho casillas de peaje numeradas con su nombre corto |
| Material práctico | Z3 | obrador: «≈170 ejemplos · 80 construidos en Ejemplos.sln · integraciones · plantillas» |
| Stack | Z5 | ver §4 |
| RL-1, RL-2 y RL-3 | Z2 | líneas (§4): RL-1 entrada → 1 → 2 → 3 → 4 → 5; RL-2 1 → 2 → 4 → 5; RL-3 1 → 2 → 4 → 6 |
| RL-4 PPS | Z6 y Z2 | **no se traza** (el inventario no dice su recorrido): leyenda «según su plan, con las marcas PPS» |
| RL-5 consulta | Z2 | punto de información con atajos punteados: «por pregunta, a la sección dueña» |
| Etapas 0–6 | Z1 | barra de obra de 7 tramos con nombre |
| Piezas del repo | Z4, al pie | siete carteles chicos: marco, mapa conceptual, métodos y marcos, guías, ejemplos, integración, anexos |
| Las 76 unidades | Z0 | sólo la cifra: «76 unidades en el temario 2.0; la guía 7 se suma en la 2.1» |

**Declarado:** G7 no está en ninguna ruta del inventario. Se une con un camino vecinal gris (no es una línea RL) a G1, barrio N4 («U-N4.8 Captura sin conexión»), y al tramo, en E5 y PdC-8. No queda nada del §2 al §6 sin ubicar.

### 3.1 La viñeta del panel y la consola (AJ-6 + AJ-7, pedido de quien pidió)

Abajo a la derecha de G1, como «centro de control vial», va un panel en miniatura hecho con rectángulos: menú lateral, barra superior, grilla con filtros y paginado (AJ-6) y, a la derecha, **la consola conversacional acoplada** (AJ-7). De la consola sale el único conector especial, un trazo doble fino «mismo ejemplo»: G4 (asistente de inspección de tramos) → G6 (U-N12.8) → consola. Así la integración conversacional se ve como diseño de interfaz del panel.

La experiencia está en la base de conocimientos de la casa (`IA.Knowledge.Base`: `AI-Layer-Chat-Console-Interface`, `AI-Layer-Conversational-Design`, `AI-Layer-Console-Assistant-Building`), nacida del asistente del panel de PushDispatch. Define una consola de seis piezas: cabecera, chip de contexto, lista del diálogo, tarjeta de respuesta, sugerencias y compositor. **No están en el inventario:** por la regla 1 se dibujan sin rótulo, salvo que la presidencia sume esa línea al AJ-7 del inventario; entonces se rotulan en 11 pt. PushDispatch no se nombra en la lámina: el origen queda en este concepto y en el `LEEME.md`.

## 4. El lenguaje gráfico

**Trazado:** octilineal (0°, 45° y 90°); ningún nombre cruza una línea (§8).

**Paleta** (seis tintas y neutros; en gris se distingue por luminancia **y** patrón): RL-1 rojo ruta #B03A2E, continuo; RL-2 ocre #E3A33B, trazo largo; RL-3 azul #2F6DB5, trazo y punto, de 18 px; carteles de pregunta verde vial #2D6A4F con texto blanco; rombo 2.1 amarillo #F2C230 con borde negro; paradores azul servicio #1D3F6E; ciudades, tramo y calzada en #EDEBE6, #BDB8AE y asfalto #3A3A3A. Cada línea lleva su sigla en placas, en los extremos y en cada ciudad.

**Tipografía:** DejaVu Sans (Bold para nombres), en el lienzo de 7016 px (1 pt ≈ 4,17 px): título 64 pt; ciudad 30 pt Bold; cartel de pregunta 18 pt; barrio 14 pt; detalle (mojones, peajes, stack, leyenda) **11 pt como mínimo absoluto** (≈ 46 px; ≈ 16 px en la versión de pantalla).

**Íconos con trazados simples:** ciudad, rectángulo redondeado con tres torres; parador, cuadrado con surtidor o alfiler; mojón, rectángulo con tapa semicircular; señal, círculo sobre poste; peaje, casilla con barrera; puente, arco con barandas; obra, franjas a 45°; 2.1, rombo; rotonda, anillo con tres flechas; calzada, rectángulos apilados con tramas de puntos o rayas.

**Corte de la calzada (Z5), de arriba abajo:** carpeta «Blazor Interactive Server (panel)»; base «Web API REST con OpenAPI»; subbase «EF Core · PostgreSQL con PostGIS»; subrasante «.NET 10 y C#». Banquinas: «Docker Engine y Compose · Git y CI» y «QGIS · Leaflet con OpenStreetMap». Señal arriba: «IA: Microsoft.Extensions.AI · Ollama local o nube». Calzada auxiliar: «Móvil (guía 7): MAUI y Blazor WebAssembly». Pie: «Lo fija el Plan de Trabajo».

## 5. Las preguntas guía

En Z4, la rotonda del método: «Cada concepto se identifica con una pregunta → la respuesta deja un artefacto → el artefacto lleva a la pregunta siguiente». Al lado, el descenso del mapa-simple en cinco escalones: «¿Qué problema queremos resolver?», «¿Qué producto imaginamos?», «¿Cuál es el Product Goal?», «¿Qué capacidades necesita?» y «¿Qué trabajo hace falta?». Abajo, «se realimenta».

Carteles de las ciudades: cada uno sale de un título o de la columna «Qué hace» del inventario.

| Lugar | Pregunta |
| --- | --- |
| Entrada | «Estoy acá → ¿qué aplico?» |
| G1 | «¿Por qué Clean y no vista, servicio y DAL?» |
| G2 | «¿Qué prueba lleva cada capa?» |
| G3 | «¿Cómo se baja del problema a las tareas?» |
| G4 | «¿Qué es un agente y cómo se orquesta?» |
| G5 | «¿Cómo se construye la misma arquitectura desde la spec?» |
| G6 | «¿Hace falta un modelo, y dónde vive la capa de IA?» |
| Viñeta del panel | «¿Qué contesta el asistente y con qué forma?» (de U-N12.2) |
| G7 | «¿Cómo se captura en campo sin señal?» |
| N6 | «¿Cómo levanto el sistema desde cero?» |
| N9 | «¿Dónde está el tramo en el mapa?» |

## 6. Boceto ASCII

```
 1   2   3   4   5   6   7   8   9 |  10  11  12
+----------------------------------+------------+
| EL CONJUNTO DE GUÍAS: MAPA DE    | PLAN DE    |
| RUTAS · 76 u. · [A][B][C]        | OBRA 0..6  |
+----------------------------------+------------+
|   [G1 CAPITAL========]  [G2]===[G3 carril B]#| ROTONDA    |
|(i)|N1 dep. | N3 API |  ||  (N6)   |   (N9)  #| ? -> art ->|
|ENT|N2 EF◇2.1| N4 UI |  ||  [srv]   |  [pin]  #| ?  DESCENSO|
|   |  [panel|consola]-~~[G4]==[G5 carril C]#ID-2| PIEZAS REPO|
|   |________|_______|  [G6]  [G7 en obra◇2.1]  +------------+
|  ━ RL-1  ╍ RL-2  ─· RL-3  ~~ mismo ejemplo  | CORTE DE   |
+----------------------------------+ CALZADA    |
| EL TRAMO  ▯I0 ▯I1 ▯I2 ... ▯I7  (puente ID-1)| ▤ carpeta  |
| ⊙E1 ⊙E2 ... ⊙E7 · ⌂PdC-1..8 · [OBRADOR]    +------------+
| ══════════════════════════════════════════   | LEYENDA    |
|                                              | RÓTULO     |
+----------------------------------+------------+
```

## 7. Los riesgos de legibilidad y cómo se cubren

- **La capital se satura** (4 barrios, 3 ajustes y la viñeta): ocupa 3 × 4 celdas; los ajustes van como lista dentro de su rombo 2.1; la viñeta lleva sólo dos rótulos.
- **Las líneas se confunden en el tronco 1 → 2:** van en paralelo a 10 px, nunca superpuestas, con placa de sigla.
- **Gris y daltonismo:** patrón por línea y luminancia escalonada (rojo y azul se parecen en gris: los separa el patrón). Prueba: `magick LC-00.png -colorspace Gray`, mirada con Read.
- **Detalle ilegible:** mínimo de 11 pt, que chequea el verificador. Una lámina atiborrada lo pasa (R2), así que se suma la lectura en 30 s del revisor y un recorte A4 impreso al 100 %.
- **Nombres sobre líneas:** fuera del trazado; el verificador de cajas incluye los rótulos contra las líneas.
- **La metáfora afirma de más:** RL-4 no se traza, G7 va con camino vecinal declarado y las piezas de la consola, sin rótulo si no entran al inventario.
- **Lo privado:** sólo «servidor Ollama local»; UICascaron sí; ni hosts ni productos de la casa.
- **El tramo, con 26 marcas:** tres hileras (mojones, señales a la vera y peajes debajo); los puentes cruzan la calzada.

## 8. Fuentes de las reglas de diseño (R1 y R3)

- **Octilineal y equidistancia.** Smashing Magazine (https://smashingmagazine.com/2017/07/transportation-map-design), abierta: «All line segments were put to the angles of 45 or 90 degrees.» y «The distances between stations were equalized.». Segunda fuente, Roberts, Univ. de Essex (https://repository.essex.ac.uk/11368/1/Roberts-Theoretical.pdf): «It utilized horizontal, vertical and 45° diagonal lines only» [SIN VERIFICAR: extracto del buscador]. La misma búsqueda informa que un plano curvilíneo de París fue más fácil de usar que el octilineal [SIN VERIFICAR]: el octilineal es estilo, no garantía de lectura.
- **Ningún nombre sobre una línea.** Smashing, misma página: «There is not a single place on London’s giant map where a station name intersects a line». Criterio de estilo.
- **Color y transbordos.** Wikipedia, «Transit map» (https://en.wikipedia.org/wiki/Transit_map): «Color coding allows the map to specify each route in an easy way».
- **Letra y distancia.** Knight ADRC, Washington University (https://knightadrc.wustl.edu/professionals-clinicians/poster-printing/fonts-posters/): «1.2 feet (0.35m)» → «8 points»; «2.4 feet (0.7m)» → «16 points». Una fuente: el mínimo de 11 pt es hipótesis hasta la prueba impresa (R4).
