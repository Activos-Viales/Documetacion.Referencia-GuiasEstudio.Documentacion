# Persistencia y evolución versionada del esquema

**Foco del temario:** A · Arquitectura Clean en .NET (capa Infrastructure).
**Versión:** 1.0 · **Fecha:** 2026-12-06
**Origen:** núcleo N2 v1.1 (`OUTPUTs/Bitacoras/Nucleos/02-Persistencia-Y-Esquema-Versionado.md`) y su entrada en el temario (`ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, §5.1.2), expediente `0001-Temario-Activo-Viales`.

## Índice

0. [Anclas y marcas](#0-anclas-y-marcas)
1. [Propósito, alcance y lugar en el temario](#1-propósito-alcance-y-lugar-en-el-temario)
2. [Mapa conceptual y cadena de preguntas](#2-mapa-conceptual-y-cadena-de-preguntas)
3. [Unidades y temas](#3-unidades-y-temas)
4. [Ejemplos](#4-ejemplos)
5. [Evaluación y nivel](#5-evaluación-y-nivel)
6. [Relación con otros temas](#6-relación-con-otros-temas)
7. [Insumos para la segunda instancia](#7-insumos-para-la-segunda-instancia)
8. [Fuentes y diferencias entre el núcleo y el artefacto](#8-fuentes-y-diferencias-entre-el-núcleo-y-el-artefacto)

## 0. Anclas y marcas

Raíz: `/vm_ext/workspaces/workspace-dev`. Anclas: [E1] comando con salida; [E2] cita con archivo y línea; [E3] contraejemplo; [E4] regla del encargo; [C] conjetura, que sólo funda una pregunta. Marcas: **existente**, **A CONSTRUIR**, **ILUSTRATIVO**, **SIN VERIFICAR**; un existente «sin salida registrada» cuenta como A CONSTRUIR hasta pasar la compuerta de ejecución.

| Sigla | Ruta o significado |
| --- | --- |
| `CT/`, `IN/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `CT/INPUTs/` |
| `MAPA`, `N10` | `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`; `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md` |
| `P:`, `S:` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/` (el Plan: `01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md`); `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/indexes/` |
| `KB/` | `IA/IA.Knowledge.Base/Knowledges/`: `MSV` = `Knowledge-Migraciones-SQL-Versionadas.md` (padre); `ESQ` = `…-Esqueletos.md` (SQL Server; el que nombró quien pidió el temario, F13); `EFL` = `Knowledge-Versionado-Esquema-Base-De-Datos-EF-Layer.md` (EF Core); `VPI` = `Knowledge-Versionado-Producto-Integral.md` |
| `LD/`, `ARQ`, `LAB/`, `LE/` | `LAB/Lab-Documentos/Lab-Documentos/Guides/`; `LD/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`; `LD/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`; `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/` |
| `R1` … `R6` | Relevamientos de la mesa, `CT/OUTPUTs/Bitacoras/Relevamiento/` (`R1-Proyecto-SigmaVial-Y-Plan.md`, `R3-Lab-E2E-Y-Lab-Ideas.md`, `R6-Fuentes-Externas.md`, …); se citan por sección |
| Web (2026-12-06) | `MS-*`: learn.microsoft.com/en-us/ef/core/ `managing-schemas/migrations/applying` (APL), `modeling/data-seeding` (SEED), `querying/filters` (QF), `querying/tracking` (TRK); `NPG-NTS`: npgsql.org/efcore/mapping/nts.html; `PG-DUMP`: postgresql.org/docs/current/backup-dump.html |

`…/` abrevia `LD/Arquitectura/Organizacion-Estilo-Patrones-Codigo/60-Patrones-de-Codigo/` (Patrones), `LD/Documentacion-Tecnica/Creacion-Guias-Tecnicas/50-Operativa/` (Deployment) y `LD/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/` (Pruebas).

## 1. Propósito, alcance y lugar en el temario

### 1.1 Propósito y realización elegida

Este tema enseña **dónde vive el dato** y **cómo cambia su estructura sin perder la cuenta**. Es la capa Infrastructure, con «EF Core types (`DbContext`, `Migration`), Repositories» (R6 §3.3) [E2], que realiza las entidades y puertos del tema de arquitectura (`MAPA` §3). Con B, cada migración realiza una fila del diccionario (tarea 3, `P:02_PLAN-ANEXOS.md:L386`); con C (SDD), nace de una especificación cuya forma fija el tema de SDD, y este tema fija qué se verifica.

**Realización.** La de EF Core (`EFL`); `ESQ` sólo como contraste, sin ficha de excepción [E2]: `MSV` se carga con «persistencia SQL Server por procedimientos almacenados y DataManager» (`MSV:L7`), `ESQ` tras el padre (`ESQ:L7`), el Plan fija «PostgreSQL con PostGIS» (`P:01_PLAN-CUERPO.md:L233`), la ficha nace al «Dejar de seguir un documento que rige» (`KB/Knowledge-Excepcion-A-Un-Conocimiento.md:L92-L93`) y el padre manda cargar **una** realización: «No se cargan los dos» (`MSV:L31-L35`). `MSV` y `ESQ` no cumplen su condición de carga, así que no rigen la realización: tomar `EFL` aplica la regla del padre, no se aparta de ella. Es decisión del temario para sus ejemplos; el ADR de persistencia del proyecto es del proyecto. F13 se cumple porque la mesa leyó `ESQ` y el temario lo usa como contraste (T-N2.3.4), único tema que lo cita.

El temario carga **`EFL` como realización** y `VPI` como contrato. El medio de `EFL` es «.NET con Entity Framework Core Migrations, sobre cualquier proveedor relacional soportado» (`EFL:L72`) [E2]. De `MSV` pasa a la guía lo que es contrato y no medio: el registro en la base y no en el repositorio (`MSV:L382-L385`), la separación entre migración y herramienta (`MSV:L392-L398`) y el paso que borra, en su propio archivo y en otro release (`MSV:L435`) [E2]. **Límite:** `EFL` «no está medida, está derivada» (`EFL:L27-L28`) [E2]: sus criterios no se presentan como práctica probada, y lo que los toque va A CONSTRUIR con salida capturada.

**Laboratorio y Plan.** El laboratorio usa `Database.EnsureCreated()` y aclara «(en un proyecto real se usan migraciones)» (`ARQ:L1717`); el Plan pide «Estructura versionada» (`P:01_PLAN-CUERPO.md:L343`); `EFL` llama a crear desde el modelo «el error más frecuente y el más caro» (`EFL:L261`); `VPI` admite no migrar sólo en `diseño` (`VPI:L286`) [E2]. La diferencia es de **fase**, no de contenido: los ejemplos están en una fase que recrea la base y lo declaran; por «comportamiento no es restricción», no obligan al temario (§4.1).

### 1.2 Capacidades, escenarios y contextos

| Capacidad (R1 §3) | Ancla [E2] | Unidad |
| --- | --- | --- |
| 5. PostgreSQL con PostGIS, estructura versionada, datos iniciales repetibles | `P:01_PLAN-CUERPO.md:L233`, `L343` | U-N2.2 a U-N2.4 |
| 12. Modelado de dominio y datos («diccionario, diagrama de entidades, catálogo») | `P:01_PLAN-CUERPO.md:L338-L339` | U-N2.1 (del diccionario al esquema, y cómo se escribe el v1), U-N2.4 |
| 13. Fecha y autor desde panel, API y QGIS | `P:02_PLAN-ANEXOS.md:L261` | U-N2.5 |
| 14. Respaldo y restauración | `P:02_PLAN-ANEXOS.md:L228` | U-N2.6 |

Modelo del Plan: «Tramo al centro (ruta → zona; elementos cuelgan del tramo)» (`P:02_PLAN-ANEXOS.md:L260`) [E2], como en SigmaVial (`S:07_MODELO-DE-DATOS.md:L80`).

- **Escenarios:** E1 alta del tramo con superficie; E2 bacheo con valores de catálogo; E3 QGIS, que escribe en la misma base sin la aplicación («QGIS abre las tablas directamente como capas», `P:01_PLAN-CUERPO.md:L233`); E4 sistema levantado desde cero.
- **Contextos:** C1 (B o C), C3 (60 h o Bloques), C4 (superficie), C5 (estado de carga). **Actores:** practicante A, cuyo compromiso es el «tramo con tipo de superficie … sin geometría» (`P:01_PLAN-CUERPO.md:L275`) [E2]; practicante C, trazabilidad (R1 §5); cuentas App, Técnico y Consulta (`P:02_PLAN-ANEXOS.md:L262`).

### 1.3 Prerrequisitos y exclusiones

Prerrequisitos de otros temas: U-N1.3, U-N1.4, diccionario v1 y catálogo, U-N6.1, U-N6.2 y, sólo para la prueba de autor, U-N3.6.

**Lugar en el recorrido** (temario §4.3 y §7; horas e incrementos del **corte T-22**: si rige T-24, se rehacen). En la tarea 3, hasta las 32 h, U-N2.1 (del diccionario al esquema); en T6–T7, hasta las 51 h, U-N2.2 → U-N2.3 → U-N2.4, y U-N2.5 (columnas de fecha y autor) → U-N3.6 → prueba de autor de U-N2.5. Incrementos del caso de estudio: **I0** U-N2.1; **I2** (porción A, tramo con superficie) U-N2.1 a U-N2.3; **I3** (porción B, bacheo con catálogo) U-N2.1, U-N2.4; **I4** (porción C, autor sin suplantación) U-N2.5; **I5** (cierre desde cero) U-N2.2 a U-N2.4 vía EJ-N2.I; **I6** (Bloque 1) U-N2.2 (geometría), U-N2.5 (baja lógica), U-N2.6.

Fuera: la geometría como concepto (mapas; este tema sólo la persiste); la identidad de la aplicación (API); pruebas y contenedores; SQLite local y sincronización (`IN/Temario-Stack-Dot-NET.md:L164-L171`; R3 §4.5), que van con el cliente MAUI (tema de interfaz); SQL Server, procedimientos almacenados (`IN/Temario-SDD-En-Dot.NET.md:L107`, `L110`) y `sqlcmd` (`ESQ:L50`) [E2]. «Modelado relacional» e «Índices y restricciones» (`L108-L109`) [E2] no dependen del motor y quedan dentro (T-N2.1.4).

## 2. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  DIC[Diccionario · desarrollo tradicional] -->|claves, relaciones, restricciones| CFG
  ENT[Entidad · arquitectura] -->|se mapea desde afuera| CFG[DbContext y configuración]
  PUE[Puerto de repositorio · arquitectura] -->|lo implementa| REP[Repositorio en Infrastructure]
  CFG --> REP
  REP -->|SaveChangesAsync| PG[(PostgreSQL + PostGIS)]
  REP -->|consulta sin seguimiento| PG
  CFG -->|diferencia contra la instantánea| MIG[Migración]
  MIG -->|actualización local · script revisado o bundle| PG
  CAT[Catálogo y datos iniciales] -->|operaciones de datos en la migración| MIG
  TRZ[Fecha, autor, baja lógica] --> PG
  PG -->|volcado y restauración| RES[Respaldo]
  PG -->|base real| N5[Testing]
  PG -->|geometría| N9[Mapas y GIS]
  MIG -->|migrar, sembrar, levantar| N6[Entorno]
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

**Orden de unidades:** U-N2.1 → U-N2.2 → U-N2.3 → {U-N2.4 → U-N2.5; U-N2.6}. Lo versionado va sobre PostgreSQL, pues SQLite no genera scripts idempotentes (`MS-APL`) [E2].

## 3. Unidades y temas

Cada unidad lleva los campos de `N10` §5.1; cada tema, los de §5.2. **Nivel** (`N10` §5.4): esencial si lo pide el compromiso de 60 h (`P:01_PLAN-CUERPO.md:L178`) o la tarea 7, «base, datos iniciales sin geometría, alta de usuarios» (`P:02_PLAN-ANEXOS.md:L390`); complementario si lo piden los Bloques, «capas, cuentas, QGIS, guía, respaldo» (misma línea), o las porciones (`P:01_PLAN-CUERPO.md:L275-L277`); opcional en otro caso. **DoD** (definición de terminado, `P:02_PLAN-ANEXOS.md:L239`): 3, «si escribe, integración contra PostGIS antes de construir la pantalla»; 4, «el sistema levanta desde cero»; 5, «fecha y autor en toda escritura» [E2]; más la prueba de identificación de `N10` §5.5.

### 3.1 U-N2.1 — Modelo relacional, mapeo, confirmación, repositorio y consulta

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E2 · C1, C4 |
| Objetivo | **Traduce** el diccionario a tablas, claves, relaciones y restricciones; **implementa** el repositorio del tramo con mapeo y consulta de sólo lectura; **demuestra** que Domain no se recompila al cambiar el almacenamiento |
| Prerrequisitos | U-N1.3, U-N1.4; diccionario v1 (T3) |
| Nivel | Esencial: el tramo y el bacheo del compromiso se escriben en la base, y la consulta de zonas y rutas es parte del compromiso (`P:01_PLAN-CUERPO.md:L178`) [E2]. Dentro de los temas, los ítems marcados complementarios u opcionales |
| Evaluación | DoD 3; el «rechazo de datos inválidos según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`) [E2]; identificación de «repositorio» frente a «unidad de trabajo» y de «consulta sin seguimiento» frente a «consulta con seguimiento» |
| Ejemplos | EJ-N2.1 a EJ-N2.3 (existentes); EJ-N2.7 |

