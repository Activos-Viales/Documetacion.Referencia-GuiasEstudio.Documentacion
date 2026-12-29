| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N2 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera (L11, «Versión: 3.3»), §3.2 «Convenciones que no se rompen» y §3.3 «Filtros de juicio que el uso dejó» (L265-L322); `Rule-Escalas-De-Juicio` §3.3 (L105-L125). Base: IA.Knowledge.Base @ 4947314, 2026-11-27 (`git log -1`) |
| Lo que cargué de ellas | Clase de ancla en todo hallazgo y `C` sólo como pregunta (§3.2); «comportamiento no es restricción» (§3.3); P0–P3 de `002` §4 |

# N2 — Persistencia y evolución versionada del esquema

## Índice

0. [Siglas de anclas](#0-siglas-de-anclas)
1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas (K4, K5, K6)](#7-contradicciones-asignadas-k4-k5-k6)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Control de cambios](#11-control-de-cambios)

## 0. Siglas de anclas

Raíz `/vm_ext/workspaces/workspace-dev`. Clases de ancla: [E1] comando con salida, [E2] cita con archivo y línea, [E3] contraejemplo, [E4] regla o restricción del folio 002, [C] conjetura.

| Sigla | Ruta |
| --- | --- |
| `CT/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` |
| `IN/`, `MAPA`, `N10` | `CT/INPUTs/`; `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`; `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md` |
| `001`, `002` | `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/001-pedido-tool-prompt.md`; `…/actuaciones/002-providencia-contrato-de-entrada.md` |
| `P:` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/` |
| `S:` | `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/indexes/` |
| `KB/` | `IA/IA.Knowledge.Base/Knowledges/` |
| `MSV`, `ESQ` | `KB/Knowledge-Migraciones-SQL-Versionadas.md` (padre); `KB/Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md` (el que pide F13) |
| `EFL`, `VPI` | `KB/Knowledge-Versionado-Esquema-Base-De-Datos-EF-Layer.md`; `KB/Knowledge-Versionado-Producto-Integral.md` |
| `LD/`, `ARQ`, `LAB/` | `LAB/Lab-Documentos/Lab-Documentos/Guides/`; `LD/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`; `LD/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/` |
| `LE/` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/` (clon en `59399ba`, R3 §0) |
| `MS-APL` | https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying (consultada 2026-12-06; `updated_at` 2026-08-11) |
| `NPG-NTS` | https://www.npgsql.org/efcore/mapping/nts.html (consultada 2026-12-06) |
| `PG-DUMP` | https://www.postgresql.org/docs/current/backup-dump.html (consultada 2026-12-06; PostgreSQL 19) |
| `MS-SEED` | https://learn.microsoft.com/en-us/ef/core/modeling/data-seeding (consultada 2026-12-06; `updated_at` 2026-08-11) |
| `MS-QF` | https://learn.microsoft.com/en-us/ef/core/querying/filters (consultada 2026-12-06; `updated_at` 2026-06-24) |
| `MS-TRK` | https://learn.microsoft.com/en-us/ef/core/querying/tracking (consultada 2026-12-06; `updated_at` 2026-06-24) |

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos

N2 enseña **dónde vive el dato** y **cómo cambia su estructura sin perder la cuenta**. Es foco A: la capa Infrastructure, que según Microsoft contiene «EF Core types (`DbContext`, `Migration`), Repositories» (R6 §3.3) [E2], y realiza las entidades y los puertos de N1 (`MAPA` §3) [E2].

- **B:** el diccionario es entregable de la tarea 3 (`P:02_PLAN-ANEXOS.md:L386`) [E2]; cada migración realiza una fila suya.
- **C:** la migración nace de una especificación cuya forma fija N8 (K7); N2 fija qué se verifica.

### 1.2 Capacidades del proyecto que cubre

| Capacidad (R1 §3) | Ancla | Unidad |
| --- | --- | --- |
| 5. PostgreSQL con PostGIS, estructura versionada, datos iniciales repetibles | `P:01_PLAN-CUERPO.md:L233`, `L343` [E2] | U-N2.2 a U-N2.4 |
| 12. Modelado de dominio y datos («diccionario, diagrama de entidades, catálogo») | `P:01_PLAN-CUERPO.md:L338-L339` [E2] | Parcial: cómo el diccionario se vuelve esquema (T-N2.1.4); escribir el diccionario, frontera con N7 (§6) |
| 13. Fecha y autor desde panel, API y QGIS | `P:02_PLAN-ANEXOS.md:L261` [E2] | U-N2.5 |
| 14. Respaldo y restauración | `P:02_PLAN-ANEXOS.md:L228` [E2] | U-N2.6 |

Modelo del Plan: «Tramo al centro (ruta → zona; elementos cuelgan del tramo)» (`P:02_PLAN-ANEXOS.md:L260`) [E2], como en SigmaVial (`S:07_MODELO-DE-DATOS.md:L80`).

### 1.3 Escenarios, contextos y actores

- **Escenarios** (`MAPA` §1.1): **E1** alta del tramo con superficie; **E2** bacheo con valores de catálogo; **E3** QGIS, que escribe en la misma base sin pasar por la aplicación («QGIS abre las tablas directamente como capas», `P:01_PLAN-CUERPO.md:L233`) [E2]; **E4** sistema levantado desde cero.
- **Contextos:** C1 (B o C), C3 (60 h o Bloques), C4 (superficie del tramo), C5 (estado de carga).
- **Actores:** practicante A, cuyo compromiso es el «tramo con tipo de superficie … sin geometría» (`P:01_PLAN-CUERPO.md:L275`) [E2]; practicante C, trazabilidad (R1 §5); cuentas App, Técnico y Consulta (`P:02_PLAN-ANEXOS.md:L262`).

### 1.4 Qué queda fuera

- Geometría como concepto: N9 (N2 sólo la persiste). Identidad de la aplicación: N3. Pruebas: N5. Contenedores: N6.
- SQLite local y sincronización (`IN/Temario-Stack-Dot-NET.md:L164-L171`; R3 §4.5): van con el cliente MAUI (N4, NI, K14).
- SQL Server y procedimientos almacenados (`IN/Temario-SDD-En-Dot.NET.md:L107`, `L110`) y `sqlcmd` (`ESQ:L50`) [E2]: fuera por K4 (§7.1). «Modelado relacional» e «Índices y restricciones» (`IN/Temario-SDD-En-Dot.NET.md:L108-L109`) [E2] no dependen del motor y quedan dentro (T-N2.1.4).

## 2. Voces de la comisión

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-NET | El recorrido existente de `ARQ` §5.3–§5.5 (almacenamiento, mapeo, confirmación); el hallazgo de `EFL`, que ninguna ficha relevó | Enseñar migraciones sobre SQLite |
| V-ACA | Nivel por unidad anclado al compromiso y a la tarea 7; lo difícil en pasos | Cargar a un novel con EF-1 a EF-20, que rigen «desde `candidata`» (`EFL:L214-L215`) |
| V-QA | Compuerta de cambios pendientes (`EFL:L148`); base real sin sustituir el repositorio (`…/Pruebas-de-API.md:L159`, §5) | Ejemplos que crean el esquema desde el modelo presentados como práctica de proyecto |
| V-OPS | Volcado y restauración en contenedor limpio; quién aplica y con qué cuenta | Aplicar migraciones al arrancar |

**Desacuerdos y resolución.**

1. **SQLite o PostgreSQL** (V-NET, V-ACA / V-QA). Por tema: el mapeo (U-N2.1) usa el laboratorio existente, porque no depende del proveedor y tiene salidas registradas; todo lo versionado (U-N2.3 en adelante) va sobre PostgreSQL, que el Plan fija (`P:01_PLAN-CUERPO.md:L233`) [E2], y porque «SQLite doesn't currently support generating idempotent migration scripts» (`MS-APL`) [E2].
2. **Quién aplica** (V-OPS / comodidad de `Database.Migrate()`). Aplicar al arrancar, **rechazado** (`EFL:L126-L127`) [E2]. Segunda fuente independiente: «The identity used by the application at run time should normally have only the permissions the application needs to read and write data» (`MS-APL`) [E2]; y el Plan: la cuenta App «no cambia estructura» (`P:02_PLAN-ANEXOS.md:L262`) [E2]. Para el novel, la vía esencial es la actualización local: «For local development, `dotnet ef database update` or `Update-Database` is usually the simplest option» (`MS-APL`) [E2]. El **script idempotente generado, revisado y archivado**, que `EFL` adopta (`EFL:L126`) [E2], rige «desde `candidata`» (`EFL:L74`) [E2] y va como complementario mientras la fase siga SIN VERIFICAR (T-N2.3.2); para E4 se contrasta con el *bundle* («For automated deployment, use a migration bundle», `MS-APL`) [E2].
3. **Cuánto contrato de versión ve el novel** (V-QA / V-ACA). Lo decide la fase: en `diseño` los pasos de migración son «opcionales» (`VPI:L286`) [E2]. La fase de la PPS está SIN VERIFICAR (§8, pregunta 1). Entretanto, migración, instantánea y actualización local son esenciales («estructura versionada», `P:01_PLAN-CUERPO.md:L343`); el script idempotente, complementario; el resto del contrato, opcional.

## 3. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  DIC[Diccionario · N7] -->|claves, relaciones, restricciones| CFG
  ENT[Entidad · N1] -->|se mapea desde afuera| CFG[DbContext y configuración]
  PUE[Puerto de repositorio · N1] -->|lo implementa| REP[Repositorio en Infrastructure]
  CFG --> REP
  REP -->|SaveChangesAsync| PG[(PostgreSQL + PostGIS)]
  REP -->|consulta sin seguimiento| PG
  CFG -->|diferencia contra la instantánea| MIG[Migración]
  MIG -->|actualización local · script revisado o bundle| PG
  CAT[Catálogo y datos iniciales] -->|operaciones de datos en la migración| MIG
  TRZ[Fecha, autor, baja lógica] --> PG
  PG -->|volcado y restauración| RES[Respaldo]
  PG -->|base real| N5[N5 Pruebas]
  PG -->|geometría| N9[N9 Mapas]
  MIG -->|migrar, sembrar, levantar| N6[N6 Entorno]
```

**Cadena de preguntas** (cada respuesta deja el artefacto que la siguiente necesita, `N10` §3.2, condición 3):

1. ¿Dónde queda el tramo cuando se apaga el servidor? → la base relacional · cadena de conexión y proveedor.
2. ¿Qué tablas, claves y relaciones salen del diccionario? → el modelo relacional · diagrama de entidades con sus restricciones.
3. ¿Cómo una entidad que no sabe de tablas llega a ser una fila? → el mapeo declarado afuera · el modelo.
4. ¿Quién decide cuándo lo cambiado se escribe? → la confirmación · el repositorio que implementa el puerto.
5. ¿Cómo leo zonas, rutas y tramos sin cambiar nada? → la consulta sin seguimiento · el método de lectura del repositorio.
6. ¿Cómo se entera la base de que el modelo cambió? → la migración · clase de migración e instantánea.
7. ¿Qué tiene ya esta base y qué le falta? → historial y script idempotente · el script revisable (complementario).
8. ¿Cómo arranco una base nueva siempre igual? → la semilla dentro de la migración · catálogo y datos iniciales.
9. ¿Quién cambió este dato, y cómo lo retiro sin perderlo? → fecha, autor y baja lógica · columnas, reglas y filtro.
10. ¿Cómo vuelvo a tener la base si se rompe? → respaldo y restauración · el volcado probado.

## 4. Plan de unidades

Fichas según `N10` §5.1–§5.2: cada tema trae su pregunta identificadora, con el vecino que no la responde, y al menos dos guías. **Nivel** (`N10` §5.4): esencial si lo pide el compromiso de 60 h (`P:01_PLAN-CUERPO.md:L178`) o la parte «Compromiso» de la tarea 7, «base, datos iniciales sin geometría, alta de usuarios» (`P:02_PLAN-ANEXOS.md:L390`) [E2]; complementario si lo piden sus Bloques, «capas, cuentas, QGIS, guía, respaldo» (misma línea) [E2], o la columna «Qué aborda en los Bloques 1 y 2» de la tabla de porciones (`P:01_PLAN-CUERPO.md:L275-L277`) [E2]; opcional en otro caso. **Evaluación**: definición de terminado (`P:02_PLAN-ANEXOS.md:L239`), puntos 3 («si escribe, integración contra PostGIS antes de construir la pantalla»), 4 («el sistema levanta desde cero») y 5 («fecha y autor en toda escritura») [E2], más la prueba de identificación de `N10` §5.5.

Orden: U-N2.1 → U-N2.2 → U-N2.3 → {U-N2.4 → U-N2.5; U-N2.6}.

### 4.1 U-N2.1 — Modelo relacional, mapeo, confirmación, repositorio y consulta

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E2 · C1, C4 |
| Objetivo | **Traduce** el diccionario a tablas, claves, relaciones y restricciones; **implementa** el repositorio del tramo con su mapeo y su consulta de sólo lectura; y **demuestra** que Domain no se recompila al cambiar el almacenamiento |
| Prerrequisitos | N1: entidades, puertos, *composition root* (ID que fije N1); N7: diccionario v1 (tarea 3, `P:02_PLAN-ANEXOS.md:L386`) |
| Nivel | Esencial: el tramo y el bacheo del compromiso se escriben en la base, y la consulta de zonas y rutas es parte del compromiso (`P:01_PLAN-CUERPO.md:L178`) [E2]. Dentro de los temas, los ítems marcados complementarios u opcionales |
| Evaluación | DoD punto 3; el «rechazo de datos inválidos según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`) [E2]; identificación de «repositorio» frente a «unidad de trabajo» y de «consulta sin seguimiento» frente a «consulta con seguimiento» |

