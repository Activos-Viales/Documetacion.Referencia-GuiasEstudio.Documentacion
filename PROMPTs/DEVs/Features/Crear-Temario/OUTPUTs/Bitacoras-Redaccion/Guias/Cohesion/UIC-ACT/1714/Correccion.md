# 1714 · correccion (v0.2.0)
Vie 18/12, 15:16-15:22. RG `construccion/2.2`, `51fe2c4`; status al empezar: 14 `M`; al terminar: 15 `M` (+ README de EJ-N13.7). Respaldo: `scratchpad/rua-respaldo/1714/correccion/` (README, CHANGELOG, Texto7, `armado/salida`). **2 rojos, los 2 corregidos.**

## Rojos
1. `EJ-N13.7-V1-A-V2/README.md:L3`. Ahora: «Con la plantilla `v0.1.5` se corrió todo de nuevo… Con la `v0.2.0`, la versión que instala el lector, no se corrió: lo que muestra este ejemplo queda SIN VERIFICAR con ella». Con el mismo grep de §7 apareció otro caso, que la verificación no había señalado: `CHANGELOG.md:L28` (compuerta EJ-N13.10). Quedó «con la 0.1.5 queda en verde, y también con la 0.2.0, la versión que instala el lector». La base es `SALIDA.md` §10 de EJ-N13.10, el caso 1 en verde con la 0.2.0. El grep «0.1.5, la versión que instala el lector» en RG da 0.
2. `G7/Plantillas/`. Las plantillas se revisaron y no cambian. Lo declara una línea nueva en `Texto7.md` §Cambios. Las dos citan `e63fe48`: 01- §7 L226-L240 y 02- §7 L258-L270. `diff` contra `v0.2.0` da igual (01- L226-L240; 02- L298-L310). El puente aparece en forma genérica, sin un número 1.x.

## Corridas
- `armar.py` rc 0 (27 docs, 0 remisiones sin destino); `laminas_rg.py` rc 0 (13/13 reproduce); `temario.py` rc 0 (175995 · V1 0); `prueba_identidad.py` rc 0 (26, 0 distintos); `comprobar.py` rc 1, el mismo de antes (V1 7 / V2 3 por D11/D13, 0 rotos).
- `correr_todo.py` rc 0: V1-V9 VERDE.
- `verificar.py --pizarras --prohibidos`: no se volvió a correr. `--pizarras` pide un argumento, y ninguno de los dos rojos salió de ahí ni toca láminas.

## Para la presidencia (decisión, no arreglo)
- En `Ejemplos/07-Movil/Directory.Packages.props` (L5, L17, L24, L26) y en `Hallazgos.Receptor.csproj:L20` siguen los comentarios «v0.1.5». No están en la lista de §6 para la 1714. La 1712 y Texto7 ya lo pasaron.
- LG-07 y `ART:L1327, L1338`, como los dejó Texto7.