Orden: T-N2.1.4 → T-N2.1.1 → T-N2.1.2 → T-N2.1.3 → T-N2.1.5.

**Metodología.** Se dibuja el diagrama de entidades desde el diccionario y se marcan claves, relaciones y restricciones. Se recorre L16–L18 con sus salidas registradas, sin reejecutar (`N10` §6.2), y se reescribe para el tramo. Con B, el repositorio y el modelo relacional salen del diccionario. Con C, la tarea trae como verificación «Domain no cambia de huella» (`ARQ:L1717`).

**T-N2.1.4 Del diccionario al esquema** (esencial; código único e incompleto, complementarios). Cada entidad del diccionario pasa a tabla con clave, relaciones y restricciones (`IN/Temario-SDD-En-Dot.NET.md:L108-L109`). Resuelve «relaciones declaradas» (`P:02_PLAN-ANEXOS.md:L260`) y que la base rechace datos inválidos «según el diccionario» (`L206`) [E2]. No es escribir el diccionario como trámite de la tarea 3 (`L386`); cómo se escribe el v1 se enseña aquí. Niveles: claves, relaciones uno a muchos (ruta → zona, tramo → ruta) y restricciones de catálogo, esenciales; el «código único en la ruta» y el «tramo incompleto», complementarios, porque son del Bloque (`P:02_PLAN-ANEXOS.md:L128`, «B1 cuenta y geometría; B2 alta, incompleto, ruta y código»; cláusula 6 de la etapa base, `L222`) [E2]. Cómo se declaran índices únicos y restricciones de verificación en EF Core 10: SIN VERIFICAR (página no abierta); A CONSTRUIR en EJ-N2.7.
- Identificadora: «¿Qué tablas, claves y relaciones salen del diccionario, y qué valor rechaza la base sola?» (vecino: la entidad de Domain). Guías: «¿De qué tabla cuelga el tramo y de cuál la ruta?»; «¿Qué restricción impide un valor fuera del catálogo?»

