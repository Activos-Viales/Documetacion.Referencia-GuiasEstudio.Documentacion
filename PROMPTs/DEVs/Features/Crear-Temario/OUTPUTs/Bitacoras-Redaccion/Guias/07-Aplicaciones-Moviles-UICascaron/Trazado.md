| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | G7 · Guía 7 · Aplicaciones móviles con UICascaron (N13, `ART` §5.7) |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.1 (fase 1138, etapa 0) |
| `ART` 2.1 leído | §0; §2; §3.1; §3.3; §4.1 a §4.6; §5.7.1 entero (L1230-L1290); las filas de las unidades remitidas en §5.1, §5.2, §5.3, §5.5 y §5.8; §6 (fila N13, L1420; carpetas, L1437; usados sin ser dueño, L1428); §7 (L1447); §10 (P-N13.1 a P-N13.3, U-1 a U-5, PP-2) |
| Otras lecturas | `PLAN` §4, §5, §6; `MR` y `PL` 0.2 enteros; `N13` 1.1 (§1 a §10); `REV:L44-L78`; `CT/OUTPUTs/Bitacoras/Integracion-2/Fases-Construccion.md` §3; `UIC/` en `e63fe48` [E1: `git log --oneline -1` → `e63fe48 Merge pull request #7`; `status -sb` → `## main...origin/main`, 2026-12-08] |

Siglas: las de `ART` §0 y la carta 002 §1. Además: `U@` = `UIC/` en `e63fe48`; `Sh/` = `POC/src/UICascaron.Shell/`; `Co/` = `POC/src/UICascaron.Content/`; `EM/` = `RG/Ejemplos/07-Movil/`. Toda ruta de `UIC/` se comprobó con `ls` el 2026-12-08 [E1].

## Índice

0. Voces del trazado
1. La ficha de la guía
2. El índice de la guía
3. La tabla de capítulos
4. Las remisiones
5. Las plantillas de la guía
6. El concepto de la lámina
7. El documento
8. El orden de escritura
9. Lo pendiente
10. El ajuste de `MR` y de `PL`
11. Control de cambios

## 0. Voces del trazado

| Voz | Aportó | Objetó, y cómo quedó |
| --- | --- | --- |
| V-MOV (voz técnica) | El orden de `ART`, que sigue los ocho fundamentos de `REV:L59-L67` (`ART:L1247`); las carpetas de los ejemplos | Copiar los existentes de `POC/` a `EM/`: se citan en `U@` (`ART:L1424`) |
| V-EDM | Una pregunta llana por capítulo en el índice; plantillas atadas a un tema | Una plantilla con un campo que se explica cuatro capítulos después: se parte el comentario (§5) |
| V-ACA | Perfil de entrada de `DG:L63`: sabe C#, .NET básico y git; «no conoce MAUI, Blazor WebAssembly, firma digital ni integración continua» | Que U-N13.1 y U-N13.2 corran el ejercicio 1 en un contenedor Docker sin pedir U-N6.2 (§1 y §9) |
| UX (lámina) | El teléfono en dos capas con el puente entre ellas; la API de la guía 1 como segundo extremo | Dibujar la API del framework: sólo conceptos (`REV:L53`) |
| V-NOV | Leyó el índice de §2 | Marcó «OTA», «outbox», «idempotencia», «carta muerta», «staging», «ROPC», «AOT», «arranque en frío» y `requires`/`optional`: la línea de cada capítulo los dice en llano y la sección los define en su parte 2. Declarado: no entiende el índice sin la guía 1 leída. En la 1.1, «contenedor» con tres sentidos: la guía dice siempre «contenedor nativo» (la app MAUI), «contenedor Docker» (donde corren los ejercicios) y «contenedor de servicios» (el de `MauiProgram`, de U-N1.10; `ART:L1239`) |

## 1. La ficha de la guía

- **Para quién.** El practicante de la extensión móvil de la PPS que va a construir «una aplicación tipo como la de la PoC de relevamiento vial» (`REV:L23`, AJ-2), y quien ya hizo la aplicación Clean de la guía 1 y necesita un segundo cliente que trabaje sin señal (`ART:L1234`).
- **Qué deja.** Una captura de un toque que guarda el hallazgo sin señal y lo envía una sola vez, con su autor, a la API de la guía 1 (PdC-8, `NI:L407`); el criterio para decidir qué viaja por tienda y qué por el canal; una publicación firmada vista en rojo y en verde. Los fundamentos de MAUI y Blazor entran «siempre mediante el framework» (AJ-2); el contenido es Blazor WebAssembly en un `HybridWebView`, y Blazor Hybrid es contraste en una línea (`REV:L56-L57`).
- **Qué hay que saber antes, por guía** (`ART:L1234`; `PLAN` §4.3): la guía 1 (con U-N1.10 y N3), la 2, el complemento de Entorno (U-N6.1 a U-N6.6) y el de Mapas (U-N9.5).
- **Por unidad** (`ART` L1238-L1245): U-N13.1 pide U-N4.1 y U-N1.2; U-N13.2 pide U-N1.10; U-N13.3 pide U-N4.1 y U-N4.6; U-N13.5 pide U-N6.2 y U-N6.3 (sólo para correr los ejercicios); U-N13.6 pide U-N2.1 y U-N3.3; U-N13.7 pide U-N5.2, U-N6.1 y U-N6.6; U-N13.8 pide U-N3.1, U-N3.4, U-N3.6 y U-N9.5. Además, U-N13.1 y U-N13.2 corren el ejercicio 1 (EJ-N13.1) en un contenedor Docker (`DG:L279-L281`): piden U-N6.2 y U-N6.3 sólo para correrlo, igual que U-N13.5 (§9).
- **Por variante de metodología** (`ART:L1284`): con B, U-N13.1, U-N13.4, U-N13.6 y U-N13.8 parten de una historia con criterios, y la integración usa historias, backlog y plan de pruebas: U-N7.3 y U-N7.5 (guía 3). Con C, U-N13.8 usa spec, plan y tareas: U-N8.2 a U-N8.4 (guía 5). Quien no leyó esa guía lee el resumen de una o dos líneas de §4 y su remisión.
- **Rutas de lectura.** RL-6, la propia (`ART:L433`); RL-5, por pregunta; RL-4 sólo como «opcional» (`ART` §4.3.3). RL-1 a RL-3 no la usan.
- **Escenarios.** E5, el propio; E2 (alta desde la app); E1 (los tramos que baja); E4 en U-N13.7. Contextos C2 (rama «captura MAUI sin conexión»), C1 y C5 (`ART:L1234`).
- **Marca PPS.** Opcional en las ocho unidades y los 32 temas (`ART` §3.1; `PM:L95-L97`; `PA:L72`; `PC:L231`).

