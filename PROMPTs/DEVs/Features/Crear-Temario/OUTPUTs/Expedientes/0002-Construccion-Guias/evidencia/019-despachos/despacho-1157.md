# Borrador del despacho de la fase 1157 (anexo de la carta 019) — 4b, ID-1 de I3 a I5, PdC-3 y PdC-1

- Pieza: la integración ID-1, `RG/Integracion/ID-1-Compromiso-Desde-Cero/`. No tiene trazado propio: rigen `ART` §7 (incrementos I3 a I5, PdC), `NI` §4.2 (terminado de cada incremento) y §6 (PdC), `MR` §6, `PLAN` §5.4 a §5.6 y, para el compose, `TR-ENT` §3 (U-N6.5, EJ-N6.11: «etiqueta I4; desde cero, etiqueta I5») y §8 (parte 2). Integración, no capítulos: no se escribe ni se edita ningún `U-….md`.
- Lo que ya está y esta fase usa (`ls` al lanzar):
  - de la 1156 (I0 a I2, PdC-4 y PdC-2): la solución de ID-1 (una por aplicación, `PLAN` §5.5), sus etiquetas I1 e I2 y `Integracion/Pruebas-De-Concepto/`. **La 1157 sigue la forma que dejó la 1156** (cómo compone la cadena, nombre de etiqueta y de carpeta de PdC); si no está o no compila, BLOQUEO;
  - de la 1148: EJ-N6.11 (`compose.yaml` con `db`, `api` y `panel`, `INSTALACION.md`, `pruebas/`) y EJ-N6.10 (`Ejemplos/Complementos/Entorno/EJ-N6.10/`). Se reusa, no se reescribe: I4 e I5 suman a la carpeta (línea de estado del `README.md`);
  - de la guía 1 (`RG/Ejemplos/01-Clean/`): EJ-N2.9, EJ-N2.14, EJ-N4.11 (bacheo); EJ-N3.9 → EJ-N3.11 → EJ-N3.15, EJ-N3.14 y EJ-N4.12 (identidad, decisión de la cookie de la 1214); EJ-N2.11; EJ-N2.I; EJ-N4.14; EJ-N6.12;
  - de la 1149 (todavía no existen): EJ-N5.8 (`Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/`), EJ-N5.9, EJ-N5.10 y U-N5.3 a U-N5.7; de la 1151: U-N7.3 y EJ-N7.6.
- **Reuso sin copia** (carta 030; `PLAN` §5.5 y §5.6): ID-1 crece en su propia solución; cada cambio porta lo que demuestra un puntual y lo cita por id en el `README.md`. No se copian carpetas de `Ejemplos/` ni se tocan.
- El caso: `BR/01-Marco-De-Referencia/Caso-De-Estudio.md` (CDE 0.2.0), por id: HC-5 y HC-6 (I3), HC-7 y HC-8 (I4), HC-9 (I5).

## Roles (desde `ART` §3.3 y §7, `NI` y `PLAN` §6, mesa del caso con V-COO)

1. **Constructor de I3 (cómputo; V-NET).** Porción B, el bacheo (E2): alta, consulta y modificación (HC-5, HC-6) sobre el tramo de I2, con el catálogo (U-N2.4, EJ-N2.9), las reglas de EJ-N2.14, el endpoint y el panel de EJ-N4.11 (U-N4.3). Terminado: puntos 1 a 4, rechazo de inválidos según el diccionario (422, carta 021 §2.2).
2. **Constructor de I4 y PdC-3 (cómputo; V-NET y V-QA).** Niveles 1 y 2 en el servidor (U-N3.3 401/403 → U-N3.4 → U-N3.6; U-N4.5), autor desde la identidad en tramo **y bacheo** (HC-8; EJ-N3.15 sólo cubre el tramo), la matriz nivel × operación 200 y 403 (U-N5.3), y el orden U-N6.4 → U-N6.5 → U-N5.4: las imágenes de `api` y `panel` salen de la solución de ID-1, el anillo de claves compartido va en un volumen del compose, y la suite con base usa la cuenta de la app (EJ-N5.8).
   - **PdC-3** (`NI` §6): la pasaría «una prueba de columna no vacía». Se combina con el cuerpo con autor falso (EJ-N3.15), en tramo y en bacheo, más el 403 del nivel 1. La prueba se ve en rojo una vez (un endpoint que toma el autor del cuerpo) y en verde después. La pata de QGIS (EJ-N9.4) es de I6: queda A CONSTRUIR.