Orden de estudio dentro de la unidad: T-N2.1.4 → T-N2.1.1 → T-N2.1.2 → T-N2.1.3 → T-N2.1.5.

- **T-N2.1.4 Del diccionario al esquema relacional.** Qué es: el paso de cada entidad del diccionario a una tabla con su clave, sus relaciones y sus restricciones; el temario de referencia lo trae como «Modelado relacional» e «Índices y restricciones» (`IN/Temario-SDD-En-Dot.NET.md:L108-L109`) [E2]. Qué resuelve: el Plan pide «relaciones declaradas» en un modelo con «Tramo al centro (ruta → zona; elementos cuelgan del tramo)» (`P:02_PLAN-ANEXOS.md:L260`) [E2], y que la base rechace datos inválidos «según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`) [E2]. Qué no es: escribir el diccionario, que es entregable de la tarea 3 (`P:02_PLAN-ANEXOS.md:L386`) y cuya frontera con N7 está en §6. Niveles: claves, relaciones uno a muchos (ruta → zona, tramo → ruta) y restricciones de catálogo, esenciales; el «código único en la ruta» y el «tramo incompleto», complementarios, porque son del Bloque (`P:02_PLAN-ANEXOS.md:L128`, «B1 cuenta y geometría; B2 alta, incompleto, ruta y código»; cláusula 6 de la etapa base, `L222`) [E2]. Cómo se declaran índices únicos y restricciones de verificación en EF Core 10: SIN VERIFICAR (página no abierta); A CONSTRUIR en EJ-N2.7.
- **T-N2.1.1 Mapeo desde afuera.** Qué es: la configuración que dice cómo se guarda la entidad, en Infrastructure. Qué resuelve: «EF Core guarda la Entity; pero el mapeo se declara afuera, y la Entity no se entera» (`ARQ:L1731`) [E2]. Qué no es: un modelo de persistencia aparte, que «casi nunca hace falta» (`ARQ:L2238`) [E2]. Contenidos de `IN/Temario-Stack-Dot-NET.md` con su nivel: esenciales L126-L129 («ORM y mapeo objeto-relacional», «DbContext y DbSet», «Entidades y relaciones», «Configuración mediante Fluent API») y, de L131, uno a muchos; opcionales L130 («Data Annotations»), uno a uno y muchos a muchos de L131, y L134 («Carga eager, lazy y explicit») [E2]. L132-L133 van a T-N2.1.5, L135 a T-N2.1.3 y L136 a T-N2.1.2.
- **T-N2.1.2 Repositorio como adaptador.** Resuelve cambiar el almacenamiento «sin tocar Domain» (`ARQ:L1715`) [E2]. No es quien decide reglas: «no decide ninguna regla» (`ARQ:L1178`) [E2]. Contenido: «Repositorios y abstracción del acceso a datos» (`IN/Temario-Stack-Dot-NET.md:L136`) [E2].
- **T-N2.1.3 Confirmación y unidad de trabajo.** «la escritura se confirma con `SaveChangesAsync`» (`ARQ:L1799`) [E2]; sube al caso de uso cuando varias escrituras deben quedar juntas (`ARQ:L1530`) [E2]. «Transacciones» explícitas (`IN/Temario-Stack-Dot-NET.md:L135`) [E2]: opcional.
- **T-N2.1.5 Consulta de sólo lectura.** Qué es: la lectura que no registra cambios; «No-tracking queries are useful when the results are used in a read-only scenario», con `AsNoTracking()` (`MS-TRK`) [E2]. Qué resuelve: la «consulta de zonas y rutas iniciales» del compromiso (`P:01_PLAN-CUERPO.md:L178`) [E2] y la parte de sólo lectura de E1 (`MAPA` §1.1) [E2]. Qué no es: la consulta con seguimiento, en la que «any changes to entity instances are persisted by `SaveChanges`» (`MS-TRK`) [E2]; tampoco es el endpoint que la expone (N3). Contenidos: «Consultas LINQ» y «Tracking y No Tracking» (`IN/Temario-Stack-Dot-NET.md:L132-L133`) [E2]. El filtrado de los dados de baja se apoya acá y se enseña en T-N2.5.2.

**Preguntas.**

| Tema | Identificadora (vecino que no la responde) | Guías |
| --- | --- | --- |
| T-N2.1.4 | «¿Qué tablas, claves y relaciones salen del diccionario, y qué valor rechaza la base sola?» (modelo relacional; vecino: la entidad de Domain) | «¿De qué tabla cuelga el tramo y de cuál la ruta?»; «¿Qué restricción impide un valor fuera del catálogo?» |
| T-N2.1.1 | «¿Cómo una entidad que no sabe de tablas llega a ser una fila?» (mapeo; vecino: el repositorio) | «¿Dónde se escribe el mapeo y quién lo lee?»; «¿Qué cambia en la entidad si cambio el nombre de la columna?» |
| T-N2.1.2 | «¿Qué pieza cambio si el tramo se guarda en otro lado, y cuál no toco?» (repositorio; vecino: la entidad) | «¿Qué regla no puede vivir en el repositorio?»; cierre: «¿cuándo no hace falta un repositorio?» («es opcional», `ARQ:L1799`) |
| T-N2.1.3 | «¿En qué momento lo que cambié en memoria pasa a la base?» (confirmación; vecino: el repositorio, que prepara pero no confirma) | «¿Qué pasa si no confirmo?»; «¿Cuándo la confirmación sube al caso de uso?» |
| T-N2.1.5 | «¿Cómo leo las rutas de una zona sin que nada quede preparado para escribirse?» (consulta sin seguimiento; vecino: la consulta con seguimiento) | «¿Qué devuelve la lectura si en la misma unidad agregué un tramo sin guardar?»; «¿Qué método del repositorio sólo lee?» |

**Metodología.** Se dibuja el diagrama de entidades desde el diccionario y se marcan claves, relaciones y restricciones. Se recorre L16–L18 con sus salidas registradas, sin reejecutar (`N10` §6.2), y se reescribe para el tramo. B: el repositorio y el modelo relacional salen del diccionario. C: la tarea trae como verificación «Domain no cambia de huella» (`ARQ:L1717`).

**Ejemplos.** EJ-N2.1 a EJ-N2.3 (existentes); EJ-N2.7.

### 4.2 U-N2.2 — PostgreSQL con PostGIS desde .NET

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E3, E4 · C3 |
| Objetivo | **Conecta** la aplicación a PostgreSQL, **nombra** la cuenta de cada vía y **declara** una columna de geometría |
| Prerrequisitos | U-N2.1; N6 (base en contenedor) |
| Nivel | T-N2.2.1 esencial («pruebas contra base real», `P:01_PLAN-CUERPO.md:L178`) [E2]. T-N2.2.2 partido: la cuenta App, esencial, porque el compromiso de C trae la «matriz de permisos de la cuenta de la aplicación» y la «separación de cuentas» (`P:01_PLAN-CUERPO.md:L277`) [E2]; las cuentas Técnico y Consulta, complementarias: «cuentas de técnico y de consulta» está en los Bloques de C (misma línea) y «cuentas» en los de la tarea 7 (`P:02_PLAN-ANEXOS.md:L390`) [E2]. T-N2.2.3 complementario: el compromiso es «sin geometría» (`P:01_PLAN-CUERPO.md:L275`; `P:02_PLAN-ANEXOS.md:L390`) [E2] |
| Evaluación | DoD punto 3; tabla vía × permiso |

- **T-N2.2.1 Proveedor de PostgreSQL.** LD lo registra: «proveedor EF Core `Npgsql.EntityFrameworkCore.PostgreSQL`» (`LD/Despliegue/Documentacion-Informe-Despliegue/99-Anexos/Referencias.md:L116`) [E2]. Resuelve cambiar el `UseSqlite` del laboratorio (`LAB/Variantes/Pedidos/Demo/Program.cs:L20`) sin tocar Domain. No es PostGIS.
- **T-N2.2.2 Cuentas de base por vía.** App «no toca geometría, no borra físicamente, no cambia estructura» (esencial); Técnico y Consulta (complementarias) (`P:02_PLAN-ANEXOS.md:L262`) [E2]; pruebas «con la cuenta de cada vía» (`P:01_PLAN-CUERPO.md:L344`) [E2]. No es la autorización por niveles de la aplicación (N3).
- **T-N2.2.3 Geometría persistida.** «PostgreSQL supports spatial data and operations via the PostGIS extension»; paquete `Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite` y llamada `UseNetTopologySuite` (`NPG-NTS`) [E2]. Resuelve que QGIS abra la tabla y que la base calcule el largo (`P:02_PLAN-ANEXOS.md:L260`). No es el SRC ni el tipo geométrico (N9). La extensión: «If you're using EF 6.0, you also need to make sure that the PostGIS extension is installed in your database (later versions do this automatically)» (`NPG-NTS`, 2026-12-06) [E2].

**Preguntas.**

| Tema | Identificadora (vecino que no la responde) | Guías |
| --- | --- | --- |
| T-N2.2.1 | «¿Qué paquete cambio para que el mismo modelo se guarde en el motor del organismo?» (proveedor; vecino: la extensión espacial) | «¿Qué línea de `Program.cs` cambia y cuál no?»; «¿Qué capa no se entera del cambio de motor?» |
| T-N2.2.2 | «¿Con qué identidad escribe cada vía y qué no le dejo hacer?» (cuenta de base; vecino: rol de la aplicación) | «¿Qué no puede la cuenta App y por qué?»; «¿Qué tabla ve QGIS y con qué cuenta?» |
| T-N2.2.3 | «¿Qué hace falta para que la base guarde y mida la línea del tramo?» (geometría persistida; vecino: el SRC, que dice en qué referencia está, N9) | «¿Qué paquete y qué llamada suma la geometría al proveedor?»; «¿Quién calcula el largo, la aplicación o la base?» |

**Metodología.** Tabla vía × permiso. B: sale de la matriz de permisos de la tarea 4 (`P:02_PLAN-ANEXOS.md:L387`). C: es parte de la especificación (N8).

**Ejemplos.** EJ-N2.6 (existente), EJ-N2.10.

### 4.3 U-N2.3 — Evolución versionada del esquema

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E4 · C1, C3, C4 (la superficie como cambio) |
| Objetivo | **Genera** una migración, **la lee** antes de aceptarla, **la aplica** con la actualización local y **explica** por qué no se crea el esquema desde el modelo; en complementario, **produce** el script idempotente |
| Prerrequisitos | U-N2.2; N6 (Git) |
| Nivel | Esencial: «Estructura versionada según el diccionario» es la tarea 7 (`P:01_PLAN-CUERPO.md:L343`) y la base es su compromiso (`P:02_PLAN-ANEXOS.md:L390`) [E2]: T-N2.3.1 y T-N2.3.3. T-N2.3.2, complementario mientras la fase siga SIN VERIFICAR: `EFL` rige entero «desde `candidata`» (`EFL:L74`) [E2]. T-N2.3.4, opcional |
| Evaluación | DoD punto 4: las migraciones aplicadas a una base vacía dejan el esquema; identificación de «migración» frente a «instantánea» |

- **T-N2.3.1 Migración, instantánea y actualización local.** La migración «provides a way to incrementally update the database schema to keep it in sync with the application's data model» (R6 §5) [E2]; la instantánea «se commitea con él y nunca se edita a mano» (`EFL:L87`) [E2]. Se aplica en desarrollo con la actualización local: «For local development, `dotnet ef database update` or `Update-Database` is usually the simplest option» (`MS-APL`) [E2]. Se lee antes de aplicar: «A migration may drop a column when the intent was to rename it» (`MS-APL`) [E2]; igual en `LD/Arquitectura/Organizacion-Estilo-Patrones-Codigo/60-Patrones-de-Codigo/Patrones-de-Acceso-a-Datos.md:L162` [E2]. No es crear el esquema desde el modelo. Contenidos de `IN/Temario-Stack-Dot-NET.md` con su nivel: esenciales L139, L140, L142, L144 y L146; complementarios L141 («Generación de scripts SQL») y L145 («Administración de esquemas entre ambientes»), que van a T-N2.3.2; opcional L143 («Reversión de cambios»), que va a T-N2.3.4 [E2].
- **T-N2.3.2 Historial, script idempotente y *bundle*** (complementario). El historial guarda «una fila por migración aplicada» (`EFL:L85`) [E2]; el script idempotente lo consulta y aplica «only … missing ones» (`MS-APL`) [E2]. No es la versión de la base: la herramienta sabe «*qué migraciones* corrieron, no *en qué versión está la base*» (`EFL:L88`) [E2]. Para E4 se contrastan dos vías con la misma fuente: el script, «when the SQL must be reviewed, modified, archived, or handed to a DBA», y el *bundle*, «For automated deployment, use a migration bundle», que «does not currently provide a way to inspect the SQL it will execute» (`MS-APL`) [E2]. `EFL` adopta el script (`EFL:L126`) [E2]; la elección para la PPS depende de la fase (§8, pregunta 1).
- **T-N2.3.3 Lo que no se hace.** Crear desde el modelo «no escribe el historial: esa base ya no se puede migrar nunca» (`EFL:L261`) [E2]; mezclar caminos da «dos esquemas que se parecen» (`EFL:L262`); «Don't call `EnsureCreatedAsync()` before `MigrateAsync()`» (`MS-APL`) [E2]. LD explica el riesgo de migrar al arrancar (EJ-N2.5) [E2]. La compuerta de cambios pendientes (`EFL:L148`) es `dotnet ef migrations has-pending-model-changes` (`MS-APL`) [E2]; complementaria.
- **T-N2.3.4 La base que dice su versión** (opcional). Tabla de una fila con el número, negativa a arrancar con la base atrasada, clase de reversión (`EFL:L93`, `L115`, §3.2) [E2]. Rige desde `candidata` (`EFL:L74`). Contraste con la realización hermana para SQL Server, que pidió el PO (F13): la migración de `ESQ` §5.1 declara su clase en la cabecera, «-- Reversion: sin-perdida» (`ESQ:L96`) [E2], algo que la herramienta de EF «no expresa» (`EFL:L115`) [E2]. Se lee como contraste de concepto, no como práctica: `ESQ` es SQL Server y `sqlcmd` (`ESQ:L50`) [E2].

**Preguntas.**

| Tema | Identificadora (vecino que no la responde) | Guías |
| --- | --- | --- |
| T-N2.3.1 | «¿Cómo se entera la base de que agregué la superficie al tramo?» (migración; vecino: la instantánea) | «¿Qué busco en la migración antes de aceptarla?»; cierre: «¿cuándo no hacen falta migraciones?» (`diseño`, `VPI:L286`) |
| T-N2.3.2 | «¿Qué le falta a esta base, si no sé cuál fue su última migración?» (script idempotente; vecino: la actualización directa) | «¿Qué dejo archivado para que otro aplique lo mismo?»; «¿Qué pierdo si uso el *bundle* en vez del script?» |
| T-N2.3.3 | «¿Por qué una base creada desde el modelo ya no se puede migrar?» (creación desde el modelo; vecino: la migración inicial) | «¿Por qué el laboratorio usa `EnsureCreated` y el proyecto no?» (EJ-N2.4); «¿Qué avisa que cambié el modelo y no generé la migración?» |
| T-N2.3.4 | «¿Cómo sabe el programa, al arrancar, que la base está en la versión que espera?» (número de esquema; vecino: el historial de migraciones) | «¿Qué dice una migración que no se puede volver?»; «¿Qué recupera la reversión y qué no?» |

**Metodología.** Ciclo esencial: cambiar el modelo, generar, leer y aplicar con la actualización local a una base vacía y a una con la migración anterior. Complementario: producir el script y aplicarlo igual. B: cada migración cita su fila del diccionario. C: la tarea derivada de la especificación verifica «migraciones aplicadas sobre base vacía» y, en complementario, «sin cambios pendientes»; el agente genera y el novel lee antes de aprobar (criterio de esta comisión, sujeto al ciclo que fije N8).

**Ejemplos.** EJ-N2.4, EJ-N2.5 (existentes); EJ-N2.7, EJ-N2.8, EJ-N2.13.

### 4.4 U-N2.4 — Catálogo y semilla repetible

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E2, E4 · C5 |
| Objetivo | **Carga** el catálogo v1 y los datos iniciales dentro de las migraciones, de modo que toda base nueva quede igual |
| Prerrequisitos | U-N2.3; N7 (catálogo, entregable de la tarea 2, R1 §2) |
| Nivel | Esencial: «catálogo v1» (`P:01_PLAN-CUERPO.md:L178`) y «datos iniciales» (`P:02_PLAN-ANEXOS.md:L390`) [E2] |
| Evaluación | E2 y el «rechazo de datos inválidos según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`) [E2]; aplicar las migraciones a una base vacía deja el catálogo, y volver a aplicarlas no lo duplica |