## 2. El índice de la guía

Como lo ve el lector. Títulos de `ART` L1238-L1282; la línea en cursiva es la pregunta del capítulo, en llano (V-NOV).

**U-N13.1 ¿Por qué otro cliente? Del panel sin señal a la app que se actualiza sola**
*¿Por qué no sirve el panel en el camino, y qué parte de una app cambia sin pasar por la tienda?*
- T-N13.1.1 El panel no anda sin red · T-N13.1.2 Contenedor nativo y contenido · T-N13.1.3 Lo que permiten las tiendas

**U-N13.2 El contenedor nativo: `MauiProgram`, permisos y pantallas propias**
*¿Qué se instala por tienda, qué arranca primero y qué permisos pide? (El contenedor nativo es la app MAUI; no es el contenedor de servicios que arma `MauiProgram` ni el contenedor Docker de los ejercicios.)*
- T-N13.2.1 `MauiProgram` · T-N13.2.2 Permisos por tienda · T-N13.2.3 Pantallas propias · T-N13.2.4 Ciclo de vida

**U-N13.3 El contenido: Blazor WebAssembly en un `HybridWebView`**
*¿Dónde corren las pantallas de negocio y cómo llegan a la vista sin un servidor web?*
- T-N13.3.1 Tres modelos de hospedaje · T-N13.3.2 `HybridWebView` · T-N13.3.3 Servir sin servidor · T-N13.3.4 Componentes y publicación · T-N13.3.5 El arranque del contenido: `Program.cs`, rutas e inyección

**U-N13.4 El puente de capacidades**
*¿Cómo le pide una pantalla al teléfono la ubicación o la cámara, y qué hace si no la tiene?*
- T-N13.4.1 Un solo método · T-N13.4.2 Catálogo, `requires`, `optional` · T-N13.4.3 El contrato · T-N13.4.4 Cámara, audio y GPS

**U-N13.5 Actualizar sin tienda: OTA firmada con vuelta atrás**
*¿Cómo llega una pantalla nueva por la red, cómo sabe el teléfono quién la publicó y qué hace si viene rota?*
- T-N13.5.1 Bajar no es aplicar · T-N13.5.4 Firmar y verificar: clave privada, clave pública y hash · T-N13.5.2 Nada sin firma · T-N13.5.3 Hacia adelante y vuelta atrás

**U-N13.6 Sin red y con cuenta**
*¿Dónde espera un hallazgo sin señal, cuándo se envía, en nombre de quién y por qué no llega dos veces?*
- T-N13.6.1 Base local · T-N13.6.2 Outbox · T-N13.6.3 Idempotencia y carta muerta · T-N13.6.4 Clases de acción y red · T-N13.6.5 Sesión

**U-N13.7 Probar la app y proteger lo que funciona**
*¿Cómo sé que un cambio no rompió lo que andaba antes de que llegue a un teléfono?*
- T-N13.7.1 La compuerta · T-N13.7.2 Rojo provocado · T-N13.7.3 Contenido sin teléfono

**U-N13.8 Integración: un toque crea el hallazgo y la API de la guía 1 lo recibe**
*¿Cómo se arma la captura del caso de punta a punta, del toque a la base de la guía 1?*
- T-N13.8.1 Un toque · T-N13.8.2 La alerta · T-N13.8.3 La API como servidor · T-N13.8.4 Evidencias pesadas

El orden es el de `ART` y respeta sus prerrequisitos: ninguna unidad pide una posterior (L1238-L1245), y T-N13.5.4 va antes de T-N13.5.2, como manda su título (L1268). Los alias de N4 no son secciones de esta guía: T-N4.8.1 remite a T-N13.3.1, y T-N4.8.3, a T-N13.8.1 (`ART:L509`).

## 3. La tabla de capítulos

Marca PPS: **opcional** en todas las filas. Largo: unos 6.000 caracteres por sección (de 4.000 a 8.000), **SIN MEDIR hasta el piloto**; la apertura del capítulo, unos 1.500, criterio de este trazado, SIN MEDIR. Estados de `ART` §0. Los E\* y AC llevan carpeta en `EM/` (§9: E\* sin copiar código, ERRATA de `ART`).