**T-N2.1.1 Mapeo desde afuera** (esencial; Data Annotations opcional). «EF Core guarda la Entity; pero el mapeo se declara afuera, y la Entity no se entera» (`ARQ:L1731`). No es un modelo de persistencia aparte, que «casi nunca hace falta» (`ARQ:L2238`) [E2]. Contenidos de `IN/Temario-Stack-Dot-NET.md` con su nivel: esenciales L126-L129 («ORM y mapeo objeto-relacional», «DbContext y DbSet», «Entidades y relaciones», «Configuración mediante Fluent API») y, de L131, uno a muchos; opcionales L130 («Data Annotations»), uno a uno y muchos a muchos de L131, y L134 («Carga eager, lazy y explicit») [E2]. L132-L133 van a T-N2.1.5, L135 a T-N2.1.3 y L136 a T-N2.1.2.
- Identificadora: «¿Cómo una entidad que no sabe de tablas llega a ser una fila?» (vecino: el repositorio). Guías: «¿Dónde se escribe el mapeo y quién lo lee?»; «¿Qué cambia en la entidad si cambio el nombre de la columna?»

**T-N2.1.2 Repositorio como adaptador** (esencial). Cambiar el almacenamiento «sin tocar Domain» (`ARQ:L1715`); «no decide ninguna regla» (`ARQ:L1178`) [E2]. Contenido: «Repositorios y abstracción del acceso a datos» (`IN/Temario-Stack-Dot-NET.md:L136`) [E2].
- Identificadora: «¿Qué pieza cambio si el tramo se guarda en otro lado, y cuál no toco?» (vecino: la entidad). Guías: «¿Qué regla no puede vivir en el repositorio?»; cierre: «¿cuándo no hace falta un repositorio?» («es opcional», `ARQ:L1799`).

**T-N2.1.3 Confirmación y unidad de trabajo** (esencial; transacciones explícitas opcional). «la escritura se confirma con `SaveChangesAsync`» (`ARQ:L1799`); el repositorio prepara pero no confirma; la confirmación sube al caso de uso cuando varias escrituras deben quedar juntas (`ARQ:L1530`) [E2]. «Transacciones» explícitas (`IN/Temario-Stack-Dot-NET.md:L135`) [E2]: opcional.
- Identificadora: «¿En qué momento lo que cambié en memoria pasa a la base?» (vecino: el repositorio). Guías: «¿Qué pasa si no confirmo?»; «¿Cuándo la confirmación sube al caso de uso?»