- **T-N2.4.1 Semilla dentro de la migración.** «datos iniciales repetibles» (R1 §3, ítem 5). **Mecanismo único:** operaciones de datos en la migración, que viajan con cualquier vía de aplicación de U-N2.3. Dos fuentes: `EFL` pone las «semillas» en «SQL a mano dentro de una migración» (`EFL:L137-L139`) [E2]; Microsoft: «Use a SQL script when review or DBA execution is required and seed data is represented by migration operations instead», y los datos que el modelo administra (`HasData`) se convierten en «`InsertData`, `UpdateData`, and `DeleteData` operations when a migration is scaffolded» (`MS-SEED`) [E2]. Qué no es: `UseSeeding` y `UseAsyncSeeding`, que el script no ejecuta («SQL script … Runs EF seeding delegates: No», `MS-APL`; «SQL script executed by an external SQL tool: None», `MS-SEED`) [E2]; tampoco son datos de prueba (N5) ni datos reales de SigmaVial (K22). Límite: este camino exige fijar la clave aunque la genere la base y es «most useful for static data that's not expected to change outside of migrations» (`MS-SEED`) [E2].
- **T-N2.4.2 Catálogo cerrado con código estable** (R3 §4.3) [E2]. Resuelve que E2 tome valores válidos y la base rechace los demás. Es el caso que el límite de T-N2.4.1 admite: dato estático con clave fija. No es el catálogo definitivo: el de la idea «no es el definitivo» (R3 §4.7).
- **T-N2.4.3 Datos iniciales de la red.** «≥ 1 ruta con tramos» desde la exportación del SAER (`P:01_PLAN-CUERPO.md:L343`) [E2]; el formato y el tamaño de esa exportación: SIN VERIFICAR (si no cabe en el límite de T-N2.4.1, §8, pregunta 5). En la guía, datos sintéticos con el formato de `S:03_DOMINIO.md` (`N10` §3.4).

