| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | relevador del proyecto (R1) |
| Corrige | — |

# R1 — Proyecto: SigmaVial (sistema de referencia) y Plan de Trabajo

## Índice

1. SigmaVial, el sistema de referencia
2. El Plan de Trabajo
3. Capacidades técnicas que el proyecto exige a los desarrolladores
4. Glosario mínimo del dominio vial
5. Actores y escenarios del proyecto
6. Lo que revisé y está bien
7. Huecos y contradicciones detectadas

**Convención de anclas.** Raíz `/vm_ext/workspaces/workspace-dev`. Ancla = `PREFIJO archivo:L<n>`, con el número de línea del archivo citado. Para no repetir rutas largas, cada prefijo se define una vez:
- `S:` = `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/`.
- `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/`.
- `F:` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/INPUTs/Fundamentos-Proyecto.md`.

Relevé sólo los índices `ia-db`.

## 1. SigmaVial, el sistema de referencia

**Qué es.** Relevamiento AS-IS por ingeniería inversa del sistema web SIGMAVIAL (gestión de conservación vial), más un informe TO-BE. Repositorio documental sin código, relevado entre el 2 y el 4 de agosto de 2026 en una instancia de demostración (S:README.md:L29-L30). El Plan lo toma como material de estudio, no como especificación (P:indexes/01_PLAN-CUERPO.md:L117).

**Stack observado (AS-IS):** IIS 10, ASP.NET WebForms con postback y AJAX, bibliotecas por CDN, sin API propia, y un visor SIG aparte con Leaflet y esri-leaflet contra ArcGIS REST (S:indexes/00_MASTER-INDEX.md:L33-L37). El TO-BE no nombra stack; su prompt fija .NET 10, Blazor interactivo en servidor, OpenStreetMap y Leaflet (S:indexes/00_MASTER-INDEX.md:L41).

**Cifras:** 194 pantallas, 110 reglas, 74 casos de uso, 101 entidades (S:indexes/00_MASTER-INDEX.md:L54-L61).

**Módulos** (S:indexes/00_MASTER-INDEX.md:L45; S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L91-L97): MOD-00 Transversal (ingreso, menú); MOD-01 Red vial (territorio, inventario, características, SEFACE, priorización); MOD-02 Recursos (deshabilitado); MOD-03 Planificación (operaciones, ajustes, presupuesto, POA); MOD-04 Seguimiento (contratos, órdenes de trabajo, avances, certificación); MOD-05 Dashboard (21 tableros); MOD-06 SIG.

**Funcionalidades, todas sobre el tramo** (S:indexes/03_DOMINIO.md:L33-L38):
- Territorio: red vial, zona, ruta, tramo.
- Inventario: 17 tipos de activo y 11 características técnicas.
- Evaluación: IRI, PCI y deflexión forman la terna SEFACE y dan un tratamiento recomendado.
- Priorización: variables ponderadas en alternativas dan una prioridad.
- Planificación: operaciones con fórmula y condición de cómputo, ajustes, presupuesto, propuesta, POA de zona y de red.
- Ejecución: por contrato o por administración, con tareas y avances.

**Entidades del dominio.** El modelo reconstruido tiene seis subdominios con el tramo (ENT-004) como eje: territorio ENT-001 a 008, inventario vial 009-027, características 028-043, evaluación y priorización 044-052, planificación 053-074 y ejecución 075-091; los catálogos compartidos son ENT-092 a 101 (S:indexes/07_MODELO-DE-DATOS.md:L80-L90).
- Los 17 tipos de activo van desde señales, drenajes, obras de arte y puentes hasta paradas de autobús y estaciones de conteo (S:indexes/03_DOMINIO.md:L256-L264). Patrón común: ubicación por progresiva y lado, condición, fecha, estado activo/inactivo, georreferenciación y multimedia (S:indexes/03_DOMINIO.md:L252).
- Las 11 características: tránsito (TMDA); estructura y estado; historia e incidencias (intervención, siniestro); documentación y gestión (S:indexes/03_DOMINIO.md:L272-L275).

**Pantallas y flujos documentados.**
- `SCR-001` ingreso, `SCR-002` menú, `SCR-003` error 404 (S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L121-L123); visor SIG `SCR-601` a `612` (S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L174-L177). Menú de 8 entradas y 7 inertes (S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L299, L313); cuatro mecanismos de navegación y vistas de detalle sin URL propia (S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L274-L279).
- Recorridos `NAV-001` a `074`. Los encadenados van del territorio al activo: rama, zona, ruta, tramo, tipo de activo (`NAV-021`); tramo, puente, inspección (`NAV-025`); contratista, contrato, tarea (`NAV-055`) (S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L339-L343).

## 2. El Plan de Trabajo

**Naturaleza.** Repositorio documental de una práctica profesional supervisada (PPS) (P:README.md:L25). El sistema propuesto es el «Sistema de Gestión de la Conservación Vial: módulo de red vial e inventario», con SigmaVial como referencia (F:L8).

**Objetivo y alcance.**
- General: iniciar el módulo de red vial e inventario (etapa base), con un primer incremento comprometido y avance con el excedente, sobre una arquitectura continuable (P:indexes/01_PLAN-CUERPO.md:L152).
- Siete de formación, entre ellos arquitectura limpia, pruebas contra base real, control de versiones y revisión entre pares (P:indexes/01_PLAN-CUERPO.md:L153).
- Siete de producto, de zonas, rutas y tramos hasta el estudio de factibilidad de importar KMZ (P:indexes/01_PLAN-CUERPO.md:L158-L164).
- Tres niveles de alcance: compromiso de 60 h, Bloques 1 y 2 (completan la etapa base) y Bloque 3 (P:indexes/01_PLAN-CUERPO.md:L178-L179).
- Los seis tipos, en orden: bacheo o daño de pavimento, señal horizontal, señal vertical, banquina, alcantarilla, defensa (P:indexes/00_MASTER-INDEX.md:L88).
- Hoja de ruta de seis etapas; la carga móvil es la última (P:indexes/00_MASTER-INDEX.md:L95-L97). HDM-4 y la certificación de obra quedan fuera (P:indexes/00_MASTER-INDEX.md:L87).

**Destinatarios.**
- Tres practicantes de la Tecnicatura Universitaria en Programación, en la Dirección Provincial de Vialidad de Entre Ríos (P:indexes/00_MASTER-INDEX.md:L26-L29).
- El tutor de la facultad hace el seguimiento y la evaluación individual; el de la entidad es el jefe del proyecto y aprueba lo producido (P:indexes/01_PLAN-CUERPO.md:L266-L267).
- El organismo no tiene personal en .NET ni PostgreSQL: la base técnica la arman los practicantes con guía (P:indexes/00_MASTER-INDEX.md:L91).

**Duración y cronograma.** Mínimo de 60 h por practicante, ampliable hasta 200 h, tope de 20 h semanales, sin fechas fijas: los hitos van por horas acumuladas. 4 fases y 10 tareas, con 16, 8, 27 y 9 h por fase (P:indexes/00_MASTER-INDEX.md:L44-L48).
- Compromiso: Encuentro 1 a las 16 h, Encuentro 2 a las 32, Encuentro 3 a las 51 y Encuentro 4 (demostración y defensa) a las 60 (P:indexes/01_PLAN-CUERPO.md:L382-L389).
- Ampliación: Bloque 1 hasta las 92 h, Bloque 2 hasta las 128, aceptación de la etapa base hasta las 136 y luego el Bloque 3 (P:indexes/01_PLAN-CUERPO.md:L398-L403).

**Entregables por tarea** (P:indexes/02_PLAN-ANEXOS.md:L384-L393): minuta y glosario (T1); dominio, catálogo e historias (T2); arquitectura, ADR y diccionario (T3); plan y matriz de permisos (T4); esqueleto (T5); porciones A, B y C (T6); base, cuentas y capas (T7); pruebas (T8); manual y traspaso (T9); demostración y defensa (T10).

**Metodología declarada.**
- Incrementos (P:indexes/01_PLAN-CUERPO.md:L340) y porciones verticales: cada practicante una funcionalidad que atraviesa todas las capas (P:indexes/01_PLAN-CUERPO.md:L255).
- Definición de terminado de seis puntos, con *The Scrum Guide* como referencia [25] (P:indexes/02_PLAN-ANEXOS.md:L239; P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L216).
- Rutina asincrónica: apertura y cierre de 10 min o menos, rama de 8 h de trabajo o menos, reunión de 30 min o menos cada 8 h (P:indexes/02_PLAN-ANEXOS.md:L279-L282).

**Stack declarado** (P:indexes/01_PLAN-CUERPO.md:L229-L237): C# sobre .NET 10; arquitectura limpia; panel Blazor Interactive Server; ASP.NET Core Web API con OpenAPI; PostgreSQL con PostGIS (decisión fija del organismo); Leaflet con OpenStreetMap, de sólo consulta; QGIS; Docker (base, API y panel); pruebas unitarias y de integración contra PostGIS real.

Todo es de código abierto, sin excepciones (P:indexes/01_PLAN-CUERPO.md:L221). Móviles: la carga desde el celular es la etapa 5, y Blazor Interactive Server no funciona sin conexión (P:indexes/01_PLAN-CUERPO.md:L231). El plan no declara framework móvil: SIN VERIFICAR, no figura en lo leído.

**Requisitos no funcionales.** Los índices leídos no los reúnen en una sección. Lo declarado equivale a:
- Seguridad: autorización en el servidor, niveles 1 a 4 más cuenta de técnico, contraseñas fuera del repositorio (P:indexes/02_PLAN-ANEXOS.md:L249-L255, L262).
- Trazabilidad: fecha y autor de toda escritura, sin suplantación ni historial de valores (P:indexes/02_PLAN-ANEXOS.md:L261).
- Métricas de rendimiento, usabilidad y mantenibilidad, pedidas en la tarea 4 sin valores (P:indexes/01_PLAN-CUERPO.md:L340).

## 3. Capacidades técnicas que el proyecto exige a los desarrolladores

1. C# sobre .NET 10 y arquitectura limpia: reglas de negocio «probadas sin base ni pantalla, compartidas por panel y API» (P:indexes/01_PLAN-CUERPO.md:L229-L230).
2. Blazor Interactive Server (P:indexes/01_PLAN-CUERPO.md:L231).
3. ASP.NET Core Web API con OpenAPI; «cada caso de uso se expone y se prueba antes de su pantalla» (P:indexes/01_PLAN-CUERPO.md:L232).
4. Identidad y autorización en el servidor, con cuentas separadas (P:indexes/02_PLAN-ANEXOS.md:L255, L262).
5. PostgreSQL con PostGIS: estructura versionada y datos iniciales repetibles (P:indexes/01_PLAN-CUERPO.md:L233, L343).
6. Geometría, sistema de referencia único y formatos KML/KMZ (P:indexes/02_PLAN-ANEXOS.md:L260; P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L87).
7. QGIS conectado a PostGIS con capas publicadas (P:indexes/01_PLAN-CUERPO.md:L235; P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L79).
8. Leaflet con OpenStreetMap, aislado para poder cambiarlo (P:indexes/01_PLAN-CUERPO.md:L234).
9. Docker: base, API y panel levantados juntos (P:indexes/01_PLAN-CUERPO.md:L236).
10. Pruebas unitarias y de integración contra PostGIS real; aceptación y usabilidad (P:indexes/01_PLAN-CUERPO.md:L237, L344).
11. Git: ramas cortas, integración revisada por un compañero, secretos fuera del repositorio (P:indexes/01_PLAN-CUERPO.md:L341; P:indexes/02_PLAN-ANEXOS.md:L280, L342).
12. Modelado de dominio y datos (diccionario, diagrama de entidades, catálogo), ADR e historias con criterios «dado, cuando, entonces» (P:indexes/01_PLAN-CUERPO.md:L338-L339; P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L65-L69).
13. Trazabilidad de escritura (fecha y autor) desde panel, API y QGIS (P:indexes/02_PLAN-ANEXOS.md:L261).
14. Respaldo y restauración de la base (P:indexes/02_PLAN-ANEXOS.md:L228).
15. Documentación técnica y de usuario; licencias de código abierto y avisos de terceros (P:indexes/01_PLAN-CUERPO.md:L345; P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L72).
16. Prueba exploratoria y estudio de factibilidad (P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L70-L71).

Contraste, no exigencia: SigmaVial usa WebForms y Leaflet con esri-leaflet (S:indexes/00_MASTER-INDEX.md:L34, L37).

## 4. Glosario mínimo del dominio vial

| Término | Definición | Ancla |
| --- | --- | --- |
| Zona | unidad de gestión; agrupa rutas, recibe presupuesto, arma el POA | S:indexes/03_DOMINIO.md:L51 |
| Ruta | código de 6 caracteres; prefijo `RN`, `RH` o `RI` | S:indexes/03_DOMINIO.md:L52-L53 |
| Tramo | segmento de ruta entre dos progresivas; unidad central | S:indexes/03_DOMINIO.md:L56 |
| Progresiva (PK) | distancia acumulada en km que ubica todo elemento | S:indexes/03_DOMINIO.md:L58 |
| Activo vial | los 17 tipos que cuelgan del tramo | S:indexes/03_DOMINIO.md:L256-L264 |
| IRI, PCI, deflexión | índices de estado; entradas de SEFACE | S:indexes/03_DOMINIO.md:L287-L289 |
| SEFACE | código de tres dígitos que da el tratamiento recomendado | S:indexes/03_DOMINIO.md:L297 |
| Baja lógica | marca de inactividad que conserva el registro | P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L85 |
| KML / KMZ | formato del OGC; KMZ es la versión comprimida | P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L87 |
| SAER | sistema vigente a reemplazar; sigla «[a completar]» | P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L111 |
| Vizir, Índice de Estado | método de deterioros y su indicador, que fija el organismo | P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L105-L106 |
| HDM-4 | software comercial de inversiones viales; fuera del sistema | P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L109 |

La expansión de IRI, PCI y TMDA no figura en lo leído (CONOCIMIENTO GENERAL, sin ancla).

## 5. Actores y escenarios del proyecto

**Escenarios del dominio** ESC-01 a ESC-08 (S:indexes/03_DOMINIO.md:L377-L384): inventariar la red; evaluar el estado; priorizar; planificar la conservación; contratar la ejecución; ejecutar; controlar; publicar y consultar. Encadenamiento en S:indexes/03_DOMINIO.md:L386.

**Contextos** CTX-01 a 05 (S:indexes/03_DOMINIO.md:L392-L396): zona; tipo de superficie del tramo (el único que cambia el cálculo); modalidad de ejecución, contrato o administración; período; estado de carga del dato.

**Roles del dominio** RD-01 a 08 (S:indexes/03_DOMINIO.md:L406-L413): contratista, inspector de puente, resolutor de tarea, quien resuelve una solicitud de mejora, quien certifica un avance por contrato, quien aprueba un avance por administración, empresa de mantenimiento, personal de obra. No son perfiles de seguridad: la instancia tiene una sola cuenta y ningún catálogo de roles (S:indexes/03_DOMINIO.md:L402).

**Actores del proyecto del Plan:**
- Tutores de la facultad y de la entidad (P:indexes/01_PLAN-CUERPO.md:L266-L267).
- Practicantes A (red, mapa y respaldo), B (inventario) y C (acceso y trazabilidad) (P:indexes/01_PLAN-CUERPO.md:L275-L277).
- Usuarios del sistema: consulta, carga de datos, analista de priorización, administrador y técnico QGIS (P:indexes/02_PLAN-ANEXOS.md:L249-L253).

**Escenarios del proyecto del Plan:**
- Alta de un tramo con superficie y de un bacheo con valores de catálogo; consulta de sólo lectura (P:indexes/02_PLAN-ANEXOS.md:L205-L207).
- Edición de geometría, ruta y código desde QGIS por un técnico con cuenta propia (P:indexes/02_PLAN-ANEXOS.md:L220-L222).
- Demostración desde otra computadora, con contenedores desde cero (P:indexes/02_PLAN-ANEXOS.md:L205).

## 6. Lo que revisé y está bien

1. Las cifras de módulos coinciden entre los índices 00 y 02 de SigmaVial (siete módulos, MOD-02 deshabilitado) (S:indexes/00_MASTER-INDEX.md:L45; S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L91-L97).
2. El stack del Plan coincide entre los índices 00 y 01 (P:indexes/00_MASTER-INDEX.md:L63-L71; P:indexes/01_PLAN-CUERPO.md:L229-L237).
3. `Fundamentos-Proyecto.md` es consistente con ambos README (F:L6-L8).

## 7. Huecos y contradicciones detectadas

- No hay requisitos no funcionales con valores: las métricas de rendimiento, usabilidad y mantenibilidad se piden en la tarea 4 y no se encontraron cifras (P:indexes/01_PLAN-CUERPO.md:L340).
- No hay stack móvil declarado. Ni el Plan ni los cuatro índices de SigmaVial mencionan desarrollo asistido por IA o Spec-Driven Development: búsqueda por texto sin resultados, sobre índices y no sobre fuentes.
- La metodología no nombra un marco ágil; sólo la definición de terminado y el incremento citan *The Scrum Guide* [25] (P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L216).
- Vigencia: los documentos del Plan son del corte T-22; un plan T-24 y la nota *ad honorem* los superan, y T-24 sólo vive en otro repositorio (P:README.md:L42). Varios anexos llevan la marca «⚠ T-24» (P:indexes/02_PLAN-ANEXOS.md:L199, L243): lo anclado ahí puede haber cambiado.
- SigmaVial: el organismo usuario no se nombra; la vinculación con la DPV de Entre Ríos es del encargo (S:README.md:L30).
- SigmaVial: los datos de ejemplo son reales; no transcribir valores (S:README.md:L72).

Sigue: segmentación en núcleos · segmentador
