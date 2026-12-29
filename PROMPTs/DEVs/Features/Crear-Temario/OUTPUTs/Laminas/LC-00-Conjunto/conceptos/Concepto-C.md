Método: concepto de lámina (carta 040, §3.1), ángulo C, «el descenso»
Fecha-hora: 2026-12-08
Quién: diseñador de concepto C
Insumos: los de la carta §1. Para AJ-7, además, la fila AJ-7 de `Bitacoras/Revision-PO-2026-12-08.md` y `Knowledge-AI-Layer-Chat-Console-Interface` (§1.2, §2.1, §2.2).

# Concepto C: el descenso

## 1. La metáfora

La lámina es un **descenso**: arriba, el problema del organismo vial («tiene que conocer el estado de sus caminos y puentes para planificar su mantenimiento»); abajo, el código, apoyado en el **lecho del stack**. Cada escalón es una pregunta, y su respuesta deja el artefacto que abre la siguiente. Es el método N10 y la forma del mapa-simple: la pregunta a la izquierda, el artefacto en el eje y el ejemplo del caso al costado.

Las guías son **estaciones** sobre el eje, como en un plano de metro: círculos con el número de la guía. Del mapa-simple pasan, enriquecidos, tres rasgos:

- **la bifurcación:** del problema a las tareas se baja por dos ramales, B (tradicional, guía 3) y C (SDD, guía 5). Se juntan en la arquitectura, sobre una balanza que es la `Comparacion.md` (ID-2);
- **el ejemplo al costado:** la columna derecha muestra el caso en cada nivel;
- **el ciclo:** una flecha sube por el borde, del código al problema, con I0–I7 como peldaños («se realimenta»).

**Por qué representa el conjunto.** Las guías son capas de un mismo proyecto: la 3 y la 5 hacen «la misma arquitectura de la guía 1» por dos métodos, la 2 prueba cada capa de la 1 y los complementos sostienen a varias. El descenso lo muestra sin flechas cruzadas.

**Aviso en la lámina:** el descenso ordena las preguntas del proyecto, no la lectura. La 3 está arriba de la 1, pero el novato lee 1, 2 y 3 (RL-1). Las rutas tienen su panel al pie.

## 2. La composición

- **Formato:** A2 vertical (420 × 594 mm), porque el descenso es vertical, como el mapa-simple. A 300 ppp, el lienzo mide **4.961 × 7.016 px**; la versión de pantalla, 2.400 px de ancho.
- **Grilla:** 8 columnas × 12 filas, con celdas de unos 620 × 585 px y un margen de 120 px.

| Zona | Filas | Cols. | Contenido |
| --- | --- | --- | --- |
| Z0 Título y método | 1 | 1–8 | Título, método y clave «¿…?» → artefacto |
| Z1 Problema | 2 | 1–6 | Cita, camino y puente, tres focos |
| Z1b Escenarios | 2 | 7–8 | E1–E7 como carteles |
| Z2 De problema a tareas | 3–4 | 1–7 | Ramales B y C, guía 4, U-N8.0 |
| Z3 Arquitectura | 5–7 | 1–7 | Guía 1 en anillos y la balanza ID-2 |
| Z4 Lo que se suma | 8 | 1–7 | Guía 6 con la viñeta AJ-7, guía 7, Mapas |
| Z5 Pruebas | 9 | 1–7 | Guía 2 como pirámide |
| Z6 Desde cero | 10 | 1–7 | Complemento Entorno |
| Z7 Lecho | 11 | 1–7 | Stack en estratos y material práctico |
| Z8 Ciclo | 3–11 | 8 | Flecha ascendente, I0–I7 e ID-1 |
| Z9 Rutas | 12 | 1–3 | RL-1 a RL-5 |
| Z10 Etapas y piezas | 12 | 4–6 | Etapas 0–6 y piezas del repo |
| Z11 Leyenda y rótulo | 12 | 7–8 | Siglas, trazos y rótulo |

En Z2 a Z7, la columna 1 lleva la pregunta del nivel; las columnas 2 a 6, la estación; y la 7, el ejemplo del caso (carteles E y rombos PdC).

**Jerarquía:**
1. **Primero,** el eje grueso, con siete círculos y dos cuadrados, que baja de la cita al lecho. En 30 s se lee «del problema al código, en guías».
2. **Segundo,** las preguntas en negrita, la bifurcación B/C y el ciclo.
3. **Tercero,** los temas, los AJ, los PdC, los escenarios, las rutas y las etapas.

## 3. La ubicación del inventario