| Capítulo | Secciones, con sus ejemplos | Esc. | Ejemplos: id · estado · carpeta | Fuentes que lee quien escriba | Largo |
| --- | --- | --- | --- | --- | --- |
| U-N13.1 | 1.1 (ninguno); 1.2 (EJ-N13.1; EJ-N4.16, lo usa); 1.3 (ninguno) | E5 · C2 | EJ-N13.1 · E\* · `EM/EJ-N13.1-Compilar/`; EJ-N4.16 · E\* · `LD/Concepts/Framework-Concept/Demo/` | `ART` L1238, L1251-L1253; `N13` §3, §4 U-N13.1; `DG` §4.1-§4.2 (L125-L169); `MFG:L143-L145`, L219-L220; `MS-HOST`; `PC:L231`; `DG:L129-L131`, L512 | 18.000 + 1.500 |
| U-N13.2 | 2.1 (EJ-N13.1, EJ-N13.2); 2.2 (EJ-N13.2); 2.3 (EJ-N4.15, contraste); 2.4 (ninguno) | E5 · C2 | EJ-N13.2 · E · `Sh/MauiProgram.cs`, `Sh/Platforms/Android/AndroidManifest.xml`; EJ-N4.15 · E\* · `LE/src/MovilidadUrbana.MAUI/Pages/` | `ART` L1239, L1254-L1257; `Sh/MauiProgram.cs:L24-L52`; `…/AndroidManifest.xml:L12-L14`; `MFG:L220`; `DG:L145`, L174, L189-L192, L243-L244; `ADR1`; `T02` §2; `DG` ej. 1 (L275-L284) | 24.000 + 1.500 |
| U-N13.3 | 3.1 (EJ-N4.16, lo usa); 3.2 (ninguno); 3.3 (EJ-N13.4); 3.4 (EJ-N13.3); 3.5 (ninguno: §9) | E5 · C2 | EJ-N13.4 · E · `Sh/Hosting/ServidorDeContenido.cs`, `Sh/Pages/ContenidoPage.xaml.cs:L37-L43`; EJ-N13.3 · E\* · `EM/EJ-N13.3-Contenido-Navegador/` | `ART` L1240, L1258-L1262; `MS-HOST`; `MS-HWV`; `MFG:L207-L211`; `DG:L134-L136`; `Co/Program.cs:L16-L28`, `Co/App.razor:L1`, `Co/Pages/Inicio.razor:L1`, `Formulario.razor:L1`; `DG` ej. 8 (L401-L408) | 30.000 + 1.500 |
| U-N13.4 | 4.1 (ninguno); 4.2 (EJ-N13.5); 4.3 (ninguno); 4.4 (EJ-N13.13) | E5 · C2 | EJ-N13.5 · E · `POC/src/UICascaron.Core/Contracts/Puente/CatalogoDeCapacidades.cs`, `Co/declaracion-del-contenido.json`; EJ-N13.13 · AC · `EM/EJ-N13.13-Ubicacion-Y-Foto/` | `ART` L1241, L1263-L1266; `T02` §2 (L45-L47, L55-L56, L63-L64, L93-L94, L120, L131-L133, L163-L168) y §7 (L258-L270); `MS-HWV`, «Invoke C# from JavaScript»; `CatalogoDeCapacidades.cs:L37-L49`; `IDEA:L118-L122`; `PA:L72`; `PERFIL:L55`; `MFG` cap. 4 | 24.000 + 1.500 |
| U-N13.5 | 5.1 (EJ-N13.7); 5.4 (EJ-N13.6); 5.2 (EJ-N13.6); 5.3 (EJ-N13.7) | E5 · C2 | EJ-N13.6 · E\* · `EM/EJ-N13.6-Firmar-Y-Romper/`; EJ-N13.7 · E\* · `EM/EJ-N13.7-V1-A-V2/` | `ART` L1242, L1267-L1270; `DG:L63`, L173-L176, §5.3 (L215-L228); `MFG:L284`, L468, L606-L609, L623, §3.6 (L752), §3.10 (L815-L823); `T01` §2, §4.3, §7 (L226-L240), L107; `T02:L139`; `DG` ej. 6 (L350-L385) y 9 (L410-L430) | 24.000 + 1.500 |
| U-N13.6 | 6.1 (ninguno); 6.2 (EJ-N13.8); 6.3 (EJ-N13.8, EJ-N13.14); 6.4 (EJ-N13.9); 6.5 (EJ-N13.9) | E5, E2 · C2, C5 | EJ-N13.8 · E · `Sh/Sync/SincronizadorDelOutbox.cs`; EJ-N13.9 · E\* · `EM/EJ-N13.9-Red-Y-Cuenta/`; EJ-N13.14 · AC · `EM/EJ-N13.14-Envio-A-La-API/` | `ART` L1243, L1271-L1275; `MFG:L350-L362`, §5.4 (L1209-L1262), L1250, L1309, L1315-L1318; `T02:L66-L67`, L97; `T07` §2; `POC/README.md:L12`; `DG:L220`, L240-L244; `IDEA:L196`; `DG` ej. 10 (L431-L486) | 30.000 + 1.500 |
| U-N13.7 | 7.1 (EJ-N13.10); 7.2 (EJ-N13.10); 7.3 (EJ-N13.3) | E5, E4 · C1 | EJ-N13.10 · E\* · `EM/EJ-N13.10-Compuerta/`; EJ-N13.3 (de U-N13.3) | `ART` L1244, L1276-L1278; `T04` §2 (L44-L52), §7; `POC/etapas/` (tres parches y `README.md`); `DG` ej. 2 a 4 (L286-L340), §7 (L487-L501), L401-L408 | 18.000 + 1.500 |
| U-N13.8 | 8.1 (EJ-N13.12; EJ-N13.11; EJ-N13.13, lo usa); 8.2 (EJ-N13.12); 8.3 (EJ-N13.14); 8.4 (EJ-N4.18, lo usa); el capítulo, EJ-N13.15 cuando exista | E5, E2 · C2, C5 | EJ-N13.11 · Ext pendiente, SIN VERIFICAR · plantilla de UICascaron, paquetes 0.1.0; EJ-N13.12 · AC · `EM/EJ-N13.12-Un-Toque/`; EJ-N13.13 (de U-N13.4; `ART:L1245`, L1437; espera U-1); EJ-N13.15 · Ext pendiente, no existe; EJ-N4.18 · E\* · `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor` | `ART` L1245, L1279-L1282, L1284; `IDEA:L113-L127`, L195-L198; `PERFIL:L28`, L38, L55-L57; `REV:L72-L76`; `NI:L407`; `N13` §10 (U-1 a U-5) | 24.000 + 1.500 |

