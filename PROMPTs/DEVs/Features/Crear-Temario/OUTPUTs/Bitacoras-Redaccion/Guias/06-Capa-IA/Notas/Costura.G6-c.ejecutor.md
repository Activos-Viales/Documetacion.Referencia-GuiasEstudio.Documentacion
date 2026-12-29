# Costura G6-c · ejecutor (fase 1328, 2026-12-09)

U-N12.5 y U-N12.6. La lista: «Para la 1328» de `Pendientes-Presidencia-G6.md` y los «pendiente de corrida» de las `.aplicacion.md` de los dos capítulos. Imagen `dotnet/sdk:10.0.403`, prioritario 2 CPU / 4 GB, i9dev.

| Pendiente | Estado |
| --- | --- |
| U-N12.5 H1 · salida de EJ-N12.10 en `RG/` | HECHO. `RG/Ejemplos/06-Capa-IA/EJ-N12.10-Workflow-Y-Contraejemplo/` (`README.md` y `SALIDA.md`): la nota de la 1154, sin el turno y con la copia a `/tmp/guia` aclarada. La ruta va en la parte 4 y en «Fuentes» de T-N12.5.2. Sigue la forma de EJ-N5.14. |
| U-N12.5 H2 · la orden de la apertura con el montaje | HECHO, turno 1443: 28/28 con las rutas `/repo`. El bloque de la apertura se reemplazó por esa salida y se quitó «su salida no se capturó». En `SALIDA.md`, paso 1, va como «Con la orden de `README.md`». |
| U-N12.5 H2 · la API del README desde la máquina, con `curl` afuera | HECHO, turno 1459: las mismas 18 órdenes (a–n). Con `diff`, y con el id y la fecha reemplazados, las respuestas son iguales. g y h van en `SALIDA.md`, paso 2, «Desde tu máquina», y salen los SIN VERIFICAR de T-N12.5.2, parte 4, y de T-N12.5.3 (el párrafo de las catorce). La API paró con `docker stop`, con salida 0. |
| U-N12.5 H4 · una situación del guion con las dos herramientas juntas | CÓDIGO HECHO, CORRIDA EN **BLOQUEO, turno 1477**: quedó en cola 20 min (i9dev sin techo de memoria) y lo cancelé (carta 019 §7). `ClienteGuionado.cs`: `Paso` suma `Y` (la segunda llamada, en la misma respuesta) y hay un paso nuevo al final, «Fijate los bacheos y anotá…». Con ese código corrieron 1443 y 1459. Actualicé la copia entera del capítulo. «Con modelo» de T-N12.5.3 describe el paso y deja su respuesta SIN VERIFICAR. Falta correr, con la API del README y como carga: o1 sin tramo en foco, la consulta y o2 con aprobación. |
| U-N12.6 H3 · salida de EJ-N12.15 en `RG/` | HECHO. `RG/Ejemplos/06-Capa-IA/EJ-N12.15-Pruebas-Y-Evaluacion/` (`README.md` y `SALIDA.md`, 37/37). La ruta va en la parte 4 y en «Fuentes» de T-N12.6.2. |
| U-N12.6 H8 (`RG/`) y «las corridas con modelo» | HECHO. EJ-N12.23 `SALIDA.md`: L3 corregida, se quitó «Pendiente» y su remisión, y se ajustó la frase de la red. `README.md`: la red `guias-ia-publica`, y L87 remite a la corrida del 2026-12-09 (17, 16 y 17 de 26, NO ACEPTADA). La forma montada queda SIN VERIFICAR. En `Plantilla-Bateria-De-Aceptacion.md` se sumó «u oráculo» a las piezas. |
| U-N12.6 H2 (opcional) · la orden del lector con modelo | NO HECHO: pide modelo (decisión 2). Queda SIN VERIFICAR en el texto. |
| U-N12.5 ejecución 1154 · `ConModeloTests` y la rama `ollama` | NO HECHO: piden modelo. El texto ya los marca SIN VERIFICAR. |

**Caracteres (`wc -m`):** U-N12.5 pasa de 128.051 a 129.384 (+1,0 %). U-N12.6 pasa de 109.895 a 110.138 (+0,2 %).

**Para el revisor y el barrido:**
- La copia de `ClienteGuionado.cs` en U-N12.5 es igual a la de `RG/`: lo comprobé por script.
- Las carpetas nuevas de EJ-N12.10 y EJ-N12.15 no están en el catálogo de `Ejemplos/README.md`, que no tiene ninguna fila EJ-N12. Va a la cohesión.
- No está en la lista y no lo toqué: el comentario de `QuitarAprobacionesYaResueltas` (H12 de U-N12.5).

**Al cerrar:** `docker ps -a --filter name=guias-1328-g6c` sale vacío. Borré `bin/` y `obj/`, que dejaron mis corridas montadas en EJ-N12.22 (`git clean -X`, sólo esa carpeta). No creé volúmenes ni redes.