**T-N2.1.5 Consulta de sólo lectura** (esencial). La lectura que no registra cambios: «No-tracking queries are useful when the results are used in a read-only scenario», con `AsNoTracking()` (`MS-TRK`) [E2]. Resuelve la «consulta de zonas y rutas iniciales» del compromiso (`P:01_PLAN-CUERPO.md:L178`) [E2] y la parte de sólo lectura de E1. No es la consulta con seguimiento, en la que «any changes to entity instances are persisted by `SaveChanges`» (`MS-TRK`) [E2], ni el endpoint que la expone (tema de API). Contenidos: «Consultas LINQ» y «Tracking y No Tracking» (`IN/Temario-Stack-Dot-NET.md:L132-L133`) [E2]. El filtrado de los dados de baja se apoya acá y se enseña en T-N2.5.2.
- Identificadora: «¿Cómo leo las rutas de una zona sin que nada quede preparado para escribirse?» (vecino: la consulta con seguimiento). Guías: «¿Qué devuelve la lectura si en la misma unidad agregué un tramo sin guardar?»; «¿Qué método del repositorio sólo lee?»

### 3.2 U-N2.2 — PostgreSQL con PostGIS desde .NET

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E3, E4 · C3 |
| Objetivo | **Conecta** la aplicación a PostgreSQL, **nombra** la cuenta de cada vía y **declara** una columna de geometría |
| Prerrequisitos | U-N2.1; U-N6.2 |
| Nivel | T-N2.2.1 esencial («pruebas contra base real», `P:01_PLAN-CUERPO.md:L178`) [E2]. T-N2.2.2 partido: la cuenta App, esencial, porque el compromiso de C trae la «matriz de permisos de la cuenta de la aplicación» y la «separación de cuentas» (`P:01_PLAN-CUERPO.md:L277`) [E2]; las cuentas Técnico y Consulta, complementarias: «cuentas de técnico y de consulta» está en los Bloques de C (misma línea) y «cuentas» en los de la tarea 7 (`P:02_PLAN-ANEXOS.md:L390`) [E2]. T-N2.2.3 complementario: el compromiso es «sin geometría» (`P:01_PLAN-CUERPO.md:L275`; `P:02_PLAN-ANEXOS.md:L390`) [E2] |
| Evaluación | DoD 3; tabla vía × permiso |
| Ejemplos | EJ-N2.6 (existente), EJ-N2.10 |

**Metodología.** Tabla vía × permiso. Con B, sale de la matriz de permisos de la tarea 4 (`P:02_PLAN-ANEXOS.md:L387`); con C, es parte de la especificación (tema de SDD).

**T-N2.2.1 Proveedor de PostgreSQL** (esencial). «proveedor EF Core `Npgsql.EntityFrameworkCore.PostgreSQL`» (`LD/Despliegue/Documentacion-Informe-Despliegue/99-Anexos/Referencias.md:L116`) [E2]. Cambia el `UseSqlite` del laboratorio (`LAB/Variantes/Pedidos/Demo/Program.cs:L20`) sin tocar Domain. No es PostGIS.
- Identificadora: «¿Qué paquete cambio para que el mismo modelo se guarde en el motor del organismo?» (vecino: la extensión espacial). Guías: «¿Qué línea de `Program.cs` cambia y cuál no?»; «¿Qué capa no se entera del cambio de motor?»

**T-N2.2.2 Cuentas de base por vía** (App esencial; Técnico y Consulta complementarios). App «no toca geometría, no borra físicamente, no cambia estructura» (`P:02_PLAN-ANEXOS.md:L262`); pruebas «con la cuenta de cada vía» (`P:01_PLAN-CUERPO.md:L344`) [E2]. No es la autorización por niveles (tema de API). Esta pregunta tiene dueño aquí: T-N3.6.2 y T-N9.3.2 la citan.
- Identificadora: «¿Con qué identidad escribe cada vía y qué no le dejo hacer?» (vecino: rol de la aplicación). Guías: «¿Qué no puede la cuenta App y por qué?»; «¿Qué tabla ve QGIS y con qué cuenta?»

**T-N2.2.3 Geometría persistida** (complementario). «PostgreSQL supports spatial data and operations via the PostGIS extension»; paquete `Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite` y llamada `UseNetTopologySuite` (`NPG-NTS`) [E2]. La extensión: «If you're using EF 6.0, you also need to make sure that the PostGIS extension is installed in your database (later versions do this automatically)» (`NPG-NTS`, 2026-12-06) [E2]. Permite que QGIS abra la tabla y la base calcule el largo (`P:02_PLAN-ANEXOS.md:L260`). No es el SRC ni el tipo geométrico (tema de mapas).
- Identificadora: «¿Qué hace falta para que la base guarde y mida la línea del tramo?» (vecino: el SRC). Guías: «¿Qué paquete y qué llamada suma la geometría al proveedor?»; «¿Quién calcula el largo, la aplicación o la base?»

### 3.3 U-N2.3 — Evolución versionada del esquema

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E4 · C1, C3, C4 |
| Objetivo | **Genera** una migración, **la lee** antes de aceptarla, **la aplica** con la actualización local y **explica** por qué no se crea el esquema desde el modelo; **produce** el script idempotente (complementario) |
| Prerrequisitos | U-N2.2; U-N6.1 |
| Nivel | Esencial: «Estructura versionada según el diccionario» es la tarea 7 (`P:01_PLAN-CUERPO.md:L343`) y la base es su compromiso (`P:02_PLAN-ANEXOS.md:L390`) [E2]: T-N2.3.1 y T-N2.3.3. T-N2.3.2, complementario mientras la fase siga SIN VERIFICAR: `EFL` rige entero «desde `candidata`» (`EFL:L74`) [E2]. T-N2.3.4, opcional |
| Evaluación | DoD 4: las migraciones aplicadas a una base vacía dejan el esquema; identificación de «migración» frente a «instantánea» |
| Ejemplos | EJ-N2.4, EJ-N2.5 (existentes); EJ-N2.7, EJ-N2.8, EJ-N2.13 |