**Cobertura.** 8 unidades, 32 temas y 15 ejemplos propios (EJ-N13.1 a EJ-N13.15), cada uno una vez como dueño; EJ-N4.15, EJ-N4.16 y EJ-N4.18 son de N4 y se usan sin cambiar de id (`ART:L1428`). El reparto de los ejemplos por sección sale de `N13` §5; donde `ART` sólo da el ejemplo por unidad (EJ-N4.15, EJ-N4.16), la sección es PROPUESTA DEL TRAZADO.

## 4. Las remisiones

**Lo que la guía 7 toma** (una o dos líneas y el enlace a la sección dueña; `PLAN` §5.1; `ART:L412`):

| De | Unidad o tema dueño | Dónde lo usa la 7 | Resumen que lleva |
| --- | --- | --- | --- |
| Guía 1 | U-N1.2 | U-N13.1 | El contenido no conoce al contenedor: la regla de dependencia aplicada a otra frontera |
| Guía 1 | U-N1.10 | T-N13.2.1, T-N13.3.5 | Host, registro y vida de los servicios: `MauiProgram` y el `Program.cs` del contenido la aplican |
| Guía 1 | U-N2.1; U-N2.7; T-N2.1.3 | T-N13.6.1, T-N13.6.2 | El mapeo y el repositorio (U-N2.1), el `DbContext` y su seguimiento (U-N2.7) y la confirmación en una transacción (T-N2.1.3): la base local los usa con SQLite, y el outbox se escribe en la misma transacción que el dato (`PLAN:L228`; `ART:L1234`) |
| Guía 1 | U-N3.1, U-N3.3, U-N3.4, U-N3.6 | T-N13.6.5, T-N13.8.3 | El endpoint que recibe, el ingreso, los niveles y el autor tomado de la identidad |
| Guía 1 | U-N4.1; U-N4.6; U-N4.10; U-N4.9 | T-N13.1.1; U-N13.3; T-N13.8.1 | El circuito que se corta; la interop; el bundle JS, por donde va el mapa del contenido (U-4 respondida, 2.1.2); el sistema de diseño V2 «donde aplique» (lista del día, no la pantalla de captura) |
| Guía 1 | T-N4.8.2 | T-N13.2.3 | MVVM, como contraste |
| Guía 2 | T-N5.1.4; U-N5.2; `Plantilla-Plan-De-Pruebas.md` (T-N5.7.1, decisión P2 de quien pidió, 2.1.1) | T-N13.7.1; U-N13.7 | Qué prueba lleva cada capa; la unitaria vista en rojo; la fila del puente en el plan |
| Guía 3 | U-N7.3; U-N7.5 | Metodología B de U-N13.1, 13.4, 13.6 y 13.8 | Historia con criterios; backlog de la porción E5 |
| Guía 5 | U-N8.2; U-N8.3; U-N8.4 | Metodología C de los mismos capítulos | Spec, plan y tareas; verificación contra la compuerta |
| C-ENT | U-N6.1 a U-N6.3; U-N6.6 | U-N13.2, U-N13.5, U-N13.7 | Ramas, contenedor y entorno fijado para los ejercicios; la CI |
| C-MAP | U-N9.5 | U-N13.8 | El mapa sin conexión y la proximidad: va en el contenido, con Leaflet por bundle JS (U-4 respondida, 2.1.2; T-N9.5.2) |

**Lo que otras piezas toman de la 7:**
- **Guía 1:** U-N4.8 queda como una línea que remite a la 7, con T-N4.8.1 → T-N13.3.1 y T-N4.8.3 → T-N13.8.1 (`ART:L509`); U-N3.7 remite la «auth en MAUI» a T-N13.6.5 (K-N13.4); N3 recibe el contrato de un cliente que envía dos veces (`N13` §6).
- **C-MAP:** U-N9.5 pide U-N4.8, cuyo contenido es ahora de la 7: ver el ciclo en §9.
- **Caso e integración:** PdC-8 tiene dueña en U-N13.8 (`N13` §6); la 7 no alimenta a `NI` ni a I0-I7 (`ART:L1447`).
- **Piezas transversales (etapa 5):** RL-6 en `Rutas-De-Lectura.md`, y al glosario: contenedor nativo, frente a contenedor de servicios y contenedor Docker; contenido, OTA, outbox, hallazgo, idempotencia, carta muerta, *staging*, semilla y arranque en frío.

## 5. Las plantillas de la guía

`PLAN` §5.3 deja que las fije este trazado (`PLAN:L313`); la propuesta es la de `N13` §8, punto 1. Las dos van en `RG/Guias/07-Aplicaciones-Moviles-UICascaron/`. Los nombres de campo de `UIC/` van «en `e63fe48`» (`REV:L55`).

| Plantilla | Campos | Se presenta en | Fuente |
| --- | --- | --- | --- |
| `Plantilla-Capacidad-Del-Puente.md` | Pedido (área y verbo); parámetros y respuesta; capacidad del catálogo con su versión; `requires` u `optional`; qué hace la pantalla si falta; permiso que declara el contenedor y si viaja por tienda; versión del puente y si el cambio es menor o mayor; prueba del contrato; clase de acción | T-N13.4.2 y T-N13.4.3, parte 7. El campo «clase de acción» se comenta en T-N13.6.4, que lo enseña; hasta ahí, una línea que remite | `T02` §7 (L258-L270); `T02:L55-L64`, L163-L168; `MFG:L856` |
| `Plantilla-Publicacion-De-Contenido.md` | Versión, mayor que la vigente y sin pre-release; canal; commit de origen; puente compatible, con techo; `requires`/`optional` contra el catálogo publicado; si cambia el propósito declarado en la tienda; compilado sin AOT; índice firmado y su vencimiento; paquetes retenidos; «Listo» probado en emulador; corrección hacia adelante o retirada; verificación como la haría el teléfono | T-N13.5.3, parte 7; T-N13.5.2 remite a ella | `T01` §7 (L226-L240); `MFG` §3.10 (L815-L823) |