**Preguntas.**

| Tema | Identificadora (vecino que no la responde) | Guías |
| --- | --- | --- |
| T-N2.4.1 | «¿Cómo arranco una base nueva con lo mínimo para trabajar, siempre igual?» (semilla; vecino: la migración que sólo crea estructura) | «¿Qué pasa si aplico dos veces las migraciones con la semilla?»; «¿Por qué la semilla no va en `UseSeeding` si aplico con script?» |
| T-N2.4.2 | «¿Qué valores puede tomar el tipo de bacheo, y quién impide los demás?» (catálogo cerrado; vecino: la validación de la pantalla) | «¿Qué valor del bacheo rechaza la base y dónde está escrito?»; «¿Qué pasa con los datos si cambio el código de un valor?» |
| T-N2.4.3 | «¿Con qué red mínima arranca el sistema para poder cargar un tramo?» (datos iniciales; vecino: el catálogo, que no es red) | «¿De dónde sale la primera ruta?»; «¿Qué dato sintético reemplaza al real en la guía?» |

**Metodología.** B: el catálogo de la tarea 2 se transcribe a operaciones de datos en la migración. C: el catálogo está en la especificación y la semilla se verifica aplicando dos veces.

**Ejemplos.** EJ-N2.9.

### 4.5 U-N2.5 — Trazabilidad y baja lógica

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E2, E3 · C5 |
| Objetivo | **Diseña** fecha, autor y baja lógica, y **muestra** con una prueba por vía que se cumplen |
| Prerrequisitos | U-N2.2, U-N2.3; T-N2.1.5; N3 (quién es el autor en la aplicación) |
| Nivel | T-N2.5.1 esencial «desde la aplicación» (`P:01_PLAN-CUERPO.md:L178`) y complementario desde QGIS, «QGIS en B1» (`P:02_PLAN-ANEXOS.md:L261`) [E2]. T-N2.5.2 complementario: la baja lógica está en la columna «Qué aborda en los Bloques 1 y 2» de A y de B (`P:01_PLAN-CUERPO.md:L275-L276`) y en «Etapa base completa + baja lógica» (`P:02_PLAN-ANEXOS.md:L294`) [E2] |
| Evaluación | DoD punto 5; las pruebas «fecha y autor, suplantación … la aplicación no pisa a QGIS» (`P:01_PLAN-CUERPO.md:L344`) [E2], escritas en N5. Baja lógica: «desaparece de consultas y mapa, se conserva en la base» (`P:02_PLAN-ANEXOS.md:L219`) [E2] |

