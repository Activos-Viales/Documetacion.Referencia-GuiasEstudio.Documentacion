| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | G2 · Guía 2 · Pruebas: unitarias, de integración y E2E (núcleo N5, `ART` §5.2) |
| Fase | 1138, etapa 0; carta `EXP2/evidencia/012-carta-trazado-de-las-guias.md` |
| Autor | trazador G2. Voces: V-QA (voz técnica), V-EDM, V-ACA, UX (lámina) y V-NOV |
| Secciones de `ART` 2.1 leídas | §0; §2; §3.1; §3.2; §3.3; §4 (4.1 a 4.6); §5.2.1 entera (L899-L972); en el resto de §5, las filas que nombran N5: L601, L620, L635, L667, L670 (guía 1), L1001, L1007, L1018 (guía 3), L1111, L1129-L1130 (guía 5), L1167, L1193, L1210 (guía 6), L1244, L1276, L1284 (guía 7), L1305 (N6); §6 (fila N5, «Dónde viven», A CONSTRUIR); §7; §8 (CON-2, L1539); §10 |
| Otras lecturas | `PLAN` §4, §5 y §6; `MR` y `PL` 0.2, enteros; N5 1.1 entero; `ENM-A` §3.2, §6 y §9; `ENM-B` §3.7; `ENM-D` §4, propuesta 3; `REV` AJ-1 (L38); detalle `ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md` (anterior a la 2.0: sólo su cabecera y sus diferencias) |
| Investigación propia | 0 búsquedas y 0 páginas web: no es un dominio nuevo (N5 y `ENM-A` abrieron las fuentes oficiales) y el trazado no crea métricas ni compuertas. Comprobaciones locales [E1, 2026-12-08]: `ls` y `grep -m1 '^doc_id'` sobre `E2G/`; `wc -l` sobre `TG/`; `sed -n` de `PAN:L570-L578`, `L592`, `L1030` y de `E2G/Beginner-Guide.md` (§6.1 en L623, §7.3 en L836, §7.6 en L986, §8.4 en L1296); `ls LE/tests` en `59399ba`; `git ls-tree 1f02f40` de `Componentes/` y `Arquitectura/`; `grep` de `PackageReference` en `LE/tests/*/*.csproj` |

