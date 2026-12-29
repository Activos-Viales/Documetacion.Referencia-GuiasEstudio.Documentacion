# Borrador del despacho de la fase 1156 (anexo de la carta 019) — 4a, el caso: ID-1 de I0 a I2, PdC-4 y PdC-2

- **Pieza:** la integración del caso (etapa 4, `PLAN` §6.1), no capítulos. **No tiene `TR`:** hacen de trazado `ART` §7, `NI` §4.2 y §6 y `PLAN` §5.4 a §5.6.
- **Carpetas:** `RG/Integracion/ID-1-Compromiso-Desde-Cero/` (existe: EJ-N6.11 de la 1148, sin `SALIDA.md` todavía) y `RG/Integracion/Pruebas-De-Concepto/PdC-4-…/` y `PdC-2-…/` (nuevas). Notas en `BR/Integracion/ID-1/Notas/` (nueva).
- **El caso dado:** `CDE` 0.2.0 (HC-1 a HC-4 cierran I2) y `MR` §5 y §6, por id.
- **Lo escrito que la fase usa** (`ls`, 9/12 10:3x): guía 1 completa en `BR/Guias/01-Arquitectura-NET-Clean/` (U-N1.0 a U-N4.10 y H-1); Entorno U-N6.1 a U-N6.4 (U-N6.5, de la 1148, en curso). Las guías 2 y 3 todavía no tienen archivos: llegan con la 1149 y la 1151, de las que esta fase depende (1156 ← 1151 ← 1149, 1150).
- **El código, sin copiarlo** (carta 030 §2): la cadena EJ-N1.11 → … → EJ-N3.16 (`CAD/Cadena.panel-y-validaciones.md`, `Cadena.revision-3.md`), la subcadena EJ-N3.9 → EJ-N3.11 → EJ-N4.12, EJ-N1.14, EJ-N3.14, EJ-N4.20 (ABM sobre la API) y EJ-N6.10 y EJ-N6.11.

## Orden de la fase (lo hace cumplir el workflow)

1. **V-COO resuelve la deuda D8** (`ART` §7, «Dueño de los dos puntos»), sin cómputo, con ancla en el Plan: (a) el terminado de I1 pide los puntos 4 y 5 de `PA:L239` y sus unidades están en I4 (el esqueleto lleva «primer registro de fecha y autor», `PC:L277`); (b) I2 lleva U-N4.1 a U-N4.3 y el hito dice «sin pantalla» (`PC:L386`). Escribe `Notas/ID-1.D8.md` (≤ 3.000), con lo que cambia en `ART` para la errata 2.1.3. **Decide además qué código es cada etiqueta** (punto 1 de «Para la presidencia»). Nadie construye antes.
2. **I0** (E7, sin código): escritor del caso. ID-1 no construye: enlaza `CDE` (historias, diccionario v1, catálogo, matriz), EJ-N1.15 (ADR de capas) y los artefactos de la guía 3 (EJ-N7.6, 7.8, 7.10, de la 1151) y de N9 (EJ-N9.1 y 9.2, de la 1150), por id. Sin constructor.
3. **I1** (esqueleto, entidad de ejemplo, ingreso, secretos fuera, PostGIS en contenedor): constructor con cómputo, después escritor.
4. **PdC-4 y PdC-2**, en paralelo, cuando terminó el constructor de I1.
5. **I2** (porción A, el tramo con superficie, HC-1 a HC-4): constructor, después escritor.
6. Revisor y aplicador, sobre todo lo anterior.

Si el ejemplo del que se parte no está o no compila, BLOQUEO, sin rehacerlo.

## Roles (desde `ART` §7, `NI` y `PLAN` §6.2: V-COO, V-NET, V-QA, V-OPS, V-NOV)

