# Trazado de la guía 1 · Arquitectura .NET Clean

| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | G1 · Guía 1 · Arquitectura .NET Clean (U-N1.9, N1, N2, N3 y N4; `ART` §5.1) |
| Fase | 1138, etapa 0; carta `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.1 |
| Voces | V-NET (voz técnica; con V-WEB y V-UX en N3 y N4), V-EDM, V-ACA, UX (lámina), V-NOV |
| Secciones de `ART` 2.1 leídas | cabecera; §0 entera; §2 entera; §3.1 entera; §3.3 entera; §4.1 y §4.1.1; §4.2; §4.3 (4.3.1 a 4.3.3); §4.4; §4.6 (filas de N1 a N4, P-6, P-11, P-12); §5 (introducción) y §5.1 entera (5.1.1 a 5.1.5); §6 (dónde viven, cuenta, existentes de N1 a N4, A CONSTRUIR, carpetas de las guías 1, 6 y 7, anexo, carpetas de N1 a N4); §7 entera; §10 y §10.1 |
| Otras lecturas | `PLAN` §4 (4.1 a 4.4), §5 (5.1 a 5.7), §6 (6.1 a 6.3); `MR` y `PL` 0.2 enteros; N1 a N4 §5 (tablas de ejemplos) y N1 §9; `ENM-D` §2, §6 a §9; índices de `ENM-A`, `ENM-D` y `ENM-E`; `REV` §1 (AJ-1 a AJ-10); carta 014 §1 y §2; especificación de LC-00 §3.8 (`CT/OUTPUTs/Laminas/LC-00-Conjunto/conceptos/Veredicto-y-Especificacion.md`). Los documentos de detalle 01 a 04 no se leyeron: rige la lista de secciones desactualizadas que da `ART` §5.1 en cada núcleo. En la aplicación 1.1 se comprobaron con `grep -n` las anclas de enmiendas que cita §3: `ENM-E` E1 a E6 y E9, y §2 con D1, D3, D4 y D5; `ENM-A` A1, A2, A4 y §2; `ENM-D` D1, D2, D5 a D14 y D16, y §2 (V-NOV); `ENM-F` F-6 (pedido de una escala de capas a V2) [E1] |

Siglas y rutas: las de `ART` §0 y de la carta 002 §1 a §3; `BR/`, `MR` y `PL`, las de la carta 012. Además, `01-Clean/` = `RG/Ejemplos/01-Clean/`. Las cifras de largo van **SIN MEDIR** hasta el piloto.

## Índice

1. [La ficha de la guía](#1-la-ficha-de-la-guía)
2. [El índice de la guía](#2-el-índice-de-la-guía)
3. [La tabla de capítulos](#3-la-tabla-de-capítulos)
4. [Las remisiones](#4-las-remisiones)
5. [Las plantillas y los anexos](#5-las-plantillas-y-los-anexos)
6. [El concepto de la lámina](#6-el-concepto-de-la-lámina)
7. [El documento](#7-el-documento)
8. [El orden de escritura](#8-el-orden-de-escritura)
9. [Lo pendiente](#9-lo-pendiente)
10. [El ajuste de MR y de PL](#10-el-ajuste-de-mr-y-de-pl)

## 1. La ficha de la guía

**Para quién es.** El practicante, perfiles A, B y C (`ART` §2.3), que todavía no sabe qué preguntas hacerse para decidir dónde va cada pieza. Es la guía de los fundamentos: las demás «usan .NET Clean como medio» (`DEV:L150`, en `ART` §4.1.1).

**Qué deja.** El alta de un tramo con superficie y su consulta (E1) y el alta de un bacheo con catálogo (E2), construidos en Clean con .NET 10: el esqueleto de proyectos con la regla de dependencia comprobada al compilar, `Program.cs` explicado, el caso de uso con su prueba sin base, el esquema versionado en PostgreSQL con PostGIS por EF Core, la API con controladores, DTO, OpenAPI, identidad y niveles 1 y 2, y el panel Blazor Interactive Server con el sistema de diseño V2. Se comprueba con los puntos 1 a 5 de la definición de terminado (`PA:L239`) que cita cada unidad, y con la prueba de identificación (PP-2).

**Qué hay que saber antes, por guía.** Nada de otra guía: el C# está en U-N1.0. Del complemento de Entorno, U-N6.1 a U-N6.3 (Git y la base en contenedor), que se escriben antes (`PLAN` §6.3). Del caso, las historias, el diccionario v1, el catálogo v1 y la matriz de permisos, **dados** en `01-Marco-De-Referencia/Caso-De-Estudio.md` (A CONSTRUIR); la guía 3 enseña a producirlos (`ART` §4.3.1).

**Qué hay que saber antes, por unidad** (prerrequisitos de `ART` §5.1; ✓ = cumplido por el orden de §2):
- N1: U-N1.0 (—); U-N1.9 apertura (U-N1.0 ✓) y cierre (apertura, U-N1.4, U-N1.5 ✓; T-N5.1.4 se remite); U-N1.1 (U-N1.0 ✓); U-N1.10 núcleo (U-N1.1 ✓) y cierre (U-N1.3 ✓); U-N1.2 (U-N1.1 ✓); U-N1.3 (U-N1.2 ✓); U-N1.4 (U-N1.2 ✓; diccionario dado); U-N1.5 (U-N1.3, U-N1.4 ✓; historia dada); U-N1.6 (U-N1.2 a U-N1.5 ✓); U-N1.7 (U-N1.2, U-N1.6 ✓); U-N1.8 (U-N1.7 ✓).
- N2: U-N2.1 (U-N1.3, U-N1.4 ✓; diccionario dado); U-N2.7 apertura (U-N1.10 núcleo, T-N2.1.1 ✓) y cierre (U-N2.1, U-N2.2 ✓); U-N2.2 (U-N2.1 ✓; U-N6.2); U-N2.3 (U-N2.2 ✓; U-N6.1); U-N2.8 (U-N2.3, U-N2.7 ✓); U-N2.4 (U-N2.3 ✓; catálogo dado); U-N2.5 (U-N2.2, U-N2.3 ✓; U-N3.6 sólo para la prueba de autor, corte de §9); U-N2.6 (U-N2.2, U-N2.3 ✓; «N6», ver §9); U-N2.9 (U-N2.7, T-N2.1.3, U-N1.5 ✓).
- N3: U-N3.1 (U-N1.5, U-N1.3 ✓); U-N3.2 (U-N3.1 ✓); U-N3.3 (U-N3.1, U-N4.1 ✓); U-N3.4 (U-N3.3 ✓); U-N3.5 (U-N1.3 ✓; U-N3.3 para la clave ✓); U-N3.6 (U-N3.3, U-N3.4, U-N2.5 ✓); U-N3.7 (U-N3.3, U-N3.4 ✓).
- N4: U-N4.1 (U-N1.0, U-N1.3 ✓); U-N4.9 (U-N4.1 ✓); U-N4.2 (U-N4.1 ✓; U-N7.3, dada y remitida); U-N4.3 (U-N4.1, U-N4.2, U-N1.5, U-N2.1, U-N3.1 ✓); U-N4.4 (U-N4.1 ✓); U-N4.5 (U-N3.3, U-N3.4, U-N4.3 ✓); U-N4.6 (U-N4.1 ✓); U-N4.10 (U-N4.6, T-N4.4.5 ✓); U-N4.7 (U-N4.2, U-N4.3 ✓); U-N4.8 (U-N4.1, U-N4.2 ✓); H-1 (U-N4.2, U-N4.5 ✓).

**Rutas de lectura que la usan** (`ART` §4.3.2): RL-1, RL-2, RL-3 y RL-6 la leen entera, primera; RL-4 toma su parte esencial en el orden de `ART` §4.3.3, que no es el de esta guía; RL-5 entra por pregunta, con CON-1 y CON-2 (`DEV:L83`), cuyo recorrido entra por U-N7.4 (T-N7.4.2 y T-N7.4.3, de la guía 3) y pasa por T-N1.9.3, T-N1.9.4, U-N1.5 y U-N1.4 (`ART` §5.1.1, «El recorrido de la consulta»).

**Escenarios que toca.** E1 y E2 (columna conducida), E4 (U-N1.10, U-N2.3, U-N2.6, U-N3.5), E3 (U-N2.2, U-N2.5, U-N3.6 en ampliación), E7 (U-N1.7), E5 (sólo U-N4.8, que remite a la guía 7) y E6 (sólo EJ-N3.12, opcional e ILUSTRATIVO). Contextos: C1 a C5; CTX-EXISTENTE no (es de la guía 6).

## 2. El índice de la guía

Un capítulo por unidad, una sección por tema, en orden de lectura. Tres unidades se parten como manda `ART` §4.3.1 (U-N1.9, U-N1.10 y U-N2.7) y aparecen en dos bloques; U-N2.1 también queda en dos, porque la apertura de U-N2.7 va dentro de ella, antes de T-N2.1.3 (`ART` §5.1.3, diagrama). Cada tema aparece una sola vez. La línea de cada capítulo dice qué responde. Las tres «partes» y las tres secciones de N2 no tienen id (`ART` §5.1.3).

**Parte 1 · Clean y el arranque**

1. **U-N1.0 El C# que el proyecto exige** — ¿Qué C# tengo que leer y escribir para seguir la guía?
   - T-N1.0.1 Inventario
   - T-N1.0.2 Material

2. **U-N1.9 Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases (apertura)** — ¿Qué duele del esquema que ya conozco (pantalla, servicio y DAL, la capa de acceso a datos) cuando la página guarda un tramo?
   - T-N1.9.1 El esquema conocido y su modelo de persistencia
   - T-N1.9.2 Las cuatro problemáticas

3. **U-N1.1 Solución, proyecto, referencia y paquete** — ¿Qué le permite a un proyecto usar los tipos de otro, y con qué versión compila el equipo?
   - T-N1.1.1 Versión de la plataforma
   - T-N1.1.2 Solución, proyecto, referencia
   - T-N1.1.3 El C# de la arquitectura

4. **U-N1.10 El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios (núcleo)** — ¿Quién arma la aplicación antes del primer pedido, y cómo le pido un objeto que nunca construyo?
   - T-N1.10.1 El host y `WebApplication.CreateBuilder`
   - T-N1.10.2 Las dos mitades de `Program.cs`
   - T-N1.10.3 Registrar
   - T-N1.10.5 Resolver
   - T-N1.10.6 Configuración y opciones
   - T-N1.10.8 Si ya viste la inyección en Spring

5. **U-N1.2 Regla de dependencia y Clean** — ¿Hacia dónde pueden apuntar las referencias sin que el negocio dependa de la base?
   - T-N1.2.1 Regla de dependencia
   - T-N1.2.2 El «estándar de Microsoft»
   - T-N1.2.3 Clean, Hexagonal, Onion
   - T-N1.2.4 Qué se gana y qué se paga

6. **U-N1.3 Inversión e inyección** — ¿Cómo guarda el dominio un tramo si no puede nombrar la base, y cuánto vive lo que entrega el contenedor?
   - T-N1.3.1 Inversión frente a inyección
   - T-N1.3.2 Composition root
   - T-N1.3.3 Ciclos de vida

7. **U-N1.10 El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios (cierre)** — ¿Dónde registra cada proyecto lo suyo, y cómo me entero antes de producción de un ciclo de vida equivocado?
   - T-N1.10.4 Registrar por interfaz y organizar por capa (cierre)
   - T-N1.10.7 Diagnóstico (cierre)

8. **U-N1.4 Domain: lo que es verdad del tramo** — ¿Qué es verdad de un tramo en cualquier pantalla y por cualquier vía?
   - T-N1.4.1 Entity, Value Object, regla, invariante
   - T-N1.4.2 Una regla del dominio vial
   - T-N1.4.3 Qué regla vive en la base
   - T-N1.4.4 Excepción o resultado

9. **U-N1.5 Application: caso de uso y prueba** — ¿Qué quiere hacer el usuario de carga, y cómo pruebo la regla sin base?
   - T-N1.5.1 Caso de uso, command, query, handler
   - T-N1.5.2 Repositorio como puerto
   - T-N1.5.3 Probar la regla sin base
   - T-N1.5.4 Caso de uso con dos entidades

10. **U-N1.9 Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases (cierre)** — ¿En qué capa va cada clase del alta, y qué pregunta la ubicó?
   - T-N1.9.3 Las preguntas que ubican cada pieza
   - T-N1.9.4 Del backlog a las clases: el alta del tramo en los dos esquemas

11. **U-N1.6 Estructura física** — ¿Qué impide, al compilar, que alguien agregue una referencia prohibida? (La evaluación desde cero en otra computadora, DoD 4, llega después, en el complemento de Entorno.)
   - T-N1.6.1 Árbol y referencias permitidas
   - T-N1.6.2 Carpetas frente a proyectos
   - T-N1.6.3 `Contracts` y cliente remoto

12. **U-N1.7 Escalera, ADR y dependencias** — ¿Cuánta estructura necesita el problema, dónde queda la decisión y puedo sumar este paquete?
   - T-N1.7.1 Escalera de opciones
   - T-N1.7.2 ADR
   - T-N1.7.3 Evaluar un paquete NuGet

13. **U-N1.8 Estilos que no hacen falta todavía** — ¿Qué estilos voy a oír nombrar y por qué todavía no los necesito?
   - (sin temas: la unidad es una tabla de reconocimiento)

**Parte 2 · Persistencia con EF Core, en tres secciones**

*Sección 1 · EF Core*

14. **U-N2.1 Modelo relacional, mapeo, confirmación, repositorio y consulta** — ¿Cómo llega el diccionario a tablas y una entidad que no sabe de tablas a ser una fila?
   - T-N2.1.4 Del diccionario al esquema (va primero)
   - T-N2.1.1 Mapeo desde afuera
   - T-N2.1.2 Repositorio como adaptador

15. **U-N2.7 EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta (apertura)** — Dentro de U-N2.1: ¿cuánto vive el objeto que sabe qué cambié, y cómo sabe qué UPDATE escribir?
   - T-N2.7.1 El `DbContext` y su vida
   - T-N2.7.2 Seguimiento de cambios

16. **U-N2.1 Modelo relacional, mapeo, confirmación, repositorio y consulta (continuación)** — ¿Cuándo pasa a la base lo que cambié, y cómo leo sin preparar escrituras?
   - T-N2.1.3 Confirmación y unidad de trabajo
   - T-N2.1.5 Consulta de sólo lectura

17. **U-N2.2 PostgreSQL con PostGIS desde .NET** — ¿Qué cambio para que el mismo modelo viva en PostgreSQL con PostGIS, y con qué cuenta escribe cada vía?
   - T-N2.2.1 Proveedor de PostgreSQL
   - T-N2.2.2 Cuentas de base por vía
   - T-N2.2.3 Geometría persistida

18. **U-N2.7 EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta (cierre)** — ¿Cómo mapeo la relación tramo–bacheos, guardo seis tipos con un patrón común y traigo un tramo con sus bacheos?
   - T-N2.7.3 Relaciones
   - T-N2.7.4 Herencia: TPH, TPT y TPC (`REV`, AJ-3)
   - T-N2.7.5 Consulta con relaciones y proyección
   - T-N2.7.6 SQL propio desde EF Core: consultas, funciones y procedimientos

*Sección 2 · Herramientas y prácticas*

19. **U-N2.3 Evolución versionada del esquema** — ¿Cómo se entera la base de que cambié el modelo, sin crearla desde el modelo?
   - T-N2.3.1 Migración, instantánea, actualización local
   - T-N2.3.2 Historial, script idempotente y *bundle*
   - T-N2.3.3 Lo que no se hace
   - T-N2.3.4 La base que dice su versión

20. **U-N2.8 Herramientas de EF Core: la CLI `dotnet ef`, el *scaffold* y el registro del SQL** — ¿Qué programa genera la migración, cómo leo una base ajena y qué SQL mandó EF, ¿y quién manda en el esquema?
   - T-N2.8.1 La CLI `dotnet ef`
   - T-N2.8.2 El *scaffold*
   - T-N2.8.3 El registro del SQL
   - T-N2.8.4 Tres estrategias para el esquema
   - T-N2.8.5 De una base existente a migraciones: la línea base

21. **U-N2.4 Catálogo y semilla repetible** — ¿Con qué arranca una base nueva, siempre igual, y quién impide un valor fuera del catálogo?
   - T-N2.4.1 Semilla dentro de la migración
   - T-N2.4.2 Catálogo cerrado con código estable
   - T-N2.4.3 Datos iniciales de la red

22. **U-N2.5 Trazabilidad y baja lógica** — ¿Quién cambió este tramo y cuándo, y cómo retiro un activo sin perder que existió?
   - T-N2.5.1 Fecha y autor
   - T-N2.5.2 Baja lógica

23. **U-N2.6 Respaldo y restauración** — ¿Cómo vuelvo a tener la base de ayer, con sus permisos?
   - T-N2.6.1 Volcado lógico
   - T-N2.6.2 Restauración

*Sección 3 · Contraste*

24. **U-N2.9 Contraste: un DAO tradicional que propaga la transacción, frente a la unidad de trabajo de EF Core** — ¿Dónde vive la garantía de que el alta queda entera: en el contexto, en el servicio o en la base?
   - T-N2.9.1 El DAO tradicional
   - T-N2.9.2 La transacción propagada
   - T-N2.9.3 Tres lugares para la atomicidad
   - T-N2.9.4 Niveles de aislamiento

*Cierre de la parte 2* · `Anexo-Mapeos-EF-Core.md`, tabla de consulta rápida que no enseña: cada fila remite a su tema dueño (`ART` §5.1.3).

**Parte 3 · Las dos puertas: la API y el panel**

25. **U-N3.1 La API como adaptador de entrada** — ¿Cómo usa otro programa un caso de uso sin pasar por la pantalla, y qué campos publica?
   - T-N3.1.1 HTTP y REST
   - T-N3.1.2 Endpoint con controladores
   - T-N3.1.3 Validación, códigos y ProblemDetails
   - T-N3.1.4 Minimal APIs: lo que Microsoft recomienda para proyectos nuevos
   - T-N3.1.5 DTO y su mapeo

26. **U-N3.2 El contrato: OpenAPI** — ¿Cómo sabe quien llama qué operaciones hay, sin leer el código? (En T-N3.2.3, B es el desarrollo tradicional y C el desarrollo con SDD, guías 3 y 5.)
   - T-N3.2.1 OpenAPI nativo de .NET 10
   - T-N3.2.2 Seguridad declarada
   - T-N3.2.3 El contrato en B y en C
   - T-N3.2.4 Esquema Bearer en Scalar

27. **U-N4.1 Página Interactive Server** — ¿Dónde corre el C# de la pantalla y qué la mantiene conectada?
   - T-N4.1.1 Modo de render y circuito
   - T-N4.1.2 Componentes Razor

28. **U-N4.9 El cascarón del panel con el sistema de diseño V2: barra superior, menú lateral y patrón de página** — ¿Qué queda a la vista en todas las pantallas y cómo se llega a cada sección?
   - T-N4.9.1 Barra superior, menú horizontal, menú de usuario y tema
   - T-N4.9.2 Menú lateral: niveles, ítem activo y cajón
   - T-N4.9.3 Patrón de página

29. **U-N3.3 Autenticación** — ¿Cómo sabe el servidor quién llama, y cómo ingresa la persona al panel?
   - T-N3.3.1 Autenticación frente a autorización
   - T-N3.3.2 Cookie y token Bearer
   - T-N3.3.3 Sistema de identidad de la plataforma

30. **U-N3.4 Autorización por niveles** — ¿Puede esta identidad hacer esta operación, aunque nadie haya marcado el endpoint?
   - T-N3.4.1 `[Authorize]`, roles y políticas
   - T-N3.4.2 Seguro por defecto
   - T-N3.4.3 Niveles como políticas
   - T-N3.4.4 Autorización por recurso
   - T-N3.4.5 La misma política en el panel

31. **U-N3.5 Secretos y configuración** — ¿Dónde viven la contraseña de la base y la clave de firma para que no queden en el repositorio?
   - T-N3.5.1 Qué es un secreto
   - T-N3.5.2 Variables de entorno y Secret Manager
   - T-N3.5.3 Opciones tipadas

32. **U-N3.6 Identidad en la trazabilidad** — ¿Quién escribió este tramo, sin que nadie pueda firmar por otro?
   - T-N3.6.1 Autor desde `ClaimsPrincipal`
   - T-N3.6.2 Cuentas separadas

33. **U-N3.7 Lo que no hace falta todavía** — ¿Qué mecanismos de seguridad existen que este proyecto no necesita todavía?
   - (sin temas: la unidad es una tabla de reconocimiento)

34. **U-N4.2 Flujo e inventario de estados** — ¿Qué pasos, decisiones, errores y estados atraviesa el usuario en el alta?
   - T-N4.2.1 Flujo de usuario
   - T-N4.2.2 Inventario de estados
   - T-N4.2.3 Microcopy de error

35. **U-N4.3 Formularios, validación y ABM** — ¿Cómo se carga, lista y corrige un tramo sin que la pantalla decida la regla?
   - T-N4.3.1 Formularios y validaciones
   - T-N4.3.2 Grilla y filtro
   - T-N4.3.3 Dónde vive la regla
   - T-N4.3.4 Orden y paginado con el estado en la URL
   - T-N4.3.5 El acuse: el resultado, no la intención

36. **U-N4.4 Asistentes, diálogos, estilos** — ¿Cómo se reutilizan pasos, diálogos y estilos sin copiarlos?
   - T-N4.4.1 Asistente de pasos
   - T-N4.4.2 Diálogo de confirmación
   - T-N4.4.3 Sistema de diseño
   - T-N4.4.4 CSS aislado, variables, adaptable
   - T-N4.4.5 Biblioteca de clases Razor
   - T-N4.4.6 Botones y acciones: jerarquía, orden y estado en curso

37. **U-N4.5 Ingreso y vista por nivel** — ¿Qué ve cada nivel, y por qué ocultar un botón no protege nada?
   - T-N4.5.1 Ingreso y ruta protegida
   - T-N4.5.2 Vista por nivel

38. **U-N4.6 Interop con JavaScript** — ¿Cómo uso desde C# un JS que escribo yo?
   - T-N4.6.1 Módulo JS aislado

39. **U-N4.10 Integrar un proyecto no .NET por bundle JS: la costura con el mapa del tramo** — ¿Cómo llega a la app un JS que se construye en otro proyecto, y cómo sé dónde se rompió la costura?
   - T-N4.10.1 Bundle y capa de interop
   - T-N4.10.2 El contrato entre los dos lenguajes
   - T-N4.10.3 La cadena de construcción
   - T-N4.10.4 Verificar la costura

40. **U-N4.7 Usabilidad breve y accesibilidad** — ¿Completa el usuario el alta sin ayuda, y cómo se escribe un requisito de accesibilidad que pueda fallar?
   - T-N4.7.1 Heurísticas de Nielsen
   - T-N4.7.2 Tasa de éxito de tarea
   - T-N4.7.3 Tiempo en tarea y SUS
   - T-N4.7.4 Accesibilidad verificable

41. **U-N4.8 Captura sin conexión (C2)** — ¿Por qué el panel no sirve sin señal, y dónde se enseña la captura móvil? (C2 es el contexto del cliente: el panel web o la captura en el celular.)
   - T-N4.8.1 Blazor Hybrid
   - T-N4.8.2 MVVM en MAUI
   - T-N4.8.3 Captura de un toque

*Cierre de la parte 3* · **H-1 Guía de usuario por nivel**, ficha de hueco, no cuenta como unidad: A CONSTRUIR en I5 (`ART` §5.1.5).

## 3. La tabla de capítulos

Una fila por capítulo, en el orden de §2. Secciones por id (títulos en §2). Marca PPS y escenarios, de `ART` §5.1; en N4 el tema hereda la marca de su unidad salvo que `ART` diga otra. Ejemplos: id, estado (`ART` §0: E, E\*, Er, Ext, AC) y carpeta; los existentes se citan sin copiar; los AC van en `01-Clean/` (`ART` §6). Los nombres de carpeta de EJ-N1.20 a 1.22, EJ-N2.14 a 2.18, EJ-N3.16 y EJ-N4.19 a 4.21 son los de `ART` §6; los demás son **PROPUESTA DEL TRAZADO**. Fuentes: lo que lee quien escribe, además de la fila de `ART` §5.1, que siempre se lee. Largo: unos 6.000 por sección (rango 4.000 a 8.000), en miles de caracteres, SIN MEDIR.

| # | Capítulo | Secciones | Marca PPS | Esc. | Ejemplos (estado · carpeta) | Fuentes para quien escribe | Largo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | U-N1.0 | T-N1.0.1, .0.2 | esencial (`PC:L229`) | E1 · C3 | sin id: el material de C# es AC (T-N1.0.2) | N1 §4 U-N1.0; `TST` §2.2; `MAPA:L94` | 12 |
| 2 | U-N1.9 apertura | T-N1.9.1, .9.2 | esencial (N10 §5.4) | E1, E2 · C1, C2 | EJ-N1.17 AC · `01-Clean/EJ-N1.17-Alta-Esquema-Clasico/` (contraste); EJ-N1.19 E · `LAB/capturas/L06-todo-junto.txt`, `L07-separado.txt` | `ENM-A` A1 y §2 (desacuerdo 1); `MS`; `ARQ:L531`, `L2272`, `L2278`, `L2346`, `L2352`; `PAN:L594`; `KB-CADM:L249`, `KB-DTN:L94` (privados: se trasladan sin nombrarlos) | 12 |
| 3 | U-N1.1 | T-N1.1.1 a .1.3 | esencial | E1 · C3 | EJ-N1.1 E · `LAB/capturas/L02`, `L03`, `L04` (el del piloto) | N1 §4 U-N1.1 y «Ficha de cada tema»; política de soporte de .NET (N1 §9, URL y fecha) | 18 |
| 4 | U-N1.10 núcleo | T-N1.10.1, .2, .3, .5, .6, .8 | esencial (`REV`, AJ-9); claves, opcional | E1, E4 · C2, C3 | EJ-N1.2 E\* · `LAB/Conceptos-DI/`; EJ-N1.3 E · `LAB/MyProject/src/Backend/MyProject.WebAPI/Program.cs`; EJ-N1.21 AC, dos de sus tres versiones (a mano y sin contenedor; con registros sueltos); la tercera, por capa, en el capítulo 7 · `01-Clean/EJ-N1.21-Arranque-Tres-Versiones/` | `ENM-D` D1 y §2 (V-NOV 1); `MS-HOST` en el sentido de `ENM-D`, `MS-MW`, `MS-DI`, `MS-DIN`, `MS-DIG`, `MS-REG`, `MS-FS`; `ARQ:L408`; T-N1.10.8: §9 de este trazado | 36 |
| 5 | U-N1.2 | T-N1.2.1 a .2.4 | esencial (`PC:L230`); T-N1.2.3 opcional | E1, E2 · C1, C2 | EJ-N1.11 AC · `01-Clean/EJ-N1.11-Esqueleto/`; EJ-N1.10 Ext · eShopOnWeb (archivado, .NET 8: lectura conceptual, no se copia) | N1 §4 U-N1.2; `ENM-A` A2; `ARQ` §2.6; `MS`, «Clean architecture» | 24 |
| 6 | U-N1.3 | T-N1.3.1 a .3.3 | esencial | E1 · C2 | EJ-N1.14 AC · `01-Clean/EJ-N1.14-Ciclos-De-Vida/`; EJ-N1.2 y EJ-N1.3 se citan desde el capítulo 4 | N1 §4 U-N1.3; `ENM-D` D2; `MS-DIN` | 18 |
| 7 | U-N1.10 cierre | T-N1.10.4, .7 | esencial | E1, E4 · C2, C3 | EJ-N1.7 E\* · `MU/Application/DependencyInjection.cs`; EJ-N1.21, la versión por capa (T-N1.10.4); EJ-N1.22 AC, sus dos primeros casos (servicio sin registrar; Scoped dentro de Singleton); el tercero, autorización antes de autenticación, se cita desde el capítulo 30 · `01-Clean/EJ-N1.22-Errores-De-Arranque/` | `ENM-D` D1; `LAB/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs:L11-L15`; `MS-DIN`; `MS-HOST` | 12 |
| 8 | U-N1.4 | T-N1.4.1 a .4.4 | esencial (`PC:L178`); variante de fábrica opcional | E1, E2 · C4 | EJ-N1.4 E · `LAB/capturas/L09`, `L10`; EJ-N1.12 AC · `01-Clean/EJ-N1.12-Entidad-Tramo/` | N1 §4 U-N1.4; `ARQ` §3.8; `S:indexes/03_DOMINIO.md:L52-L57` (ILUSTRATIVO); diccionario dado del caso | 24 |
| 9 | U-N1.5 | T-N1.5.1 a .5.4 | esencial; salvedad de T-N1.5.2 opcional | E1, E2 · C1 | EJ-N1.5 E · `LAB/capturas/L11`, `L12`; EJ-N1.13 AC · `01-Clean/EJ-N1.13-Alta-De-Tramo/`; EJ-N1.16 AC, integración (porción E1 con B y C, K-NI.1) · `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/` | N1 §4 U-N1.5; `NI` §5.1; historia dada del caso | 24 |
| 10 | U-N1.9 cierre | T-N1.9.3, .9.4 | esencial (`PC:L230`; DoD 2) | E1, E2 · C1 | EJ-N1.18 AC (documento) · `RG/03-Metodos-Y-Marcos/` | `ENM-A` A1 y A4; `ARQ` §7.1, §7.4, §7.6, `L423`, `L2111`, `L2238-L2240`, `L2277-L2280`; `DEV:L83`, `L131-L133`; U-N5.2 (guía 2), compañera del cierre (`ART:L620`), por remisión | 12 |
| 11 | U-N1.6 | T-N1.6.1 a .6.3 | esencial; prueba de arquitectura esencial (K-I.2); T-N1.6.3 esencial en la variante K-I.1 | E1 · C2 | EJ-N1.6 E · `LAB/capturas/L23`; EJ-N1.8 Er · `LE@1f02f40` (contraste); EJ-N1.11 se cita desde el capítulo 5 | N1 §4 U-N1.6; `ARQ` §8.1, §8.3, §8.5, `L2405`, `L2420`, `L2448`; `COH` §6 | 18 |
| 12 | U-N1.7 | T-N1.7.1 a .7.3 | esencial (ADR en T3, `PA:L386`; versiones en T5, `PC:L341`); CPM opcional | E1, E7 · C1, C3 | EJ-N1.9 E · `LAB/capturas/L24`; EJ-N1.15 AC · `01-Clean/EJ-N1.15-ADR-Capas/` | N1 §4 U-N1.7; `ARQ:L2424`, `L2722-L2724`; `PC:L221`; `P:05` `L65`; `Plantilla-ADR.md` | 18 |
| 13 | U-N1.8 | — | opcional | sin escenario | — | N1 §4 U-N1.8 | 4 |
| 14 | U-N2.1 | T-N2.1.4, .1.1, .1.2 | esencial; código único e incompleto, complementarios; Data Annotations opcional | E1, E2 · C1, C4 | EJ-N2.1 E · `ARQ` §5.3, `LAB/capturas/L16`, `L17`; EJ-N2.7 AC, primera parte: zona, ruta y tramo modelados y configurados desde el diccionario, sin base; se completa en el capítulo 19 · `01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/` | N2 §4.1; `ENM-D` D5, D10; `MS-IDX`; `EFL` (privado) | 18 |
| 15 | U-N2.7 apertura | T-N2.7.1, .7.2 | esencial | E1, E2 · C1, C4 | EJ-N2.14 AC · `01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (los estados) | `ENM-D` D6 y §2 (V-NOV 2); `MS-CT`; `DependencyInjection.cs:L13` de EJ-N1.3 | 12 |
| 16 | U-N2.1 continuación | T-N2.1.3, .1.5 | esencial; transacción explícita opcional | E1, E2 · C1 | EJ-N2.2 E · `ARQ` §5.5, `LAB/capturas/L18-*`; EJ-N2.3 E · `LAB/Variantes/Pedidos/`; EJ-N2.7, la lectura sin seguimiento de las rutas de una zona (el código; su salida se captura en el capítulo 19) | N2 §4.1; `MS-TX` | 12 |
| 17 | U-N2.2 | T-N2.2.1 a .2.3 | esencial; cuentas Técnico y Consulta y geometría, complementarios | E1, E3, E4 · C3 | EJ-N2.6 E\* · `…/Pruebas-de-API.md:L263` (N2 §5); EJ-N2.10 AC · `01-Clean/EJ-N2.10-Geometria-Tramo/` | N2 §4.2; `ENM-D` D16; `NPG-NTS`; `NUGET` | 18 |
| 18 | U-N2.7 cierre | T-N2.7.3 a .7.6 | esencial; TPT y TPC en detalle, opcional | E1, E2, E3, E4, E7 · C1, C3, C4, C5 | EJ-N2.14 AC (relaciones); EJ-N2.15 AC · `01-Clean/EJ-N2.15-Anexo-Mapeos/` (filas 14 y 15, de T-N2.7.6); EJ-N2.17 AC, variantes D-EF, D-EF-1, INY, Q, F-1, F-2 y P-OUT (T-N2.7.6) · `01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/`; EJ-N2.19 AC, paso 8 (ver capítulo 20) | `ENM-D` D6, D7; `MS-REL`, `MS-INH`, `MS-CPLX`, `MS-CT`; T-N2.7.6: `MS-SQLQ`, `MS-KEYLESS`, `MS-UDF`, PostgreSQL 18 (`CREATE PROCEDURE`, `CALL`) y Npgsql; `SER:L200`; `PA:L260`; `PC:L187` | 18 |
| 19 | U-N2.3 | T-N2.3.1 a .3.4 | esencial (`PC:L343`); T-N2.3.2 complementario; T-N2.3.4 opcional | E1, E4 · C1, C3, C4 | EJ-N2.4 E (contraste) · `MU/Infrastructure/Persistence/DatabaseInitializer.cs`; EJ-N2.5 E (texto) · `…/Patrones-de-Acceso-a-Datos.md:L162`; EJ-N2.8 AC · `01-Clean/EJ-N2.8-Migracion-Aditiva/`; EJ-N2.13 AC · `01-Clean/EJ-N2.13-EnsureCreated-Y-Migrar/`; EJ-N2.7 AC, segunda parte: en PostgreSQL con el proveedor del capítulo 17, primera migración, instantánea y actualización local sobre base vacía, y la salida de la lectura sin seguimiento (N2 núcleo, `02-Persistencia-Y-Esquema-Versionado.md:L308`) | N2 §4.3, §7.1, §7.2; `MS-MIG`; `ESQ` §5.1 (contraste, privado) | 24 |
| 20 | U-N2.8 | T-N2.8.1 a .8.5 | T-N2.8.1 y .8.4 esencial; .8.5 complementario; .8.2 y .8.3 opcional | E1, E3, E4, E7 · C1, C3, C4, C5 | EJ-N2.16 AC · `01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/`; EJ-N2.19 AC (T-N2.8.4, pasos 1 a 3 y 7; T-N2.8.5, pasos 4 a 8) · `01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` | `ENM-D` D8, D16; `MS-CLI`, `MS-SCAF`, `MS-LOG`, `MS-MIG`; T-N2.8.4 y .8.5: `MS-SCH`, `MS-EF6`, `MS-MIGM`, `MS-PORT`, `MS-ENT` | 18 |
| 21 | U-N2.4 | T-N2.4.1 a .4.3 | esencial | E2, E4 · C5 | EJ-N2.9 AC · `01-Clean/EJ-N2.9-Catalogo-Y-Semilla/` | N2 §4.4; catálogo dado del caso | 18 |
| 22 | U-N2.5 | T-N2.5.1, .5.2 | autor desde la app esencial; desde QGIS y baja lógica, complementarios | E1, E2, E3 · C5 | EJ-N2.11 AC · `01-Clean/EJ-N2.11-Fecha-Autor-Baja/` | N2 §4.5; `MS-QF`; `ART` §4.3.3, corte U-N2.5 ↔ U-N3.6 | 12 |
| 23 | U-N2.6 | T-N2.6.1, .6.2 | complementario | E4 · C3 | EJ-N2.12 AC · `01-Clean/EJ-N2.12-Volcado-Y-Restauracion/`; EJ-N2.I AC, integración parcial U-N2.2 a U-N2.6 · `01-Clean/EJ-N2.I-Migrar-Sembrar-Levantar/` | N2 §4.6 y §5 | 12 |
| 24 | U-N2.9 | T-N2.9.1 a .9.4 | opcional | E2 · C1 | EJ-N2.17 AC · `01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/` (las siete variantes; las de T-N2.7.6 van en el capítulo 18, y su variante D-EF llama al procedimiento de la D); EJ-N2.18 AC (T-N2.9.4) · `01-Clean/EJ-N2.18-Niveles-De-Aislamiento/` | `ENM-D` D9; `ARQ:L1613`; `MS-TX`; `KB-CADM:L149-L164`, `KB-DTN:L187`, `KB-DT:L255` (privados); T-N2.9.4: `ART` §5.1.3 (fila T-N2.9.4) y PostgreSQL 18 §13.2, https://www.postgresql.org/docs/18/transaction-iso.html | 18; T-N2.9.4, 43 (medido, 1398) |
| — | Anexo de mapeos | 15 filas (14 y 15, de T-N2.7.6) | sigue a su dueño | — | EJ-N2.15 (cada fila compilada) | `ENM-D` D11; `ART` §5.1.3, tabla del anexo | 8 |
| 25 | U-N3.1 | T-N3.1.1 a .1.5 | esencial; T-N3.1.4 opcional | E1, E2 · C1, C3 | EJ-N3.1 E · `JWT/src/RestApiJwt.Api/Controllers/ProductsController.cs`; EJ-N3.2 E\* · `LE/src/MovilidadUrbana.ApiWeb/`; EJ-N3.3 AC, con controladores (`ENM-D` D12) · `01-Clean/EJ-N3.3-Endpoints-Tramo/`; EJ-N3.16 AC · `01-Clean/EJ-N3.16-DTO-Y-Mapeo/`; EJ-N1.20 AC, id de U-N1.10, se hace al cerrar este capítulo · `01-Clean/EJ-N1.20-Program-Comentado/` | N3 §4 U-N3.1; `ENM-D` D12 a D14; `MS-APIS`; `TMIN:L216`; `SER:L192-L202`; `ARQ:L1036`, `L1155`, `L1256`, `L2157`, `L2175` | 30 |
| 26 | U-N3.2 | T-N3.2.1 a .2.4 | esencial (`PC:L232`); T-N3.2.4 sin fuente en el Plan | E1, E2 · C1 | EJ-N3.4 E · `JWT/capturas/13-openapi-scalar.txt`; EJ-N3.5 E\* · `LE/tests/MovilidadUrbana.ApiWeb.Tests/DocumentationTests.cs`; EJ-N3.6 AC · `01-Clean/EJ-N3.6-Contrato-OpenAPI/` | N3 §4 U-N3.2 | 24 |
| 27 | U-N4.1 | T-N4.1.1, .1.2 | esencial | E1, E2 · C2 | EJ-N4.1 E\* · `LE/src/WebBlazor.HolaMundo/`; EJ-N4.2 E\* · `MU/Components/App.razor`; EJ-N4.4 E\* · `MU/Components/Shared/ReconnectionNotice.razor` | N4 §4.1 | 12 |
| 28 | U-N4.9 | T-N4.9.1 a .9.3 | esencial; tema oscuro sin fuente en el Plan | E1, E2 · C2 | EJ-N4.19 AC · `01-Clean/EJ-N4.19-Cascaron-Panel/` | `ENM-E` E1 y §2 (D1, D5); `KB-HV2`, `KB-HPC`, `KB-HPR`, `KB-BSDD` (privados: el ancla pública es EJ-N4.19 con `SALIDA.md`, `ART` §0) | 18 |
| 29 | U-N3.3 | T-N3.3.1 a .3.3 | esencial; JWT de la API sin fuente | E1, E2 · C2 | EJ-N3.7 E (nivel sin fuente) · `JWT/src/RestApiJwt.Auth/`; EJ-N3.8 E\* («malo») · `LE/src/WebBlazor.Login/`; EJ-N3.9 AC · `01-Clean/EJ-N3.9-Ingreso-Panel/` | N3 §4 U-N3.3; `AUTH` §6; `PC:L277` | 18 |
| 30 | U-N3.4 | T-N3.4.1 a .4.5 | esencial niveles 1 y 2; T-N3.4.4 opcional; T-N3.4.5 sólo con la otra variante de K-I.1 | E1, E2; E6 sólo en EJ-N3.12 | EJ-N3.10 E · `ProductsController.cs:L22`, `L48`; EJ-N3.11 AC · `01-Clean/EJ-N3.11-Politicas-Por-Nivel/`; EJ-N3.12 AC, opcional, ILUSTRATIVO · `01-Clean/EJ-N3.12-Autorizacion-Por-Recurso/`; EJ-N1.22, el caso de autorización antes de autenticación (viene del capítulo 7) | N3 §4 U-N3.4; `PA:L207`, `L251`; matriz dada del caso | 30 |
| 31 | U-N3.5 | T-N3.5.1 a .5.3 | esencial la cadena de conexión; clave JWT y `JwtOptions` sin fuente | E1 a E4 | EJ-N3.14 AC · `01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/`; EJ-N3.13 E · `REST` §4.6, §11.3; EJ-N3.8 como «malo» | N3 §4 U-N3.5; `PA:L262` | 18 |
| 32 | U-N3.6 | T-N3.6.1, .6.2 | esencial (DoD 5) | E1, E2 (E3 en ampliación) | EJ-N3.15 AC · `01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/` | N3 §4 U-N3.6; T-N2.2.2, dueña de la pregunta de T-N3.6.2 | 12 |
| 33 | U-N3.7 | — | opcional | sin escenario | EJ-N3.7 (topología) | N3 §4 U-N3.7; K-N13.4 | 4 |
| 34 | U-N4.2 | T-N4.2.1 a .2.3 | esencial (F6) | E1, E2 · C5 | EJ-N4.3 E\* · `MU/Components/Shared/SurfaceState.cs`; EJ-N4.9 E\* · `DOC-UX:L197-L232`; EJ-N4.10 AC · `01-Clean/EJ-N4.10-Flujo-Alta-Tramo/` | N4 §4.2; `DOC-UX:L38`, `L381-L389` | 18 |
| 35 | U-N4.3 | T-N4.3.1 a .3.5 | esencial; T-N4.3.4 sin fuente | E1, E2 | EJ-N4.5 E\* · `MU/Components/Pages/Localidades.razor`; EJ-N4.11 AC · `01-Clean/EJ-N4.11-Alta-Bacheo/`; EJ-N4.12 es de U-N4.5 (cap. 37; errata 2.1.3, `ART` L847) y se cita; EJ-N4.20 AC · `01-Clean/EJ-N4.20-ABM-Tramos/` | N4 §4.3; `ENM-E` E2; `KB-HPC`, `KB-HPR`, `KB-PANEL` (privados). Ancla pública (`PLAN:L366`): T-N4.3.4 y T-N4.3.5, EJ-N4.20 con su `SALIDA.md`; lo que el ejemplo no demuestre va como criterio del material, SIN VERIFICAR | 30 |
| 36 | U-N4.4 | T-N4.4.1 a .4.6 | complementario | E2 | EJ-N4.6 E\* · `MU/Components/Pages/Encuesta.razor`; EJ-N4.7 E\* · `MU/wwwroot/css/Tokens.css`; EJ-N4.13 AC · `01-Clean/EJ-N4.13-Biblioteca-Razor/` | N4 §4.4; `ENM-E` E3; `ENM-F` F-6 (escala de capas); `DOC-UX:L413`; `KB-HV2`, `KB-BV2` (privados). Ancla pública (`PLAN:L366`), con su `SALIDA.md`: T-N4.4.1, .4.2 y .4.5, EJ-N4.13 (`Dialog` y `Wizard` compartidos, N4 núcleo `04-…md:L305`); T-N4.4.3, .4.4 y .4.6, EJ-N4.19 (la hoja mínima propia) y EJ-N4.20 (los botones del ABM); lo que no demuestren va como criterio del material, SIN VERIFICAR | 36 |
| 37 | U-N4.5 | T-N4.5.1, .5.2 | esencial | E1 | EJ-N4.8 E\* · `LE/src/WebBlazor.Login/Components/Pages/Account/Login.razor`; EJ-N4.12 AC · `01-Clean/EJ-N4.12-Consulta-Sin-Permiso/` (errata 2.1.3: es de este capítulo) | N4 §4.5; `PA:L207` | 12 |
| 38 | U-N4.6 | T-N4.6.1 | complementario | puente a N9 | EJ-N4.18 E · la demo `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor` en `19fa5b9`, sin corrida; su traslado al panel, `01-Clean/EJ-N4.18-Modulo-JS-Aislado/`, con `SALIDA.md` (errata 2.1.3: un estado por tramo) | N4 §4.6; `ENM-E` E5; `MS-JS` | 6 |
| 39 | U-N4.10 | T-N4.10.1 a .10.4 | complementario (`PC:L340`, `L234`) | E1, E2 · C2 | EJ-N4.21 AC, A MEDIR · `01-Clean/EJ-N4.21-Costura-Mapa/` | `ENM-E` E4, E6, E9 y §2 (D3, D4); `MS-JS`; `LF-INS`; `NODE-REL`; `KB-BJS` (privado) | 24 |
| 40 | U-N4.7 | T-N4.7.1 a .7.4 | prueba y tasa, esenciales; heurísticas, tiempo y accesibilidad, complementarios; SUS opcional | E1, E2 | EJ-N4.14 AC · `01-Clean/EJ-N4.14-Usabilidad-Alta/` | N4 §4.7; `DOC-UX:L409`; `PA:L309` | 24 |
| 41 | U-N4.8 | T-N4.8.1 (alias de T-N13.3.1), .8.2, .8.3 (alias de T-N13.8.1) | opcional | E5 · C2 | EJ-N4.15 E\* · `LE/src/MovilidadUrbana.MAUI/Pages/`; EJ-N4.16 E\* · `LD/Concepts/Framework-Concept/Demo/`; EJ-N4.17 AC (ver §9) | N4 §4.8; K-N13.1; N13 §1 | 8 |
| — | H-1 | — | esencial (`PC:L345`) | E1, E2 | A CONSTRUIR, en I5 | `ART` §5.1.5, fila H-1 | 3 |