**Metodología.** Ciclo esencial: cambiar el modelo, generar, leer y aplicar con la actualización local a una base vacía y a una con la migración anterior. Complementario: producir el script y aplicarlo igual. Con B, cada migración cita su fila del diccionario. Con C, la tarea derivada de la especificación verifica «migraciones aplicadas sobre base vacía» y, en complementario, «sin cambios pendientes»; el agente genera y el novel lee antes de aprobar (criterio del núcleo, sujeto al ciclo que fije el tema de SDD). Límite: `EFL` «no está medida, está derivada» (`EFL:L27-L28`) [E2]; lo que la toque va A CONSTRUIR con salida capturada (§1.1).

**T-N2.3.1 Migración, instantánea y actualización local** (esencial). La migración «provides a way to incrementally update the database schema to keep it in sync with the application's data model» (R6 §5) [E2]; la instantánea «se commitea con él y nunca se edita a mano» (`EFL:L87`) [E2]. Se aplica en desarrollo con la actualización local: «For local development, `dotnet ef database update` or `Update-Database` is usually the simplest option» (`MS-APL`) [E2]. Se lee antes de aplicar: «A migration may drop a column when the intent was to rename it» (`MS-APL`); igual en `…/Patrones-de-Acceso-a-Datos.md:L162` [E2]. No es crear el esquema desde el modelo. Contenidos de `IN/Temario-Stack-Dot-NET.md` con su nivel: esenciales L139, L140, L142, L144 y L146; complementarios L141 («Generación de scripts SQL») y L145 («Administración de esquemas entre ambientes»), que van a T-N2.3.2; opcional L143 («Reversión de cambios»), que va a T-N2.3.4 [E2].
- Identificadora: «¿Cómo se entera la base de que agregué la superficie al tramo?» (vecino: la instantánea). Guías: «¿Qué busco en la migración antes de aceptarla?»; cierre: «¿cuándo no hacen falta migraciones?» (`diseño`, `VPI:L286`).

**T-N2.3.2 Historial, script idempotente y *bundle*** (complementario; fase SIN VERIFICAR). El historial guarda «una fila por migración aplicada» (`EFL:L85`); el script idempotente lo consulta y aplica «only … missing ones» (`MS-APL`) [E2]. No es la versión de la base: la herramienta sabe «*qué migraciones* corrieron, no *en qué versión está la base*» (`EFL:L88`) [E2]. Para E4 se contrastan dos vías con la misma fuente: el script, «when the SQL must be reviewed, modified, archived, or handed to a DBA», y el *bundle*, «For automated deployment, use a migration bundle», que «does not currently provide a way to inspect the SQL it will execute» (`MS-APL`) [E2]. `EFL` adopta el script (`EFL:L126`) [E2]; la elección para la PPS depende de la fase (§7, pregunta 1).
- Identificadora: «¿Qué le falta a esta base, si no sé cuál fue su última migración?» (vecino: la actualización directa). Guías: «¿Qué dejo archivado para que otro aplique lo mismo?»; «¿Qué pierdo si uso el *bundle* en vez del script?»

**T-N2.3.3 Lo que no se hace** (esencial; compuerta de cambios pendientes complementaria). Crear desde el modelo «no escribe el historial: esa base ya no se puede migrar nunca» (`EFL:L261`); mezclar caminos da «dos esquemas que se parecen» (`EFL:L262`); «Don't call `EnsureCreatedAsync()` before `MigrateAsync()`» (`MS-APL`) [E2]; migrar al arrancar está **rechazado** (`EFL:L127`), y LD explica su riesgo (EJ-N2.5) [E2]. Compuerta (`EFL:L148`): `dotnet ef migrations has-pending-model-changes` (`MS-APL`).
- Identificadora: «¿Por qué una base creada desde el modelo ya no se puede migrar?» (vecino: la migración inicial). Guías: «¿Por qué el laboratorio usa `EnsureCreated` y el proyecto no?» (EJ-N2.4); «¿Qué avisa que cambié el modelo y no generé la migración?»

**T-N2.3.4 La base que dice su versión** (opcional; rige desde `candidata`, `EFL:L74`). Número de esquema en una tabla, negativa a arrancar con la base atrasada, clase de reversión (`EFL:L93`, `L115`) [E2]. Contraste (F13): la migración de `ESQ` §5.1 declara su clase, «-- Reversion: sin-perdida» (`ESQ:L96`), algo que EF «no expresa» (`EFL:L115`) [E2]; se lee como contraste de concepto, no como práctica: `ESQ` es SQL Server y `sqlcmd` (`ESQ:L50`) [E2].
- Identificadora: «¿Cómo sabe el programa, al arrancar, que la base está en la versión que espera?» (vecino: el historial). Guías: «¿Qué dice una migración que no se puede volver?»; «¿Qué recupera la reversión y qué no?»