- **Constructor del incremento** (cómputo; V-NET y V-OPS). Deja el estado de ID-1 en el incremento según lo que fijó V-COO: la solución de ID-1 (`PLAN` §5.5, «una solución por aplicación») y su `compose.yaml`, por ruta relativa a la cadena. Corre build y pruebas con el SDK, levanta el compose, corre `pruebas/probar.sh` y captura `SALIDA.md` por incremento. Notas: `Notas/ID-1.I<n>.ejecucion.md` (≤ 3.000).
- **Escritor del caso** (V-COO, V-NOV). Escribe en `RG/Integracion/ID-1-…/README.md` la sección de cada incremento: qué demuestra, qué unidades junta (con ids), el terminado de `NI` §4.2 punto por punto contra la `SALIDA.md`, y la etiqueta que lo marca. Sin teoría: remite al tema (`PLAN` §5.5). No toca `CDE` ni `MR`: los cambios van a sus notas.
- **Constructor de PdC** (cómputo; V-QA). Uno por PdC; abajo.
- **Revisor** (V-QA y V-NOV) y **aplicador**: carta 019 §2.4 y §2.5.

## PdC-4 · Dirección de dependencias (K-I.2; `NI` §6)

Sobre ID-1 en I1. Corre las pruebas de referencias de las capas (las de EJ-N1.11: Domain, Application, Infrastructure) **y suma la del Panel** (Panel → Contracts, K-I.1), que hoy no existe. Verde, y después **una referencia prohibida en rojo**, en una copia en `/tmp` del contenedor, nunca en `RG/`: «una prueba que nunca se vio fallar» es la que la pasaría sin validar. EJ-N1.8 y EJ-N5.14 (Er, `LE@1f02f40`) se citan, no se corren.

## PdC-2 · El panel pasa por la API (K-I.1)

La pasaría «un panel que muestra "sin permiso" pero llama a `Application` en proceso». Dos tramos:
- **I1:** el panel de ID-1 no referencia Application, Infrastructure ni Domain (lo prueba PdC-4), y con la API detenida el panel falla al leer: la llamada pasa por loopback.
- **El 403:** la misma operación por el panel y por la API, con una cuenta de nivel 1, sobre EJ-N4.12 y EJ-N3.11 por ruta relativa (la identidad de ID-1 llega en la 1157, I4).

## Imágenes, compose y turno

- Imágenes: `mcr.microsoft.com/dotnet/sdk:10.0.403`, `mcr.microsoft.com/dotnet/aspnet:10.0.14`, `postgis/postgis:18-3.7` (volumen en `/var/lib/postgresql`, nunca en `…/data`). Si la captura del panel pide navegador, `mcr.microsoft.com/playwright:v1.62.1-noble`. No se trae ninguna otra; si falta, BLOQUEO.
- Paquetes: los de `RG/Directory.Packages.props`; si falta uno, la estable vigente con su fecha, a la raíz.
- **Compose con un solo turno por corrida:**
  1. `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '60 minutes','1156 ID-1 I<n>')`, con `Infra/Infra/herramientas/infra-db/infra-db.sh`;
  2. `docker compose -p guias-id1 --env-file <archivo fuera del repo> up -d --build`, `pruebas/probar.sh` y la captura;
  3. `docker compose -p guias-id1 down -v` (el volumen `guias-id1_datos` se recrea con `db/`; la 1157 levanta el suyo, `guias-id1-4b`);
  4. `infra.cerrar_turno(<id>)`.
- `docker build` y `docker run` sueltos (pruebas, PdC-4) con `Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d prioritario 2 4 <h> "1156 …" -- …`, con `--rm`, `--user $(id -u):$(id -g)` y `-e HOME=/tmp`. Total ~2 CPU-h.
- Nombres con `guias-`; nunca un contenedor ajeno. Puertos por variable (`API_PUERTO`, `PANEL_PUERTO`), no en el compose.
- Claves generadas en la corrida, fuera del repo; tapadas en `SALIDA.md`.
- **Al terminar no queda nada encendido:** cada ejecutor corre `docker ps --filter name=guias-` y frena lo suyo; su nota lo dice en una línea.

## Reglas que valen

- **La regla del largo:** las 13 líneas de la carta 026 §3, enteras. Cada pregunta guía lleva su pista (línea 10) y cada paso que se manda reproducir, su orden (línea 11).
- En `RG/` no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/D8, `PC:L…`): en `SALIDA.md` la orden va como la correría el lector y el turno va en las notas. Fuentes privadas: nunca (`PLAN` §5.7); antes de citar un repo, `VIS`.
- Sin commit ni push (carta 019, regla 6). Ninguna PdC se presenta como ejecutada sin su `SALIDA.md`.
- **Decisiones de quien pidió:** P-1 aprobada, no toca la fase. P-2 (QGIS) no toca: es I6 (1159). P-3: sin Testcontainers en esta fase. P-4: sin IA. P-6 y P-7 no tocan. **P-5:** con o sin respuesta (el umbral sale de la 1162), G4 sigue como lectura crítica con el umbral PROPUESTA (PP-2): no aprueba ni rechaza.

