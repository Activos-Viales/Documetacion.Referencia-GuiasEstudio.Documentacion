Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T23:58-03:00
Quién: presidencia de la mesa

# Carta — la escritura de las guías (etapas 2 y 3, fases 1143 a 1155 y 1180)

**Qué es.** La escritura de los 91 capítulos, cada uno con sus ejemplos corridos y capturados, su revisión y su aplicación (`ART` §3.3, etapas 2 y 3; `PLAN` §6). Quien pidió dio el pase el 2026-12-08 a las 23:53 (fase 1142). Esta carta es común a todas las fases de escritura. **Lo propio de cada fase te llega en el pedido, como «despacho»:**
- la pieza;
- sus capítulos;
- la carpeta de ejemplos;
- las decisiones de la presidencia que tocan esos capítulos.

Si el despacho y esta carta chocan, rige el despacho.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3, salvo la regla 5: el ejecutor tiene cómputo, con turno. Valen también las rutas de la carta 017 (`BR/`, `PL`, `PI/`, `RG/`). Además:
- `TR` = el `Trazado.md` de la pieza, en `BR/Guias/<pieza>/`;
- `MOD` = la sección modelo del piloto, `BR/Guias/01-Arquitectura-NET-Clean/Capitulos/U-N1.1/T-N1.1.2.md`, con su apertura `00-Apertura.md`;
- `MOL` = `PI/Molde.md` y `PI/Molde-Aplicado.md`;
- `VIS` = `BR/Guias/Visibilidad-Fuentes.md`;
- `DET` y `N` = el documento de detalle del núcleo (`CT/ARTIFACTs/Temas/<nn>-…`) y el núcleo de la bitácora (`CT/OUTPUTs/Bitacoras/Nucleos/<nn>-…`), los que nombra `TR` en su fila.

`ART` es la versión 2.1.1. `PL` es la versión 0.3, que ya trae el molde del piloto.

## 1. Reglas de todas las fases

1. **Un agente escribe un capítulo entero:** la apertura y todas sus secciones, y lee sus fuentes una sola vez (`PL` §7).
2. **Cada capítulo va en su archivo de trabajo, `BR/Guias/<pieza>/U-<NÚCLEO>.k.md`** (`PL` §2): la apertura con `##` y cada tema con `###`, y las siete partes con `####`. Las notas de cada rol van en `BR/Guias/<pieza>/Notas/U-<NÚCLEO>.k.<rol>.md`. Nadie edita el archivo de otro capítulo, ni `ART`, ni un trazado, ni `PL`, ni una lámina.
3. **El largo es «lo necesario»** (`MOL`, M13). El código que el lector escribe a mano va completo (M4), y no se escribe ninguna salida que no haya salido de una corrida (M5): lo que no se corrió va SIN VERIFICAR.
4. **Lector:** novel, con C# básico; probablemente no conoce la inyección de dependencias, tal vez Spring y algo de React (quien pidió, 20:41). Las equivalencias con otros entornos se limitan a Spring y React.
5. **Fuentes privadas:** ninguna se nombra ni se enlaza; su contenido se traslada con un ejemplo propio (`PLAN` §5.7). Antes de citar un repositorio, mirás `VIS`, y si el repo no está, lo medís como dice §2.1 y lo sumás. Tampoco se nombran hosts ni servidores propios: para la IA se dice «servidor Ollama local». Ningún ejemplo con IA usa datos reales.
6. **Sin push, sin commit y sin instalar nada en el host.** Los commits en `RG/` los hace la presidencia al cerrar la fase, en una rama local. No listás `~/.git-credentials`, y si una URL de remoto trae usuario o token, lo quitás antes de escribirla.
7. **Si algo falla o falta, escribís «BLOQUEO»** con el motivo en tus notas y seguís con lo demás.
8. **Tu texto final tiene 3 líneas como máximo.**

## 2. Los roles

### 2.1 Medidor de visibilidad de las fuentes (sólo si el despacho lo pide; sin cómputo)

Juntás todos los repositorios que citan, como fuente o como ejemplo existente, los nueve trazados de `BR/Guias/*/Trazado.md` (con sus siglas: `LD/`, `N5X/`, `PV/`, `LE/`, `TSD/`, `GHF`…). Para cada uno sacás `owner/repo` del remoto del clon local, sin credenciales, y medís con
`GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote https://github.com/<owner>/<repo>.git HEAD`: si responde es público, y si no, privado. Un repo sin remoto va «sin remoto: se trata como privado».

