Método: mesa de revisión (carta 019 §2.4), fase 1143 · Fecha: 2026-12-09 · Voces: revisor V-OPS que no escribió, V-EDL, V-NOV

# U-N6.2 · Revisión

**Contrastado con:** `TR` §1, §3, §4, §9; `ART:L1306`, `L1319-L1322`; `DET` §3.2; `N` K-N6.c; `GEN:L1352-L1355`, `N5X/README.md` en `LD@19fa5b9`; E5-1 y E5-4 (`diff`: idénticas); `EJ-N6.6/` (SQL idéntico; las 32 líneas de salida citadas están en `SALIDA.md`); `PA`/`PC` citados y `PA:L431`; `VIS`; Profile. Abiertas hoy: docs.docker.com (las cinco páginas, *docker run*, Dockerfile) y la API de Docker Hub.

**Sin P0:** ningún repo ni ruta privada nombrada (`grep` de hosts y repos: 0), ninguna salida predicha, EJ-N6.6 con `SALIDA.md`.

**Decisiones de la revisión.** «El Plan de Trabajo de la PPS» citado sin ruta ni repo se acepta, igual que en U-N6.1 y U-N6.3 (sus citas coinciden con `PA`/`PC`). La revisión «pendiente del cierre de la fase» de EJ-N6.6 se acepta: el commit es de la presidencia (carta §3).

## Hallazgos

**H1 · P1 · L587-L591, L597, L646, L658.** «Qué motor cumple las dos cosas en Windows no tiene fuente abierta» es falso: el Plan dice «Herramientas: VS Code; Docker Engine en Linux o en el subsistema de Linux de Windows [40] (H fila 13)» (`PA:L431`). Viene de `DET` §3.2 y `N` K-N6.c. Dirección: decir que el Plan propone Docker Engine en WSL, sin probar (SIN VERIFICAR), y que confirma el organismo (L-3). Errata de `DET` y `N` para el coordinador.

**H2 · P1 · L531-L542.** La plantilla del anexo, copiada tal cual, no da contraseña: `-e POSTGRES_PASSWORD` sin `=` y sin la variable exportada «the variable is unset in the container» (docs.docker.com, *docker container run*), y la imagen exige que «must not be empty or undefined» (Docker Hub, `postgres`, 2026-12-09). EJ-N6.6 anda porque `correr.sh:L23` la exporta. Dirección: una línea que la defina antes (el `.env` de T-N6.1.3 o `--env-file`), con las dos citas; sigue SIN VERIFICAR. Criterio opcional: `-p 127.0.0.1:5432:5432`.

**H3 · P2 · L197, L520, L535.** «`/var/lib/postgresql/data`, la carpeta que se usaba con versiones anteriores» no tiene ancla y ya la tiene oficial: «The defined `VOLUME` was changed in 18 and above to `/var/lib/postgresql`. Mounts and volumes should be targeted at the updated location» y «(for PostgreSQL 17 and below) Mount the data volume at `/var/lib/postgresql/data`» (Docker Hub, `postgres`, 2026-12-09); `postgis/postgis`: «Please adjust your volume mounts for 18+ images». Dirección: citarlas; montar ahí con la 18 sigue SIN VERIFICAR (el arranque de `master` lo chequea; sin corrida).

**H4 · P2 · L373, L524.** La documentación responde lo que el texto da por no medido: «Just like named volumes, anonymous volumes persist even if you remove the container that uses them», salvo con `--rm` (*Volumes*). Y «sin volumen, lo que el contenedor escribe se va con él» es inexacto con esta imagen: sin `--rm`, los datos quedan en un volumen anónimo huérfano que el contenedor nuevo no usa. Dirección: citar la frase (lo medido en EJ-N6.6 sigue siendo C→D) y reescribir el punto clave: «sin volumen nombrado, un contenedor nuevo no ve los datos». El volumen anónimo por el `VOLUME` de la imagen: anclar en la referencia de Dockerfile.

**H5 · P2 · L228, L434-L440.** «La línea que crea el contenedor A, tal como está en `correr.sh`» no es textual: `correr.sh` la arma con `lanzar` (`L32-L36`) y `docker run --rm "$@"` (`L17`). Dirección: «equivale a lo que corre `correr.sh` (L17 y L32-L36)».

**H6 · P2 · L385.** «**Qué no es:** un problema de permisos de la carpeta» choca con la salida que sigue (`rm: … Permiso denegado` sobre `obj/` de root), y el mecanismo va sin ancla. Dirección: «no se arregla con permisos del repositorio: el dueño es otro»; anclar en `e4-uid-en-bind-mount/experimento.sh:L3` («En Linux el bind mount conserva UID/GID numéricos»).

**H7 · P2 · G2 · `TR` §3.** `EJ-N6.6/` no tiene `README.md`, que `TR` §3 pide a todo AC (lo avisó la escritura). Dirección: la presidencia lo escribe antes del commit.

**H8 · P3 · L8.** «Para quién» omite dos guías que remiten acá (`TR` §4): la 4 (U-N11.4, para correr sus ejemplos) y la 7 (U-N13.5, sólo para los ejercicios). Dirección: sumarlas.

**H9 · P3 · V-NOV.** El capítulo va antes de la guía 1 y usa sin definir: «SDK» (L81), `iconv` y `file` (L83), codificación, ISO-8859 y UTF-8 (L99, L116), «puerto» (L534), «Bloque 1 (I6)» (L71, L203, L407), «alcance C3» y «perfil A» (L8), «pregunta abierta L-3 del temario» (L591). Además L116 iguala ISO-8859 y cp1252: el README dice cp1252 y `file` lo informa como ISO-8859. Dirección: una frase en el primer uso, al glosario; quitar I6 y L-3 o decirlos en palabras.

**H10 · P3 · L40, L191, L579, L645.** Citas y anclas: la página dice «It's still a process, so every container…», no «is still a process». «Docker Hub también publica `19-3.7`» va sin ancla (API de etiquetas: `last_updated` 2026-12-07T16:55:26Z, consultada el 2026-12-09). Compose con Apache 2.0 sólo se apoya en el Plan: falta fuente pública o SIN VERIFICAR.

**H11 · P3 · G1 · L666-L674.** «Fuentes del capítulo» con `####` bajo T-N6.2.4 parece una octava parte. Los enlaces `#u-n2-2`, `#u-n2-6`, `#t-n12-3-5` y `#u-n9-3` no resuelven en este documento. Dirección: sacar el bloque de la jerarquía y marcar los enlaces de otra guía para la etapa 6. El Plan figura como fuente (L674): cómo se lista un documento no publicado lo decide la presidencia.

**H12 · P3 · largo.** 44.545 caracteres contra 25.500 del `TR` (1,75×); apertura 2.030 contra 1.500. Dato para el recálculo (carta §3); sin recorte: el exceso es SQL y salidas (M4, M5).

## G1 y G2

G1: cumple, salvo H11; mermaid revisado a ojo, sin renderizar. G2: rutas y revisiones de EJ-N6.4 y EJ-N6.5 correctas (`19fa5b9`, salidas en `68902e4`); ILUSTRATIVO marcado (L250, L273); sin datos reales ni hosts. Pendientes: H7, y las anclas de H3, H4 y H10.

**Pendiente de corrida (opcional, para la presidencia):** la plantilla del anexo (H2) y el montaje en `…/data` con la 18 (H3).