La guía 7 no suma anexos. Usa, sin ser dueña, `Plantilla-Historia-De-Usuario.md` (guía 3), `Plantilla-Plan-De-Pruebas.md` (guía 2, desde la 2.1.1) y `Plantilla-Spec.md`, `Plantilla-Plan.md` y `Plantilla-Tasks.md` (guía 5) en U-N13.8.

**El apartado «Si encontrás una falla o tenés una duda»** (devolución 0002; `EXP2/actuaciones/003-providencia-devolucion-0002-guia-7.md` §1; 2.1.1). No es un tema nuevo: va en la **parte 7 de T-N13.7.2** (Rojo provocado), porque es donde el lector distingue un rojo que provocó él de uno que no es de su código. Dice cómo se pide el permiso de escritura; que una falla va a los issues del repo público de UICascaron con versión, pasos, lo esperado y lo observado; que las dudas van a sus discusiones y la documentación está en su wiki. Sin datos del organismo. Las direcciones, las categorías y el permiso van como marcadores, `<URL de issues>`, `<URL de discusiones>`, `<URL de la wiki>` y `<cómo se pide el permiso>`, hasta que los pase UICascaron (consulta 44, punto 5). Lo escribe la fase 1155 (§8).

## 6. El concepto de la lámina

`Lamina-07-Aplicaciones-Moviles.png`, con su `.def.json` al lado (`PLAN` §5.2). Parte del diagrama de `N13` §3 y de `DG` §4.2 (`ART:L1290`).

- **La pregunta que abre:** «¿Cómo anota la cuadrilla un problema del camino sin señal, y cómo llega a la oficina sin perderse ni repetirse?»
- **Las preguntas en orden, con el artefacto que deja cada una:**
  1. ¿Por qué el panel no sirve en el camino? → la tabla «por tienda / por el canal» (U-N13.1).
  2. ¿Qué se instala y qué arranca primero? → el `MauiProgram` leído y comentado (U-N13.2).
  3. ¿Dónde corren las pantallas? → la versión activa servida al `HybridWebView` (U-N13.3).
  4. ¿Cómo pide una pantalla el GPS o la cámara? → la declaración `requires`/`optional` (U-N13.4).
  5. ¿Cómo llega una pantalla nueva, y quién la firmó? → la publicación firmada, vista en rojo y en verde (U-N13.5).
  6. ¿Dónde espera el hallazgo sin señal, y en nombre de quién sale? → la fila en el outbox (U-N13.6).
  7. ¿Cómo sé que no rompí nada? → el rojo provocado y su salida (U-N13.7).
  8. ¿Cómo llega a la base de la guía 1? → el hallazgo con su autor, PdC-8 (U-N13.8).
- **Qué se ve primero:** el teléfono partido en dos capas, «Contenedor nativo» abajo y «Contenido» arriba, con «Puente» entre las dos; a la derecha, la API de la guía 1; dos flechas que entran al teléfono, «Tienda» al contenedor y «Canal firmado» al contenido.
- **Hermanas.** `PLAN` §5.2 no le da hermana. PROPUESTA DEL TRAZADO: la API se dibuja con el mismo bloque y rótulo que en las láminas 1 y 2, para que se lea como el mismo servidor; lo coteja V-COO.
- **Elementos, con su texto exacto (18):** 1 «¿Cómo anota la cuadrilla un problema sin señal?» · 2 «Contenedor nativo (MAUI) · se instala por tienda» · 3 «Contenido (Blazor WebAssembly) · llega por el canal» · 4 «HybridWebView» · 5 «Puente: un solo método» · 6 «Catálogo: requires / optional» · 7 «Índice firmado · se verifica antes de leer» · 8 «Bajar no es aplicar: se activa al abrir la app cerrada» (en llano, como `ART:L1242` define el arranque en frío) · 9 «Sin “Listo”, vuelve a la anterior» · 10 «Base local (SQLite)» · 11 «Outbox: espera la señal» · 12 «Se envía una vez, con su autor» · 13 «Compuerta: rojo visto antes del verde» · 14 «API de la guía 1» · 15 «Un toque crea el hallazgo (E5 · PdC-8)» · 16 «Blazor Hybrid: no es esto» (nota al margen del 3) · 17 «Tienda» y 18 «Canal firmado» (las dos flechas que entran al teléfono).
- **Boceto.** `[n]` es el elemento n, con su texto exacto; `(Pn)` es la pregunta n de la lista de arriba, puesta junto al artefacto que deja: el recorrido se lee de P1 a P8, como en el mapa-simple.