- **T-N2.5.1 Fecha y autor.** «Alta y última modificación: fecha (servidor) y autor (persona, nombre de cuenta), por panel, API o QGIS; sin suplantación, con prueba; sin valores anteriores» (`P:02_PLAN-ANEXOS.md:L261`) [E2]. No es historial de valores. Como QGIS escribe sin la aplicación, la regla no puede vivir sólo en ella; el Plan dice que «parte de las reglas viven en la base» (`P:01_PLAN-CUERPO.md:L237`) [E2]. El mecanismo lo decide el ADR de la tarea 3; el temario lo pregunta [C]. Si es SQL a mano, va dentro de una migración (`EFL` §3.3) [E2].
- **T-N2.5.2 Baja lógica** (complementario). «Marca de inactividad que conserva el registro» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L85`) [E2]; la cuenta App «no borra físicamente». En EF Core, los inactivos se filtran con un filtro global: «Global query filters can be used to filter out soft-deleted rows by default», declarado con `HasQueryFilter` y desactivado en una consulta con `IgnoreQueryFilters` (`MS-QF`) [E2]. Qué no es: el borrado. El filtro actúa en las consultas de EF; QGIS lee las tablas sin pasar por la aplicación (`P:01_PLAN-CUERPO.md:L233`) [E2], así que cómo la baja «desaparece del mapa» en QGIS queda fuera del filtro.

**Preguntas.**

| Tema | Identificadora (vecino que no la responde) | Guías |
| --- | --- | --- |
| T-N2.5.1 | «¿Quién cambió este tramo y cuándo, aunque haya sido desde QGIS?» (trazabilidad; vecino: historial de valores) | «¿Qué fecha vale, la del cliente o la del servidor?»; «¿Qué prueba muestra que nadie firma por otro?» |
| T-N2.5.2 | «¿Cómo retiro un activo sin perder que existió?» (baja lógica; vecino: borrado) | «¿Qué consulta todavía ve el tramo dado de baja, y por qué?»; «¿Qué cuenta no puede borrar físicamente?» |

**Metodología.** B: la regla sale de la historia y del ADR. C: la especificación trae los casos «dado, cuando, entonces» y N5 los convierte en pruebas.

**Ejemplos.** EJ-N2.11.

### 4.6 U-N2.6 — Respaldo y restauración

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E4 · C3 |
| Objetivo | **Respalda** la base y **la restaura** en un contenedor limpio con permisos intactos |
| Prerrequisitos | U-N2.2, U-N2.3; N6 |
| Nivel | Complementario: «respaldo» está en los Bloques de la tarea 7 (`P:02_PLAN-ANEXOS.md:L390`) [E2] |
| Evaluación | «Restauración en contenedor limpio con permisos intactos» (`P:02_PLAN-ANEXOS.md:L228`) [E2] |

- **T-N2.6.1 Volcado lógico.** «a file with SQL commands that, when fed back to the server, will recreate the database in the same state» (`PG-DUMP`) [E2]. No es una migración: copia estructura y datos.
- **T-N2.6.2 Restauración.** Texto con `psql`; los demás formatos con `pg_restore` (`PG-DUMP`) [E2]. Que los permisos sobrevivan exige las cuentas en el destino: «Before restoring an SQL dump, all the users who own objects or were granted permissions on objects in the dumped database must already exist» (`PG-DUMP`, 2026-12-06) [E2].

**Preguntas.**

| Tema | Identificadora (vecino que no la responde) | Guías |
| --- | --- | --- |
| T-N2.6.1 | «¿Cómo vuelvo a tener la base de ayer si hoy se rompe?» (respaldo; vecino: la reversión de una migración, que «no recupera datos pisados», `EFL:L115`) | «¿Cómo sé que el respaldo sirve sin restaurarlo?»; «¿Qué trae el volcado que la migración no trae?» |
| T-N2.6.2 | «¿Qué tiene que existir en el contenedor limpio antes de cargar el volcado?» (restauración; vecino: el volcado) | «¿Qué cuenta necesito para restaurar?»; «¿Con qué herramienta restauro cada formato?» |

**Metodología.** Práctica con V-OPS sobre el entorno de N6; B y C no difieren.

**Ejemplos.** EJ-N2.12.

## 5. Tabla consolidada de ejemplos

Rutas existentes verificadas con `ls` y `grep` el 2026-12-06 [E1]. Estados según `N10` §6: un existente «sin salida registrada» cuenta como A CONSTRUIR para G2.

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N2.1 | T-N2.1.2 | puntual | existente, con salida | `ARQ` §5.3 (L1713); `LAB/capturas/L16-compilar-con-efcore.txt`, `L17-mismo-contrato.txt` (huella de Domain, `ARQ:L1717`) | E1 | Cambiar el repositorio del tramo |
| EJ-N2.2 | T-N2.1.3 | puntual | existente, con salida | `ARQ` §5.5 (L1797); `LAB/capturas/L18-sin-savechanges.txt`, `L18-corregido-con-savechanges.txt` | E1 | El error de no confirmar |
| EJ-N2.3 | T-N2.1.3 | puntual | existente, con salida | `LAB/Variantes/Pedidos/` (`Application/Common/IUnitOfWork.cs`); `LAB/Variantes/capturas/V02-registrar-pedido.txt` (`ARQ:L1526`) | E2 | Alta que escribe varias cosas juntas |
| EJ-N2.4 | T-N2.3.3 | contraste | existente | `LE/src/MovilidadUrbana.Web/Infrastructure/Persistence/DatabaseInitializer.cs:L10-L11`: «Se usa `EnsureCreated` y no migraciones a propósito: el laboratorio no versiona el esquema»; igual `LAB/Variantes/Pedidos/Demo/Program.cs:L34` | — | Cuándo vale no migrar |
| EJ-N2.5 | T-N2.3.2–3 | texto | existente, sin código | `…/Patrones-de-Acceso-a-Datos.md:L162-L164`; `…/Deployment-Guide.md:L200`, `L331` | E4 | Lectura previa a EJ-N2.7 |
| EJ-N2.6 | T-N2.2.1 | texto sintético | existente, sin salida registrada | `…/Pruebas-de-API.md:L263` (`UseNpgsql`; «una base por clase de prueba», L161) | E1 | Base real de prueba (N5) |
| EJ-N2.7 | T-N2.1.4, T-N2.1.1, T-N2.1.5, T-N2.3.1 | puntual | A CONSTRUIR | Zona, ruta y tramo en PostgreSQL desde el diccionario: claves, relaciones y restricción de catálogo; primera migración, instantánea y actualización local sobre base vacía; lectura sin seguimiento de las rutas de una zona; salida capturada. Esencial | E1, E4 | La fila del tramo |
| EJ-N2.8 | T-N2.3.1, T-N2.3.2 | puntual | A CONSTRUIR | Superficie del tramo como cambio aditivo aplicado sobre base con la primera (esencial); script idempotente y compuerta de cambios pendientes en rojo y en verde (complementarios) | E1 · C4 | Evolución sin pérdida |
| EJ-N2.9 | T-N2.4 | puntual | A CONSTRUIR | Catálogo v1 del bacheo y una ruta con tramos sintéticos como operaciones de datos en la migración; migraciones aplicadas dos veces sin duplicar; rechazo fuera de catálogo | E2 | Catálogo cerrado (R3 §4.3) |
| EJ-N2.10 | T-N2.2.3 | puntual | A CONSTRUIR | Geometría del tramo con PostGIS y `UseNetTopologySuite`; largo calculado. SRC y tipo, de N9 | E3 | Tramo ubicado en el mapa (R3 §4.1) |
| EJ-N2.11 | T-N2.5 | puntual | A CONSTRUIR | Fecha y autor (esencial desde la aplicación) y baja lógica con filtro global (complementaria), con prueba por vía contra PostGIS real (N5) | E2, E3 | Quién registró cada observación |
| EJ-N2.12 | T-N2.6 | puntual | A CONSTRUIR | `pg_dump` y restauración en contenedor limpio: demostración de que, con las cuentas creadas antes (`PG-DUMP`), los permisos quedan intactos | E4 | Continuidad de lo relevado |
| EJ-N2.13 | T-N2.3.3 | contraejemplo | A CONSTRUIR | `EnsureCreated` y después `MigrateAsync`: salida capturada de la falla que anuncia `MS-APL` | — | No mezclar caminos |
| EJ-N2.I | U-N2.2–U-N2.6 | integración | A CONSTRUIR | «Migrar, sembrar, levantar» desde cero en otra computadora, con N6 y NI; la semilla viaja en las migraciones (T-N2.4.1) y la vía para E4 sale del contraste de T-N2.3.2 | E4 | Base del caso conducido E1 → E2 (`N10` §3.5) |

`…/` abrevia `LD/Arquitectura/Organizacion-Estilo-Patrones-Codigo/60-Patrones-de-Codigo/` (Patrones), `LD/Documentacion-Tecnica/Creacion-Guias-Tecnicas/50-Operativa/` (Deployment) y `LD/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/` (Pruebas).

## 6. Dependencias

| Dir. | Con | Qué | Frente a `MAPA` §3 |
| --- | --- | --- | --- |
| Toma | N1 | Entidades, puertos, *composition root* | Coincide |
| Toma | N7 | Diccionario (T3) y catálogo (T2) | **Diferencia declarada:** el mapa no traza N7 → N2; ambos son entregables de N7 (R1 §2). **Frontera para la integración:** N2 enseña cómo el diccionario se vuelve esquema (T-N2.1.4); quién enseña a escribir el diccionario no está asentado: N1 lo delega a «N2 y N7» (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L39`) [E2] y el documento de N7 no lo nombra [E1: `grep -c -i diccionario 07-Desarrollo-Tradicional-Scrum.md` = 0] (§8, pregunta 6) |
| Toma | N6 | PostgreSQL en contenedor y Git | **Diferencia declarada:** el mapa traza sólo N2 → N6; el orden de estudio (N6 antes que N2) y EJ-N2.I resuelven el ciclo |
| Toma | N3 | Identidad del autor para U-N2.5 | **Diferencia declarada:** el mapa traza sólo N2 → N3 |
| Entrega | N3, N9, N5, N6 | Esquema y repositorios, con su consulta de sólo lectura (T-N2.1.5), que N3 expone; geometría persistida; base real, semilla y cuentas; la secuencia migrar, sembrar, restaurar | Coincide |
| Entrega | N8 | Tarea de persistencia con su verificación | No trazada; N8 decide si la toma |