**Cobertura** [E1: `grep` sobre `ART:L588-L898` y sobre §2, con `diff`, 2026-12-08; recontado con `grep` sobre §2 y §3 el 2026-12-16, con T-N2.9.4, T-N2.7.6, T-N2.8.4, T-N2.8.5, EJ-N2.18 y EJ-N2.19]: 37 unidades y 127 temas, cada uno una vez (N1 38, N2 34, N3 22, N4 33); 79 ejemplos (N1 22, N2 20 con EJ-N2.I, N3 16, N4 21). Alias que remiten a su dueño: T-N4.8.1 y T-N4.8.3. Los documentos de detalle 01 a 04 (`ARTIFACTs/Temas/`) quedan como insumo congelado con las secciones desactualizadas que lista `ART` §5.1 en cada núcleo.

## 4. Las remisiones

**Lo que la guía 1 toma de otras** (una o dos líneas y el enlace al tema dueño):
- **Guía 3:** U-N7.3 (historias y criterios: dato para U-N1.5 y U-N4.2); U-N7.4, T-N7.4.2 y T-N7.4.3 (de la historia a la tarea: U-N1.9 cierre); la matriz de la tarea 4 (dato para U-N3.4).
- **Guía 2:** T-N5.1.4 (qué prueba lleva cada capa: T-N1.9.2 P2, U-N1.9 cierre); U-N5.2 (unitarias y dobles: compañera de U-N1.5 en el cierre de U-N1.9, `ART:L620`, `L453`). Frontera: T-N1.5.3 enseña **que** la regla se prueba sin base, con un repositorio falso; U-N5.2 enseña **cómo** se escribe la unitaria y el doble; el capítulo 10 la nombra; T-N5.7.3 (prueba de arquitectura: U-N1.6, K-I.2); U-N5.4 (pruebas contra PostGIS: N2); U-N5.3 (201, 400, 403: U-N3.1 y U-N3.4).
- **Guía 5:** T-N8.2.1 (la constitución, cuando la metodología dice «con C»); U-N8.1 (tradicional frente a SDD).
- **Guía 6:** U-N12.9 (la consola conversacional en el panel: U-N4.4 y U-N4.9 la nombran; T-N4.4.4 le reserva una capa).
- **Guía 7:** T-N13.3.1 y T-N13.8.1 (alias de U-N4.8); T-N13.6.5 (auth en MAUI: U-N3.7).
- **Complemento de Entorno:** U-N6.1 a U-N6.3 (Git y base en contenedor: U-N2.2, U-N2.3, U-N2.6); U-N6.5 (desde cero: evaluación DoD 4 de U-N1.6).
- **Complemento de Mapas:** U-N9.4, T-N9.4.6 y T-N9.4.7 (qué capa cruza: U-N4.10); el SRC de N9 (T-N2.2.3, P-11).