### 3.4 U-N2.4 — Catálogo y semilla repetible

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E2, E4 · C5 |
| Objetivo | **Carga** el catálogo v1 y los datos iniciales dentro de las migraciones, de modo que toda base nueva quede igual |
| Prerrequisitos | U-N2.3; catálogo (T2) |
| Nivel | Esencial: «catálogo v1» (`P:01_PLAN-CUERPO.md:L178`) y «datos iniciales» (`P:02_PLAN-ANEXOS.md:L390`) [E2] |
| Evaluación | E2 y el «rechazo de datos inválidos según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`) [E2]; aplicar las migraciones a una base vacía deja el catálogo, y volver a aplicarlas no lo duplica |
| Ejemplos | EJ-N2.9 |

**Metodología.** Con B, el catálogo de la tarea 2 se transcribe a operaciones de datos en la migración. Con C, el catálogo está en la especificación y la semilla se verifica aplicando dos veces.

**T-N2.4.1 Semilla dentro de la migración** (esencial). «datos iniciales repetibles» (capacidad 5). **Mecanismo único:** operaciones de datos en la migración, que viajan con cualquier vía de aplicación de U-N2.3. Dos fuentes: `EFL` pone las «semillas» en «SQL a mano dentro de una migración» (`EFL:L137-L139`) [E2]; Microsoft: «Use a SQL script when review or DBA execution is required and seed data is represented by migration operations instead», y los datos que el modelo administra (`HasData`) se convierten en «`InsertData`, `UpdateData`, and `DeleteData` operations when a migration is scaffolded» (`MS-SEED`) [E2]. No es `UseSeeding` ni `UseAsyncSeeding`, que el script no ejecuta («SQL script … Runs EF seeding delegates: No», `MS-APL`; «SQL script executed by an external SQL tool: None», `MS-SEED`) [E2]; tampoco son datos de prueba (tema de testing) ni datos reales de SigmaVial. Límite: exige fijar la clave aunque la genere la base y es «most useful for static data that's not expected to change outside of migrations» (`MS-SEED`) [E2].
- Identificadora: «¿Cómo arranco una base nueva con lo mínimo para trabajar, siempre igual?» (vecino: la migración que sólo crea estructura). Guías: «¿Qué pasa si aplico dos veces las migraciones con la semilla?»; «¿Por qué la semilla no va en `UseSeeding` si aplico con script?»

**T-N2.4.2 Catálogo cerrado con código estable** (esencial). Resuelve que E2 tome valores válidos y la base rechace los demás (R3 §4.3) [E2]; es el caso que el límite de T-N2.4.1 admite: dato estático con clave fija. No es el catálogo definitivo: el de la idea «no es el definitivo» (R3 §4.7).
- Identificadora: «¿Qué valores puede tomar el tipo de bacheo, y quién impide los demás?» (vecino: la validación de la pantalla). Guías: «¿Qué valor del bacheo rechaza la base y dónde está escrito?»; «¿Qué pasa con los datos si cambio el código de un valor?»

**T-N2.4.3 Datos iniciales de la red** (esencial). «≥ 1 ruta con tramos» desde la exportación del SAER (`P:01_PLAN-CUERPO.md:L343`) [E2]; formato y tamaño: SIN VERIFICAR (si no cabe en el límite de T-N2.4.1, §7, pregunta 5). En la guía, datos sintéticos con el formato de `S:03_DOMINIO.md` (`N10` §3.4).
- Identificadora: «¿Con qué red mínima arranca el sistema para poder cargar un tramo?» (vecino: el catálogo, que no es red). Guías: «¿De dónde sale la primera ruta?»; «¿Qué dato sintético reemplaza al real en la guía?»

### 3.5 U-N2.5 — Trazabilidad y baja lógica

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E1, E2, E3 · C5 |
| Objetivo | **Diseña** fecha, autor y baja lógica, y **muestra** con una prueba por vía que se cumplen |
| Prerrequisitos | U-N2.2, U-N2.3; U-N3.6 sólo para la prueba de autor (corte del ciclo); T-N2.1.5 |
| Nivel | T-N2.5.1 esencial «desde la aplicación» (`P:01_PLAN-CUERPO.md:L178`) y complementario desde QGIS, «QGIS en B1» (`P:02_PLAN-ANEXOS.md:L261`) [E2]. T-N2.5.2 complementario: la baja lógica está en la columna «Qué aborda en los Bloques 1 y 2» de A y de B (`P:01_PLAN-CUERPO.md:L275-L276`) y en «Etapa base completa + baja lógica» (`P:02_PLAN-ANEXOS.md:L294`) [E2] |
| Evaluación | DoD 5; las pruebas «fecha y autor, suplantación … la aplicación no pisa a QGIS» (`P:01_PLAN-CUERPO.md:L344`) [E2], escritas en el tema de testing. Baja lógica: «desaparece de consultas y mapa, se conserva en la base» (`P:02_PLAN-ANEXOS.md:L219`) [E2] |
| Ejemplos | EJ-N2.11 |

**Metodología.** Con B, la regla sale de la historia y del ADR. Con C, la especificación trae los casos «dado, cuando, entonces» y el tema de testing los convierte en pruebas.

**T-N2.5.1 Fecha y autor** (esencial desde la aplicación; QGIS complementario). «fecha (servidor) y autor (persona, nombre de cuenta), por panel, API o QGIS; sin suplantación, con prueba; sin valores anteriores» (`P:02_PLAN-ANEXOS.md:L261`) [E2]. No es historial de valores. QGIS escribe sin la aplicación, así que la regla no puede vivir sólo en ella: «parte de las reglas viven en la base» (`P:01_PLAN-CUERPO.md:L237`) [E2]. El mecanismo lo decide el ADR de la tarea 3 [C]; si es SQL a mano, va en una migración (`EFL` §3.3).
- Identificadora: «¿Quién cambió este tramo y cuándo, aunque haya sido desde QGIS?» (vecino: historial de valores). Guías: «¿Qué fecha vale, la del cliente o la del servidor?»; «¿Qué prueba muestra que nadie firma por otro?»

**T-N2.5.2 Baja lógica** (complementario). «Marca de inactividad que conserva el registro» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L85`); la cuenta App «no borra físicamente». En EF Core, los inactivos se filtran con un filtro global: «Global query filters can be used to filter out soft-deleted rows by default», declarado con `HasQueryFilter` y desactivado en una consulta con `IgnoreQueryFilters` (`MS-QF`) [E2]. No es el borrado. El filtro actúa en las consultas de EF; QGIS lee las tablas sin pasar por la aplicación (`P:01_PLAN-CUERPO.md:L233`) [E2], así que cómo la baja «desaparece del mapa» en QGIS queda fuera del filtro.
- Identificadora: «¿Cómo retiro un activo sin perder que existió?» (vecino: borrado). Guías: «¿Qué consulta todavía ve el tramo dado de baja, y por qué?»; «¿Qué cuenta no puede borrar físicamente?»

### 3.6 U-N2.6 — Respaldo y restauración