```text
 [1] ¿Cómo anota la cuadrilla un problema sin señal?

 (P1) [17] Tienda ────┐               (P1, P5) [18] Canal firmado ──────┐
                      │                                                 │  [7] Índice firmado · se verifica antes de leer
                      │                                                 │  [8] Bajar no es aplicar: se activa al abrir la app cerrada
                      │                                                 ▼  [9] Sin “Listo”, vuelve a la anterior
                      │    ┌────────────────────────────────────────────────────────────────────────┐
                      │    │ (P3) [3] Contenido (Blazor WebAssembly) · llega por el canal           │  ← [16] Blazor Hybrid: no es esto
                      │    │      [4] HybridWebView                                                 │
                      │    ├─ (P4) [5] Puente: un solo método · [6] Catálogo: requires / optional ──┤
                      └───►│ (P2) [2] Contenedor nativo (MAUI) · se instala por tienda              │
                           │ (P6) [10] Base local (SQLite) ─► [11] Outbox: espera la señal          │
                           └────────────────────────────────────────────────────────────────────────┘
                                         │ [12] Se envía una vez, con su autor
                                         ▼
                                   (P8) [14] API de la guía 1

 (P7) [13] Compuerta: rojo visto antes del verde      (P8) [15] Un toque crea el hallazgo (E5 · PdC-8)
```

## 7. El documento

- **Ruta:** `RG/Guias/07-Aplicaciones-Moviles-UICascaron/Aplicaciones-Moviles-UICascaron.md` (`PLAN` §5.1 y §5.4; `ART:L1290`); los capítulos se escriben en `BR/Guias/07-Aplicaciones-Moviles-UICascaron/U-N13.k.md` y el frontmatter en `00-Frontmatter.md` (ajuste de `PL` en §10).
- **Frontmatter** (campos de `PL` §3):

```yaml
doc_id: guia-07-aplicaciones-moviles-uicascaron   # PROPUESTA DEL TRAZADO
doc_type: study-guide
title: Aplicaciones móviles con UICascaron
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: alta en lo leído en UICascaron e63fe48 y en lo capturado; media en lo rotulado PROPUESTA o criterio de esta guía
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [quien sabe C#, .NET básico y git, y no conoce MAUI, Blazor WebAssembly, firma digital ni integración continua]
prerequisites: ["Guía 1, con U-N1.10 y N3", "Guía 2", "Complemento de Entorno, U-N6.1 a U-N6.6", "Complemento de Mapas, U-N9.5"]
sdk_validado: "<.NET SDK de global.json; workload MAUI y emulador Android con WebView ≥ 94: se completa con cada salida>"
traces: [U-N13.1, U-N13.2, U-N13.3, U-N13.4, U-N13.5, U-N13.6, U-N13.7, U-N13.8,
         T-N13.1.1, T-N13.1.2, T-N13.1.3, T-N13.2.1, T-N13.2.2, T-N13.2.3, T-N13.2.4,
         T-N13.3.1, T-N13.3.2, T-N13.3.3, T-N13.3.4, T-N13.3.5, T-N13.4.1, T-N13.4.2, T-N13.4.3, T-N13.4.4,
         T-N13.5.1, T-N13.5.4, T-N13.5.2, T-N13.5.3, T-N13.6.1, T-N13.6.2, T-N13.6.3, T-N13.6.4, T-N13.6.5,
         T-N13.7.1, T-N13.7.2, T-N13.7.3, T-N13.8.1, T-N13.8.2, T-N13.8.3, T-N13.8.4,
         EJ-N13.1, EJ-N13.2, EJ-N13.3, EJ-N13.4, EJ-N13.5, EJ-N13.6, EJ-N13.7, EJ-N13.8, EJ-N13.9,
         EJ-N13.10, EJ-N13.12, EJ-N13.13, EJ-N13.14]   # EJ-N13.11 y EJ-N13.15 se suman cuando existan
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Complemento-Entorno, Complemento-Mapas-Y-GIS, Ejemplos/07-Movil/, "UICascaron en e63fe48"]
guia: 7
nucleos: [N13]
escenarios: [E1, E2, E4, E5]
```

- **Versiones:** las que fija el framework en `e63fe48`: SDK 10.0.400 con `rollForward: latestPatch`, `Microsoft.Maui.Controls` 10.0.20, `Microsoft.AspNetCore.Components.WebAssembly` 10.0.11, `Microsoft.EntityFrameworkCore.Sqlite` 10.0.11; nuget.org es la señal de obsolescencia (`ART:L1288`).
- **Partir el documento:** no. `PLAN` sólo prevé partir la guía 1; con 32 secciones, un solo documento. Si el piloto mide más de 8.000 caracteres por sección, la propuesta es partir en dos: U-N13.1 a U-N13.5 (la app y su actualización) y U-N13.6 a U-N13.8 (los datos y la integración).
- **Largo total estimado:** 192.000 de secciones (128.000 a 256.000), 12.000 de aperturas y unos 6.000 de presentación y lámina: **≈ 210.000 caracteres, SIN MEDIR**.

## 8. El orden de escritura

`PLAN` §6.3 manda capítulos en paralelo dentro de la guía; la 7 va última y espera la fase 537 de UICascaron (`PLAN:L472`). Lo que tiene que estar escrito antes, por capítulo:

| Tanda | Capítulos | Espera |
| --- | --- | --- |
| 1, en paralelo | U-N13.1, U-N13.2, U-N13.3, U-N13.4 (sin T-N13.4.4) | La guía 1 (U-N1.2, U-N1.10, U-N4.1, U-N4.6) y N6-a (fase 1143). Sus ejemplos son lectura de `POC/` o corren en un contenedor Docker |
| 2, en paralelo | U-N13.5, U-N13.6 | Tanda 1 para sus remisiones; N2 y N3 de la guía 1; emulador para EJ-N13.7 y EJ-N13.9 (`N13` §8, punto 2) |
| 2 bis | U-N13.7 | La guía 2 (U-N5.2, T-N5.1.4) y N6-c (U-N6.6, fase 1150) |
| 3 | U-N13.8 | Las siete anteriores; U-N9.5 escrita (1150); la fase 537 (EJ-N13.11); la guía 3, y la guía 5 para su variante C |
| Cuando respondan | T-N13.4.4 (U-1), T-N13.8.4 (U-2), la lista del día de T-N13.8.1 (U-3, y la 594 si cubre estilo). EJ-N13.14 ya no espera: U-5 está respondida (§9, 2.1.1) | Las preguntas a UICascaron (`ART` §10) |

