# Inventario del conjunto, para la lámina LC-00

Lo armó la presidencia el 2026-12-08 a las 15:1x. Las fuentes son `ART` 2.0 (§2.1, §3.3, §4.1.1, §4.3.2, §5, §7 y §8) y el registro de la revisión de quien pidió (`OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`, AJ-1 a AJ-7). Las unidades, guía por guía, están en `inventario-unidades.md`, en esta misma carpeta. Si este inventario y el temario difieren, manda el temario.

## 1. Qué es el conjunto

Son guías de estudio, con su material teórico y práctico, para desarrolladores que recién empiezan y trabajan en un proyecto de activos viales.
- **El caso de estudio** es un organismo vial que «tiene que conocer el estado de sus caminos y puentes para planificar su mantenimiento». En las guías se llama «el caso de estudio».
- **Tres focos:**
  - A, la arquitectura .NET Clean;
  - B, el desarrollo tradicional;
  - C, el desarrollo con SDD asistido por IA.
- **Un método didáctico:** cada concepto se identifica con una pregunta, y la respuesta deja el artefacto que lleva a la pregunta siguiente. Es la forma del mapa-simple.

## 2. Las guías (siete) y los complementos (dos)

| Guía | Núcleos | Unidades | Qué hace |
| --- | --- | --- | --- |
| 1 · Arquitectura .NET Clean | N1, con N2 (persistencia), N3 (Web API) y N4 (interfaz) como capas | 31 | Los fundamentos. Abre con el comparativo Clean frente a vista, servicio y DAL |
| 2 · Pruebas: unitarias, de integración y E2E | N5 | 8 | Qué prueba lleva cada capa de la guía 1 |
| 3 · Desarrollo tradicional | N7 | 7 | La guía 1 con las pruebas de la 2, por el mapa-simple: del problema a las tareas, con Scrum |
| 4 · Agentes, orquestación, skills y memoria | N11 | 6 | Los conceptos (modelo, contexto, herramienta, agente, orquestación, skill y memoria) y seis marcos en dos familias, con un ejemplo común: el asistente de inspección de tramos |
| 5 · Desarrollo con SDD | N8, abierto por la unidad puente U-N8.0 (el mapa en dos niveles) | 5 | La misma arquitectura de la guía 1, construida con SDD. La parte 1 es el diseño y la parte 2, las pruebas |
| 6 · Capa de IA y aplicaciones conversacionales | N12 | 8 | La IA dentro de la aplicación .NET, con su diseño conversacional y su medición |
| 7 · Aplicaciones móviles con UICascaron (AJ-2, entra en la 2.1) | N13, nuevo | por definir | La app de captura en campo: un contenedor MAUI y contenido Blazor WebAssembly en `HybridWebView`, con OTA firmada, trabajo sin red y outbox, cámara, audio y GPS. Su ejemplo integrador es RelevamientoVial |
| Complemento · Entorno, contenedores, Git y CI | N6 | 6 | Lo usan las guías 1, 2, 3 y 5 |
| Complemento · Mapas y GIS | N9 | 5 | QGIS, PostGIS, Leaflet y el tramo en el mapa. Lo usan las guías 3 y 5 |
| (método) | N10 | — | No es una guía: es el método con que se escriben todas |

**Los seis marcos de la guía 4:**
- para construir agentes, con código: LangChain, el OpenAI Agents SDK y Semantic Kernel con su sucesor, Microsoft Agent Framework;
- para organizar agentes de desarrollo: BMAD Method, Agent OS y Agent Skills.

## 3. Ajustes de la revisión de quien pidió, que entran en la 2.1

Tienen que verse en la lámina:
- **AJ-1, en la guía 1 (persistencia):**
  - EF Core: el `DbContext`, el seguimiento de cambios, las relaciones y la consulta;
  - herramientas y prácticas: las migraciones, la CLI y el *scaffold*;
  - un contraste con DAO tradicional y transacción propagada;
  - un anexo de consulta rápida de mapeos (uno a uno, uno a muchos, muchos a muchos…).