Los temas salen de `inventario-unidades.md`, acortados sin cambiarles el sentido.

| Elemento | Zona | Cómo se muestra |
| --- | --- | --- |
| §1 Qué es | Z0 | Bajada: guías de estudio, teoría y práctica, para desarrolladores que recién empiezan |
| §1 Caso (cita) | Z1 | Cita grande con ícono de camino y puente |
| §1 Focos A, B y C | Z1 y eje | Tres cintas. A (azul) recorre el eje; B (ocre) y C (verde) son los ramales |
| Método (N10) | Z0 y Z11 | «Cada concepto es una pregunta; su respuesta deja el artefacto que lleva a la siguiente.» Más «No es una guía: es el método de todas» |
| Guía 3 (N7, 7 u.) | Z2, ramal B | Del problema al Product Goal; épicas e historias; de la historia a la tarea; backlog e incrementos; el Sprint |
| Guía 5 (N8, 5 u.) | Z2, ramal C | Qué es SDD; constitución y especificación; del plan al código sobre Clean; verificar contra la spec; parte 1, diseño, y parte 2, pruebas |
| U-N8.0 | Z2 | Pasarela punteada de B a C: «el mapa en dos niveles» |
| Guía 4 (N11, 6 u.) | Z2, vía lateral de C | Modelo, contexto y herramienta; agente y orquestación; skills y memoria; marcos para construir (LangChain, OpenAI Agents SDK, Semantic Kernel → Microsoft Agent Framework) y para organizar (BMAD Method, Agent OS, Agent Skills); el asistente de inspección de tramos |
| ID-2 | Z3, arriba | Balanza: «el mismo caso por dos líneas» |
| Guía 1 (N1–N4, 31 u.) | Z3 | Anillos: Domain («lo que es verdad del tramo»), Application y, afuera, N2, N3 y N4. A la izquierda, U-N1.9: «vista, servicio y DAL → Clean». Regla de dependencia; inversión e inyección; escalera y ADR |
| N2 con AJ-1 y AJ-3 | Sector N2 | PostGIS desde .NET; esquema versionado. AJ-1: EF Core (`DbContext`, seguimiento, relaciones, consulta), migraciones, CLI, *scaffold*, contraste con DAO y transacción propagada, anexo de mapeos. AJ-3: TPH, TPT, TPC |
| N3 | Sector N3 | API como adaptador; OpenAPI; autenticación y autorización por niveles |
| N4 con AJ-6 | Sector N4 | Interactive Server; formularios y ABM; captura sin conexión. AJ-6: el sistema de diseño V2 (menú lateral, barra superior, botones, grillas, ABM, asistentes, filtros, orden, paginado) y el bundle JS (Leaflet) |
| Guía 6 (N12, 8 u.) con AJ-4 y AJ-7 | Z4 izq. | ¿Hace falta un modelo?; diseño conversacional; ¿qué sabe el modelo?; ¿qué puede hacer?; probar y medir. AJ-4: «servidor Ollama local o nube». Viñeta AJ-7 |
| Guía 7 (N13, AJ-2) | Z4 centro | Borde a trazos (nueva en la 2.1): teléfono MAUI con Blazor WebAssembly en `HybridWebView`; OTA firmada; sin red con outbox; cámara, audio y GPS; RelevamientoVial; «unidades por definir» |
| Mapas (N9, 5 u.) | Z4 der. | Cuadrado: QGIS, PostGIS y Leaflet; el tramo en el mapa; «lo usan las guías 3 y 5» |
| Guía 2 (N5, 8 u.) | Z5 | Pirámide: unitarias, integración, E2E. Hilos a los anillos: «qué prueba lleva cada capa». Dobles; PostGIS real; del criterio al caso; CI y verificación de la spec |
| Entorno (N6, 6 u.) | Z6 | Cuadrado: Git y ramas cortas; contenedores; desde cero con Compose; CI; «lo usan 1, 2, 3 y 5» |
| E1–E7 | Z1b y col. 7 | Lista completa en Z1b; miniatura junto a su nivel: E7 en Z2; E1 y E2 en Z3; E3 y E5 en Z4; E6 en Z5; E4 en Z6 |
| I0–I7, ID-1, ID-3 | Z8 y Z4 | Peldaños del ciclo; ID-1 en su base («el compromiso desde cero, por incrementos»); ID-3 junto a Mapas |
| PdC-1 a PdC-8 | col. 7 | Rombos: PdC-6 en Z2; PdC-2, 3 y 4 en Z3; PdC-5 y 8 en Z4; PdC-1 y 7 en Z6 |
| Material práctico | Z7 | «Unos 170 ejemplos, 80 construidos, uno por carpeta, en `Ejemplos.sln`»; integraciones; plantillas |
| §5 Stack (10 ítems) | Z7 | Un estrato por ítem, con el texto del inventario |
| §6 Rutas | Z9 | RL-1: caso → 1 → 2 → 3 → 4 → 5; RL-2: 1 → 2 → 4 → 5; RL-3: 1 → 2 → 4 → 6; RL-4 y RL-5 en texto |
| §6 Etapas 0–6 | Z10 | Siete escalones con su nombre |
| §6 Piezas del repo | Z10 | Siete pestañas; el mapa conceptual con «estoy acá → qué aplico» |
| AJ-5 | — | No está en el inventario §3: no se dibuja |