**Cruce con `Fases-Construccion.md` §3:** pone la G7 en paralelo con la G5, y la variante C de U-N13.8 usa spec, plan y tareas de la guía 5 (`ART:L1284`). O U-N13.8 espera la G5, o su variante C va como remisión a U-N8.2 y U-N8.3 sin escribir la porción E5 con SDD. Lo decidió V-COO (`Coordinacion-Trazados.md` §2, O2): U-N13.8 espera la guía 5 escrita.

**La guía partida** (`EXP2/actuaciones/003-providencia-devolucion-0002-guia-7.md` §2; 2.1.1). El documento sigue siendo uno (§7); lo que se parte es su escritura:
- **La fase 1155 (G7-a)** escribe U-N13.1 a U-N13.7, sin T-N13.4.4, y el apartado de fallas en la parte 7 de T-N13.7.2 (§5). Se apoya en la demo, en la app de plantilla y en el conocimiento propio de UICascaron (`KUIC` de `ART` §0). La app de plantilla sale de la fase 1185 de UICascaron (`dotnet new uicascaron-app`, que depende de su 537), y la 1155 depende de la 1185 (`CT/OUTPUTs/Bitacoras/README.md`, fila de las 20:3x).
- **La fase 1180 (G7-b)** escribe U-N13.8, T-N13.4.4 y T-N13.8.4, los ejemplos sobre RelevamientoVial (EJ-N13.15) y las citas de los conocimientos de MAUI y de Blazor WebAssembly que produzca UICascaron. Espera la 1155, la 1153 (la guía 5, O2) y la 1163, y las tareas de UICascaron cuando las cargue.
- La revisión de quien pidió y la publicación de la parte 2 son las fases 1181 y 1182.

## 9. Lo pendiente

**SIN VERIFICAR:**
- si un solo `global.json` en `RG/` sirve a la guía 6 (10.0.403) y a la 7 (10.0.400) (`ART:L1288`): lo resuelve la base técnica de la etapa 0;
- la página de Play citada en T-N13.1.3, que no se abrió (`ART:L1253`);
- EJ-N13.11, la plantilla de la fase 537; EJ-N13.15 no existe;
- que el build MAUI y el emulador corran en contenedor (fase 1155: «build MAUI SIN VERIFICAR»);
- las cifras del framework (30 s, 5 min, 30 días, tres paquetes): valen «en `e63fe48`», en un borrador (`REV:L53`).

**Del trazado, para corregir sin editar `ART`:**
- **Un ciclo con C-MAP.** U-N9.5 pide U-N4.8 (`ART:L1345`); el contenido de U-N4.8 pasó a la 7 (T-N4.8.3 → T-N13.8.1), y U-N13.8 pide U-N9.5. Propuesta: U-N9.5 sólo necesita «por qué el panel no sirve sin señal», que es T-N13.1.1; se lee después de U-N13.1 y antes de U-N13.8. Pieza a corregir: C-MAP (su prerrequisito) y RL-6. **Decidido en la 2.1.1 (E9): no se aplica.** Obligaría a escribir U-N9.5 después de la 7, y N9 va antes de la guía 3. U-N9.5 conserva U-N4.8, que está en la guía 1 y se escribe antes; la apertura de U-N9.5 lo declara (`ART` §5.8.2).
- **Un prerrequisito implícito.** U-N13.1 (sección 1.2) y U-N13.2 corren el ejercicio 1, `scripts/contenedor.sh dotnet build …`, en un contenedor Docker (`N13` §4; `DG:L279-L281`), y no piden U-N6.2 ni U-N6.3, que sí pide U-N13.5 «sólo para correr los ejercicios en un contenedor» (`ART:L1242`). RL-6 lo cubre; la apertura de U-N13.1 y la de U-N13.2 lo declaran con esa misma fórmula.
- **RL-6 sin las guías 3 y 5.** `ART:L433` arma RL-6 con «1, 2, los complementos … y 7», pero la metodología B de U-N13.8 usa la guía 3 y la C, la guía 5 (`ART:L1284`). La ficha (§1) lo declara por variante. ERRATA de RL-6 para el expediente: sumar U-N7.3 y U-N7.5 (variante B) y U-N8.2 a U-N8.4 (variante C), o declararlas como remisión. Pieza a corregir: RL-6 (etapa 5); lo pasa V-COO. **Aplicada en la 2.1.1 (E3),** como remisión (`ART` §4.3.2).
- **T-N13.3.5 sin ejemplo con id.** Su parte 4 lee `Co/Program.cs:L16-L28`; no se inventa un id: «Ejemplos: ninguno» y la lectura como fuente.
- **E\* sin copiar código: ERRATA de `ART` para el expediente.** `ART:L1424` pide en la misma línea dos cosas que no caben juntas para los E\* de N13: «la misma forma que las demás: un ejemplo por carpeta, con `README.md`, `src/`, `tests/` y `SALIDA.md`» y «Los existentes de N13 no se copian». Como `ART` 2.1 queda fija, se resuelve como errata (`PLAN` §6.3, «Las erratas del temario», `PLAN:L481`), no en este trazado. La salida que se propone a la presidencia: los ejercicios de `DG` se citan en `U@`; su `SALIDA.md` va en `EM/EJ-N13.k-…/` con un `README.md` que dice cómo correrlos contra `e63fe48`, sin `src/`. La etapa 2 aplica lo que resuelva la presidencia; V-COO la suma a la lista de quien pidió. **Aplicada en la 2.1.1 (E4):** los E\* de N13 llevan carpeta en `EM/` con `README.md` y `SALIDA.md`, sin `src/` ni `tests/`; los E no llevan carpeta (`ART` §6).
- **K-N13.5.** `DG` §5.2 describe la demo anterior al corte: la guía lo cita como historia y practica con la PoC mínima (`ART:L1284`).