**Lo que otras toman de la guía 1:** guía 2 (todas las capas como objeto de prueba; U-N1.5, U-N1.6); guía 3 (la arquitectura que recorre con el mapa-simple); guía 4 (U-N1.5 en T-N11.4.3); guía 5 (la arquitectura y la tabla de T-N1.9.3 como restricción de la constitución); guía 6 (N1, N3 y N4: U-N4.9, U-N4.4 y T-N4.4.4; U-N2.1 y U-N3.5, R8); guía 7 (U-N1.2, U-N1.10, U-N2.1, U-N2.7, T-N2.1.3, U-N3.1, U-N3.3, U-N3.4, U-N3.6, U-N4.1, U-N4.6, U-N4.10, T-N4.8.2 y V2, R8; y los ejemplos EJ-N4.15, EJ-N4.16 y EJ-N4.18, que usa sin ser dueña, `ART:L1428`); complemento de Mapas (U-N4.6, U-N4.10; T-N2.2.2, dueña de la pregunta de T-N9.3.2; T-N2.2.3); complemento de Entorno (U-N6.4 y U-N6.5 piden N2, N3 y N4, según `ART` §4.2; `PLAN:L468` dice N1, N3 y N4: diferencia anotada en §9 para la coordinación); `03-Metodos-Y-Marcos/` (EJ-N1.18); `Preguntas-De-Consulta.md` (CON-1 y CON-2).

