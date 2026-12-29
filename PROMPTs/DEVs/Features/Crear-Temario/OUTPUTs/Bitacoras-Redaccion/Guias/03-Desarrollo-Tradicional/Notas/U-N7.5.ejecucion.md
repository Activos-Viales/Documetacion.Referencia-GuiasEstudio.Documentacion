# U-N7.5 · ejecución (fase 1151, carta 019 §2.2)

2026-12-09 14:3x. Sin contenedores ni turno: la fase no corre (despacho, decisión 6). Verificación con awk/grep del host.

| Ejemplo | Tema | Estado | Dónde |
| --- | --- | --- | --- |
| EJ-N7.8 (AC) | T-N7.5.1 | construido y verificado, sin ejecución | `RG/Ejemplos/03-Tradicional/EJ-N7.8-Backlog-Priorizado/`: `README.md`, `Backlog-Priorizado.md`, `SALIDA.md` |
| EJ-N7.2 (E) | T-N7.5.1, T-N7.5.2 | existente; no se corre | `LD/Guides/Metodologia-Agiles/Scrum-Guide/Estudio-Guide.md`; `git rev-parse` 19fa5b9, último commit en Metodologia-Agiles 82b2fe1 (2026-09-28). Lo registra el ejecutor de U-N7.1 |
| EJ-N7.6 (AC, paso «Incremento») | T-N7.5.3 | lo construye el ejecutor de U-N7.2 | `RG/Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/` (no estaba a las 14:34) |

**EJ-N7.8, para la mesa de escritura:**
- 37 ítems: compromiso 9 (HC-1 a HC-9, «Con criterios en el caso»), Bloque 1 8 y Bloque 2 8 («Sólo listado: se completa en la preparación del Bloque n», 61-64 h y 93-96 h), Bloque 3 7 (objetivos, orden del Plan), horizonte 5 (Etapas 1 a 5).
- Columnas: Orden · Ítem · Lugar en el backlog (los cinco valores del campo de la plantilla de historia, TR §5) · Incremento · Refinamiento · Depende de.
- Secciones: qué demuestra cada incremento (Encuentro 3, 51 h; ampliación 1, 92 h; ampliación 2, 128 h, C 132 h); dónde el orden no es por valor (geometría a las 68 h, HC-9 última, matriz de consulta al empezar el Bloque 1, control de tipos); recorte (defensa, después alcantarilla).
- Citas textuales verificadas: 9 del Plan contra `FPT` (tarea 2 L566-L568, tarea 4 L615-L618, §2.3 L266-L307, §7 L865 y L871, D.2 L1784); la tarea 2 pide listarlas «con su título y su criterio principal» para los ítems de los Bloques: el ejemplo da sólo el título y lo dice (el caso no trae esas historias); 1 de `SG` (curl 200, 34.943 bytes, 2026-12-09).
- Falla provocada (sobre copias en el scratchpad): A, fila 28 arriba de la 10 → «fuera de orden: 10 Bloque 1», rc 1; B, HC-5 depende de 9 → «depende de uno posterior: 5 -> 9», rc 1.
- Orden dentro de los Bloques 1 y 2: propuesta del ejemplo (lo dice el documento), salvo tipos y dependencias.
- `Ejemplos/README.md`: fila de EJ-N7.8 agregada al final del catálogo.

**Avisos:**
- En el shell de las sesiones, `grep` es una función que llama a ugrep. Las corridas que registra `SALIDA.md` se repitieron con `env -i PATH=/usr/bin:/bin`: GNU grep 3.11, GNU Awk 5.2.1. Mismo resultado.
- No se nombran SAER, SIGMAVIAL ni PaviRevisor; el Plan se cita por sección, sin ruta.
- Revisión humana en pares: no hecha; `SALIDA.md` lo dice.

`docker ps --filter name=guias-`: `guias-g7-1155-ej-n13-1` y `guias-g7-build-1155`, de la fase 1155; no son míos y no los toqué. No levanté ninguno.