| Campo | Contenido |
| --- | --- |
| Foco y escenarios | A · E4 · C3 |
| Objetivo | **Respalda** la base y **la restaura** en un contenedor limpio con permisos intactos |
| Prerrequisitos | U-N2.2, U-N2.3; tema de entorno |
| Nivel | Complementario: «respaldo» está en los Bloques de la tarea 7 (`P:02_PLAN-ANEXOS.md:L390`) [E2] |
| Evaluación | «Restauración en contenedor limpio con permisos intactos» (`P:02_PLAN-ANEXOS.md:L228`) [E2] |
| Ejemplos | EJ-N2.12 |

**Metodología.** Práctica con V-OPS (la voz devops, temario §3.3) sobre el entorno del tema de contenedores; B y C no difieren. Este tema es dueño del procedimiento de respaldo; el de entorno sólo prueba la restauración en contenedor limpio, complementaria.

**T-N2.6.1 Volcado lógico** (complementario). «a file with SQL commands that, when fed back to the server, will recreate the database in the same state» (`PG-DUMP`) [E2]. No es una migración: copia estructura y datos.
- Identificadora: «¿Cómo vuelvo a tener la base de ayer si hoy se rompe?» (vecino: la reversión, que «no recupera datos pisados», `EFL:L115`). Guías: «¿Cómo sé que el respaldo sirve sin restaurarlo?»; «¿Qué trae el volcado que la migración no trae?»

**T-N2.6.2 Restauración** (complementario). Texto con `psql`; los demás formatos con `pg_restore` (`PG-DUMP`). Que los permisos sobrevivan exige las cuentas en el destino: «Before restoring an SQL dump, all the users who own objects or were granted permissions on objects in the dumped database must already exist» (`PG-DUMP`, 2026-12-06) [E2]. No es el volcado.
- Identificadora: «¿Qué tiene que existir en el contenedor limpio antes de cargar el volcado?» (vecino: el volcado). Guías: «¿Qué cuenta necesito para restaurar?»; «¿Con qué herramienta restauro cada formato?»

## 4. Ejemplos

Rutas verificadas con `ls` y `grep` el 2026-12-06 [E1].

### 4.1 Existentes

Estados según `N10` §6: un existente «sin salida registrada» cuenta como A CONSTRUIR para la compuerta G2. «Esc.» es el escenario.

| Id | Tema | Tipo · estado | Esc. | Ruta o descripción · aporte al caso |
| --- | --- | --- | --- | --- |
| EJ-N2.1 | T-N2.1.2 | puntual · existente, con salida | E1 | `ARQ` §5.3 (L1713); `LAB/capturas/L16-compilar-con-efcore.txt`, `L17-mismo-contrato.txt` (huella de Domain, `ARQ:L1717`) · cambiar el repositorio del tramo |
| EJ-N2.2 | T-N2.1.3 | puntual · existente, con salida | E1 | `ARQ` §5.5 (L1797); `LAB/capturas/L18-sin-savechanges.txt`, `L18-corregido-con-savechanges.txt` · el error de no confirmar |
| EJ-N2.3 | T-N2.1.3 | puntual · existente, con salida | E2 | `LAB/Variantes/Pedidos/` (`Application/Common/IUnitOfWork.cs`); `LAB/Variantes/capturas/V02-registrar-pedido.txt` (`ARQ:L1526`) · alta que escribe varias cosas juntas |
| EJ-N2.4 | T-N2.3.3 | contraste · existente | — | `LE/src/MovilidadUrbana.Web/Infrastructure/Persistence/DatabaseInitializer.cs:L10-L11`: «Se usa `EnsureCreated` y no migraciones a propósito: el laboratorio no versiona el esquema»; igual `LAB/Variantes/Pedidos/Demo/Program.cs:L34` · cuándo vale no migrar |
| EJ-N2.5 | T-N2.3.2, T-N2.3.3 | texto · existente, sin código | E4 | `…/Patrones-de-Acceso-a-Datos.md:L162-L164`; `…/Deployment-Guide.md:L200`, `L331` · lectura previa a EJ-N2.7 |
| EJ-N2.6 | T-N2.2.1 | texto sintético · existente, sin salida registrada | E1 | `…/Pruebas-de-API.md:L263` (`UseNpgsql`; «una base por clase de prueba», L161) · base real de prueba (tema de testing) |

EJ-N2.1 a EJ-N2.3 sirven sólo para mapeo y confirmación: el laboratorio usa `EnsureCreated()` por la **fase** (`VPI:L286`; `ARQ:L1717`) [E2].

### 4.2 A CONSTRUIR

La columna «Inc.» da el incremento del caso de estudio en que entra la unidad del ejemplo (temario §7, corte T-22).

| Id | Tema | Tipo | Esc. | Qué demuestra | Aporte al caso | Inc. |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N2.7 | T-N2.1.4, T-N2.1.1, T-N2.1.5, T-N2.3.1 | puntual | E1, E4 | Zona, ruta y tramo en PostgreSQL desde el diccionario: claves, relaciones y restricción de catálogo; primera migración, instantánea y actualización local sobre base vacía; lectura sin seguimiento de las rutas de una zona; salida capturada. Esencial | La fila del tramo | I2 |
| EJ-N2.8 | T-N2.3.1, T-N2.3.2 | puntual | E1 · C4 | Superficie del tramo como cambio aditivo aplicado sobre base con la primera (esencial); script idempotente y compuerta de cambios pendientes en rojo y en verde (complementarios) | Evolución sin pérdida | I2 |
| EJ-N2.9 | T-N2.4 | puntual | E2 | Catálogo v1 del bacheo y una ruta con tramos sintéticos como operaciones de datos en la migración; migraciones aplicadas dos veces sin duplicar; rechazo fuera de catálogo | Catálogo cerrado (R3 §4.3) | I3 |
| EJ-N2.10 | T-N2.2.3 | puntual | E3 | Geometría del tramo con PostGIS y `UseNetTopologySuite`; largo calculado. SRC y tipo, del tema de mapas (SRC ILUSTRATIVO, temario §4.6, P-11) | Tramo ubicado en el mapa (R3 §4.1) | I6 |
| EJ-N2.11 | T-N2.5 | puntual | E2, E3 | Fecha y autor (esencial desde la aplicación) y baja lógica con filtro global (complementaria), con prueba por vía contra PostGIS real (tema de testing) | Quién registró cada observación | I4; baja lógica, I6 |
| EJ-N2.12 | T-N2.6 | puntual | E4 | `pg_dump` y restauración en contenedor limpio: demostración de que, con las cuentas creadas antes (`PG-DUMP`), los permisos quedan intactos | Continuidad de lo relevado | I6 |
| EJ-N2.13 | T-N2.3.3 | contraejemplo | — | `EnsureCreated` y después `MigrateAsync`: salida capturada de la falla que anuncia `MS-APL` | No mezclar caminos | I2 |
| EJ-N2.I | U-N2.2 a U-N2.6 | integración | E4 | «Migrar, sembrar, levantar» desde cero en otra computadora, con el tema de entorno y el caso de estudio; la semilla viaja en las migraciones (T-N2.4.1) y la vía para E4 sale del contraste de T-N2.3.2 | Base del caso conducido E1 → E2 (`N10` §3.5) | I5 |

