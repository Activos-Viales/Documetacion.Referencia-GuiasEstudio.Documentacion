| Campo | Valor |
| --- | --- |
| Tipo | refutación a ciegas |
| Fecha | 2026-12-08 |
| Pieza | G7 · `Trazado.md` (26.449 caracteres) |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.2 |
| Leído | `ART` 2.1 §5.7.1 (L1230-L1290), §4.2 (L412), §4.3.2 (L425-L433), §6 (L1397-L1440), U-N3.5 (L800), U-N4.8 (L850), U-N9.5 (L1345); `PLAN` §4, §5.1-§5.4, §6.3; `PL` §2, §3, §9; `MR` L76, L203, L218; `N13` §5-§10; `Fases-Construccion.md` §3; `UIC/` en `e63fe48` (`T02` §7, `MFG` §3.10, `DG:L275-L284`) |

## Comprobaciones

- **Cobertura [E1].** `grep -o 'U-N13\.[0-9]*\|T-N13\.[0-9]*\.[0-9]*\|EJ-N13\.[0-9]*'` sobre `ART` y sobre el trazado, `sort -u` y `comm`: nada de `ART` falta en el trazado. Lo que sólo aparece en el trazado (EJ-N13.2, .4, .7 y .9) son ids que `ART` escribe abreviados («13.2»). Hay 8 unidades, 32 temas y 15 ejemplos, sin repetir dueño. Los largos suman 192.000 + 12.000.
- **Orden interno.** Ningún capítulo pide uno posterior. T-N13.5.4 va antes de T-N13.5.2, como manda `ART:L1268`.
- **Plan.** Las plantillas salen de `T02` §7 y `MFG` §3.10 (verificadas en `e63fe48`), y `PLAN:L313` deja que las fije el trazado. La ruta del documento sigue `PLAN` §5.1.
- **Lo privado.** El texto destinado a la guía (índice, lámina y frontmatter) no nombra hosts, PushDispatch, KB ni datos reales. Los números de fase aparecen sólo en §8 y §9, que no van a la guía.

## Hallazgos

**H1 · P2 · Guías 3 y 5: el lector de RL-6 llega a U-N13.8 sin ellas.** Ancla: `Trazado.md:L40-L41` (ficha), contra L114-L115 (remisiones) y L206 (orden); `ART:L433` (RL-6); `ART` §5.7.1, «Metodología» (la integración es la porción E5 «con historias, backlog y plan de pruebas (guía 3)» y, con C, «spec, plan y tareas (guía 5)»). Impacto: la ficha y RL-6 no nombran la 3 ni la 5. Quien sigue RL-6 encuentra en U-N13.8 una historia, un backlog y una spec que nadie le enseñó. El propio trazado pone a la 3 y a la 5 como espera de escritura, pero no como saber previo del lector. Dirección: en la ficha, «para la variante B de U-N13.8, U-N7.3 y U-N7.5; para la C, U-N8.2 a U-N8.4», o el resumen de una o dos líneas con su remisión. Llevarlo a §9 como errata de RL-6 para V-COO.

**H2 · P2 · EJ-N13.1 en U-N13.1: el mismo prerrequisito implícito.** Ancla: L90 (sección 1.2 con EJ-N13.1) y L222. El ejercicio corre `scripts/contenedor.sh dotnet build …` (`DG:L279-L281`). Impacto: el capítulo 1 pide Docker, pero sus prerrequisitos son U-N4.1 y U-N1.2. §9 lo declara sólo para U-N13.2. `ART` §5.7.1 resuelve el mismo caso en U-N13.5 con «U-N6.2 y U-N6.3, sólo para correr los ejercicios en un contenedor». Dirección: que la apertura de U-N13.1 lo declare igual, o que la sección 1.2 lea la salida de EJ-N13.1 sin correrlo. Sumarlo al punto de L222.

**H3 · P2 · «Contenedor» con tres sentidos, y V-NOV no lo marcó.** Ancla: L34 (V-NOV), L54-L56, L108 y L203. En la guía conviven el contenedor nativo (U-N13.2), el contenedor Docker de los ejercicios (L41, L203) y el contenedor de servicios de `MauiProgram` (T-N13.2.1; `ART`: «los servicios del contenedor como `AddSingleton`»). Impacto: U-N13.2 se titula «El contenedor nativo» y su ejercicio corre «en un contenedor». El novato, que «no conoce MAUI» (L32), no puede separar los tres. Dirección: nombrar siempre «contenedor nativo», «contenedor Docker» y «contenedor de servicios»; aclararlo en la línea de U-N13.2 y sumar al glosario (L123) «contenedor de servicios» frente a «contenedor nativo».