- **AJ-3, también en la guía 1:** la herencia en el mapeo, con las tres estrategias, una tabla por jerarquía, por tipo y por tipo concreto (TPH, TPT y TPC).
- **AJ-2:** la guía 7, aplicaciones móviles con UICascaron.
- **AJ-4:** la IA corre en un servidor Ollama local (los pasantes montan el suyo) o en la nube. No se nombra ninguna infraestructura privada.
- **AJ-6, en la guía 1 (interfaz):**
  - el sistema de diseño V2 del panel: menú lateral, barra superior, botones, grillas, ABM, asistentes, filtros, orden y paginado;
  - la integración de proyectos no .NET por bundle JS, como en el mapa con Leaflet.
- **AJ-7, en la guía 6:** la consola o el asistente conversacional dentro del panel, como diseño de interfaz.

## 4. El caso y su integración

- **Escenarios:**
  - E1: alta de un tramo con superficie y consulta;
  - E2: alta de un activo (bacheo) con catálogo;
  - E3: edición de geometría desde QGIS;
  - E4: demostración en otra computadora, desde cero;
  - E5: relevamiento sin señal;
  - E6: revisión en oficina;
  - E7: del problema a las tareas del equipo.
- **Incrementos:** I0 a I7.
- **Integraciones demostrativas:**
  - ID-1, el compromiso desde cero, por incrementos;
  - ID-2, el caso completo por las dos líneas: B, la tradicional (guía 3), y C, con SDD (guía 5), con su `Comparacion.md`;
  - ID-3, el tramo en el mapa.
- **Pruebas de concepto:**
  - PdC-1, desde cero;
  - PdC-2, el panel pasa por la API;
  - PdC-3, autor sin suplantación;
  - PdC-4, dirección de dependencias;
  - PdC-5, tramo en el mapa;
  - PdC-6, dos métodos;
  - PdC-7, CI condicionada;
  - PdC-8, captura sin conexión.
- **Material práctico:**
  - unos 170 ejemplos puntuales, de los cuales 80 se construyen, uno por carpeta, todos en `Ejemplos.sln`;
  - las integraciones;
  - las plantillas de cada guía.

## 5. El stack

Lo fija el Plan de Trabajo y las guías lo usan:
- .NET 10 y C#;
- Blazor Interactive Server para el panel;
- Web API REST con OpenAPI;
- PostgreSQL con PostGIS;
- EF Core;
- QGIS y Leaflet con OpenStreetMap;
- contenedores (Docker Engine y Compose);
- Git y CI;
- para la IA, `Microsoft.Extensions.AI`, con modelos locales (Ollama) o en la nube;
- para el móvil (guía 7), MAUI y Blazor WebAssembly.

## 6. Cómo se lee y cómo se construye

- **Rutas de lectura:**
  - RL-1, el novato: entra por el caso; lee 1, 2 y 3, y después 4 y 5;
  - RL-2, quien pasa de tradicional a SDD: 1, 2, 4 y 5;
  - RL-3, quien integra IA: 1, 2, 4 y 6;
  - RL-4, la PPS: según su plan, con las marcas PPS;
  - RL-5, quien consulta un tema: por pregunta, a la sección dueña.
- **Etapas de la construcción:**
  - 0, trazado y láminas;
  - 1, piloto;
  - 2, escritura;
  - 3, revisión por capítulo;
  - 4, integración del caso;
  - 5, piezas transversales;
  - 6, cohesión final.
- **Las piezas del repo:**
  - el marco de referencia;
  - el mapa conceptual («estoy acá → qué aplico», preguntas de consulta, mapa-simple, mapa en dos niveles);
  - métodos y marcos;
  - las guías;
  - los ejemplos;
  - la integración;
  - los anexos.