**Siglas.** Las de `ART` §0 y las de la carta 012 (`BR/`, `MR`, `PL`). Además: `TG/` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/`; `TUA` = `TG/Pruebas-Unitarias-Y-Arquitectura.md`; `PIP` = `TG/Pruebas-De-Interfaz-Por-Pantalla.md`; `PG` = el `05_GLOSARIO-Y-REFERENCIAS.md` del Plan (N5, siglas); `EJ02/` = `RG/Ejemplos/02-Pruebas/` (nombre propuesto por este trazado: `PLAN` §5.4 sólo fija `01-Clean/ … 07-Movil/`).

## Índice

1. [La ficha de la guía](#1-la-ficha-de-la-guía)
2. [El índice de la guía](#2-el-índice-de-la-guía)
3. [La tabla de capítulos](#3-la-tabla-de-capítulos)
4. [Las remisiones](#4-las-remisiones)
5. [Plantillas y anexos](#5-plantillas-y-anexos)
6. [El concepto de la lámina](#6-el-concepto-de-la-lámina)
7. [El documento](#7-el-documento)
8. [El orden de escritura](#8-el-orden-de-escritura)
9. [Lo pendiente](#9-lo-pendiente)
10. [El ajuste de `MR` y de `PL`](#10-el-ajuste-de-mr-y-de-pl)
11. [Control de cambios](#11-control-de-cambios)

## 1. La ficha de la guía

**Para quién.** El practicante (perfiles A, B y C, `ART` §2.3) que ya construyó las capas de la guía 1 y tiene que demostrar que lo construido cumple. En el Plan, el practicante B es el «referente de pruebas» de la tarea 8 (`N5` §1; `PC:L326`). También quien lee las guías 3, 5, 6 y 7, cuyos capítulos de pruebas aplican temas de ésta (`ART:L945-L952`).

**Qué deja.** Decidir «qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo» (`ART:L903`). En artefactos: una unitaria por regla del tramo, vista en rojo; una prueba en proceso de la API (201 y 400; después, 200 y 403); una prueba contra PostGIS con la cuenta de la aplicación (fecha, autor y suplantación); la matriz criterio → caso con la definición de terminado; un plan de una página; el registro de defectos de una sesión de usabilidad; el informe de aceptación y de usabilidad; y las suites separadas por categoría en el pipeline. La E2E queda completa y opcional (`ART:L911`).

**Qué hay que saber antes.**
- **Por guía:** la guía 1 (capas, regla de dependencia, endpoints, identidad y panel); del complemento de Entorno, U-N6.1 a U-N6.5; de la guía 3, U-N7.3, que se da hecha en el caso (`ART` §4.3.1, dependencia invertida).
- **Por unidad** (`ART:L907-L914`, L940): U-N5.1 pide U-N1.2, y su T-N5.1.4 suma U-N1.3, U-N1.5 y T-N1.9.2; U-N5.2, U-N1.4 y U-N1.5; U-N5.3, U-N5.2, U-N3.1 y U-N3.4; U-N5.4, U-N5.3, U-N2.2 a U-N2.4 y U-N6.5; U-N5.5, U-N5.3 y N4; U-N5.6, U-N7.3 (dato) y U-N5.1; U-N5.7, U-N5.6 y U-N4.7; U-N5.8, U-N5.4 y N6 (CI), y U-N8.4 sólo para la parte de la spec, que no va en esta guía.

**Rutas de lectura** (`ART` §4.3.2). Está en todas: RL-1 (1, 2 y 3), RL-2 (1, 2, 4 y 5), RL-3 (1, 2, 4 y 6), RL-6 (1, 2, Entorno, Mapas y 7); en RL-4, con sus marcas: U-N5.1 → U-N5.6 en T4, U-N5.2 en T5, U-N5.3 y U-N5.4 en T6–T7 y U-N5.7 en T8 (`ART:L452-L455`); en RL-5, el recorrido de CON-2 termina en T-N5.1.4 (`ART:L1539`).

**Escenarios.** E1, E2, E4 y E7; E3 sólo en la parte complementaria de U-N5.4 (Bloques). Contextos C1 a C5. No toca E5 ni E6: la prueba de la app de campo es de la guía 7 (U-N13.7), que aplica T-N5.1.4.

## 2. El índice de la guía

Como lo ve el lector. Un capítulo por unidad, una sección por tema, en orden de lectura. Ningún capítulo pide uno posterior (prerrequisitos de §1); un ejemplo con sede posterior sólo se anuncia (§3).

**Guía 2 · Pruebas: unitarias, de integración y E2E**

- **U-N5.1 Qué es una prueba y sus tipos.** Responde: ¿cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto, y cuánto de lo real tiene que participar?
  - T-N5.1.1 La pregunta de la prueba · T-N5.1.2 Los tres niveles · T-N5.1.3 Pirámide y trofeo · T-N5.1.4 La prueba depende de la capa
- **U-N5.2 Unitarias y dobles.** Responde: ¿cómo verifico una regla del tramo sin base ni pantalla?
  - T-N5.2.1 Unitaria pura · T-N5.2.2 Stub, fake y mock · T-N5.2.3 Unitarias de autorización
- **U-N5.3 Integración en proceso de la API.** Responde: ¿cómo entro como un cliente, pero sin red?
  - T-N5.3.1 `WebApplicationFactory`
- **U-N5.4 Integración contra PostGIS real.** Responde: ¿cómo verifico lo que sólo la base sabe?
  - T-N5.4.1 Por qué base real · T-N5.4.2 Casos del Plan por alcance · T-N5.4.3 Aislar la base
- **U-N5.5 E2E y componentes.** Responde: ¿cómo compruebo en cada cambio, sin una persona, que la pantalla cumple?
  - T-N5.5.1 E2E con Playwright · T-N5.5.4 Escribir y estabilizar un caso E2E en Blazor Server · T-N5.5.2 Componentes con bUnit · T-N5.5.3 Móvil (C2)
- **U-N5.6 Del criterio al caso; terminado.** Responde: ¿cuándo puedo decir que una historia está hecha?
  - T-N5.6.1 Criterio y caso · T-N5.6.2 Del requerimiento al caso · T-N5.6.3 Definición de terminado · T-N5.6.4 Aceptación del compromiso
- **U-N5.7 Plan, usabilidad y defectos.** Responde: ¿qué decidimos no probar, y quién lo firmó?
  - T-N5.7.1 Plan de pruebas · T-N5.7.2 Usabilidad breve · T-N5.7.3 Requisitos no funcionales
- **U-N5.8 Prueba en CI y como verificación de la spec.** Responde: ¿cómo sé que cada integración deja las pruebas en verde sin correrlas a mano?
  - T-N5.8.1 Suites en el pipeline · T-N5.8.2 Pruebas generadas con IA

**Dos órdenes que decide este trazado.** T-N5.1.4 cierra U-N5.1, porque usa los niveles de T-N5.1.2. En U-N5.5, T-N5.5.4 sigue a T-N5.5.1, porque profundiza el mismo caso E2E; bUnit y móvil van después, como contraste. Los ids no cambian.

**Lo que marcó V-NOV en este índice.** «E2E» se escribe «de punta a punta (E2E)» la primera vez; «stub, fake y mock» necesita antes «doble» (T-N5.2.2 lo define al abrir); «`WebApplicationFactory`» es un nombre de clase: el título se conserva por el id, y la primera frase dice «una aplicación levantada dentro de la prueba»; «PostGIS» se explica en una línea y remite a U-N2.2; «SUT» se escribe «sistema bajo prueba» (`ENM-A`, NOV-4). Queda declarado: «spec» en el título de U-N5.8 se entiende sin la guía 5 sólo con una línea que diga qué es y remita a ella. Sin cambiar los títulos, la línea «Responde:» o la primera frase glosa: «del Plan» = del Plan de Trabajo de la PPS (no el plan de T-N5.7.1); «compromiso» = el alcance de 60 h, el primer incremento (`ART:L1443`); «C2» = el cliente móvil (`ART:L175`); «pirámide y trofeo» = dos dibujos de cuántas pruebas de cada nivel conviene tener; «historia» = historia de usuario.

## 3. La tabla de capítulos

Cada id está asignado a un solo capítulo. Los ejemplos van con su **sede**, el capítulo que lo presenta en su parte 4 y donde se construye; los demás capítulos lo usan por id (tabla de abajo). Largo: unos 6.000 caracteres por sección (rango 4.000 a 8.000), **SIN MEDIR** hasta el piloto, más unos 1.500 por apertura de capítulo. Las citas por línea de `PA`, `PC`, `FPT` y `PG` son para quien escribe: el texto de la guía dice «el Plan de Trabajo de la PPS» con la sección de `ART` que lo recoge (§9).

| Capítulo | Secciones | Marca PPS (`ART:L907-L941`) | Esc. | Ejemplos con sede aquí (id · estado · carpeta) | Fuentes para quien escribe | Largo |
| --- | --- | --- | --- | --- | --- | --- |
| U-N5.1 | T-N5.1.1 a T-N5.1.4 | esencial; T-N5.1.4 esencial (`PC:L230`, `L237`) | E1, E2 · C1 | ninguno; anuncia EJ-N5.1 y EJ-N5.7 (sus afirmaciones, sin el código); usa de la guía 1 EJ-N1.13 y EJ-N1.17 (T-N5.1.4) | `PAN` §3.1-§3.2 (L466, L478), §7.1 (L728), L572-L577, L592, L1030; `TG/README.md:L24-L38`; R6 §5 (Microsoft Learn, unit testing); N5 §3, preguntas 1 y 2; `ENM-A` B1 | 25.500 |
| U-N5.2 | T-N5.2.1 a T-N5.2.3 | esencial (DoD 2); T-N5.2.3, material A CONSTRUIR | E1, E2 · C4 | EJ-N5.1 · E · `LE/tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs`@`59399ba`; EJ-N5.7 · AC · `EJ02/EJ-N5.7-Tramo-Incompleto/`; EJ-N5.5 · E · `LE/tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs` (dobles de la plataforma) | `TUA` L5, §3.1 (L98), §5.2 (L246); `PAN:L568`, §3.1, §5.1; Meszaros vía Fowler (`PAN` §10, [B: 2]); `PC:L230`, `L344`; `PA:L239` (punto 2), `L249-L255` (niveles), `L265` (regla de EJ-N5.7) | 19.500 |
| U-N5.3 | T-N5.3.1 | esencial (DoD 3) | E1, E2 | EJ-N5.2 · E · `LE/tests/MovilidadUrbana.ApiWeb.Tests/ApiWebApplicationFactory.cs` y `LocalidadesTests.cs` (SQLite: mecanismo, no base del proyecto) | R6 §5 (Microsoft Learn, integration tests); `PAN:L529`, §3.1, §7.6; `PA:L239` (punto 3); `PC:L232`; `ART:L1478` (la unidad se parte: 201 y 400 en I2; matriz 200 y 403 en I4) | 7.500 |
| U-N5.4 | T-N5.4.1 a T-N5.4.3 | esencial con la cuenta de la app; otras cuentas, complementario; Testcontainers, opcional | E2, E4; E3 en Bloques · C3, C5 | EJ-N5.8 · AC · `EJ02/EJ-N5.8-PostGIS-Cuenta-App/`; EJ-N5.13 · AC (complementario) · `EJ02/EJ-N5.13-Casos-Bloques/` | `PC:L236`, `L237`; `PA:L131`, `L226`; `FPT:L616`, `L754-L756`, `L1562`; `PAN:L606-L618`, §5.3; Testcontainers.PostgreSql 4.17.0 (NuGet, 2026-12-08); `ENM-A` B3; N5 §2, desacuerdo 2 | 19.500 |
| U-N5.5 | T-N5.5.1, T-N5.5.4, T-N5.5.2, T-N5.5.3 | opcional, completa en la guía | E1 · C2 | EJ-N5.3 · E · `LE/tests/MovilidadUrbana.E2ETests/`; EJ-N5.4 · Er · `LE@1f02f40` `tests/MovilidadUrbana.UnitTests/Componentes/*Tests.cs`; EJ-N5.11 · AC (opcional) · `EJ02/EJ-N5.11-E2E-Alta-Tramo/`; usa EJ-N5.5 | `E2G/` serie E2E-00 (`Beginner-Guide.md`) a E2E-04 (`Del-Requerimiento-Al-Caso.md`); `E2G/Beginner-Guide.md` §6.1-§6.4 y §7.1-§7.3 (L623-L836), §7.6 (L986); `E2G/Mapa-Del-Conjunto.md:L94`; `E2G/Template-SDD-Aplicado.md:L116`; `PAN:L514`, `L989`; https://bunit.dev/; `PIP`; `TUA:L354`, `L368` | 25.500 |
| U-N5.6 | T-N5.6.1 a T-N5.6.4 | esencial; T-N5.6.2, lectura complementaria | E2, E7 · C1 | EJ-N5.6 · E · `TPL` y `TCS`; EJ-N5.9 · AC · `EJ02/EJ-N5.9-Matriz-Y-Aceptacion/` | `TCS:L42`, `L106` y §7 (plantilla); `E2G/Del-Requerimiento-Al-Caso.md:L18`, `L242-L296`; `PA:L239`; `PG:L216`; `FPT:L757`, `L764`, `L1566-L1567`; EJ-N7.7 (criterios del caso) | 25.500 |
| U-N5.7 | T-N5.7.1 a T-N5.7.3 | esencial; prueba de arquitectura esencial (K-I.2, `ART:L504`) | E1, E2, E4 | EJ-N5.10 · AC · `EJ02/EJ-N5.10-Usabilidad-Defectos/`; EJ-N5.14 · Er · `LE@1f02f40` `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs`; usa EJ-N5.6 | `TPL:L30`, `L34`, `L42`, `L44`, `L225`, `L232-L234`; https://www.nngroup.com/articles/usability-testing-101/; `FPT:L623-L625`, `L758-L759`, `L1801`; `PG:L70`; `PC:L340`, `L344`; `TG/README.md:L53-L55` | 19.500 |
| U-N5.8 | T-N5.8.1, T-N5.8.2 | partida (K-I.4): CI, opcional condicionado (U-N6.6); spec, sin fuente en el Plan, en la guía 5 | E4 | EJ-N5.12 · AC · `EJ02/EJ-N5.12-Suites-En-CI/` | `ART:L954` (dueña de qué suites corren y cómo se separan); `E2G/Beginner-Guide.md` §8.4 (L1296); R3 §1.1 (workflows de Lab-E2E = EJ-N6.13); `FPT:L625`; `PA:L239` (punto 4); `IN/Temario-SDD-En-Dot.NET.md:L434-L442` | 13.500 |

**Sede y uso de cada ejemplo** (14 de N5; `ART` §6, L1413 y L1422):

| Ejemplo | Sede | Lo usan |
| --- | --- | --- |
| EJ-N5.1 · E | T-N5.2.1 | T-N5.1.1 lo anuncia: clasifica sus afirmaciones, sin el código |
| EJ-N5.2 · E | T-N5.3.1 | — |
| EJ-N5.3 · E | T-N5.5.1 | T-N5.5.4 |
| EJ-N5.4 · Er | T-N5.5.2 | — |
| EJ-N5.5 · E | T-N5.2.2 (dobles de la plataforma) | T-N5.5.3 |
| EJ-N5.6 · E | T-N5.6.1 | T-N5.7.1 |
| EJ-N5.7 · AC | T-N5.2.1 | T-N5.1.1 lo anuncia |
| EJ-N5.8 · AC | T-N5.4.1 a T-N5.4.3 | U-N5.8 (la suite con base) |
| EJ-N5.9 · AC | T-N5.6.1, T-N5.6.3, T-N5.6.4 | T-N5.7.1 (criterio de salida) |
| EJ-N5.10 · AC | T-N5.7.2 | T-N5.6.4 nombra el apartado de usabilidad del informe (`FPT:L764`) y remite; no lo usa en su ejercicio |
| EJ-N5.11 · AC, opcional | T-N5.5.1 | T-N5.5.4 |
| EJ-N5.12 · AC | T-N5.8.1, T-N5.8.2 | guía 5: la parte de la matriz, compartida con EJ-N8.9, se completa allí (U-N8.4) |
| EJ-N5.13 · AC, complementario | T-N5.4.2 | — |
| EJ-N5.14 · Er | T-N5.7.3 | guía 1, U-N1.6 (la nombra en una línea) |

## 4. Las remisiones

**Lo que la guía 2 toma de otras** (se resume en una o dos líneas y se remite; `PLAN` §5.1):

| Desde | Qué | Dónde lo usa | Resumen en la guía 2 |
| --- | --- | --- | --- |
| Guía 1 | U-N1.2 a U-N1.5, T-N1.9.2 (P2: «comprobar la regla exige base») | U-N5.1, T-N5.1.4, U-N5.2 | Las capas y la regla de dependencia; dónde vive la regla del tramo; el repositorio como puerto |
| Guía 1 | T-N1.5.3 «Probar la regla sin base» (`ART:L667`) | T-N5.2.1, T-N5.2.2 | Allí se usa el repositorio falso como paso de la capa; acá se clasifican los dobles y se dice cuándo no sirven; T-N5.2.1 suma el nivel y la falla vista. Sus preguntas casi coincidían (`ART` 2.1, L667 y L921); en la 2.1.1 (E6) la de T-N5.2.1 identifica lo suyo: la falla vista con sólo entrada y salida, sin dobles (`ART` §5.2.1) |
| Guía 1 | EJ-N1.13 y EJ-N1.17 | T-N5.1.4 | La misma regla probada sin base y con base, con sus dos salidas |
| Guía 1 | U-N2.2 a U-N2.5, U-N3.6 (esquema, migraciones, catálogo, fecha y autor) | U-N5.4 | Qué regla vive en la base y cómo se registra el autor |
| Guía 1 | U-N3.1, U-N3.4 (endpoint y matriz nivel × operación) | U-N5.3 | Qué responde el endpoint del alta y quién puede qué |
| Guía 1 | U-N4.1 (circuito de Blazor), U-N4.7 (usabilidad del flujo) | T-N5.5.4, U-N5.7 | El circuito y su corte; los criterios del flujo del alta |
| Entorno | U-N6.4, U-N6.5 (Compose desde cero); U-N6.6 y EJ-N6.13 (pipeline) | U-N5.4, U-N5.8 | La base del Compose es la base de prueba; el pipeline es del complemento |
| Guía 3 | U-N7.3, T-N7.3.4, EJ-N7.7 (historia y criterio «dado, cuando, entonces») | U-N5.6 | El criterio pertenece al requisito; se da hecho en `Caso-De-Estudio.md` |
| Guía 5 | U-N8.4 (matriz criterio → prueba de la spec) | U-N5.8 | La verificación contra la spec se escribe allí |
| Complemento de Mapas | Los criterios de T-N9.3.3 (capa publicada, sin bajas) y T-N9.3.4 (reglas espaciales en la base: fuera de la provincia) | U-N5.4, T-N5.4.2, EJ-N5.13 | La guía 2 se escribe antes (1149) que el complemento (1150): los toma de `ART` §5.8.2 (L1359-L1360) y de la fila «Entrega N5» de N9 §6 («fuera de la provincia, capa sin bajas, la aplicación no pisa a QGIS»), no de la sección escrita; en la etapa 6, el ancla pasa a la sección. Adelantarlos crearía un ciclo, porque U-N9.3 remite a T-N5.4.2 escrita (Coordinación O3 y R5) |

**Lo que otras guías toman de la guía 2:**

| Guía | Qué toma | Ancla |
| --- | --- | --- |
| 1 | T-N1.9.2 nombra T-N5.1.4 en una línea; U-N1.6 y T-N1.6.2 remiten la prueba de arquitectura a T-N5.7.3; N2 remite las pruebas contra PostGIS a U-N5.4 | `ART:L601`, L635, L670; `ENM-D` §4, propuesta 3 |
| 3 | Su capítulo de pruebas aplica U-N5.6, U-N5.7 y T-N5.1.4, sin ser dueño; T-N7.5.3 usa la definición de terminado de T-N5.6.3 | `ART:L945-L952`, L1007, L1018 |
| 5 | Parte 2: aplica U-N5.2 a U-N5.5 sobre la matriz; U-N5.8 en su parte de spec; U-N5.6 y U-N5.7 como contraste; U-N8.3 y U-N8.4 piden U-N5.2 y U-N5.3; T-N5.8.2 en cada prueba generada | `ART:L1111`, L1129-L1130, L951 |
| 6 | U-N12.6 pide U-N5.2 y U-N5.3; T-N12.6.2 «aplica la guía 2»; con B, la batería sale de U-N5.6 | `ART:L1167`, L1193, L1210 |
| 7 | U-N13.7 pide U-N5.2; T-N13.7.1 remite la regla por capa a T-N5.1.4; el plan de pruebas suma una fila para el puente. T-N5.5.3 es dueña de la prueba genérica del cliente MAUI (ViewModel con dobles, Appium); la 7 la aplica a UICascaron y remite | `ART:L1244`, L1276, L1284, L930 |
| Entorno | U-N6.6 pide N5 | `ART:L1305` |
| Complemento de Mapas | U-N5.4 y T-N5.4.2, con EJ-N5.13: las pruebas de consulta, técnico y provincia viven aquí; el complemento pone sus criterios y EJ-N9.5 no repite la prueba automatizada | C-MAP §4; Coordinación R5 |

## 5. Plantillas y anexos

**`Plantilla-Caso-De-Prueba.md`** (`PLAN` §5.3), en `RG/Guias/02-Pruebas/`. Se presenta en T-N5.6.1 (parte 7, comentada) y se usa desde U-N5.2. Campos, de `TCS` §4.1 y §7 (L89-L104, L471-L500): `TC-` identificador; título que dice qué verifica; traza (el criterio «dado, cuando, entonces» o el `RF-`); nivel; prioridad; tipo (positivo, negativo, borde); automatizado (ruta, o motivo); precondiciones; datos (sintéticos, ILUSTRATIVO); pasos; resultado esperado; poscondiciones. Suma tres, como criterio de esta guía, porque son sus preguntas guía: **capa** (T-N5.1.4), **cuenta con que escribe** (guía de U-N5.4, `ART:L943`) y **vista en rojo** (la falla provocada, U-N5.2).

**`Plantilla-Plan-De-Pruebas.md`** (decisión P2 de quien pidió, 2026-12-08; `PLAN` §5.3, actualización 2.1.1; `ART` §5.2.1), en `RG/Guias/02-Pruebas/`. Se presenta en T-N5.7.1, su tema dueño (parte 7, comentada). La guía 3 la aplica en su capítulo 8 (8.3) y la 7 suma la fila del puente (U-N13.7); las dos remiten. Campos, trasladados del trazado de la guía 3 (1.2, §5):

| Campo | Pregunta que lo completa |
| --- | --- |
| Alcance y porción | ¿Qué historias del período cubre? |
| Niveles | ¿Qué va en unitaria, en integración, en aceptación y en usabilidad? (T-N5.1.4) |
| Exclusiones | ¿Qué decidimos no probar, y quién lo firmó? |
| Entrada y salida | ¿Cuándo empiezo a probar y cuándo termino? |
| Casos por criterio | ¿Qué caso demuestra cada criterio? (U-N5.6) |
| Entorno | ¿Dónde corre? (base del Compose, K-I.4) |
| Defectos | ¿Dónde se registra cada defecto, y quién lo cierra? |

**Anexos.** La guía 2 no tiene anexo propio. Sus listas de verificación (G1 de cada caso, la del plan de una página) y los términos nuevos (doble, stub, fake, mock, sistema bajo prueba, categoría, localizador, intermitencia, pipeline) van a `Anexos/` (`PLAN` §5.3). Los formatos del registro de defectos y del informe de aceptación no son plantillas: son EJ-N5.10 y EJ-N5.9, A CONSTRUIR (`N5` §4, U-N5.6).

## 6. El concepto de la lámina

**Pregunta que abre el recorrido:** «¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio?» (T-N5.1.1).

**Las preguntas en orden, con su artefacto** (las 14 identificadoras de `ART` §5.2.1, en el orden de §2; la de T-N5.1.1 es el cartel). Cada sonda y cada escalón lleva debajo, en chico, su pregunta literal y su artefacto (columna «En»):

| # | Tema | Pregunta | Artefacto | En |
| --- | --- | --- | --- | --- |
| 1 | T-N5.1.2 | ¿Cuánto de lo real tiene que participar para responderla? | El nivel elegido | 19 |
| 2 | T-N5.1.4 | ¿Cuál es la capa más adentro donde puedo responder la pregunta de esta prueba? | La capa de la prueba | 9 |
| 3 | T-N5.2.1 | ¿Qué prueba ve fallar una sola regla del tramo con sólo darle una entrada y mirar la salida, sin dobles, base ni pantalla? (2.1.1, E6) | Una unitaria por regla, vista en rojo | 4 |
| 4 | T-N5.2.2 | ¿Qué pongo en lugar de un colaborador que no quiero ejercitar? | El doble elegido: stub, fake o mock | 5 |
| 5 | T-N5.3.1 | ¿Cómo entro como un cliente, pero sin red? | La prueba en proceso: 201 y 400 | 6 |
| 6 | T-N5.4.1 | ¿Cómo verifico lo que sólo la base sabe? | La prueba contra PostGIS con la cuenta de la app | 7 |
| 7 | T-N5.5.1 | ¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple? | El caso E2E (opcional) | 8 |
| 8 | T-N5.5.4 | ¿Por qué esta prueba pasa una vez y falla otra sin que nadie haya tocado el código? | El caso E2E estable | 8 |
| 9 | T-N5.6.3 | ¿Cuándo puedo decir que una historia está hecha? | La matriz criterio → caso y los seis puntos de terminado | 12, 13 |
| 10 | T-N5.6.4 | ¿Cómo muestro, al cerrar el compromiso, que cada historia cumple lo acordado? | El informe de aceptación y de usabilidad | 16 |
| 11 | T-N5.7.1 | ¿Qué decidimos no probar, y quién lo firmó? | El plan de una página | 14 |
| 12 | T-N5.7.2 | ¿Puede una persona dar de alta un tramo y un bacheo sin ayuda? | El registro de defectos | 15 |
| 13 | T-N5.8.1 | ¿Cómo sé que cada integración deja las pruebas en verde sin correrlas a mano? | El pipeline en verde | 17 |

El único desvío del orden de §2 es la escalera (12 a 16): la aceptación va al final, porque su informe junta el de usabilidad (EJ-N5.10).

**Qué se ve primero.** En el centro, el corte de la calzada de la guía 1 (su mismo dibujo, en estratos: las capas externas arriba y el núcleo abajo) con **sondas que bajan**, una por tipo de prueba. Cada sonda entra por la capa por donde entra su prueba y baja hacia el núcleo. Una sola medida: el largo de la sonda es cuánto de lo real participa; las capas que atraviesa se encienden (la unitaria, sólo el dominio; la E2E, todas, desde el panel). La regla de T-N5.1.4 va escrita al pie (9), no como otra medida. A la izquierda, la escalera del criterio (historia → caso → terminado → plan → usabilidad → aceptación); abajo, la cinta del pipeline.

**Hermana: la guía 1** (`PLAN` §5.2). La 2 no redibuja el stack: toma de la lámina de la 1 sus capas, sus colores y sus rótulos, y le suma sólo las sondas, la escalera y la cinta. La 1 eligió el corte de la calzada en estratos (G1 §6), con las flechas Infrastructure → Application, WebAPI → Application, Panel → Application y Application → Domain, y ninguna que salga del núcleo: la 2 las dibuja iguales y sus sondas bajan (Coordinación L1). Con `LC-00`, la ciudad G2 conserva su cartel «¿Qué prueba lleva cada capa?» (`CT/OUTPUTs/Laminas/LC-00-Conjunto/LC-00.def.json`).

**Elementos y su texto exacto** (19):
1. Título: «Guía 2 · Pruebas: ¿qué prueba lleva cada capa?»
2. Cartel de apertura: la pregunta de T-N5.1.1, literal.
3. Capas: los textos 12 a 17 de LG-01, tal cual, en sus estratos y con sus flechas de dependencia hacia el núcleo (G1 §6).
4. Sonda «Unitaria · una regla del tramo · sin base ni pantalla»
5. Sonda «Unitaria con dobles · el repositorio reemplazado»
6. Sonda «Integración en proceso · 201 y 400 · sin red»
7. Sonda «PostGIS real · cuenta de la app · fecha y autor»
8. Sonda punteada «E2E · entra por donde entra la persona · opcional»
9. Regla al pie de las sondas: «La capa más adentro que pueda responder»
10. Pirámide al costado: «La de interfaz es la más cara y no la única»
11. Semáforo: «¿Se vio fallar una vez?»
12. Escalón: «Historia: dado, cuando, entonces» → «Matriz criterio → caso»
13. Escalón: «Terminado: seis puntos»
14. Escalón: «Plan de una página: qué no se prueba y quién lo firmó»
15. Escalón: «Usabilidad breve: un tramo y un bacheo, una persona»
16. Escalón: «Informe de aceptación y de usabilidad»
17. Cinta: «Cada integración, en verde: el pipeline corre las suites» y, en chico, «El pipeline: complemento de Entorno»
18. Bifurcación: «B: el caso sale de la historia · C: el caso sale de la spec»
19. Leyenda: «Línea llena: esencial · Punteada: opcional · Largo de la sonda: cuánto de lo real participa»

**Boceto:**

```text
+----------------------------------------------------------------------+
| Guía 2 · Pruebas: ¿qué prueba lleva cada capa?                       |
| [¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo ...?]|
+----------------------+-----------------------------------+-----------+
| ESCALERA DEL CRITERIO|  CORTE DE LA GUÍA 1 · SONDAS ↓    | PIRÁMIDE  |
| Historia (B)/spec (C)|  E2E ┊     proc. ║    PostGIS ║   | /\ E2E    |
|   v                  | [16 Panel] [15 WebAPI] [14 Infra] | /  \ int. |
| Matriz criterio→caso |   ┊  │       ║  │        ║  │     | /____\ un.|
|   v                  |   ┊  ▼       ║  ▼        ╨  ▼     | «la de    |
| Terminado: 6 puntos  | ╔═ núcleo ═════════════════════╗  | interfaz  |
|   v                  | ║ [13] Application ◄─ dobles ↓ ║  | ...»      |
| Plan de una página   | ║ [12] Domain ◄─     unitaria ↓║  |           |
|   v                  | ╚══════════════════════════════╝  |           |
| Usabilidad · defectos| [17] Dependencias hacia adentro   |           |
|   v                  | «La capa más adentro que pueda    |           |
| Informe de aceptación|  responder» (9) · semáforo R/V    |           |
|                      | Sonda: baja desde la capa donde   | Leyenda   |
|                      | entra; largo = cuánto real entra  |           |
+----------------------+-----------------------------------+-----------+
| ====== Cada integración, en verde: el pipeline corre las suites =====|
+----------------------------------------------------------------------+
```

## 7. El documento

**Destino:** `RG/Guias/02-Pruebas/Pruebas.md`, con `Lamina-Pruebas.png`, `Lamina-Pruebas.def.json`, `Plantilla-Caso-De-Prueba.md` e `Images/` (`ART` §3.1, «Forma del material»; nombres, propuesta de este trazado). Archivos de trabajo: `BR/Guias/02-Pruebas/00-Frontmatter.md` y `U-N5.k.md`, uno por capítulo (`PL` §2, con la carpeta de la carta 012).

**Frontmatter** (campos de `PL` §3):

```yaml
---
doc_id: guia-02-pruebas            # propuesta; el coordinador unifica el patrón de las nueve piezas
doc_type: study-guide
title: "Guía 2 · Pruebas: unitarias, de integración y E2E"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado en SALIDA.md; media en lo rotulado como criterio de esta guía"
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [desarrollador que recién empieza y ya construyó las capas de la guía 1]
prerequisites: ["Guía 1: U-N1.2 a U-N1.5, T-N1.9.2, U-N2.2 a U-N2.5, U-N3.1, U-N3.4, U-N3.6, U-N4.1, U-N4.7", "Complemento de Entorno: U-N6.1 a U-N6.5", "Guía 3: U-N7.3, dada hecha en el caso de estudio"]
sdk_validado: "<SDK de global.json>; navegador de Playwright de la versión fijada; imagen de PostGIS del Compose"
traces: [U-N5.1 … U-N5.8, T-N5.1.1 … T-N5.8.2 (los 24 de §2), EJ-N5.1 … EJ-N5.14]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/03-Desarrollo-Tradicional/, Guias/05-Desarrollo-Con-SDD/, Guias/06-Capa-IA/, Guias/07-Aplicaciones-Moviles-UICascaron/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Ejemplos/02-Pruebas/]
guia: 2
nucleos: [N5]
escenarios: [E1, E2, E3, E4, E7]
---
```

**Versiones** (`ART:L958-L969`, sin cambios). Regla de `ART` §3.1: se fija la del laboratorio (Playwright.NUnit 1.62.0, NUnit 4.3.2, Mvc.Testing 10.0.11, bunit 2.15.2); Testcontainers.PostgreSql 4.17.0 es la vigente, porque el laboratorio no la trae. Los dos saltos mayores son P-ENM-A.3 (§9).

**Partir el documento:** no se propone (8 capítulos, 24 secciones); el piloto lo confirma con el largo medido.

**Largo total estimado:** 24 secciones × 6.000 = 144.000, más 8 aperturas × 1.500 = 12.000 y unos 4.000 de frontmatter, índice y explicación de la lámina: **unos 160.000 caracteres** (rango 112.000 a 208.000), SIN MEDIR.

## 8. El orden de escritura

**Antes de la guía 2** (`PLAN` §6.3, actualización de las 18:1x: la 2 sigue a la 1, en paralelo con la 4):
- la guía 1 escrita en lo que se toma (§4), con EJ-N1.13 y EJ-N1.17 capturados;
- `01-Marco-De-Referencia/Caso-De-Estudio.md` con las historias y sus criterios del alta del tramo y del bacheo (dato de U-N5.6);
- la base técnica con `global.json` y `Directory.Packages.props`.

U-N6.4 y U-N6.5 esperan sólo a la ola B (U-N5.4), y P-ENM-A.3, al primer ejemplo que fija versión (NUnit en EJ-N5.7; Mvc.Testing en U-N5.3).

**Dentro de la guía:**

```mermaid
flowchart LR
  subgraph A[Ola A · en paralelo]
    U1[U-N5.1]
    U2[U-N5.2]
    U3[U-N5.3]
    U5[U-N5.5]
    U6[U-N5.6]
  end
  subgraph B[Ola B]
    U4[U-N5.4]
    U7[U-N5.7]
  end
  U3 --> U4
  U6 --> U7
  U4 --> N66[U-N6.6 · complemento, entre U-N5.4 y U-N5.8]
  N66 --> U8[U-N5.8 · Ola C]
```

- **Ola A:** U-N5.1, U-N5.2, U-N5.3, U-N5.5 y U-N5.6. El texto se escribe en paralelo (`PLAN` §6.3); EJ-N5.7, EJ-N5.9 y EJ-N5.11 se construyen en esta ola.
- **Ola B:** U-N5.4, porque EJ-N5.8 pide el esquema de la guía 1 y la base del Compose (U-N6.1 a U-N6.5 y EJ-N6.11, `PLAN` §6.3); U-N5.7, porque EJ-N5.10 usa la matriz de EJ-N5.9 y los criterios de U-N4.7.
- **Ola C:** U-N5.8, porque EJ-N5.12 corre EJ-N5.8 en el pipeline; su parte de matriz con EJ-N8.9 espera la guía 5, que va después de la 3 y la 4 (`PLAN` §6.3). U-N6.6 del complemento va antes de U-N5.8 y después de U-N5.4: la parte de CI de U-N5.8 (EJ-N5.12) usa su workflow (C-ENT §8; Coordinación O1). No demora la ola C, que ya espera a la guía 5 (1153); U-N6.6 se escribe en 1150.
- Los Er (EJ-N5.4, EJ-N5.14) se corren y se capturan desde `LE@1f02f40` antes de G2.

## 9. Lo pendiente

**SIN VERIFICAR:**
- Testcontainers.PostgreSql con una imagen de PostGIS (`ART:L927`).
- Que Lab-E2E separe sus suites por categoría (`ART:L954`).
- La versión oficial de los paquetes del laboratorio que `ART:L958-L969` no lista: Appium.WebDriver 8.0.0 (T-N5.5.3), Microsoft.NET.Test.Sdk 17.14.0, NUnit3TestAdapter 5.0.0, NUnit.Analyzers 4.7.0 y coverlet.collector 6.0.4 [E1: `grep` de `PackageReference`, `LE/tests`, `59399ba`, 2026-12-08]. Van a la tabla de versiones de la guía con «versión oficial: SIN VERIFICAR» hasta abrir NuGet.
- EF Core, PostgreSQL y PostGIS: los fija N2 (`ART:L967`).
- Los recuentos de casos de Lab-E2E (`N5` §7, K17): ninguno entra como hecho sin corrida.
- **Lo privado** (lo decide el trazado, `MR:L265`): la guía, pública, no cita por ruta ni línea `PA`, `PC`, `FPT` ni `PG`; dice «el Plan de Trabajo de la PPS» con la sección de `ART` que lo recoge (§2 o §7). Las citas por línea quedan como notas de trazado mientras la visibilidad de esos repos siga SIN MEDIR. T-N5.8.2 no cita `KB-MESA:L291`, que es privado: va como «criterio de esta guía».

**A CONSTRUIR que el texto no puede afirmar:** las unitarias de autorización (T-N5.2.3); las guías de rendimiento y de cobertura por regla y la prueba de arquitectura local en .NET 10 (T-N5.7.3, PdC-4); el formato del informe de aceptación (T-N5.6.4).

**Preguntas abiertas de `ART` §10 que tocan la pieza:** P-ENM-A.3 (NUnit 5.0.0 y Mvc.Testing 11.0.0); PP-2 (identificación como evaluación de cada unidad, umbrales de G4); L-3 (motor de contenedores: los ejemplos con base quedan neutrales); L-4 (evaluación con la definición de terminado, columna «Evaluación» de cada capítulo); D8 (el terminado de I1, que incluye U-N5.1 y U-N5.2); PdC-1, PdC-3, PdC-4 y PdC-7, que componen EJ-N5.8, EJ-N5.14 y EJ-N5.12.

**Preguntas de este trazado:**
- **T-1.** U-N5.4 verifica fecha y autor, pero sus prerrequisitos en `ART:L910` no nombran U-N2.5 ni U-N3.6, que la ruta de la PPS pone antes (`ART:L454`). Este trazado las suma a la remisión (§4) sin cambiar `ART`; si es errata, va al expediente (`PLAN` §6.3).
- **T-2.** U-N5.8 y U-N6.6 se piden mutuamente (`ART:L914`, L1305). Resolución propuesta: T-N5.8.1 resume el pipeline en dos líneas y remite a U-N6.6 por id; EJ-N5.12 y EJ-N6.15 se construyen juntos.
- **T-3.** La parte de spec de U-N5.8 no tiene tema propio en `ART`. Este trazado deja T-N5.8.1 y T-N5.8.2 en la guía 2; la guía 5 aplica T-N5.8.2 y escribe la verificación contra la spec dentro de U-N8.4. Que lo confirme el coordinador con el trazado de la guía 5.
- **T-4.** `Plantilla-Plan-De-Pruebas.md`: en la guía 3 o en la 2 (§5). **Resuelta en la 2.1.1:** va en la guía 2 (P2 de quien pidió).
- **T-5.** EJ-N5.8 y EJ-N5.12 son integraciones parciales: ¿`Ejemplos/02-Pruebas/` o `Integracion/`? `ART` §6 no lo fija; este trazado propone `Ejemplos/`.

**Lo que el piloto tiene que medir:** el largo real de una sección y de una apertura; si las secciones «sin pregunta propia» (10 de 24: T-N5.1.3, 5.2.3, 5.4.2, 5.4.3, 5.5.2, 5.5.3, 5.6.1, 5.6.2, 5.7.3 y 5.8.2) pasan G1 y G4; el costo de capturar EJ-N5.8 con PostGIS en contenedor; y el de correr EJ-N5.11 con su navegador.

## 10. El ajuste de `MR` y de `PL`

Lo que la guía 2 necesita; no se editan aquí.

**En `PL`:**
1. **Rótulo de la apertura.** `ART:L956` pide que cada capítulo de la guía 2 abra con «De qué va», «Para quién» y «Qué deja», como `E2G/` y `TG/`; `PL` §4 dice «Qué es». Que `PL` admita «De qué va» como rótulo del bloque «Qué es» en la guía 2, o lo adopte para todas.
2. **Marca partida.** T-N5.4.2, T-N5.4.3, T-N5.7.3 y U-N5.8 llevan dos marcas. Que la línea de cabecera admita «Marca PPS: esencial (…) · complementario (…)».
3. **Tema sin pregunta propia.** `PL` §5.2 abre la parte 2 con la pregunta identificadora. Diez temas de la guía 2 no la tienen: que la parte 2 abra con «Pregunta: la de T-…» y el concepto, sin inventar una.
4. **`sdk_validado`.** Que liste también los entornos que no son SDK y deciden una salida: el navegador de Playwright y la imagen del motor de base.
5. **Ejemplo de otra guía.** Que la línea «Ejemplos:» admita ids de otra guía con su remisión (EJ-N1.13 y EJ-N1.17 en T-N5.1.4), y que G2 pida la captura de los Er desde su commit.
6. **Prerrequisito invertido.** Que «Qué hay que saber antes» admita «se da hecho en `Caso-De-Estudio.md`; se aprende en la guía 3, U-N7.3».
7. **Carpeta de trabajo.** `PL` §2 dice `<nn>-<Guia>/` bajo `BR/`; la carta 012 pone las guías en `BR/Guias/<nn>-<Guia>/`.

**En `MR`:**
1. **Las cuentas de base.** U-N5.4 distingue la cuenta de la aplicación, la de técnico y la de consulta (`PA:L131`, `L226`). `MR` §4 sólo nombra usuarios. Que el glosario sume «cuenta de la aplicación»: la cuenta de base con que escribe la API, distinta de la persona que la usa.
2. **`Caso-De-Estudio.md`.** Que traiga las historias del alta del tramo y del bacheo con sus criterios, porque U-N5.6 las usa como dato.
3. **Al día con la 2.1.** `MR` §8 dice «de la 1 a la 6», da RL-6 sin el complemento de Entorno y pone el complemento «en las guías 1, 2, 3 y 5»; la 2.1 suma la 7 (`ART` §4.1.1, §4.3.2). `MR` §10 llama 2.0 a `ART`.

## 11. Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | trazador G2 | Trazado inicial |
| 1.1 | 2026-12-08 | aplicador G2 | Refutación: 11 hallazgos aplicados y H-10 en parte (`Trazado.aplicacion.md`). Lámina: una medida por sonda, 13 preguntas con su elemento, texto literal; sede de EJ-N5.5 en T-N5.2.2; EJ-N5.1, 5.7 y 5.10 se anuncian; la matriz de EJ-N5.12 espera la guía 5; lo privado decidido; glosas de V-NOV; frontera con la 7 y con T-N1.5.3; condiciones previas por ola; `related` con la 6 y la 7 |
| 1.2 | 2026-12-08 | Aplicador de los cruces (carta `EXP2/evidencia/015`) | Aplica los cruces de `Coordinacion-Trazados.md` §2: R5 y O3 (§4: el complemento de Mapas en las dos tablas; T-N9.3.3 y T-N9.3.4 desde `ART` §5.8.2 y N9 §6); L1 (§6: estratos, sondas que bajan y flechas de G1; elemento 3 y boceto); O1 (§8: U-N6.6 entre U-N5.4 y U-N5.8). Detalle en `../Aplicacion-Cruces.md` |
| 1.3 · 2.1.1 | 2026-12-08 | Aplicador de la 2.1.1 (carta `EXP2/evidencia/016`, fase 1186) | §5: `Plantilla-Plan-De-Pruebas.md` pasa a esta guía (P2), con los campos que traía G3; §4 y §6: la pregunta de T-N5.2.1 de `ART` 2.1.1 (E6); §9: T-4 resuelta. La pregunta del capítulo U-N5.2 (§2) no cambia: es la n.º 3 de N5 §3. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md` |

Sigue: coordinación · V-COO