**H4 · P2 · Remisión que no está en `ART`.** Ancla: L120, «Si U-N3.5 quiere explicar la "clave de firma", remite a T-N13.5.4». `ART:L1234` sólo dice que N6 no trata la firma digital. La clave de firma de U-N3.5 es la de JWT (`ART:L466`, L800), un secreto de firma de tokens, no la firma de un índice con clave privada y pública (ECDSA). Impacto: es una remisión inventada (§3.1, «nada que no esté en `ART`»). Manda la guía 1, esencial, a la 7, opcional y última, y V-COO le pediría a G1 una reciprocidad falsa. Dirección: quitarla de «Lo que otras piezas toman», o dejarla en §9 como PROPUESTA DEL TRAZADO, sin asignársela a G1.

**H5 · P2 · EJ-N13.13 falta en U-N13.8.** Ancla: L97, contra `ART:L1245`, que da a U-N13.8 «EJ-N13.11 a 13.14». T-N13.8.1 enseña «GPS que falla» y la ubicación del hallazgo, y EJ-N13.13 es «ubicación y foto por el puente, con GPS que falla» (`ART:L1437`). Impacto: la tabla de capítulos se aparta de `ART` y la integración pierde el ejemplo que la sostiene. Dirección: agregar EJ-N13.13 (lo usa) en 8.1, con su espera por U-1 (ya prevista en L207).

**H6 · P2 · La lámina no dibuja su recorrido.** Ancla: L141-L166. El boceto no numera las 8 preguntas ni las pone en orden sobre el dibujo: el recorrido «como el mapa-simple» (`PLAN` §5.2) no se ve. Además faltan elementos (6 «Catálogo» y 16 «Blazor Hybrid: no es esto»), y los textos no coinciden con los exactos («Blazor WASM» frente a «Blazor WebAssembly»; «Puente: 1 método» frente a «un solo método»). El elemento 8, «se activa al abrir en frío», usa una jerga que la lámina no explica. Impacto: no se entiende con sus preguntas, y la fase 1139 dibujaría otra cosa. Dirección: números 1 a 8 junto al artefacto de cada pregunta, el boceto con los 16 textos exactos y «al abrir la app cerrada» en el 8.

**H7 · P3 · E\* sin `src/`: es una errata de `ART`, no una propuesta.** Ancla: L86 y L224, contra `ART:L1424` («la misma forma que las demás: … `src/`, `tests/` y `SALIDA.md`»). `ART` 2.1 es fija (`PLAN` §6.3, «Las erratas del temario»). Impacto: si no se marca como errata, la etapa 2 la aplica sin aprobación, o G2 la rechaza. Dirección: rotularla ERRATA para el expediente y ponerla en la lista que V-COO pasa a quien pidió.

**H8 · P3 · `traces` con rangos y con ejemplos que no existen.** Ancla: L186. `PL` §3 pide los ids. «U-N13.1 … U-N13.8» no se puede verificar con grep, y EJ-N13.15 «no existe» (L216). Dirección: escribir la lista explícita de ids y sumar EJ-N13.11 y EJ-N13.15 cuando existan.

**H9 · P3 · Remisiones a N2 sin función.** Ancla: L109. U-N2.8 (la CLI y el *scaffold*) y U-N2.9 (contraste con DAO) no sirven a la base local. `ART:L1234` remite a «N2 (persistencia y transacción del servidor)». Dirección: dejar U-N2.1, U-N2.7 y T-N2.1.3, o decir para qué sirve cada una.

**H10 · P3 · La lista de prerrequisitos por unidad es ambigua.** Ancla: L41. «U-N13.1, U-N4.1 y U-N1.2 · U-N13.2, U-N1.10 · …» se lee como una sola lista de ids. Dirección: «U-N13.1 pide U-N4.1 y U-N1.2; U-N13.2 pide U-N1.10; …».

Sigue: aplicación · aplicador G7
