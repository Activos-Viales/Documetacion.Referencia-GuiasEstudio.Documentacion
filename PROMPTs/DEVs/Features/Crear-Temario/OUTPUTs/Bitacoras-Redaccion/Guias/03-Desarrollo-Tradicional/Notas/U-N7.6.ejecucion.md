# U-N7.6 — notas del ejecutor (fase 1151, 2026-12-09)

**El capítulo no tiene nada que correr.** Sus ejemplos son dos existentes (E), y el despacho de la 1151 («Quién construye qué») no le asigna a U-N7.6 ningún AC: no se construyó nada, no se pidió turno y no se levantó ningún contenedor.

| Ejemplo | Estado | Secciones | Ruta y revisión |
| --- | --- | --- | --- |
| EJ-N7.1 | E (con la corrección de K9) | T-N7.6.1 a T-N7.6.3 | `CT/INPUTs/mapa-simple.bmp` (no versionado: `git log` sobre el archivo no devuelve nada). Se cita desde `RG/02-Mapa-Conceptual/mapa-simple.png`, que deja el ejecutor de U-N7.1 (decisión 10) y completa la 1160 |
| EJ-N7.11 | E | las seis | `LD/Guides/Metodologia-Agiles/Scrum-Guide/2020-Scrum-Guide-US.pdf`; `LD/` HEAD `19fa5b9`, último commit del archivo `82b2fe1` (2026-09-28). Que coincida con `SG` sigue SIN VERIFICAR (TR §3.1) |

Medido con `git rev-parse --short HEAD` y `git log -1 --format='%h %cs' -- <ruta>` en `LAB/Lab-Documentos/Lab-Documentos/`, 2026-12-09. El registro de los E de la guía es del ejecutor de U-N7.1 (despacho); esto es sólo la copia para la mesa de U-N7.6.

Sin `SALIDA.md` propia: los E no se corren. Al terminar, `docker ps --filter name=guias-` no muestra ningún contenedor; no hay nada mío que frenar.
