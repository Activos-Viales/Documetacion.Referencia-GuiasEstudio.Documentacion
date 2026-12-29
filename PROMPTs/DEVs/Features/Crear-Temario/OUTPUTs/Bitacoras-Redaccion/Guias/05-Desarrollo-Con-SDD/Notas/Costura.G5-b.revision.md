Método: revisor de costura (carta 039 §2.2; despacho 1328, grupo G5-b)
Fecha-hora: 2026-12-09T21:xx-03:00 · Capítulo: U-N8.4

# Costura G5-b · revisión

**Veredicto: CONFORME.** No edité nada: la lista no pide remisiones en U-N8.4, y las 30 anclas del capítulo (`](#…)`) tienen su `<a id>`: 17 de la guía 5, 11 de las guías 1, 2 y 4 y del Entorno, y 2 del Marco. Los 6 `EJ-N…` existen en `RG/Ejemplos/`.

**Pendientes, contra la lista y la nota del ejecutor.**
- EJ-N8.17 `SALIDA.md` §2 (h. 9): hecho. Repetí las órdenes en una réplica: `rc=0`. `diff -rq` contra `a/` difiere sólo en `E2EBase.cs` y en `AltaDeUnTramoValidoTests.cs`. El `diff -u` real de `E2EBase.cs` es igual al del capítulo, L590-L612 (4 líneas quitadas y 2 agregadas, «cambian dos y se quitan dos»). El `.csproj`, `global.json` y `Directory.Packages.props` son iguales byte a byte.
- §3.5, el `git stash` (h. 5): hecho. Coincide con `Cadena-3.ejecucion.md` L30.
- `README.md` y la cabecera de `compose.e2e.yaml`, `--logger` (h. 4): hecho. El bloque del capítulo, L479-L487, está igual en el README.
- EJ-N8.9 §11, punto 2 (h. 1): hecho. Dice lo mismo que U-N8.4 L74.
- EJ-N8.8 L430, antes L417 (h. 2): hecho. Lo comprobé en `tasks.md` de EJ-N8.9: la fase 7 tiene sólo T081. En `openapi.yaml`, el 403 está sólo en `POST /tramos` (L55).
- El README dice que la causa del 139 está SIN VERIFICAR: hecho (L9). L741 del capítulo no la contradice.
- La declaración de root: **la fila quedó cerrada.** La hizo G5-a en EJ-N8.5 `SALIDA.md` §1 (`apt-get install git`, root y `chown`). Lo confirman su nota (fila «Cadena · root») y el `git diff`.
- Decisión 1: la lleva U-N8.2 (G5-a). En U-N8.4 sólo L910 nombra 400 y 422, y no la contradice.

**Marcas de otra fase en el capítulo.** No hay «A CONSTRUIR», «pendiente de corrida» ni comentarios a la presidencia. Los comentarios son los `<!-- etapa 6 … -->` de trazabilidad, como en U-N8.0 a U-N8.3. Los SIN VERIFICAR que quedan tienen su motivo: L387 y L418 (las 35 en rojo) y la causa del 139.

**Código copiado contra `RG/`.** Bloque por bloque, después de las correcciones:
- iguales byte a byte: `trx-a-tsv.py`, `mutar.sh`, `matriz.py`, `AltaDeUnTramoValidoTests.cs`, las órdenes de copia, las del README y las 12 salidas;
- extractos fieles (líneas de `SALIDA` §9 y de `mutantes.tsv`): L267, L275 y L362;
- ILUSTRATIVOS o plantilla: L434, L748 y L986.

El capítulo no cambió, y no hacía falta.

**Bitácora en `RG/`.** Hice un `grep` de presidencia, fases, turno, hosts, carta, despacho, mesa, scratchpad, hallazgo, G5- y ejecutor sobre las líneas agregadas y sobre `Ejemplos/05-SDD`: 0. La única coincidencia es «hallazgos de analyze», que ya estaba.

**Menor, sin efecto.** La nota del ejecutor dice «21:xx», y su archivo es de las 20:28.
