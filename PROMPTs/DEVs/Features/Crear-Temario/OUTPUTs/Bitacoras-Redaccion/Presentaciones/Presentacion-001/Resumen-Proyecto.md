# Resumen del proyecto (fase 1247, lector del proyecto)

Notas para la Presentación 001; las anclas no van a los entregables. `PC`/`PA` = índices del cuerpo y de los anexos del Plan de Trabajo de la PPS, por línea del índice; `MR` = marco; `CDE` = `Caso-De-Estudio.md`.

**Vigencia.** El plan indexado es el corte T-22 (60 h por practicante, cuatro fases, diez tareas). Un caso posterior (T-24) armó un plan vertical sin horas por tarea y marcó desalineados A.3, B, C y D.2-D.5, sin cambiar el texto (`PC:L13-L18`; `PA:L10`). Lo que sigue es lo que dice el texto. El guion lo cuenta como «el plan, en su versión actual»; si rige otro, cambia la ruta, no las guías (`MR:L226`).

## 1. Qué construyen y para quién

- **Para quién:** un organismo vial provincial que quiere reemplazar su sistema viejo por uno web propio, abierto, documentado y mantenible sin proveedor; hoja de ruta de seis etapas, y la práctica empieza la **etapa base** (`PC:L100`; `PA:L85-L94`).
- **Qué:** el «módulo de red vial e inventario»: zonas, rutas y tramos con superficie, y los elementos que cuelgan del tramo, empezando por el bacheo, con quién cargó qué y cuándo (`PC:L68-L69`, `L151-L152`; `CDE:L54`).
- **Con qué** (lo fijó el organismo): C# sobre .NET 10 en arquitectura limpia, panel Blazor Interactive Server, ASP.NET Core Web API con OpenAPI, PostgreSQL con PostGIS, Leaflet sobre OpenStreetMap, QGIS conectado a la base y Docker; todo de código abierto (`PC:L215-L237`).
- **Quiénes:** tres practicantes, mínimo 60 h cada uno, tope de 20 h semanales, sin fecha de cierre; tutor de la facultad y tutor de la entidad, que es el jefe del proyecto y aprueba lo producido (`PC:L251`, `L264-L267`).

## 2. El alcance, en el orden del plan

1. **Compromiso (60 h, lo único que se evalúa):** relevamiento, incluida la geometría; catálogo v1; diseño, diccionario e informe preliminar de factibilidad; consulta de zonas y rutas y tramo con superficie, sin geometría; bacheo sobre un patrón común; niveles 1 (consulta) y 2 (carga); fecha y autor desde la aplicación; API y panel en contenedores con pruebas contra base real; documentación, traspaso y defensa (`PC:L178`; `PA:L40`).
2. **Bloque 1 (hasta 92 h):** geometría y mapa, señal horizontal, bajas lógicas, cuentas de técnico y de consulta, corrección de geometría y autor desde QGIS, capas publicadas, respaldo (`PA:L141`).
3. **Bloque 2 (hasta 128-136 h):** tipos 3.º a 6.º, control de tipos, alta de tramos desde QGIS con ruta y código, tramo incompleto, prueba exploratoria de KMZ (`PA:L142`).
4. **Bloque 3:** ficha del tramo, importación KMZ opcional, ABM de zonas y rutas, entre otros (`PC:L195`).

Seis tipos en el orden del organismo: bacheo, señal horizontal, señal vertical, banquina, alcantarilla, defensa; si no entran, salen los últimos (`PC:L138`, `L199`). Pasar el mínimo no es exigencia: lo no logrado va a la Etapa 1 (`PC:L179`; `PA:L41`).

## 3. Incrementos y entregables, con horas

