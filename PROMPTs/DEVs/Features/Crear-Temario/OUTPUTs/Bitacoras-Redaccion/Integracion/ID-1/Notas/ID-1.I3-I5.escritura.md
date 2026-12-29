# ID-1 · I3 a I5, escritor del caso (V-COO, V-NOV; 1157, 9/12, sin cómputo)

**Qué escribí.** En `RG/…/ID-1-…/README.md`: línea de estado, filas I3 a I5 de «Los estados», tabla «Qué hay» rehecha para la rama, `### I3`, `### I4`, `### I5` y `## De la historia a la prueba`. `INSTALACION.md`: estado, índice, §7 (cuentas de prueba e ingreso, I4) y §8 (desde cero, I5); §1 a §6 sin tocar. `README.md` de PdC-3 y de PdC-1. Ninguna `SALIDA*.md`.

**Medida** (`wc -m`): I3 13.384; I4 15.565; I5 11.625; historia → prueba 1.828; INSTALACION 10.963; PdC-3 5.221; PdC-1 6.073. Las tres secciones, dentro de 11.000–26.000. Los 22 enlaces nuevos existen (`test -d`). `grep` de fases, turnos, presidencia, hosts, `PA:`, `NI`: 0.

**I5 no corrió desde cero** (`ID-1.I5.ejecucion.md`): la sección dice «pendiente de corrida» en el estado, el terminado dice «Pendiente» y «Dónde se verá», sin resultados, y las órdenes llevan un SIN VERIFICAR. PdC-1 va sin `SALIDA.md`, como construida.

**Decisiones (se avisan).**
1. **«`SALIDA.md`» del rol 4:** entendí que hay que dejar coherentes las referencias a las salidas (tablas de estados y «Qué hay») y no escribir salidas: una salida sale de una corrida (carta 019 §1.3). ¿Va?
2. **`INSTALACION.md` §1–§6 queda en EJ-N6.11**, porque U-N6.5 (L1054) la transcribe «completa» y su tabla de L1282 mapea esas secciones. Lo de I4 e I5 va en §7 y §8.
3. **La clave de las cuentas de prueba:** la orden de §2 da sólo hex en minúsculas, que Identity rechaza (`.env.example`). En §7 doy `Aa1-` + hex: deducido de esa línea, no corrido.
4. **HC-5, primer criterio:** el caso dice km 3,25 con 1,80 m², que ya es el bacheo sembrado; la corrida dio de alta en el km 3,75 con 2,40 m². Lo digo en la fila.
5. **I3 sin catálogo** (el despacho lo ponía en I3; el constructor lo pasó a I5, decisión 4): la cláusula B queda «en parte» en I3.
6. Las secciones de I4 e I5 dicen que `INSTALACION.md` §7 y §8 están en la rama, no en su etiqueta.

**Para la presidencia.**
- **`id1-i5` existe con la salida parcial.** Cuando corran I5 y PdC-1: cambiar la línea de estado de arriba y la de I5, la fila I5 de «Los estados» («parcial»), el terminado de I5 (columna «En I5»), la última columna de HC-1, HC-7 y HC-9 en «De la historia a la prueba», el aviso de §8 de `INSTALACION.md`, y el estado y la falla provocada del `README.md` de PdC-1.
- **`RG/`, bitácora en código:** `SistemaDesdeCeroTests.cs` dice «PA, "contra PostgreSQL + PostGIS real"» en un comentario (carta 026, regla 9). Para el aplicador o la 1328.
- PdC-1 y PdC-3 siguen fuera del `git add` del etiquetador: sin commit.

**V-NOV** (lectura propia): sumé una oración con el porqué de la matriz como convención, de la siembra como la dueña, del 405 de zonas y de los proyectos propios de I3.

**Encendido:** ningún contenedor ni turno.
