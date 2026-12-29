Método: ejecutor del capítulo (carta 019 §2.2), fase 1143
Fecha-hora: 2026-12-09
Quién: ejecutor de U-N6.3

# U-N6.3 · Ejecución

**Nada que correr.** Los cuatro ejemplos son existentes (E): no se corrió ningún contenedor ni se pidió turno. Revisiones con `git rev-parse HEAD`, en el clon local, el 2026-12-09.

| Ejemplo | Tema | Ruta | Revisión | Salida registrada |
| --- | --- | --- | --- | --- |
| EJ-N6.7 | T-N6.3.2 | `N5X/e3-clon-windows-en-linux/experimento.sh` | `LD@19fa5b9` | `N5X/salidas/E5-3-clon-windows-en-linux.txt` (24 líneas; commit `68902e4`, 2026-10-11) |
| EJ-N6.17 | T-N6.3.2 | `N5X/e6-imagen-dev-vs-ci/` (`experimento.sh`, `fuente/`, `global.json.ci`) | `LD@19fa5b9` | `N5X/salidas/E5-6-imagen-dev-vs-ci.txt` (8 líneas; `68902e4`) |
| EJ-N6.16 | T-N6.3.4 | `N5X/e2-etiqueta-vs-digest/experimento.sh` | `LD@19fa5b9` | `N5X/salidas/E5-2-etiqueta-vs-digest.txt` (32 líneas; `68902e4`) |
| EJ-N6.8 | T-N6.3.3, contraejemplo | `LE/.devcontainer/` (`devcontainer.json`, `Dockerfile`, `dev.sh`) | `LE@1f02f40` (`origin/main`) | No tiene ni la necesita: se cita como configuración, no se corre |

`LD@19fa5b9` es `HEAD` y `origin/main`. La carpeta `N5X/` está limpia; el árbol de LD tiene borrados ajenos en `Concepts/`, que no tocan estos ejemplos. En LE, el clon local está en `59399ba` y `origin/main` en `1f02f40`, pero `git diff HEAD origin/main -- .devcontainer` sale vacío: lo citado es igual en las dos (último cambio, `3e119b8`, 2026-09-13).

## Lo que la escritura tiene que saber

- **EJ-N6.8 no se corre.** Pide `--privileged` (`devcontainer.json:L6`), USB y `FROM mcr.microsoft.com/dotnet/sdk:10.0` (`Dockerfile:L9`), una etiqueta flotante y una imagen fuera del despacho. Si la sección quisiera mostrar una salida suya, sería un BLOQUEO, no una predicción. La lección del contraejemplo sale del texto de esos archivos.
- **Lo que no se transcribe de EJ-N6.8:** el comentario de `devcontainer.json:L3` y la cabecera del `Dockerfile` (L2) nombran otro proyecto propio, y `runArgs` trae un nombre de contenedor propio. Se citan por línea, sin copiarlos, o se resumen.
- **Las salidas son de 2026-10-11 y no se vuelven a correr.** EJ-N6.16 usa `sdk:8.0` y `8.0.425`, y EJ-N6.17 muestra SDK 10.0.400 y `10.0.100-rc.2`. Son las versiones de aquella corrida, no las de la casa (`sdk:10.0.403`): la sección lo aclara y no las «actualiza» sin una corrida nueva.
- **Prueba viva para T-N6.3.4:** el digest de `postgis/postgis:18-3.7` lo captura el ejecutor de U-N6.2 en `RG/Ejemplos/Complementos/Entorno/EJ-N6.6/SALIDA.md`. Si se cita, se cita de esa salida.
- **T-N6.3.1** no tiene ejemplo propio: remite a EJ-N6.4 (`N5X/e1-que-fija-el-contenedor/`, `salidas/E5-1-…txt`), de U-N6.2.
- La visibilidad de LD y LE se toma de `VIS`. Por la carta §4, LE es público.
