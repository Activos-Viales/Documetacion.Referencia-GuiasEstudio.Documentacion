# Aplicación de la revisión HC-01E · aplicacion-hc · 2026-12-21

Fuentes, de `origin/main` (`6b9b028`): anexo, `SALIDA.md`, `Fila14EntidadSinClave.cs`, `Fila15FuncionMapeada.cs` y la parte 2 de la guía.
La HC-01E pasa a la **1.1** (la 1.0 queda entera en `HC-01E/version-1.0/`). La LG-01E sigue en la **1.4** y su dibujo no cambia: sólo se corrige su LEEME.

| # | Decisión | Por qué y cómo |
| --- | --- | --- |
| 1 P1 | Rechazado para la 1.4 | El pedido dice que lo único que cambia del A2 son las celdas 14 y 15. La remisión «→ HC-01E» en las cabezas de la zona E queda propuesta para una 1.5, sin medir. Lo declara el LEEME de la LG |
| 2 P2 | Aplicado y ampliado | Manda el `.cs` que corrió. Tarjeta 15: `Tramos` / `.OrderBy(t => t.Codigo)` / `.Select(…)`, con la cita `Fila15FuncionMapeada.cs` L63-L65. El control nuevo encontró el mismo defecto en la 14: el `.cs` dice `> 1m` y la hoja copiaba el rótulo de L2002, `> 1`. Va con L78-L80 |
| 3 P2 | Aplicado | La tarjeta 15 suma el método que se mapea (L30, literal, partido en 3 renglones) y lo que va dentro de `HasDbFunction(…)` (L39-L40). `HasDbFunction(…)` sigue igual en la placa, porque es literal del anexo |
| 4 P2 | Aplicado | La leyenda trae entera la línea 11 (con la ruta del ejemplo) y un renglón «→ T-N2.7.6 es "SQL propio desde EF Core: consultas, funciones y procedimientos", en la parte 2…». El título es literal del índice de la parte 2 (L44) |
| 5 P2 | Opción (a) | Se publica la 1.4 con el rojo del 19 declarado, y la leyenda va a una 1.5, por el mismo límite del pedido. La hoja ya usa la L11 nueva |
| 6 P2 | Aplicado | La pieza queda como en el inventario: `y la lectura con` con la unión `, `. Como el código es literal, la coma de una unión que sigue a un código no se dibuja. El control 1 compara con lo que se dibuja (`unir_dibujado`) |
| 7 P3 | Rechazado para la 1.4 | Por el mismo motivo que el 1, va con el 5 a la 1.5 |
| 8 P3 | Aplicado | El `SELECT` interior lleva 4 espacios duros (U+00A0, que están en la tabla de anchos), y el control 20 compara contra la sangría relativa de L2004-L2008 |
| 9 P3 | Aplicado en parte | En la hoja quedan «(L10)» y «(L6)», como en el póster, para que los dos usen la misma convención. El renglón «ad.» suma «(L6) y (L10), sin `SALIDA.md`, son líneas del anexo» |
| 10 P3 | Aplicado | Controles nuevos: **18**, cada bloque de código de la tarjeta igual a las líneas del `.cs` que cita (`--filas`); **19**, ningún renglón de texto empieza con puntuación; **20**, la sangría; **21**, el nombre del dueño (`--p2`) y la L11 entera. El LEEME de la LG pasa a decir 33 controles en las dos tablas |

**Rojo antes que verde.** Con la definición 1.0, rojo en 18, 19, 20 y 21. Al 18 le faltaban la cita del `.cs` en la 1.0; con la cita agregada, marca «el código dibujado no es …» en la 14 y en la 15. La planta 4 pasó a mutar el SQL, porque la consulta ahora la cuida el 18.
**Verde.** HC 1.1: VERDE · 21 controles, contraste mínimo 5,95. `--plantar`: 21 de 21 en rojo. Con la lista vacía, rojo en el 12. La lista privada se leyó en memoria, desde la variable de entorno.
**Render** con el método de `render.sh`: impresión 1,2 s y pantalla 0,5 s, 4961 × 3508. Miré el PNG entero y los recortes `HC-01E/recortes/apl-hc-{poste14-config,tarjeta14,tarjeta15,leyenda}.png`: nada se superpone y la leyenda termina antes del rótulo.

**10 segundos** (estimación propia sobre el PNG, con un solo lector):
- «¿qué va dentro de `HasDbFunction`?»: celda 15, poste 15, tarjeta. Unos 6 s, y ahora la línea responde.
- «¿cómo paso un valor a mi SQL?»: unos 7 s.

Desde el panel E del póster se sigue sin llegar (hallazgo 1).

## PNG finales

- HC-01E 1.1: `G1-MAP/Poster/HC-01E/HC-01E.png` (impresión) y `HC-01E/HC-01E-pantalla.png`.
- LG-01E 1.4, sin cambios en esta aplicación: `G1-MAP/Poster/LG-01E/LG-01E.png` y `LG-01E/LG-01E-pantalla.png`.