**Viñeta AJ-7, la consola en el panel.** Quien pidió quiere que entre la experiencia de integración conversacional en el diseño de interfaz. Es un wireframe de 2 × 1 celdas, en el lenguaje del panel V2:

- menú lateral, barra superior y una grilla de tramos, con la consola acoplada a la derecha;
- sus seis piezas rotuladas: cabecera, chip de contexto, diálogo, tarjeta de respuesta con su rótulo de origen, sugerencias y compositor;
- debajo, la misma conversación en tres miniaturas: lateral, hoja inferior y pantalla completa;
- la frase «La consola consulta y lleva; lo irreversible se confirma en el panel»;
- un hilo a trazos hasta AJ-6, rotulado «mismo sistema de diseño V2». Así lo dice la fila AJ-7: «la guía 1 (N4) remite a esa sección, que es la dueña».

La fuente es `AI-Layer-Chat-Console-Interface` (§2.1, §1.2 y regla 3.7). El inventario dice sólo «la consola o el asistente conversacional dentro del panel», así que **el jurado decide** si entran los rótulos de las piezas; si no entran, queda el wireframe sin ellos. No se nombra el producto de origen.

## 4. El lenguaje gráfico

| Uso | Trazo o texto | Relleno |
| --- | --- | --- |
| Tinta y eje | `#1F2A33` | papel `#FAF8F3` |
| Foco A: eje y guías 1, 2, 6 y 7 | `#2F5D7C` | `#E3ECF2` |
| Foco B: ramal B | `#8A5A12` | `#F3EAD9` |
| Foco C: ramal C y guía 4 | `#2E6B4F` | `#E0EEE6` |
| Caso: problema, E y PdC | `#9C3D26` | `#F5E3DD` |
| Lecho, complementos y leyenda | `#5A6470` a `#C9CED4` | — |

- **En gris:** B y C quedan con luminancias parecidas, así que no se distinguen por el color. B va en trazo continuo y C a trazos; las guías son círculos y los complementos, cuadrados; lo nuevo de la 2.1 lleva una etiqueta con borde a trazos.
- **Contraste:** el texto queda en 4,5:1 o más. Es el criterio oficial WCAG 2.2, SC 1.4.3: «The visual presentation of text and images of text has a contrast ratio of at least 4.5:1» (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html, abierta). Los colores son una propuesta: **el verificador del compositor calcula la razón** (R4).
- **Tamaños en A2 a 300 ppp** (1 pt ≈ 4,17 px):
  - título: 54 pt;
  - estación: 26 pt;
  - pregunta: 18 pt en negrita;
  - temas: 11 pt;
  - rótulos y leyenda: **9 pt como mínimo** (≈ 38 px, que en la pantalla de 2.400 px son ≈ 18 px).

  El piso cartográfico de 6 pt para lo impreso está **[SIN VERIFICAR]**: sale del extracto del buscador de dos fuentes (la «Map design quick card» de mn.gov y el cap. 12 de *Making Maps*, de Colorado) cuyas páginas no abrieron. Los 9 pt dejan margen sobre ese piso.
- **Tipografía:** DejaVu Sans; DejaVu Sans Mono sólo para los nombres de código.
- **Íconos,** hechos con trazados:
  - camino: dos líneas con trazos al centro;
  - puente: un arco con tablero;
  - estación: un círculo de 150 px;
  - complemento: un cuadrado redondeado;
  - balanza: un triángulo y una barra con dos platos;
  - anillos: círculos concéntricos en sectores;
  - pirámide: tres bandas;
  - teléfono: un rectángulo redondeado;
  - pin: un círculo y un triángulo;
  - contenedor: un rectángulo con costillas;
  - Git: tres nodos con una rama;
  - estratos: polilíneas onduladas;
  - PdC: un rombo;
  - escenario: un cartel con poste.