## 7. Contradicciones asignadas (K4, K5, K6)

### 7.1 K4 — El Knowledge pedido es para SQL Server; el Plan fija PostgreSQL

**Hechos.** `ESQ` declara «SQL Server 2019+, `sqlcmd`» (`ESQ:L50`) y «No se lee solo» (`ESQ:L25`) [E2]. Su padre se carga con «persistencia SQL Server por procedimientos almacenados y DataManager» (`MSV:L7`) y se presenta como «una de las dos realizaciones de igual rango»; la otra es `Knowledge-Versionado-Esquema-Base-De-Datos-EF-Layer.md`, y «No se cargan los dos» (`MSV:L31-L35`) [E2]. Esa otra existe [E1: `ls KB | grep -i -E 'migra|ef'`], su medio es «.NET con Entity Framework Core Migrations, sobre cualquier proveedor relacional soportado» (`EFL:L72`) [E2]. El Plan fija PostgreSQL (`P:01_PLAN-CUERPO.md:L233`) [E2].

**Resolución.** El temario carga **`EFL` como realización** y `VPI` como contrato; `MSV` y `ESQ` quedan como contraste. Fundamento: la regla del padre, una sola realización «según su ADR de persistencia» (`MSV:L31-L35`) [E2], aplicada a la persistencia que fija el Plan (`P:01_PLAN-CUERPO.md:L233`) [E2]. F13 (`001:L64`) [E4] sostiene que `ESQ` se cargue y se lea, no que sea la realización: por eso `ESQ` entra como contraste. Pasa a la guía lo que es contrato y no medio: el registro en la base y no en el repositorio (`MSV:L382-L385`), la separación entre migración y herramienta (`MSV:L392-L398`) y el paso que borra en otro release (`MSV:L435`) [E2]. `ESQ` aporta un contraste, con nivel opcional: la clase de reversión declarada en la cabecera de la migración (`ESQ` §5.1, `L96`), en T-N2.3.4 [E2]. Fuera de las siglas (§0), de la exclusión de `sqlcmd` (§1.4) y de esta sección, T-N2.3.4 es el único tema que cita `ESQ`.