## 5. Las plantillas y los anexos

| Archivo | Campos | Se presenta en |
| --- | --- | --- |
| `Plantilla-ADR.md` (`PLAN` §5.3) | decisión propia, contexto, alternativas y consecuencias (`P:05` `L65`, en T-N1.7.2); la alternativa descartada (EJ-N1.15); el criterio de `ARQ:L2424` como pregunta, con las dos variantes de K-I.1 | U-N1.7, T-N1.7.2, parte 7 |
| `Anexo-Mapeos-EF-Core.md` (`PLAN` §5.3; `ENM-D` D11) | Caso · En el caso vial · Configuración · Qué queda en la base · Dueño; 15 filas: la 13, de `REV`, AJ-8 (b); la 14, «Entidad sin clave», y la 15, «Función mapeada», de T-N2.7.6; cada fila compilada en EJ-N2.15, y la que no compila no se publica | cierre de la parte 2; lo nombran T-N2.7.3, T-N2.7.4, T-N2.7.6 y T-N3.1.5 |

Los demás artefactos (ficha de paquete, flujo `FLU-`, tabla de estados, matriz nivel × operación, guion de usabilidad) van comentados en la parte 7 de su tema, sin archivo propio, porque `PLAN` §5.3 no los nombra (pregunta a la coordinación en §9).