El plan no da fechas, sólo horas acumuladas por practicante; con 20 h semanales, 60 h son al menos 3 semanas (`PC:L51`, `L373`).
- **Tres incrementos:** 1.º sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2 (`PC:L340`).
- **Cronograma del compromiso:** h 1-16 tareas 1-2 → **encuentro 1** (catálogo validado); h 17-24 entorno y esqueleto; h 25-32 diseño y plan → **encuentro 2**; h 33-36 primera integración; h 37-49 incremento (39 h tramo, 45 h bacheo); h 50-51 reserva → **encuentro 3** (compromiso validado); h 52-57 documentación; h 58-60 → **encuentro 4** (demostración y defensa) (`PC:L380-L389`).
- **Entregables por tarea:** relevamiento y glosario (T1); dominio, catálogo v1 e historias (T2); arquitectura, ADR, diccionario v1 e informe preliminar (T3); lista priorizada, plan, riesgos y matriz de permisos (T4); esqueleto (T5); las porciones (T6); base y datos iniciales (T7); pruebas y usabilidad (T8); manual, guía de usuario, traspaso (T9); demostración (T10); y un registro de avance por sesión en el gestor de incidencias (`PA:L382-L395`).

## 4. Definición de terminado

Una historia está terminada cuando: 1) sus criterios se demostraron ante un compañero; 2) la regla está en la capa de aplicación con pruebas unitarias; 3) está en la API y, si escribe, probada contra PostGIS real antes de la pantalla; 4) está revisada e integrada, y el sistema levanta desde cero; 5) toda escritura deja fecha y autor; 6) la documentación y el registro de avance están al día (`PA:L239`).

**Cierre del compromiso:** desde otra computadora y con contenedores desde cero, consulta de zona y ruta y alta, cambio y consulta de un tramo (A); bacheo con catálogo y rechazo de lo inválido (B); consulta que ve todo y no modifica, ni por panel ni por API, y autor sin suplantación (C); cada escritura probada contra PostGIS real (los tres) (`PA:L205-L209`).

## 5. Porciones y escenarios

**Porciones verticales:** cada practicante, una funcionalidad que atraviesa todas las capas, más un tema del que es referente (`PC:L255`).

| Porción | Compromiso | Referente de |
| --- | --- | --- |
| A · Red, mapa y respaldo | Consulta de zonas y rutas; alta, cambio y consulta del tramo sin geometría; carga inicial | Contenedores e instalación |
| B · Inventario | Conduce el catálogo; patrón común; bacheo | Pruebas y defectos |
| C · Acceso y trazabilidad | Niveles 1 y 2 en el servidor; fecha y autor sin suplantación; matriz de permisos | Modelo de datos y seguridad |

(`PC:L275-L277`.)

**Escenarios y etapas del caso** (las guías los usan; los datos del caso son inventados): E7 del problema a la lista (I0) → esqueleto (I1) → E1 tramo, porción A (I2) → E2 bacheo, porción B (I3) → niveles y autor, porción C (I4) → E4 desde cero (I5) → E3 QGIS, Bloque 1 (I6) → tramo incompleto, Bloque 2 (I7) (`MR:L74-L80`, `L153-L163`). El compromiso es I0 a I5 (`MR:L55`). Historias dadas HC-1 a HC-9, con su matriz de permisos (`CDE:L95-L160`, `L276-L285`).

**Los dos métodos sobre la misma arquitectura:** tradicional con Scrum (problema → épica → historia → tarea → Sprint) o SDD (la historia se vuelve una especificación); cambia el camino, no el resultado (`MR:L188-L192`). El plan de la PPS no nombra SDD, agentes ni IA (`MR:L226`).

## 6. Cómo se evalúa

- **El organismo** evalúa el resultado: el compromiso, en el encuentro 3. **La facultad** evalúa a cada uno (`PA:L363`).
- **Evidencias:** sus entregables de análisis; su sección del estudio (ADR); su porción contra la definición de terminado; pedidos de integración, revisiones y registro de avance; su parte del esqueleto; sus cláusulas del cierre; la defensa individual, de su porción y de la de otro (`PA:L365-L374`).
- **Una sola condición de aprobación** para los tres: el compromiso a las 60 h; la falta de un insumo del organismo no cuenta en contra (`PA:L376`). Instrumentos, ponderación y escala: «[a completar]» en el plan (`PA:L363`).
- **Rutinas que quedan en el gestor de incidencias** (el plan no nombra Jira): apertura y cierre de sesión de ≤ 10 min dejando en la incidencia qué hizo y qué falta; ramas de ≤ 8 h de trabajo; reunión de ≤ 30 min cada 8 h trabajadas (`PA:L279-L282`).