## Cotejo (contra `NI` §3.2 por incremento y §6, ajustado por `ART` 2.1.x; no hay `TR`)

- **I0:** `CDE`; EJ-N1.15 (AC, hecho); EJ-N7.6, 7.8, 7.10 (AC, 1151); EJ-N9.1 y 9.2 (AC, 1150); EJ-N6.1 (E). EJ-N6.2 sale (`PV/` privado, carta 019 §4).
- **I1:** EJ-N1.11 y EJ-N1.14 (cadena); EJ-N3.9 y EJ-N3.14 (subcadena); EJ-N6.3 y EJ-N6.6 (1143); EJ-N1.8 y EJ-N5.14 (Er, se citan); PdC-4 y PdC-2 (AC, esta fase).
- **I2:** EJ-N1.12, 1.13, 2.7, 2.14, 3.3, 3.16 (cadena); EJ-N2.8, 2.13, 4.10 y 4.20 (guía 1); EJ-N5.7 (guía 2, 1149).
- **Deja para otra fase:** I3 a I5, PdC-3 y PdC-1 (1157); `Comparacion.md` (1158); ID-3 (1159); `B-Tradicional/` es de ID-2 y enlaza las etiquetas.

## Decisiones de la presidencia (9/12 11:0x), que rigen sobre lo de arriba

1. **I1 es EJ-N1.11** (el esqueleto, que ya lleva la superficie), con el ingreso declarado como la diferencia que llega en I2: es la opción (a). V-COO lo asienta en `Notas/ID-1.D8.md` junto con la deuda D8.
2. **Los Dockerfile de EJ-N6.10 suman `ARG PREFIJO`,** con valor por defecto `EJ-N3.16`. Es una excepción a la regla 2: sólo esas líneas, en la carpeta de la 1148. **Las etiquetas de imagen de ID-1 van por variable** (`tramos-api:${ETIQUETA_ID1:-0.1.0}` y lo mismo con el panel), con una etiqueta por incremento (`i1`, `i2`). La 1154 usa las suyas (`guias-g6-*`), así que no se pisan.
3. **Las etiquetas de git** (`id1-i1` e `id1-i2`) las hace el etiquetador, sin partir la fase. Es la misma excepción del despacho de la 1157:
**El etiquetador** (excepción a la carta 019, regla 6, para que el workflow no espere a la presidencia entre incrementos): un agente con esta única tarea, después de cada incremento, hace en la rama local `construccion/escritura` de `RG/`, **sin push**:
`git -C <RG> add -- Integracion/ID-1-Compromiso-Desde-Cero && git -C <RG> -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "ID-1, incremento I<n>: <qué demuestra>" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git -C <RG> tag id1-i<n>`.
Antes, `git -C <RG> status --short` tiene que mostrar sólo esa carpeta; si muestra otra cosa, BLOQUEO, sin commit. Nada más: ni push, ni reset, ni cambio de rama.
4. **El cierre de la 1148** lo controla `puede_lanzar`. ID-1 parte del commit con que la presidencia la cierre.
5. **El tasado baja a 885:** I0 no tiene constructor.
6. **Se confirma la ruta `BR/Integracion/ID-1/Notas/`** para las notas.

**Hash de cierre de la 1148** (presidencia, 9/12 11:09): `95c5fdd`. ID-1 parte de ese commit.

## Decisión de la presidencia (9/12 12:4x), que rige sobre lo de arriba

**El etiquetador, con otras fases en paralelo.** Después de `git add -- <carpeta>`, el control es `git diff --cached --name-only`, y tiene que traer sólo rutas de esa carpeta. `add`, `commit` y `tag` corren juntos bajo `flock` sobre `RG/.git/guias-commit.lock`. Esa misma traba la usan la 1157, la 1158 y la presidencia.