## 6. El concepto de la lámina

**LG-01** (carta 014). **Pregunta que abre:** «¿Dónde va cada pieza del alta de un tramo, y quién puede depender de quién?».

**Las preguntas en orden, con su artefacto** (como el mapa-simple, una flecha por paso):

| Paso | Pregunta | Artefacto |
| --- | --- | --- |
| 0 | ¿Qué duele del esquema que ya conozco? | el alta clásica anotada (EJ-N1.17) |
| 1 | ¿Hacia dónde apuntan las flechas? | el mapa de referencias (EJ-N1.11) |
| 2 | ¿Quién arma la aplicación antes del primer pedido? | el arranque en sus versiones (EJ-N1.21, cap. 4; el `Program.cs` comentado, EJ-N1.20, llega al cerrar la API) |
| 3 | ¿Qué es verdad del tramo, se guarde como se guarde? | la entidad `Tramo` (EJ-N1.12) |
| 4 | ¿Qué quiere hacer el usuario? | el caso de uso con su prueba sin base (EJ-N1.13) |
| 5 | ¿Cómo decido y dejo constancia? | el ADR (EJ-N1.15, cap. 12, antes de la persistencia) |
| 6 | ¿Cómo se vuelve fila y cómo cambia la tabla sin perder la cuenta? | la migración (EJ-N2.7, EJ-N2.8) |
| 7 | ¿Qué publica la API y quién puede llamarla? | el contrato y la matriz nivel × operación (EJ-N3.6, EJ-N3.11) |
| 8 | ¿Qué ve la persona y por dónde navega? | el flujo del alta y el panel (EJ-N4.10, EJ-N4.20) |