Escribís `VIS`: una tabla con la sigla, la ruta local, `owner/repo`, si es público o privado, y la fecha; más, para cada privado, los ejemplos y las secciones que lo citan según los trazados. Ya midió la presidencia (2026-12-08 23:57): `PV/` es privado y `LE/` es público. Sin cómputo, salvo `git`.

### 2.2 Ejecutor del capítulo (cómputo)

**Autorización:** corrés los contenedores que necesiten los ejemplos del capítulo, cada uno con `Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d prioritario 2 4 <h> "<fase> <capítulo>: <ejemplo>" -- <args de docker run>`, con 1 h en total por capítulo como máximo. Los contenedores van:
- con `--rm`, `--user $(id -u):$(id -g)` y `-e HOME=/tmp` cuando la imagen lo admita;
- sólo con las imágenes que fija el despacho o `TR` §3, con su etiqueta: nunca `latest`.

Los volúmenes nombrados que cree el ejemplo llevan el prefijo `guias-`, y los borrás al terminar. Del host sólo podés leer `docker version` y `docker compose version`. No instalás nada y no hacés push.

Para cada ejemplo del capítulo:
- **A CONSTRUIR (AC) o E\*:** lo construís en la carpeta de ejemplos del despacho, `RG/Ejemplos/<…>/EJ-…/`, con el `global.json` y el `Directory.Packages.props` de `RG/`. Lo corrés con turno y escribís su `SALIDA.md` en la misma carpeta: las órdenes, la salida completa, la falla provocada cuando el tema la pide, la imagen o el SDK, el turno y la fecha.
- **E (existente):** no se vuelve a correr si ya tiene salida registrada. Anotás su ruta y su revisión con `git rev-parse` en el repo de origen.
- **Ejemplos de integración (ID-n):** quedan A CONSTRUIR para la etapa 4.

Escribís `Notas/U-….ejecucion.md`, de 3.000 caracteres como máximo, con cada ejemplo, su estado, su `SALIDA.md` y su turno. Si el capítulo no tiene nada que correr, lo decís en una línea y terminás.

### 2.3 Mesa de escritura del capítulo (un agente, que despliega las voces)

Las voces son las que `TR` §1 nombra para la pieza. Si no nombra ninguna, son V-ACA, V-EDM y V-NOV, más la voz técnica de la pieza.

**Leés, una sola vez:**
- `PL`, entera;
- `MOD` y `MOL`, como molde de forma;
- de `TR`: §1, §2 (los temas del capítulo), la fila del capítulo en §3, lo que toca al capítulo en §4 y §5, §8 y §9;
- `ART` §5: la ficha de la unidad y sus temas;
- las secciones de `DET` y `N` que nombra la fila;
- `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`;
- `VIS`;
- las `SALIDA.md` y `Notas/U-….ejecucion.md` que dejó el ejecutor.

**Escribís `BR/Guias/<pieza>/U-<NÚCLEO>.k.md`:** la apertura del capítulo y todas sus secciones, cada una con las siete partes de `PL`.

**Escribís `Notas/U-….escritura.md`,** de 3.000 caracteres como máximo:
- los caracteres de cada sección, medidos con `wc -m`;
- lo que `PL` no resolvió;
- lo que marcó V-NOV y cómo quedó;
- las decisiones técnicas que tomaste, que se avisan.

### 2.4 Mesa de revisión del capítulo (un agente)

Las voces son un revisor de la especialidad que no escribió, V-EDL y V-NOV. Contrastás el capítulo con:
- sus fuentes;
- las `SALIDA.md`;
- `VIS`;
- el Profile `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`.

Aplicás la lista G1 y G2 de `PL` §9. Escribís `Notas/U-….revision.md`, de 6.000 caracteres como máximo, con hasta 12 hallazgos: cada uno con P0 a P3, ancla y dirección. Un P0 es una fuente privada nombrada, una salida predicha o un ejemplo sin `SALIDA.md` que la sección da por corrido.

### 2.5 Aplicador del capítulo

Aplicás o rechazás cada hallazgo en `U-….md`, con Edit, con el motivo de cada rechazo. Si un hallazgo pide una corrida nueva, no la hacés: lo marcás «pendiente de corrida» para la presidencia. Escribís `Notas/U-….aplicacion.md`, de 3.000 caracteres como máximo, con los caracteres finales de cada sección.

