# LC-00 · Actualización al temario 2.1 (lámina 2.0)

Fecha: 2026-12-08 · Rol: actualizador de LC-00 (carta `EXP2/evidencia/014`, §3.4) · Escribe sólo en `LC/`.

## Qué cambió

| Pedido de la carta | En la lámina | Fuente en ART 2.1 |
| --- | --- | --- |
| 91 unidades | Z0: «7 guías · 2 complementos · 91 unidades · temario 2.1» | L326 |
| Guía 1 con 37 | G1: «37 unidades · foco A» | L357 |
| Guía 6 con 9 | G6: «9 unidades · N12» | L362 |
| Guía 7 con 8 y su N13 | G7: «8 unidades · N13»; insignias N6 y N9; temas con el puente de capacidades; AJ-2 «nueva · espera a UICascaron» | L363 |
| Complementos con 6 y 5 | Sin cambio de cifra; ahora dicen «Lo usan las guías 1, 2, 3, 5 y 7» y «3, 5 y 7 · ID-3» | L364–L365 |
| Ruta RL-6 | Línea violeta `#6A3D9A` (trazo «30 8 6 8», con puertos y punta de sentido): G1 → G2 → Entorno → Mapas → G7 (`C13-1` a `C13-4`), placa vertical RL-6 sobre el haz de G1 a G2, fila en «Rutas de lectura» y pie de G7 | L433 |
| Rótulo «temario 2.1» | «LC-00 · Lámina del conjunto · temario 2.1 · 2026-12-08 · …» | — |

Los apartamientos A24 a A28 del `LEEME.md` explican lo que hubo que mover para que entrara: franja izquierda de 370 px, RL-5 en menos renglones, carriles B y C corridos hacia adentro, temas de la guía 7 compactados y el cruce inevitable de RL-6 con RL-1 en la calle de la columna 2.

## Cómo se comprobó

- `python3 Generadores/lc00.py` y `python3 Generadores/verificar_lc00.py`: **verde** en los diez controles y en lo privado (297 formas, 441 renglones, 35 trazos, 184 elementos de inventario). El verificador suma RL-6 al inventario y los cuatro tramos a las conexiones.
- Render con la regla 5 (`timeout 60 taskset -c 23 inkscape …`): pantalla de 2400 px en 0,9 s e impresión de 7016 px en 3,3 s. Sin BLOQUEO.
- Mirada con Read del PNG de pantalla y de tres recortes (`recortes/a21-rl6-*.png`, con `magick -crop`): la ruta se sigue de punta a punta y no tapa texto.

## Lo que no cambió y por qué

- El formato sigue siendo A2 apaisado a 7016 px, porque es el método de LC-00. El A3 de 4961 px de la regla 2 es el de las láminas de las guías.
- La medición R4 del ancho de los glifos no se repitió: la tipografía y la tabla de anchos son las mismas.
- RL-4 sigue sin trazarse: depende del plan de la PPS.

## Para la revisión

- RL-6 corre pegada al carril B entre N9 e ID-2 y lo cruza una vez. Si se lee confuso, la alternativa es marcarla con placas en cada parada, sin línea.
- La 1.1 está en `version-1.1/` para compararlas.