**Trámite.** `002` §6 lista `Migraciones-SQL-Versionadas-Esqueletos` 2.1 como convención de contenido y prevé `Excepcion-A-Un-Conocimiento` «si una comisión propone no seguir una convención» [E4]. No usar `ESQ` como realización choca con el Plan (`ESQ:L50` frente a `P:01_PLAN-CUERPO.md:L233`) [E2], y la propia regla del padre manda una sola realización (`MSV:L31-L35`) [E2]. Si eso es seguir la convención o exceptuarla no lo decide este núcleo: la ficha de `Excepcion-A-Un-Conocimiento` §5.1 queda **elevada** a la integración (§8, pregunta 7). Mientras se decide, rige esta resolución como provisoria.

**Límite.** `EFL` «no está medida, está derivada» (`EFL:L27-L28`) [E2]: sus criterios no se presentan como práctica probada; lo que los toque va A CONSTRUIR con salida capturada.

### 7.2 K5 — Ejemplos con `EnsureCreated` y SQLite; el Plan pide estructura versionada en PostGIS

**Hechos.** El laboratorio usa `Database.EnsureCreated()` y aclara «(en un proyecto real se usan migraciones)» (`ARQ:L1717`) [E2]; LE lo hace «a propósito» (EJ-N2.4) [E2]. El Plan pide «Estructura versionada» (`P:01_PLAN-CUERPO.md:L343`) [E2]; `EFL` llama a crear desde el modelo «el error más frecuente y el más caro» (`EFL:L261`) [E2]; `VPI` admite no migrar sólo en `diseño` (`VPI:L286`) [E2].

**Resolución.** La contradicción es de **fase**, no de contenido: los ejemplos están en una fase que recrea la base, y lo declaran. Por «comportamiento no es restricción» (Mesa §3.3) [E4], no obligan al temario. EJ-N2.1 a EJ-N2.3 se usan sólo para mapeo y confirmación; EJ-N2.4 como contraste explícito; U-N2.3 entera se construye sobre PostgreSQL (EJ-N2.7, EJ-N2.8), también porque SQLite no genera scripts idempotentes (`MS-APL`) [E2].