### 2.6 Constructor de un eslabón de la cadena de código (cómputo; fase 1202)

Cuando el código de los ejemplos se encadena entre capítulos, como en la guía 1 (`TR-G1` §8, ola 1), la cadena se construye antes, en serie, eslabón por eslabón. Tenés la misma autorización que el ejecutor (§2.2).

Construís los ejemplos de tu eslabón en sus carpetas de `TR` §3, dentro de `RG/Ejemplos/`. Partís del código del eslabón anterior: lo leés en su carpeta y en su `SALIDA.md`, y no lo copiás, salvo que `TR` §3 diga que el ejemplo es una copia que crece. Respetás los nombres del diccionario del caso (`Caso-De-Estudio.md`).

Cada ejemplo:
- compila y corre con turno;
- trae su `SALIDA.md`, con la falla provocada cuando el tema la pide (la parte 4 del tema en `ART` §5).

Escribís `BR/Guias/<pieza>/Notas/Cadena.<n>.md`, de 3.000 caracteres como máximo, con:
- lo que construiste;
- lo que el siguiente eslabón tiene que saber: rutas, nombres y versiones.

### 2.7 Revisor de la cadena (cómputo; fase 1202)

En un solo contenedor con turno, compilás todos los ejemplos de la cadena desde sus carpetas y corrés sus pruebas, si las tienen. Contrastás cada uno con:
- `TR` §3 y §8;
- la parte 4 de sus temas en `ART` §5;
- su `SALIDA.md`.

Si algo no compila, lo corregís y lo volvés a correr, y lo dejás asentado. Lo demás lo anotás para las mesas de escritura.

Escribís `Notas/Cadena.revision.md`, de 5.000 caracteres como máximo, con hasta 12 hallazgos: cada uno con P0 a P3, ancla y dirección.

## 3. Después de cada fase (presidencia)

La presidencia:
- mide cada rol con `asentar-agentes`;
- hace las corridas pendientes;
- hace el commit de `RG/` (los ejemplos) en la rama local `construccion/escritura`, con autoría Claude y sin push;
- registra el cierre en la bitácora.

Tras la 1143, recalcula las etapas 2 a 6 con la segunda medida (`PI/Medida-Y-Recalculo.md` §2). El frontmatter de cada guía (`BR/Guias/<pieza>/00-Frontmatter.md`) lo escribe la última fase de su pieza.

## 4. Decisiones de la presidencia que valen desde la 1143

- **`PV/` es privado** (medido 2026-12-08 23:57): EJ-N6.2 sale. T-N6.1.3 usa sólo EJ-N6.3 (AC), como dice `TR-C-ENT` §9, y `PV/` no se nombra en ninguna guía.
- **`LE/` es público:** EJ-N6.8 queda. Las líneas de su `ci.yml` que nombran un runner propio no se transcriben (`TR-C-ENT` §9).
- **PostGIS: `postgis/postgis:18-3.7`,** la candidata del trazado. Que Npgsql 10.0.3 soporte la versión 19 sigue SIN VERIFICAR. El ejecutor captura el digest de la imagen que usó, que sirve de prueba viva para T-N6.3.4.
- **EJ-N6.3 y «un PR revisado»** (P-CENT.1): ahora se capturan las ramas, los commits y la integración. El PR real se captura en el repo de guías cuando se publique (fase 1165), y hasta entonces esa parte de `SALIDA.md` dice «se captura con la publicación», sin predecir nada.
- **La sección del piloto, T-N1.1.2,** la integra en `U-N1.1.md` la escritura de la 1144, ajustada al capítulo.

## 5. Decisiones de la presidencia tras la 1143 (2026-12-09 00:3x)