## 5. Las preguntas guía

Las preguntas en *cursiva* son literales. Las demás las redacté desde la unidad o el inventario, y **el jurado las fija contra ART §5**.

| Nivel | Pregunta |
| --- | --- |
| Problema | *¿Qué problema queremos resolver?* (mapa-simple) |
| De problema a tareas | ¿Cómo llega el problema a las tareas del equipo? (E7) |
| B / C | ¿Qué historias y tareas salen del problema? / ¿Qué dice la spec y cómo se verifica? |
| Guía 4 | ¿Qué es un agente y quién lo organiza? |
| Arquitectura | ¿Dónde vive cada responsabilidad y hacia dónde apuntan las dependencias? |
| N2 / N3 / N4 | ¿Cómo se guarda y evoluciona el dato? / ¿Quién entra y qué puede hacer? / ¿Qué ve y hace la persona en el panel? |
| Guía 6 | *¿Hace falta un modelo, y dónde vive la capa de IA?* (U-N12.1) |
| Guía 7 / Mapas | ¿Cómo se releva sin señal? / ¿Dónde está el tramo? |
| Pruebas | *¿Qué prueba lleva cada capa?* (inventario §2) |
| Entorno | ¿Lo levanta otra persona desde cero? |
| Ciclo | ¿Qué aprendimos y qué sigue? |

## 6. Boceto ASCII

```
   1    2    3    4    5    6    7    8
 +----------------------------------------+
 | DEL PROBLEMA AL CÓDIGO  (¿…?)→[art] N10| 1
 +-------------------------------+--------+
 | «conocer el estado de sus     | E1..E7 | 2
 |  caminos y puentes…»  A B C   |        |
 +------------║------------------+---^----+
 |¿tareas? B(3)━━╬━━C(5)··(4)   ◇6  | I7 | 3-4
 |        Scrum U-N8.0  spec        |    |
 +--------\---║---/-----------------+ I5 |
 |¿dónde? [ID-2] ((Dom)App)N2N3N4 (1)◇2-4| 5-7
 | U-N1.9→Clean AJ-1 AJ-3 ... AJ-6  | I4 |
 +------------║---------------------+    |
 |(6)[panel|consola] (7)tel □Mapas ◇5◇8  | 8
 | AJ-4 AJ-7 lat/hoja/pant AJ-2 ID-3| I2 |
 +------------║---------------------+    |
 |¿prueba?  /E2E\ (2) ··anillos     | I1 | 9
 +------------║---------------------+    |
 |¿desde cero? □Entorno git CI  ◇1◇7| I0 | 10
 +------------║---------------------+ID-1| 
 | ≈ .NET · Blazor · API · PostGIS · EF ≈ | 11
 | ≈ QGIS · Docker · Git/CI · IA · MAUI ≈ |
 +-------------+------------+-------------+
 | RL-1..RL-5  | etapas 0-6 | leyenda     | 12
 |             | piezas     | rótulo      |
 +-------------+------------+-------------+
```

## 7. Los riesgos de legibilidad

| Riesgo | Cobertura |
| --- | --- |
| Leer el descenso como orden de lectura | Frase fija en Z0 y cadenas numeradas en Z9 |
| Z3 saturada (31 u. y tres AJ) | Tres filas de alto, 3 a 6 temas por sector y AJ en etiquetas de 2 o 3 líneas |
| Viñeta AJ-7 chica | 9 pt como mínimo. Si no entra, las miniaturas van sin texto y con «tres superficies, una conversación» |
| B y C iguales en gris | Continuo frente a trazos, y la letra en cada tramo |
| Hilos de la guía 2 sobre los anillos | Punteado gris fino que se corta en el borde |
| Ciclo frente al eje | 6 px contra 16 px y en gris; los peldaños en tinta |
| Siglas (RL, PdC, ID, AJ, E, I, N, U, SDD, ADR, ABM, OTA, PPS, CI, E2E) | Una línea por sigla en Z11 |
| Afirmar fuera del inventario | Sólo las cifras del inventario; preguntas redactadas marcadas; anatomía de AJ-7 sujeta al jurado |
| Algo privado | Sin productos, hosts ni servicios de la casa; «servidor Ollama local»; UICascaron sí |
| Pantalla de 2.400 px | Recorte de Z4 y Z11 |

**Banco de consultas (R5):** «minimum font size printed map legibility points map labels cartography guideline»; «WCAG 2.2 understanding contrast minimum 4.5:1 large text 18 point».
