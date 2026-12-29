# Pub-DOC: armado de la publicación del .Documentacion (14/12/2026)

**Estado: commit local, sin push.** Clon `Documetacion.Referencia-GuiasEstudio.Documentacion.publicacion`, rama `publicacion/2026-12-14`, commit **`7e34ef9a7859b696d9ac61691ba7458f0e8011df`** sobre origin/main.

## Remoto
- `.Documentacion`: **público** (`private: false`); main `561089162b4ad01fc15cb2652b423134dfdb7be0`.
- `.Private`: privado (`true`).

## Respaldo (paso 0)
- `sincronizar.sh`: main `0fc0de6`; 0 diferencias entre la carpeta viva y el `.Private` en lo copiado (el README propio del respaldo está excluido a propósito).
- Los 10 archivos que salen del main público se copiaron con `git show origin/main:<ruta>` a `.Private/Historico-Publico/`.
- Se agregó `--exclude=/Historico-Publico/` al rsync de `sincronizar.sh`: sin él, el `--delete` borraba la carpeta en la segunda corrida.
- Segunda corrida: main `c0b3d89`, privado, 10 archivos en Historico-Publico.

## Árbol: 11 archivos, 70.737 B (0,07 MB), 0 imágenes
| Carpeta | Cambio | Archivos | Bytes |
|---|---|---|---|
| `PROMPTs/` | agregados (temarios) | 4 | 60.550 |
| `PROMPTs/` | movidos a `INPUTs/TMP/` | 3 | 678 |
| `PROMPTs/` | salen | 7 | 22.872 |
| raíz | cambia el README | 1 | 1.070 |

- Dejan de publicarse 10 rutas: 5 de `PROMPTs/Crear-Temario/` y 5 de `PROMPTs/Crear-Temario-Guias-Ejemplos/`. De ellas, 3 reaparecen en `INPUTs/TMP/`. Todas siguen en la historia pública.
- `.gitignore` y `PROMPTs/Indexado/` (2) no cambian: van en la versión de origin/main. La versión local de Indexado no se subió.

## Barrido
1. `control-rg.py`, corrido en el clon con el índice sin preparar para que lea los archivos nuevos enteros:
   - **[bitácora] `Temario-Stack-Dot-NET.md:328`**: el tema «Manejo de prompts» coincide con el patrón de la palabra PROMPTs. Es casi seguro un falso positivo, pero no es una coordenada de SVG ni un número de versión. **Se sacó el archivo** y no se editó. Por eso quedan 11 archivos y no 12. Si se acepta ese texto, se puede reponer.
   - **[repositorio u organización privada] y [bitácora] en `README.md`**: era el README nuevo, escrito en este paso, que nombraba el repo en el título y daba rutas con PROMPTs. Se reescribió.
   - Reintento: **0 avisos** sobre 8 archivos.
2. `V3_secretos.py --raiz` sobre el índice exportado: **VERDE**, 11 archivos y 0 hallazgos.
3. Imágenes: 0 en el árbol. No hay cita que comprobar.

## Pendiente
- Push y PR con conformación automática, comprobando la visibilidad antes del push.