3. **Constructor de I5 y PdC-1 (cómputo; V-OPS).** El cierre desde cero (E4, `PA:L205`, `L209`): U-N6.5 desde cero, U-N2.2 a U-N2.4 vía EJ-N2.I (esquema por migraciones y semilla), U-N5.6 (matriz criterio → caso, EJ-N5.9), U-N4.7 → U-N5.7 (EJ-N4.14, EJ-N5.10 y la prueba de arquitectura). H-1 y H-2 se enlazan como fichas, A CONSTRUIR.
   - **PdC-1**: la pasaría «un compose con imagen o volumen ya cargados» (`MR` §6). Se corre desde un clon limpio de la rama local en un directorio nuevo, con otro nombre de proyecto, `docker compose build --no-cache`, sin volumen previo (`docker volume ls` antes, en `SALIDA.md`) y con las tres cláusulas de HC-9. «Otra computadora» se demuestra como contenedor limpio en el mismo host, y el `README.md` lo dice como límite (ver «Para la presidencia»).
4. **Quien escribe la parte del caso (V-COO, sin cómputo).** En ID-1: `README.md` (I3 a I5, qué demuestra cada etiqueta, la tabla historia → prueba), `INSTALACION.md` (cuentas de prueba de I4, pasos desde cero de I5) y `SALIDA.md`. En `Pruebas-De-Concepto/`: el `README.md` de PdC-3 y PdC-1, con qué las pasaría sin validar. A las notas, la lista de capítulos que tienen que enlazar cada etiqueta, para la 1163. No edita capítulos.
5. **Revisión (V-COO, V-QA, V-NOV).** Contra `NI` §4.2 (terminado de I3 a I5), `PA:L205-L209`, las `SALIDA.md` y G2 (SDK fijo, salida capturada). G4 es lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza.

**Orden que hace cumplir el workflow:** I3 → I4 y PdC-3 → I5 y PdC-1 → escritura → revisión → aplicador. Entre un incremento y el siguiente, la presidencia hace el commit y la etiqueta en la rama local de `RG/` (carta 019, regla 6). Si el incremento anterior no compila, BLOQUEO y no se rehace.

## Imágenes, cómputo y cierre

- Imágenes: `mcr.microsoft.com/dotnet/sdk:10.0.403`, `mcr.microsoft.com/dotnet/aspnet:10.0.14` y `postgis/postgis:18-3.7` (volumen en `/var/lib/postgresql`, nunca en `…/data`). No se trae ninguna otra. Paquetes: los de `RG/Directory.Packages.props`; si falta uno, la versión estable vigente de nuget.org con su fecha, a la raíz.
- Cada compose, con un solo turno: `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '60 minutes','1157 <I3|I4|I5> compose')`, `docker compose -p guias-id1-4b up -d`, las pruebas y la captura, `docker compose -p guias-id1-4b down -v` e `infra.cerrar_turno(<id>)`. PdC-1 usa `-p guias-id1-cero`. Puertos por variable: `API_PUERTO=8280` y `PANEL_PUERTO=8281`. Los `docker build` y `docker run` sueltos, con `Gestion/herramientas/infra-db/correr-con-turno.sh`. Nombres con `guias-`; nunca un contenedor ajeno. ~2 CPU-h en total.
- **Al terminar no queda nada encendido.** Cada ejecutor corre `docker ps --filter name=guias-` y `docker volume ls --filter name=guias-id1-` antes de su texto final, y frena y borra lo suyo. Una línea en su nota.

## Reglas de texto

- **La regla del largo:** las 13 líneas de la carta 026 §3, que se leen enteras. Cada pregunta guía lleva su pista, y cada paso que se manda reproducir, su orden.
- En `RG/` no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-): en `SALIDA.md`, la orden como la correría el lector, y el turno en las notas. Ningún secreto: claves generadas en la corrida, en un `.env` fuera del clon. Datos ILUSTRATIVOS. Ninguna PdC va como ejecutada sin su `SALIDA.md`. Ni fuentes privadas ni hosts (carta 019, regla 5).

## Decisiones de quien pidió (10:2x)

- P-1 aprobada: no toca ID-1 (la IA está fuera del compromiso, `ART` §7). P-4: no se usan claves. P-6: no toca la pieza.
- P-2 y P-3, con o sin respuesta, nada cambia: la pata QGIS de PdC-3 es de I6, y ID-1 prueba contra el `db` del compose, sin Testcontainers.
- P-5: G4 con el umbral PROPUESTA con o sin respuesta: el umbral lo fija la 1162. P-7: si suma una fuente para la API, va a la 1163.