### 7.3 K6 — Ninguna ficha relevó los Knowledge de migraciones

**Resuelta aquí.** Leí por secciones `MSV` (§0, §1, §2.1, §4, §7), `ESQ` (§0–§4, §6, §7), `EFL` (§0–§7) y `VPI` §2.8 [E1: `grep -n '^#'` y `sed -n`, 2026-12-06]. El hallazgo que cambia el núcleo es `EFL`, que el mapa no nombra (`MAPA` §2, N2, «Fuentes»). No leí `KB/Knowledge-Release-Y-Despliegue-Versionado.md` (el acto de desplegar, `MSV:L36`): SIN VERIFICAR y fuera de un novel de 60 h.

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Tipo | Depende de |
| --- | --- | --- | --- |
| 1 | Guía U-N2.3 «Migraciones versionadas con EF Core sobre PostgreSQL» con EJ-N2.7, EJ-N2.8 y EJ-N2.13, salida capturada y SDK fijo | guía + ejemplos | N6 |
| 2 | Guía U-N2.1 que va del diccionario al esquema y adapta `ARQ` §5.3–§5.5 al tramo, con la consulta de sólo lectura | guía | N1, N7 |
| 3 | EJ-N2.9 (semilla) y EJ-N2.11 (trazabilidad) | ejemplos | N7, N3, N5 |
| 4 | EJ-N2.I «migrar, sembrar, levantar» | prueba de concepto | N6, NI |
| 5 | EJ-N2.10 (geometría) y EJ-N2.12 (respaldo) | ejemplos | N9, N6 |

**Preguntas para la integración:**

1. ¿En qué fase (`VPI:L286-L288`) está el producto de la PPS? Decide si T-N2.3.4 deja de ser opcional. SIN VERIFICAR.
2. ¿Qué mecanismo deja fecha y autor cuando escribe QGIS? Lo decide el ADR de la tarea 3 (§4.5).
3. ¿N9 fija el SRC único, hoy «(dato a completar)» (`P:02_PLAN-ANEXOS.md:L260`)? Sin él, no hay EJ-N2.10.
4. ¿El Plan T-24 (K16) cambia la tarea 7? Las anclas de este núcleo son del corte T-22.
5. ¿La exportación del SAER para los datos iniciales (`P:01_PLAN-CUERPO.md:L343`) cabe en el límite de las operaciones de datos en la migración, «static data» (`MS-SEED`)? Formato y tamaño, SIN VERIFICAR (T-N2.4.3).
6. ¿Qué núcleo enseña a escribir el diccionario v1 (tarea 3)? N2 enseña su paso a esquema (T-N2.1.4); N1 lo delega a N2 y N7, y N7 no lo nombra (§6).
7. **Elevada:** ¿no usar `ESQ` como realización requiere la ficha de `Excepcion-A-Un-Conocimiento`, o es cumplir la regla del padre (`MSV:L31-L35`)? (§7.1, «Trámite»).

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `001`; `002` §1–§5; `MAPA` §0–§5; `N10` §3–§6; R1 §1–§5, R2 §3–§4, R3 §2, §4, R6 §3.3, §5 | Pedido, restricciones, núcleo, forma y relevamiento |
| `P:01_PLAN-CUERPO.md:L178`, `L233`, `L237`, `L275`–`L277`, `L338`–`L339`, `L343`, `L344` | Compromiso, motor, reglas en la base, porciones A, B y C, tareas 2 y 3, tarea 7, pruebas por vía |
| `P:02_PLAN-ANEXOS.md:L128`, `L206`, `L219`, `L222`, `L228`, `L239`, `L260`–`L262`, `L294`, `L386`, `L387`, `L390` | Cuenta de técnico por bloque, E2, baja lógica, código repetido, restauración, DoD, modelo, trazabilidad, cuentas, etapa base, tareas 3, 4 y 7 |
| `IN/Temario-Stack-Dot-NET.md:L125-L146`; `IN/Temario-SDD-En-Dot.NET.md:L107-L110` | Contenidos importados con su nivel; modelado relacional |
| `P:05_GLOSARIO-Y-REFERENCIAS.md:L85`; `S:07_MODELO-DE-DATOS.md:L80` | Baja lógica; tramo como eje |
| `MSV`, `ESQ`, `EFL`, `VPI` (líneas en §4 y §7) | Versionado del esquema |
| `ARQ`, `LAB/`, `LE/`, `LD/` (rutas en §5) | Ejemplos y textos existentes |
| `MS-APL`; `NPG-NTS`; `PG-DUMP` | Despliegue de migraciones; PostGIS desde EF Core; volcado y restauración |
| `MS-SEED`; `MS-QF`; `MS-TRK` | Semilla en la migración; filtro de bajas; consulta sin seguimiento |

## 10. Lo que revisé y está bien

1. El tramo como eje (`MAPA` §2, N2) coincide en el Plan («Tramo al centro», `P:02_PLAN-ANEXOS.md:L260`) y en SigmaVial (`S:07_MODELO-DE-DATOS.md:L80`); comprobado con `sed -n` el 2026-12-06.
2. Que LD no tiene `.sql` ni guía de migraciones (R2 §3) se sostiene. Matiz: LD nombra Npgsql (EJ-N2.6; `Referencias.md:L116`), que R2 no buscó; PostGIS sigue ausente [E1: `grep -rn -i -E 'postgis|npgsql'` en `LD/`].
3. `E:00:L214` (R3) coincide con el clon (`DatabaseInitializer.cs:L10`, `L25`) [E1: `grep -n`].

## 11. Control de cambios

| Versión | Fecha | Quién | Qué cambió |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N2 | Comisión: documento inicial |
| 1.1 | 2026-12-06 | aplicador N2 | Aplica la refutación (`02-Persistencia-Y-Esquema-Versionado.refutacion.md`); detalle en `02-Persistencia-Y-Esquema-Versionado.aplicacion.md`. **H-N2.1:** semilla como operaciones de datos en la migración (T-N2.4.1, U-N2.4, EJ-N2.9, EJ-N2.I). **H-N2.2:** T-N2.1.4 del diccionario al esquema relacional; §1.4 ya no excluye L108-L109; frontera N2/N7 en §6 y §8. **H-N2.3:** T-N2.1.5 consulta de sólo lectura; filtro de bajas en T-N2.5.2. **H-N2.4:** cuenta App esencial, Técnico y Consulta complementarias; baja lógica complementaria con la cláusula L219 como evaluación. **H-N2.5 (en parte):** §7.1 corrige la frase sobre `ESQ` y la clase del ancla, da a `ESQ` §5.1 su contraste en T-N2.3.4 y eleva la excepción (§8, pregunta 7). **H-N2.6:** actualización local esencial; script idempotente complementario; contraste script frente a *bundle* para E4 (§2, U-N2.3). **H-N2.7:** nivel por ítem en las listas importadas y en EJ-N2.8. **H-N2.8:** identificadora y dos guías en cada tema. **H-N2.9:** citas literales de `PG-DUMP` (T-N2.6.2, EJ-N2.12) y de `NPG-NTS` (T-N2.2.3). **H-N2.10:** cada término de §1.4 con su fuente |

Sigue: integración (WF3) · presidencia
