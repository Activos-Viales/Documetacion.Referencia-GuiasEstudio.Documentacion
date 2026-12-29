Método: constructor de PdC (despacho 1157, rol 3; V-OPS), fase 1157
Fecha-hora: 2026-12-09T21:22-03:00
Quién: constructor de I5 y PdC-1

# PdC-1 · Desde cero · ejecución

**Estado: BLOQUEO, no se corrió.** No hay `SALIDA.md`, así que PdC-1 no va como ejecutada. El motivo es el mismo que en `ID-1.I5.ejecucion.md`: el motor de contenedores no crea ni borra contenedores desde las 20:53. Además, I5 no corrió desde cero, y PdC-1 lo necesita.

**Lo construido:** `RG/Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/pruebas/desde-cero.sh`. Sólo se probó su sintaxis (`bash -n`). Forma de la 1156 (`pruebas/`), sin `compose.yaml` propio: usa el de ID-1 del clon.
- **Paso 0, precondiciones.** El guion se detiene si ya existen el directorio, el volumen `guias-id1-cero_*` o la imagen `tramos-*:<ETIQUETA_ID1>`. Por eso la etiqueta tiene que ser nueva (`i5-cero`).
- **Pasos 1 y 2.** `git clone --branch <ref>`, con `status --short --ignored` vacío y el árbol de ID-1. Después, `build --no-cache`, y cada imagen tiene que haberse creado después del inicio.
- **Paso 3.** `up -d --wait` y la fecha de creación de los volúmenes.
- **Pasos 4 a 6, las tres cláusulas de HC-9.** (4) SQL con `tramos_app`: las migraciones, el catálogo, los recuentos y las rutas de la zona 1. (5) `probar.sh`. (6) `run --rm integracion`: Base, CuentaDeLaApp y DesdeCero.
- **Paso 7, la falla provocada** (qué la pasaría: «un compose con imagen o volumen ya cargados», `MR` §6). `down` sin `-v`, `up` otra vez, y DesdeCero sobre el volumen cargado tiene que dar rojo: `RN99989000` ya existe y el alta da 422. Es una predicción, SIN VERIFICAR.
- **Paso 8.** `down -v`, `docker image rm` de las dos imágenes, y `ps` y `volume ls` vacíos.

**Cómo correrla cuando haya cómputo** (un turno prioritario 2/4 de 60 min, `-p guias-id1-cero` fijo en el guion, API en 8280 y panel en 8281):
- después del etiquetador: `bash pruebas/desde-cero.sh <RG> id1-i5 <dir nuevo> <vars> -f <override con límites y etiquetas infra.*>`. Al servicio `integracion` le llegan límites y etiquetas por `INTEGRACION_EXTRA="-f <override-integracion>"`;
- antes del etiquetador: dejé `scratchpad/i5/staging`, una copia de la rama con I5 en un commit de prueba (`9725f56`, padre `13ee442`), con árbol de ID-1 `8752ced35124de8948ac63307714957f358f8029`. Si se corre desde ahí, `git rev-parse id1-i5:Integracion/ID-1-Compromiso-Desde-Cero` tiene que dar ese mismo árbol. Si la carpeta cambia: `scratchpad/i5/preparar-staging.sh`.
- `scratchpad/i5/viales-cero.env` ya tiene las claves al azar y `ETIQUETA_ID1=i5-cero`.

**Para quien escribe (rol 4):** el límite de la decisión 4 es «otra computadora» = un clon limpio en el mismo equipo, con otro nombre de proyecto, `--no-cache` y sin volumen ni imagen previos. Las imágenes base (`sdk`, `aspnet` y `postgis`) ya están en el equipo y no se bajan: eso tampoco lo prueba. La prueba en otra máquina queda para el ensayo de E4 entre pares. El `README.md` de PdC-1 no se escribe como ejecutada.

**Encendido:** no levantó nada propio.