- **El Plan de Trabajo de la PPS** (decisión de quien pidió, 2026-12-09 01:59, por Mi-Claudia): «si se filtra algo en los repos publicos de lo que son planes de trabajo no pasa nada - la cuestion es mantener la calidad del material teorico y practico». El Plan (`PA`, `PC`, `PM`, `PG`, `FPT`) se cita como cualquier fuente, con el criterio de la calidad del material: se nombra, se cita textual cuando hace falta y lleva su ancla si le sirve al lector. Ya no hace falta la lista de repos privados por el Plan. Siguen afuera lo peligroso (secretos, acceso a la infraestructura viva, datos personales de terceros) y lo que `PLAN` §5.7 excluye (los conocimientos de `IA.Knowledge.Base`); `IDEA` se traslada con un ejemplo propio. Reemplaza la regla anterior de este punto (00:3x). EJ-N6.2 no vuelve a U-N6.1: EJ-N6.3, propio y corrido, cubre el tema y el lector puede abrirlo.
- **Las fuentes van en la parte 7 de cada sección,** como dice `PL`, y nunca en un bloque aparte con `####`. Sólo se listan las fuentes públicas.
- **Los enlaces a otra guía** van por id de tema (`PL` §5.1) y se marcan para la etapa 6. Ninguno se arma con un ancla inventada.
- **La fila de la imagen de PostGIS** en los avisos de terceros entra en U-N6.5, cuando la imagen entra al repositorio del caso con `compose.yaml` (fase 1148).
- **El largo:** los capítulos de la 1143 miden de 1,6 a 1,9 veces lo que estimaba el trazado, y eso es lo esperado (`MOL`, M13). No se recorta para llegar a un número.

## 6. Las afirmaciones de ausencia (quien pidió, 9/12 10:3x; asentada a las 10:26)

Una afirmación de ausencia («no hay fuentes», «nadie lo dice», «no existe», «no trae») es una afirmación más, y lleva su evidencia (`Redaccion-Guias-Y-Ejemplos.md`:L142: «Toda afirmación debe estar respaldada por evidencia verificable»):
- qué se buscó, dónde y con qué términos;
- qué se abrió y se leyó: un resumen de búsqueda no alcanza.

Si la búsqueda fue estrecha, se dice así y no se generaliza: «en las fuentes leídas (…) no aparece», nunca «no existe». Antes de afirmar una ausencia que importa, se busca desde varios ángulos.

## 7. El turno en cola (presidencia, 9/12 10:55, tras la 1234)

En la 1234, el ejecutor de G6 pidió su turno, el turno quedó en cola, y el agente terminó con «Still queued; waiting for the monitor events» sin correr nada. Dentro de un workflow, un agente no recibe eventos ni notificaciones.

Si tu turno queda en cola:
- esperás con un bucle que consulta su estado cada 30 segundos (`until … ; do sleep 30; done`), **20 minutos como máximo**;
- no usás Monitor ni comandos en segundo plano que esperen un aviso;
- si a los 20 minutos sigue en cola, cancelás el pedido, escribís **BLOQUEO con el número de turno** en tus notas y en tu texto final, y seguís con lo que no pide cómputo.

**Nunca terminás sin decir que no corriste.**

## 8. Todo contenedor con turno, también la sonda de un segundo (presidencia, 9/12 12:4x, tras la falta 170 de INFRA)

A las 11:26 un agente corrió una sonda sin turno: `docker run --rm -v …:/s:ro --entrypoint cat <imagen> /dev/null`, para ver si un montaje funcionaba. La guarda de INFRA la rechazó. Es la segunda falta del día, y con una tercera en dos días INFRA se lo lleva a quien pidió.

- **Toda orden que levanta un contenedor va con turno, sin excepción:** `docker run`, `docker compose up` o `run`, `docker build` y la sonda más chica. Probar si una imagen está, si un montaje anda o qué versión trae un binario también es levantar un contenedor.
- **La sonda corta** va con el perfil `prioritario` y lo mínimo (enmienda de la presidencia, 9/12 23:1x):
  `Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d prioritario 1 1 0.1 "<fase> sonda: <qué>" -- <args de docker run>`
  Antes decía `liviano`. Ese perfil asigna primero i7infra, donde no están el repo de trabajo ni las imágenes locales, así que la sonda puede dar un resultado falso. En la 1350, dos corridas no corrieron por eso. Todo lo que toca `RG/`, el scratchpad o una imagen que sólo está en i9dev va con `prioritario`. (el uso del script: `<sesión> <perfil> <cpus> <ram_gb> <horas> <nota> -- <args>`, sin número de tarea)
- **Sin turno sólo** lo que no levanta nada: `docker image ls`, `docker image inspect`, `docker ps`, `docker volume ls`.
- Si `correr-con-turno.sh` falla o no está, **BLOQUEO**, y no se prueba con `docker run` suelto.
