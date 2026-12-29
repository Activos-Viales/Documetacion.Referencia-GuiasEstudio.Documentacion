# U-N7.1: notas del ejecutor (fase 1151, 2026-12-09 14:3x)

No hay nada que correr. Los ejemplos del capítulo son existentes (E) y no se vuelven a correr. No se pidió turno ni se levantó ningún contenedor.

## Los E de la guía 3 (despacho: los registra U-N7.1)

`LD/` = `LAB/Lab-Documentos/Lab-Documentos/`, `hdcm-dev/Lab-Documentos` (público, `VIS`). HEAD `19fa5b9` (`git rev-parse`), rama `main...origin/main`. El último commit de cada archivo es `82b2fe1` (2026-09-28 07:28 -0300). Ninguno de los cuatro tiene cambios locales (`git status --porcelain` vacío). El árbol tiene borrados sin asentar en `Concepts/Framework-Concept/`, que no tocan a la guía.

| Ejemplo | Secciones | Ruta | Blob (`git rev-parse HEAD:<ruta>`) | Anclas |
| --- | --- | --- | --- | --- |
| EJ-N7.2 | T-N7.2.2, U-N7.5 | `SGD/Estudio-Guide.md` | `8209773` | L148, L257, L363 (el archivo tiene 594 líneas) |
| EJ-N7.3 | T-N7.3.3 | `SGD/Caso-De-Estudio-1-Guide.md` | `7d7331a` | L39-L41, L85-L92 (139 líneas) |
| EJ-N7.4 | T-N7.1.3 | `SGD/ Metodologias-Agiles-Jira-Guide.md` (el nombre empieza con un espacio) | `34f2062` | L240-L252 (2.836 líneas) |
| EJ-N7.11 | T-N7.1.2, U-N7.6 | `SGD/2020-Scrum-Guide-US.pdf` | `d13496f` | No se abrió el PDF: que coincida con `SG` sigue SIN VERIFICAR (TR §9.1) |
| EJ-N7.1 | T-N7.1.3, T-N7.6.1 a T-N7.6.3 | `CT/INPUTs/mapa-simple.bmp`, sin versionar (`git ls-files` no lo encuentra; sha256 `2a7586a5…ceca61`) | no aplica | Se cita desde `RG/02-Mapa-Conceptual/mapa-simple.png` |

## mapa-simple.png (decisión 10)

- Origen: `CT/INPUTs/mapa-simple.bmp`, BMP RGB de 2732 × 3068 y 25.145.382 bytes. Se leyó y no se tocó.
- Destino: `RG/02-Mapa-Conceptual/mapa-simple.png`. El archivo **ya estaba** cuando llegué: lo escribieron a las 14:29:53, 44 s antes de mi medición, y no hay nota que diga quién. No lo sobrescribí. Lo verifiqué con PIL 11.1.0 del host (`python3 -I`): PNG RGB de 2732 × 3068, 378.996 bytes, sin metadatos (`info` vacío), sha256 `576bb461…dc391`.
  `ImageChops.difference(bmp, png).getbbox()` devolvió `None`, o sea que es **idéntico píxel a píxel** al BMP. Control: una reconversión propia en el scratchpad (`save(..., optimize=True)`, 370.804 bytes) también salió idéntica. Sólo cambian los bytes de la compresión.
- En `RG/` (rama `construccion/escritura`, `2f1b6a1`), `02-Mapa-Conceptual/` está sin seguimiento (`??`) y no lo ignora `.gitignore` (`git check-ignore`, código 1). El commit es de la presidencia, sin push. La 1160 completa la carpeta.

## Cierre

`docker ps --filter name=guias-` no devuelve nada. No queda nada mío que frenar.