Los pasos siguen el orden de lectura de §2 (aplicación 1.1, H4).

**Qué se ve primero:** la pregunta de apertura y el corte de la calzada con el núcleo marcado en el centro (Domain y Application) y las capas externas (Infrastructure, WebAPI y Panel) **alrededor**, no apiladas encima ni debajo, cada una con su flecha de dependencia hacia el núcleo.

**Las flechas de dependencia (obligatorias en el dibujo):** Infrastructure → Application; WebAPI → Application; Panel → Contracts (errata 2.1.3: como la LG-01 2.1 y el código, K-I.1); Application → Domain. Ninguna flecha sale del núcleo hacia afuera. El dibujo no apila Application sobre Infrastructure: esa imagen es la de «la lógica depende de la base» que U-N1.9 (T-N1.9.2) y U-N1.2 desarman.

**Las hermanas:** la 1 y la 2 comparten el dibujo del corte de la calzada de LC-00 (§3.8 de su especificación). Los textos 14 a 16 y 17 llevan, tal cual, los rótulos de capa de LC-00 §3.8 («Blazor Interactive Server para el panel», «Web API REST con OpenAPI», «EF Core · PostgreSQL con PostGIS», «.NET 10 y C#»), precedidos por el nombre de la capa Clean. Pedido a la coordinación: que LG-02 use los textos 12 a 17 de abajo tal cual, con las mismas flechas, y pinte, sobre cada capa, la prueba que le toca (T-N5.1.4).

**Los elementos y su texto exacto:**
1. «Guía 1 · Arquitectura .NET Clean»
2. «¿Dónde va cada pieza del alta de un tramo, y quién puede depender de quién?»
3. a 11. las nueve filas de la tabla de arriba, cada una como «n · pregunta → artefacto» (por ejemplo, «4 · ¿Qué quiere hacer el usuario? → el caso de uso con su prueba sin base»)
12. «Domain · lo que es verdad del tramo»
13. «Application · lo que quiere hacer el usuario»
14. «Infrastructure · EF Core · PostgreSQL con PostGIS»
15. «WebAPI · Web API REST con OpenAPI»
16. «Panel · Blazor Interactive Server para el panel»
17. «Las dependencias apuntan hacia adentro · todo sobre .NET 10 y C#»
18. «Contenedores, Git y CI: complemento de Entorno»
19. «Mapa: bundle JS con Leaflet; sigue en el complemento de Mapas»
20. «Las historias llegan dadas del caso: se aprenden a producir en la guía 3»; diccionario (U-N2.1, P-7) y matriz (U-N3.4) son de esta guía (L5)

**Boceto:**

```text
 [1] Guía 1 · Arquitectura .NET Clean          [2] ¿Dónde va cada pieza del alta...?
 ┌─[18] banquina ─┬──────────────── calzada en corte ─────────────────┬─[19] banquina ─┐
 │ Contenedores,  │ [16] Panel ← 8   [15] WebAPI ← 7   [14] Infra ← 6 │ Mapa: bundle   │
 │ Git y CI       │      │                │                 │         │ JS con Leaflet │
 │                │      ▼                ▼                 ▼         │                │
 │                │  ╔══════════════ núcleo ════════════════════════╗ │                │
 │                │  ║ [13] Application ──► [12] Domain    ← 3, 4   ║ │                │
 │                │  ╚══════════════════════════════════════════════╝ │                │
 │                │  [17] Las dependencias apuntan hacia adentro ·    │                │
 │                │       todo sobre .NET 10 y C#                     │                │
 └────────────────┴──── 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 ───────────┴────────────────┘
 [20] Las historias llegan dadas del caso: se aprenden a producir en la guía 3
```

## 7. El documento

**Frontmatter** (campos de `PL` §3):

```yaml
doc_id: guia-01-arquitectura-net-clean          # PROPUESTA DEL TRAZADO
doc_type: study-guide
title: Guía 1 · Arquitectura .NET Clean
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: alta en lo capturado; media en lo rotulado como criterio de esta guía
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [desarrollador que recién empieza, practicante de la Tecnicatura en Programación]
prerequisites: ["Git y la base en contenedor (complemento de Entorno, U-N6.1 a U-N6.3)", "los datos del caso (01-Marco-De-Referencia/Caso-De-Estudio.md)"]
sdk_validado: "<SDK de .NET 10 de global.json; Node.js 22.23.5 para EJ-N4.21>"
traces: [U-N1.0 … U-N4.10, T-…, EJ-…]   # los 37, 123 y 77 ids de §3
related: [Guias/02-Pruebas/, Guias/03-Desarrollo-Tradicional/, Guias/04-Agentes/, Guias/05-Desarrollo-Con-SDD/, Guias/06-Capa-IA/, Guias/07-Aplicaciones-Moviles-UICascaron/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Guias/Complemento-Mapas-Y-GIS/, Ejemplos/01-Clean/]
guia: 1
nucleos: [N1, N2, N3, N4]
escenarios: [E1, E2, E3, E4, E5, E6, E7]
```

**Si conviene partirlo.** Sí, como propuesta para el piloto. El largo estimado pasa de lejos lo manejable, y `ART` §3.1 prevé «cuatro documentos autocontenidos, uno por capa». Hallazgo: con cuatro, N3 y N4 se piden entre sí (U-N3.3 pide U-N4.1; U-N4.3 pide U-N3.1), así que los documentos 3 y 4 quedan en ciclo aunque los capítulos no. **Propuesta:** tres documentos, 1 · Clean y el arranque (N1), 2 · Persistencia con EF Core (N2, con el anexo) y 3 · La API y el panel (N3 y N4), que son las tres partes de §2; la variante de cuatro sirve si el documento de N4 declara que sus capítulos 27 y 28 se leen antes de U-N3.3. Lo decide el piloto con el largo medido.

**Largo total estimado** (SIN MEDIR): parte 1, unos 232.000; parte 2, unos 188.000 con el anexo; parte 3, unos 327.000 con H-1; con la introducción y la apertura de cada capítulo, **unos 760.000 caracteres** (rango de 520.000 a 1.010.000, con 4.000 a 8.000 por sección).

## 8. El orden de escritura

Dentro de la guía los capítulos van en paralelo (`PLAN` §6.3); lo que espera es el código de los ejemplos, que se encadena.
- **Antes de empezar:** el piloto (T-N1.1.2 con EJ-N1.1) y su molde; la base técnica (`global.json` y `Directory.Packages.props`, carta 013); `Caso-De-Estudio.md` con historias, diccionario v1, catálogo v1 y matriz; U-N6.1 a U-N6.3 del complemento de Entorno.
- **Ola 1, en paralelo:** capítulos 1 a 13 (N1), 14 a 18 y 24 (EF Core y contraste), 25 y 26 (API sin identidad), 27, 28, 36 y 38 (panel sin datos). Cadena de código: EJ-N1.11 → EJ-N1.12 → EJ-N1.13 → EJ-N2.7, primera parte (modelo y configuración, cap. 14) → EJ-N2.14 y EJ-N2.15 → EJ-N3.3 y EJ-N3.16; el proveedor de PostgreSQL (cap. 17) va antes de la segunda parte de EJ-N2.7.
- **Ola 2:** el capítulo 19 (completa EJ-N2.7 con la migración, sobre el cap. 17), los 20 a 23 (piden EJ-N2.7 completo), 29 a 33 (identidad), 34, 35, 37, 39 y 40 (piden la API), y el anexo (pide EJ-N2.15 compilado).
- **Ola 3:** EJ-N1.20 (pide el cierre de U-N2.7 y U-N3.1), EJ-N2.I, la prueba de autor de EJ-N2.11 tras EJ-N3.15, capítulo 41 y H-1.
- **De otras guías, escrito antes:** nada en texto; las remisiones a las guías 2, 3, 5, 6 y 7 y al complemento de Mapas apuntan a ids estables (`PL` §5.1) y se verifican en la etapa 6.

## 9. Lo pendiente

**SIN VERIFICAR** (de `ART`): las versiones de QGIS, NetTopologySuite, Docker, Scalar, TypeScript, esbuild, `@types/node` y Bootstrap, y el fin de soporte de Node 22; la validación de ámbitos con `WebApplication.CreateBuilder` (T-N1.10.7, lo mide EJ-N1.22); el índice único en uno a uno y los nombres de columna del objeto de valor (anexo); ASP.NET Core Identity (P-12); Hexagonal frente a Onion; RPL-1.5; la fase de T-N2.3.2; el formato del SAER; el tope de 32 h de T3 (P-ENM-A.4); que Visual Studio rechace nombres repetidos.

**Preguntas abiertas de `ART` §10 que tocan la guía:** P-ENM-A.1 (¿el esquema compartido con QGIS es ajeno?); P-ENM-A.4; P-ENM-D.1 (EF Core 10.0.12 con Npgsql 10.0.3 o 10.0.16 con 10.0.4); P-NODE.1; P-11 (SRC); P-12; PP-1 y PP-2; D8 (terminado de I1 e I2, al V-COO en la etapa 4); L-3 y L-4 (motor de contenedores y evaluación, para el organismo).

**T-N1.10.8 y P-ENM-D.2, respondida** (P1 de quien pidió, 2026-12-08, 20:41; literal en `ART` 2.1.1 §10). Reemplaza la regla de dos entornos: la sección parte de C# básico y de quien no conoce la inyección (el `new` a mano de EJ-N1.21 frente a `IServiceProvider`). Único contraste, Spring: «The container then injects those dependencies when it creates the bean» (`SPR-DI`, Spring Framework 7.1.0, 2026-12-08); React, a lo sumo en una nota (`REACT-CTX`). Sale NestJS. Las citas y la pregunta, en `ART` §5.1.2. Búsqueda R5: «Spring Framework reference dependency injection».

**Decisiones del trazado que piden confirmación:**
- U-N1.0 va como capítulo 1, antes de la apertura de U-N1.9, porque la apertura pide U-N1.0; «la apertura abre la guía» se cumple en el relato de la introducción.
- U-N4.1 y U-N4.9 van entre U-N3.2 y U-N3.3, como en `ART` §4.3.3 (T5), porque U-N3.3 configura el ingreso del panel.
- La prueba de autor de U-N2.5 (corte de `ART` §4.3.3) se escribe en U-N2.5 y se ejecuta al cerrar U-N3.6, que remite a ella.
- U-N2.6 pide «N6» sin unidad: se toma U-N6.2; si pide U-N6.5 (restauración), queda hacia adelante.
- EJ-N4.17 (captura de un toque) y EJ-N13.12 de la guía 7 describen lo mismo: con K-N13.1 se propone no construir EJ-N4.17 y remitir a EJ-N13.12; como cambia la cuenta de 97 A CONSTRUIR, va como errata al expediente 0002. **Aplicada en `ART` 2.1.3:** EJ-N4.17 no se construye y remite a EJ-N13.12.
- La carpeta de EJ-N1.16 (en `Integracion/`: es integración, `NI` §3.1) y la de EJ-N2.I (en `Ejemplos/01-Clean/`, como la integración parcial EJ-N12.26 de la guía 6): cerradas por la coordinación.
- Los artefactos sin archivo de §5: ¿alguno pasa a plantilla de la guía?
- U-N6.4 y U-N6.5 piden N2, N3 y N4 en `ART` §4.2 y N1, N3 y N4 en `PLAN:L468`; el trazado sigue `ART`. Lo resuelve la coordinación.

**Lo que va hacia adelante, declarado** (aplicación 1.1):
- **EJ-N2.7** se parte: el modelo y su configuración, sin base, en el capítulo 14; la lectura sin seguimiento, como código, en el 16; la base PostgreSQL, la primera migración y la salida de la lectura, en el 19, después del proveedor del 17.
- **EJ-N1.21:** dos versiones en el capítulo 4 y la tercera, por capa, en el 7.
- **EJ-N1.22:** el caso «autorización antes de autenticación» pide U-N3.3 y U-N3.4: se cita desde el capítulo 30, no desde el 7.
- **U-N1.6:** la evaluación desde cero (DoD 4) va con U-N6.5, del complemento de Entorno, después de la guía 1 (`ART:L473`). La apertura del capítulo 11 lo dice.

**Lo que el piloto tiene que medir:** el largo real de una sección y de un capítulo (calibra los 6.000); el costo por capítulo; si la guía se parte y en cuántos documentos; los umbrales de G4 y la primera pregunta de PP-1; si la forma del capítulo partido se lee; la corrida de EJ-N2.15 con las dos combinaciones de P-ENM-D.1; y la costura de EJ-N4.21 con Node 22, A MEDIR.

## 10. El ajuste de MR y de PL

**`MR`** (sin editarlo):
1. §10 y el cuerpo nombran `ART` 2.0; rige la 2.1.
2. §8: RL-6 dejó de ser propuesta y suma el complemento de Entorno (`ART` §4.3.2); la fila del complemento de Entorno suma la guía 7, y la de Mapas, la 7 (U-N9.5).
3. C2 dice «Blazor Server»; la guía usa «Blazor Interactive Server» (`PC:L231`): conviene un solo término.
4. §9, glosario del caso: faltan «diccionario de datos v1», «historia» y «matriz nivel × operación», que la guía 1 usa como dato desde `Caso-De-Estudio.md`.
5. `doc_id`: se propone `marco-de-referencia`, con la misma convención que §7.

**`PL`** (sin editarla):
1. **Capítulo partido** (U-N1.9, U-N1.10, U-N2.7 y, por arrastre, U-N2.1): falta la forma. Propuesta: el primer bloque lleva el ancla `u-n1-9` y sólo sus temas; el segundo, `## U-N1.9 (cierre) …` con ancla `u-n1-9-cierre`, una línea «Viene de …» y sin repetir la apertura del capítulo; un solo archivo de trabajo por unidad.
2. **Partes sin id** (las tres de §2 y las tres secciones de N2): con el capítulo en `##`, no tienen nivel de título. Propuesta: un separador con rótulo en negrita, o el título del documento si la guía se parte (§7).
3. **Tema alias** (T-N4.8.1, T-N4.8.3): la regla de las siete partes no aplica; propuesta: título, línea de cabecera y una o dos líneas que remiten al dueño.
4. **Ficha de hueco** (H-1): forma propia, sin las siete partes, con «A CONSTRUIR» y su incremento.
5. **Anexo de la guía** que no es plantilla (`Anexo-Mapeos-EF-Core.md`): `PL` §5.2, parte 7, sólo prevé plantillas; falta la regla «el anexo no enseña: cada fila enlaza el ancla del dueño».
6. **`sdk_validado`:** «cada entorno» debe nombrar también Node.js, no sólo el SDK y Python.
7. **Marca PPS por tema:** si la unidad tiene una marca y `ART` no da otra para el tema, el tema hereda la de la unidad (las tablas de N4 no traen columna).
8. §1 nombra el temario 2.0; rige la 2.1.
9. **Guía partida** (§7 de este trazado): `PL` §3 dice «uno solo por guía, no por capítulo» y no prevé la partición de `ART:L225`. Propuesta: cada documento parcial lleva su frontmatter, con `doc_id` `guia-01-…-parte-<n>`, `traces` sólo con sus ids y `related` a las otras partes; las remisiones entre partes van con ruta relativa y ancla del tema dueño (`PL` §5.1); la introducción de la guía queda en la parte 1.

## Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | Trazador de G1 (fase 1138) | Trazado inicial |
| 1.1 | 2026-12-08 | Aplicador de G1 (fase 1138) | Aplicación de la refutación (`Trazado.refutacion.md`): H1 a H6 y H8 a H11 aplicados; H7 aplicado en (a), (c) y (d), y en (b) se mantiene `ART` §4.2 y la diferencia con `PLAN:L468` pasa a §9. Detalle en `Trazado.aplicacion.md` |
| 1.2 | 2026-12-08 | Aplicador de los cruces (carta `EXP2/evidencia/015`) | Cruces de `Coordinacion-Trazados.md` §2: R8 (§4), L5 (§6, texto 20) y carpetas (§9). Detalle en `../Aplicacion-Cruces.md` |
| 1.3 · 2.1.1 | 2026-12-08 | Aplicador de la 2.1.1 (carta `EXP2/evidencia/016`, fase 1186) | §9: P-ENM-D.2 respondida (P1); T-N1.10.8 parte de C# básico, con Spring como único contraste y React a lo sumo en una nota; sale NestJS. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md` |
| 1.4 · 2.1.3 | 2026-12-10 | Aplicador de la errata (carta `EXP2/evidencia/037` §3.4; fase 1163) | Filas de `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §2 que tocan este trazado: §3, EJ-N4.12 pasa del capítulo 35 al 37 (U-N4.5) y EJ-N4.18 a un estado por tramo; §6, «Panel → Contracts»; §9, EJ-N4.17 aplicada. Detalle en `../Cohesion/Aplicacion-Errata-2-1-3.md` |
| 1.5 · 2.1.3 | 2026-12-10 | Aplicador de la errata del cierre de la cohesión (carta `EXP2/evidencia/037` §3.4; `../Cohesion/Decisiones-Presidencia.md` D7 y D22) | T-N2.9.4, escrito, entra en §2 (capítulo 24) y EJ-N2.18 en §3 (fila 24). Se separa en dos renglones la fila 1.4, que estaba pegada a la 1.3. Detalle en `../Cohesion/Cierre.errata.md` |

Sigue: refutación · refutador G1
