# Corridas 1398 · grupo g1a (guía 1), 2026-12-10

Turnos, todos prioritarios en i9dev: 1538 (base B), 1543 (SDK B), 1544 (navegador B), 1539 (base A), 1546 (SDK A). Todos en cola de 4 a 15 min (menos de 20) y cerrados «terminado». La semilla y el reintento del paso 16 fueron `docker exec` dentro de 1538 y 1543.

| Fila | Estado |
| --- | --- |
| G1-C1 | queda, 1398: D21 |
| G1-C6 | hecho. 1546, rc 0: paso 6 en rojo («But was: <http://localhost/Account/Login?…>», rc 1), `cp` de vuelta, `diff` rc 0, prueba verde; 7.7: 302, y otra vez con `/tmp/claves`, «La API te reconoce como «admin».»; copia «iguales». EJ-N3.9 §10 |
| G1-C2 | queda: EJ-N4.10 no tiene identidad; medir pide cambiar su código. El evento con identidad ya está medido en EJ-N3.9 §8 |
| G1-C7 | hecho. 1543, rc 0: pasos 16-19 de EJ-N4.20; las 3 fallas y la del paso 15, cada una rc 1 → `cp` → rc 0; final «191 en verde», «iguales». **Categoría `Api`: 3 de 5 (rc 1)**: el alta falla en la tanda («No elements… '#alta-codigo'») y sola pasa; igual tras resembrar |
| G1-C9 | hecho. 1544, rc 0: «después de Enter: aria-expanded=true…; foco en button[data-accion=mas]» / «después de Escape: aria-expanded=true» |
| G1-C8 | hecho. 1543/1544: renombrado en `RG/`, 9 en verde, rótulos «Progresiva de origen (km) \| … destino (km)» en Chromium |
| G1-C10 | hecho. 1543, rc 0: «--ink-soft #B5C4BF sobre --primario-tint #1F3A48: 6.61:1, pasa 4,5:1» |

## Archivos que cambié

`RG/`:
- `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/SALIDA.md` (§10, nueva)
- `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md` (tercera corrida, pasos 16-20)
- `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/SALIDA.md` (pasos 18-21)
- `…/EJ-N4.13-Biblioteca-Razor/src/EJ-N4.13.Tramos.Panel/Components/Pages/AltaDeTramo.razor`

Capítulos (`BR/Guias/01-Arquitectura-NET-Clean/`):
- `U-N3.3.md`: L544, las órdenes `cp`; detrás del bloque del 7.7, cómo se deshace
- `U-N4.3.md`: L56, el comentario se cambió por las órdenes de 8 y 10 y el 3 de 5; la orden que deshace cada falla de EJ-N4.20, en T-N4.3.2, T-N4.3.4 y T-N4.3.5
- `U-N4.4.md`: el bloque de `AltaDeTramo.razor`, igual a `RG/`; L956, la cita del 6,61:1; L1952, lo medido con el teclado

## Para la presidencia

1. EJ-N4.20, categoría `Api`: `El_alta_valida…` falla después de `El_alta_con_una_ruta…` y sola pasa. La causa no se buscó. U-N4.3 L29 sigue diciendo «5 más», de la corrida del 9/12.
2. Las fallas de EJ-N4.11 (T-N4.3.1 y T-N4.3.3) siguen sin el `cp` que las deshace. Su `SALIDA.md` no era de esta lista.
3. G1-C2: medir EJ-N4.10 con la identidad pide una copia de EJ-N4.12 con `@rendermode InteractiveServer` en el alta, o bien un cambio de código. Queda por decidir. El aplicador puede decir en U-N4.2 L487 lo que ya mide EJ-N3.9 §8.
4. La restauración avisa NU1902 (Identity EF Core y Extensions.Identity.Core 10.0.12, moderada) y NU1903 (Microsoft.Extensions.Validation 10.0.13, alta, por bUnit). Antes daba 0 avisos. Afecta a todos los ejemplos con Identity o bUnit.
5. El menú «⋮» no cumple el patrón *menu button*: si se corrige, cambia EJ-N4.20.

`docker ps --filter name=guias-` al terminar: guias-1398-g7-ci guias-1398-g58-n58-pruebas-run-7a1d545990d5 guias-1398-g1b-nav19 guias-1398-g58-n58-db-1 guias-id1-cero-integracion-run-2f7bda6081a0 guias-id1-cero-panel-1 guias-id1-cero-api-1 guias-id1-cero-db-1 guias-ej-n6-6-d (ninguno de g1a).
