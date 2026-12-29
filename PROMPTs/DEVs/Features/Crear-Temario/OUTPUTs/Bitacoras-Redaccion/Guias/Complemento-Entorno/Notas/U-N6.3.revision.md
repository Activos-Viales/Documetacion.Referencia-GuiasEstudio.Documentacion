Método: mesa de revisión (carta 019 §2.4), fase 1143 · Fecha: 2026-12-09 · Voces: revisor V-OPS que no escribió, V-EDL, V-NOV

# U-N6.3 · Revisión

**Contrastado con:** `TR` §1-§3, §9; `ART:L1307`, `L1323-L1326`; `DET` §3.3; `N` U-N6.3; `GEN@19fa5b9` (todas las líneas citadas); `N5X/README.md:L11-L18`; las salidas E5-2, E5-3, E5-6 (transcripciones idénticas, byte a byte); `LE@1f02f40` `.devcontainer/` y `git ls-tree`; `RG@79d501f` `global.json` y `.gitattributes`; `RG/…/Entorno/EJ-N6.6/SALIDA.md`; `PI/EJ-N1.1-SALIDA.md`; `VIS`; el Profile. Las cuatro citas oficiales, abiertas hoy, coinciden literalmente. Citas del Plan (tarea 5, DoD 4, «a confirmar») coinciden con su texto y no se nombra la fuente privada.

**Sin P0:** ninguna fuente privada nombrada, ninguna salida predicha, ningún ejemplo dado por corrido sin salida.

**Decisiones de la revisión** (pedidas por la escritura): EJ-N6.8 sin `SALIDA.md` se acepta: es lectura de configuración, la sección dice que no se corre y no presenta salida. La marca PPS mixta de la apertura se acepta: la fijan `TR` §3 y `ART:L1307`; queda anotada para `PL` §4.

## Hallazgos

**H1 · P1 · L137, L169, L251, L259.** «Con la regla escrita, el repositorio decide por todos» y «decide el fin de línea por todos» es falso para lo que sólo cubre `* text=auto`: la misma página de git-scm sigue «If `text` is set but neither of those variables is, the default is `eol=crlf` on Windows and `eol=lf` on all other platforms». El comentario de L169 omitió lo que dice la fuente (`RG/.gitattributes:L2-L3`: «lo entrega con el final de línea nativo de cada sistema»). Dirección: restituir ese sentido en el comentario y acotar las tres frases: el repositorio decide el fin de línea de los archivos con `eol`; para el resto garantiza LF guardado y la copia de trabajo sigue a cada máquina.

**H2 · P2 · L129, L250, L293.** La regla «nunca una etiqueta sin número de parche» la incumple el propio ejemplo: `postgis/postgis:18-3.7` no tiene parche (trae PostgreSQL 18.7 y PostGIS 3.7.0, `EJ-N6.6/SALIDA.md:L19`), y Docker Hub no publica etiquetas estables más finas (consultado 2026-12-09: `18-3.7`, `18-3.7-alpine` y sólo candidatas `3.7.0rcN`). Dirección: «la etiqueta con versión más específica que el publicador ofrece, elegida a propósito; nunca `latest`».

**H3 · P2 · L465.** `EJ-N6.6/SALIDA.md` ya existe: digest `sha256:d15ce495…f21269` e imagen «Creada el 2026-12-07T16:54:38Z» (`L19`, `L130`, `L250`); Docker Hub da `last_updated` 2026-12-07T16:55:41Z para la etiqueta. Dirección: citar el digest y la fecha con su línea; lo que sigue SIN VERIFICAR es sólo si la etiqueta apuntaba antes a otro digest.

**H4 · P2 · L463.** «la sección 3 entera lista siete paquetes»: la salida E5-2 §3 lista nueve (libexpat1, libpcre2-8-0, libperl5.36, libssl3, openssl, perl, perl-base, perl-modules-5.36, tzdata). Dirección: «nueve».

**H5 · P2 · L320, L344, L364.** Contradicción: la respuesta dice que el devcontainer fija la capa 4 «sólo por digest» (`GEN:L1531`), pero la lectura de EJ-N6.8 dice que «fija capa 4, por etiqueta flotante» y el punto clave omite la condición. Dirección: con digest fija la 4; con etiqueta con versión, el SDK; con etiqueta flotante (`sdk:10.0`), nada estable: lo decide el día de la construcción.

**H6 · P2 · L172-L173.** `*.sln text eol=crlf` se presenta para «la solución» del caso, pero con el SDK 10 `dotnet new sln` crea `.slnx` (`PI/EJ-N1.1-SALIDA.md:L30`, paso 1.3). Dirección: una frase: la línea vale para `.sln` (como `Ejemplos.sln` de `RG/`); el `.slnx` queda en `* text=auto`. Una regla nueva para `.slnx` necesita una corrida y, mientras tanto, va como pendiente.

**H7 · P3 · L148, L332, L357.** Lo que es criterio se presenta como hecho, sin rótulo (Profile, «Trazable»; `PL` §7): que el asistente de C corra en el entorno fijado es criterio de la comisión (`DET` §3.3, «[C …] P-10»), y «Sin privilegios, salvo una necesidad escrita» no tiene fuente. Además «temario, pregunta P-10» no le dice nada al lector. Dirección: rotular «criterio de esta guía» y quitar «P-10».

**H8 · P3 · V-NOV · L35, L41, L52, L79, L203, L434.** Términos sin definir en el primer uso: «runtime», «glibc», «DLL», «hash/`sha256`», «`buildx`»; «CRLF» aparece en L79 y se define recién en L137. Dirección: una frase en el primer uso de cada uno, y todos al glosario.

**H9 · P3 · L513; L47, L98, L117, L164.** «Fuentes del capítulo» con `####` bajo T-N6.3.4 se lee como una octava parte del tema (G1: siete partes). Los enlaces `#t-n1-7-3` y `#t-n1-1-2` apuntan a otra guía y no resuelven dentro del complemento. Dirección: sacar el bloque de la jerarquía (párrafo en negrita o comentario para la etapa 6) y escribir los enlaces de otra guía con su documento, o marcarlos para la etapa 6.

**H10 · P3 · L262-L274.** Largo 37.545 contra 25.500 del trazado. El anexo de T-N6.3.2 repite completo el `global.json` de L154-L161. Dirección: en el anexo, remitir al bloque de la parte 4 y dejar sólo la tabla de preguntas.

**H11 · P3 · G1 · L312.** La identificadora de T-N6.3.3 dice «herramientas de desarrollo … dentro de un contenedor»: casi el término que define («contenedor de desarrollo», L314). Dirección, por ejemplo: «¿Cómo uso el SDK y el depurador de una imagen sin instalarlos en mi computadora, con la receta guardada en el repositorio?».

**H12 · P3 · L164.** «falla con 10.0.400 o con 10.0.500» no tiene ancla y no viene de una corrida. Dirección: anclarla en la fila `latestPatch` de Microsoft Learn («…greater than or equal to the specified value. If not found, fails») y presentarla como lo que dice la documentación, no como algo observado.

## G1 y G2

G1: cumple, salvo H9 y H11. G2: rutas y revisiones correctas; el ILUSTRATIVO de L370 está marcado; sin datos reales, hosts ni nombres privados (`grep`: 0). Pendiente: H3.

**Pendiente de corrida:** ninguno, salvo una regla para `.slnx` (H6) si la presidencia la quiere.