## Cotejo (borrador, para la presidencia)

- I3: EJ-N2.9 y EJ-N2.14 (portados), EJ-N4.11 (portado), U-N7.3 (historias de la 1151, enlazadas); etiqueta I3.
- I4: EJ-N3.9, 3.11, 3.15, 3.14 y EJ-N4.12 (portados), EJ-N2.11, EJ-N5.8 (de la 1149), EJ-N6.10 y EJ-N6.11 (sumados en la carpeta); PdC-3 (AC, esta fase); etiqueta I4.
- I5: EJ-N6.11 desde cero, EJ-N2.I, EJ-N5.9, EJ-N4.14 y EJ-N5.10 (de la 1149), EJ-N5.14 (Er, citado), EJ-N6.12 (citado); H-1 y H-2 A CONSTRUIR; PdC-1 (AC, esta fase); etiqueta I5.
- Lo que deja: la pata QGIS de PdC-3 (I6); los enlaces de los capítulos a las etiquetas (1163); ID-2C y PdC-6 (1158); ID-3 y PdC-5 (1159).

## Decisiones de la presidencia (9/12 11:5x), que rigen sobre lo de arriba

1. **No hay choque con la 1159:** la base ya tiene 1159 ← 1157, así que van una después de la otra. Además, las etiquetas de imagen de ID-1 van por variable (`ETIQUETA_ID1`, despacho de la 1156): aquí son `i3`, `i4` e `i5`.
2. **Las dependencias:** la presidencia suma a la base 1157 ← 1149 y 1157 ← 1151, directas.
3. **Las etiquetas de git** se llaman `id1-i3`, `id1-i4` e `id1-i5`. Las hace el etiquetador, con el orden I3 → etiqueta → I4 y PdC-3 → etiqueta → I5 y PdC-1 → etiqueta.
**El etiquetador** (excepción a la carta 019, regla 6, para que el workflow no espere a la presidencia entre incrementos): un agente con esta única tarea, después de cada incremento, hace en la rama local `construccion/escritura` de `RG/`, **sin push**:
`git -C <RG> add -- Integracion/ID-1-Compromiso-Desde-Cero && git -C <RG> -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "ID-1, incremento I<n>: <qué demuestra>" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git -C <RG> tag id1-i<n>`.
Antes, `git -C <RG> status --short` tiene que mostrar sólo esa carpeta; si muestra otra cosa, BLOQUEO, sin commit. Nada más: ni push, ni reset, ni cambio de rama.
4. **«Otra computadora»:** un contenedor limpio en el mismo host, con un clon limpio de la rama, otro nombre de proyecto, `--no-cache` y sin volumen previo, declarado en el `README.md` como límite. La prueba en otra máquina queda para el ensayo de E4 entre pares (`TR-ENT` §3).
5. **«Sin copiarlos»:** la misma forma que la 1156. La solución de ID-1 compone los puntuales por ruta relativa, como EJ-N6.10, y los cita por id.
6. No se trae ninguna imagen.

## Decisión de la presidencia (9/12 12:4x), que rige sobre lo de arriba

**El etiquetador, con la 1158 en paralelo.** El control `git status --short` pasa a ser `git diff --cached --name-only` después de `git add -- <carpeta>`, y tiene que traer sólo rutas de esa carpeta. Además, `add`, `commit` y `tag` corren juntos bajo `flock` sobre `RG/.git/guias-commit.lock`. Esa misma traba la usan la 1158 y la presidencia.

## Decisión de la presidencia (9/12 16:5x), al cerrar la 1156

**I4 lleva también el ingreso.** La 1156 dejó I2 en EJ-N4.20 (HC-1 a HC-4, sin ingreso), y el ingreso pasa a I4 (`BR/Integracion/ID-1/Notas/ID-1.D8.md` y `Pendientes-Presidencia-ID.md`, decisión 1).
- **El constructor de I4** suma la sesión del panel y la de la API, con la cookie, como en la cadena EJ-N3.9 → EJ-N3.11 → EJ-N4.12, por ruta relativa y sin copiar.
- **I3 parte de `id1-i2`,** que construye con sus propios Dockerfile en `imagenes/`.
- **`id1-i1` apunta a `fd95a76`.** No se toca.