**Respondidas en la 2.1.1** (`ART` §10):
- **P-N13.2, sí:** el apartado de fallas (§5), en la fase 1155.
- **P-N13.3, no:** los fundamentos de U-N13.2 y U-N13.3 citan los conocimientos de MAUI y de Blazor WebAssembly que UICascaron produzca con CDD, cuando existan (fase 1180), y desde ya `UIC/Conocimientos/Knowledge-App-Hibrida-OTA-Offline-First.md` (`KUIC`, público, en `e63fe48`). No se escriben pensando en la base de conocimientos.
- **U-5, para EJ-N13.14** (consulta 44, `CT/OUTPUTs/Bitacoras/README.md`, fila de las 20:3x). La app de plantilla no trae receptor propio: toma `FcReceptorUrl` (y `FcCanalUrl`) al compilar. Sus rutas son `POST {receptor}/acciones/{accion}`, `POST {receptor}/respuestas` y `GET {receptor}/referencias/{conjunto}`. EJ-N13.14 (`EM/EJ-N13.14-Envio-A-La-API/`) es un endpoint de ASP.NET Core con esas rutas, que reemplaza al receptor didáctico, con autor de la identidad (U-N3.6) y la clave de T-N13.6.3. Las rutas están en un commit posterior a `U@`: `UIC/Demo/DISENO-RED-Y-AUTENTICACION.md` §4.2 (L408-L411) y §6.6, puente 1.4.0, en origin/main `b5a215a` [E1, 2026-12-08]; quien escriba cita ese commit, no `e63fe48`. Que la plantilla no traiga receptor queda SIN VERIFICAR hasta la fase 1185.

**Preguntas abiertas de `ART` §10 que tocan la pieza:** U-1 a U-3, de UICascaron; U-4 respondida en la 2.1.2: el mapa del teléfono va en el contenido, con Leaflet por bundle JS, y K-N13.3 queda resuelta (`ART` §5.7.1); sigue abierto, con dueño UICascaron, si las teselas sin conexión viajan por el canal OTA o por el servidor del producto (`ART` §10); PP-2, los umbrales de G4. P-N13.1 está respondida (`ART:L1616`).

**Lo que el piloto tiene que medir para esta guía:** el largo real de una sección que lee un framework y no un ejemplo propio; el costo de capturar un E\* con emulador; si la parte 3 de siete filas, con cuatro «No aplica» por sección, cabe en 6.000 caracteres.

## 10. El ajuste de `MR` y de `PL`

**`MR` (sin editarlo):**
1. §8, fila de la guía 7: dice «se define en el temario 2.1»; ya está definida: N13, 8 unidades, usa la 1, la 2 y los dos complementos (`ART:L363`).
2. §8, filas de los complementos: suman la guía 7 (Entorno, U-N6.1 a U-N6.6; Mapas, U-N9.5).
3. §8, RL-6: la versión adoptada suma el complemento de Entorno (`ART:L433`) y ya no es «propuesta».
4. §9, glosario: falta **hallazgo**, el término de E5; y contenedor nativo, contenido y OTA, en una línea cada uno, porque C2 nombra MAUI.
5. §5 y §6: PdC-8 con su unidad dueña, U-N13.8, y sus ejemplos (EJ-N13.12 a EJ-N13.14).
6. §10: `ART` es la 2.1, y falta la sigla N13.

**`PL` (sin editarla):**
1. §2: los capítulos de una guía se escriben en `BR/Guias/<nn>-<Guia>/U-<NÚCLEO>.k.md`, junto a su `Trazado.md`, y no en `BR/<nn>-<Guia>/`.
2. §3: `related` admite un framework externo por commit («UICascaron en `e63fe48`»), y `sdk_validado` admite el emulador y su WebView como entorno.
3. §5.1: la línea de cabecera suma el estado «Ext pendiente» (`ART` §0), que hoy no lista.
4. §7: una regla para fuentes externas en borrador: se citan por commit y por concepto, no por API; toda firma de código va «en `<commit>`» (`REV:L55`).
5. §5.2, parte 7: una plantilla de la guía puede comentarse en dos temas, con remisión al que completa el campo (§5 de este trazado).

## 11. Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | Trazador G7 (carta 012 §3.1) | Trazado inicial |
| 1.1 | 2026-12-08 | Aplicador G7 (carta 012 §3.3) | Aplica H1 a H10 de `Trazado.refutacion.md` en §0 a §4 y §6 a §9; el detalle, en `Trazado.aplicacion.md` |
| 1.3 · 2.1.1 | 2026-12-08 | Aplicador de la 2.1.1 (carta `EXP2/evidencia/016`, fase 1186) | §4 y §5: `Plantilla-Plan-De-Pruebas.md` pasa a la guía 2 (P2); §5: el apartado de fallas en la parte 7 de T-N13.7.2; §8: la guía partida (1155 y 1180) y O2; §9: E3, E4 y E9 resueltas, P-N13.2, P-N13.3 y U-5 respondidas (EJ-N13.14). No hubo 1.2: el aplicador de los cruces no tocó esta pieza. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md` |
| 1.4 · 2.1.2 | 2026-12-09 | Aplicador de la 2.1.2 (carta `EXP2/evidencia/020`) | §4, filas «Guía 1» y «C-MAP», y §9: el mapa del teléfono va en el contenido, con Leaflet por bundle JS (U-4 respondida, K-N13.3 resuelta); abierto el origen de las teselas sin conexión. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-2.md` |

Sigue: refutación · refutador G7