## 5. Evaluación y nivel

Se ancla a la definición de terminado (`P:02_PLAN-ANEXOS.md:L239`) [E2], según la fila «Evaluación» de cada unidad (§3), más la prueba de identificación (`N10` §5.5): dada la pregunta, el novel nombra el concepto y su vecino [C].

**Nivel, resumen** (detalle en §3). Esencial: U-N2.1 (salvo lo opcional), T-N2.2.1, T-N2.3.1, T-N2.3.3, U-N2.4, T-N2.5.1 desde la aplicación. Opcional: T-N2.3.4. El resto, complementario.

## 6. Relación con otros temas

Documentos hermanos en `ARTIFACTs/Temas/`.

**Toma:** de `01-Arquitectura-Clean-NET-Y-Dependencias.md`, entidades y puertos (U-N1.3, U-N1.4); de `07-Desarrollo-Tradicional-Scrum.md`, U-N7.3, el glosario (T1) y el catálogo (T2), mientras que a escribir el diccionario v1 lo enseña este tema (U-N2.1); de `06-Entorno-Contenedores-Git-CICD.md`, PostgreSQL en contenedor y Git (U-N6.2, U-N6.1), antes de este tema; de `03-Web-API-Identidad-Y-Autorizacion.md`, U-N3.6, sólo para la prueba de autor.

**Entrega:** a `03-Web-API-Identidad-Y-Autorizacion.md`, esquema, repositorios con su lectura (T-N2.1.5), fecha y autor, y la pregunta de T-N2.2.2; a `09-Mapas-Y-GIS.md`, geometría persistida, cuentas por vía y estructura versionada (N9 es dueño del concepto, el SRC y las funciones); a `05-Testing-Variantes-Y-Criterios.md`, base real, semilla y cuentas; a `06-Entorno-Contenedores-Git-CICD.md`, migrar, sembrar y restaurar (U-N6.4, U-N6.5); a `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md`, la escritura desde los casos de uso (U-N4.3); a `08-Desarrollo-Asistido-IA-SDD.md`, la tarea de persistencia. El registro de fecha y autor es de este tema; la identidad, del de API (`P:02_PLAN-ANEXOS.md:L261`) [E2].

## 7. Insumos para la segunda instancia

Prioridad (y de qué temas depende): 1) guía U-N2.3 «Migraciones versionadas con EF Core sobre PostgreSQL» (EJ-N2.7, EJ-N2.8, EJ-N2.13), con salida capturada y SDK fijo (entorno); 2) guía U-N2.1, del diccionario al esquema, adaptando `ARQ` §5.3–§5.5 al tramo, con la consulta de sólo lectura (arquitectura, desarrollo tradicional); 3) EJ-N2.9 y EJ-N2.11 (desarrollo tradicional, API, testing); 4) EJ-N2.I, prueba de concepto (entorno, caso de estudio); 5) EJ-N2.10 y EJ-N2.12 (mapas, entorno).

**Preguntas abiertas:**
1. ¿En qué fase (`VPI:L286-L288`) está el producto? Decide si T-N2.3.4 deja de ser opcional. SIN VERIFICAR.
2. ¿Qué mecanismo deja fecha y autor cuando escribe QGIS? Lo decide el ADR de la tarea 3; el temario lo enseña como pregunta del ADR (U-N1.7).
3. El SRC único es «(dato a completar)» (`P:02_PLAN-ANEXOS.md:L260`); para los ejemplos, el temario lo resolvió como ILUSTRATIVO (P-11), y lo fija el tema de mapas.
4. ¿El Plan en su corte T-24 cambia la tarea 7? Las anclas son del corte T-22; la pregunta está elevada (L-5).
5. ¿La exportación del SAER cabe en la semilla? SIN VERIFICAR (T-N2.4.3).

## 8. Fuentes y diferencias entre el núcleo y el artefacto

**Fuentes.** Las siglas de §0, en las líneas citadas. LD no tiene `.sql` ni guía de migraciones; nombra Npgsql (EJ-N2.6), y PostGIS sigue ausente [E1, 2026-12-06]. No se leyó `Knowledge-Release-Y-Despliegue-Versionado.md` (`MSV:L36`): SIN VERIFICAR.

**Diferencias entre el núcleo y el artefacto** (manda el artefacto; en todas se tomó su versión):
- Ficha de excepción por no usar `ESQ`: el núcleo la elevaba; el artefacto dice que no la pide (§1.1).
- Dueño del diccionario v1: el núcleo no lo asentaba; el artefacto, N2 (§1.2, §3.1). Autor desde QGIS, T-24, SAER y SRC: abiertos en el núcleo; el artefacto los resuelve o eleva como en §7; la fase sigue SIN VERIFICAR.
- U-N2.5 depende de U-N3.6 sólo para la prueba de autor (§3.5); T-N2.2.2 es dueña de la pregunta de cuentas (§3.2); N9 lo es de la geometría como concepto (§6).
