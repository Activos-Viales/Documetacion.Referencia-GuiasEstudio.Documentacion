# Revisión de la HC-01E 1.0 y de la LG-01E 1.4 · revisor-hc · 2026-12-21 18:40

**Corrido.** HC: VERDE · 17 con la lista privada; lista vacía, rojo en el 12; `--plantar`, 17 de 17 en rojo. LG: con el
anexo de `origin/main` (`6b9b028`), ROJO en el 19; lista vacía, rojo en 14 y 19; con el anexo de `c0919ba`, VERDE · 33.
Cotejo aparte: los 62 textos del SVG de la hoja contra el anexo, EJ-N2.15 (`SALIDA.md` y los `.cs` de las filas),
EJ-N2.17 y T-N2.7.6 de `origin/main`; la lista privada sobre SVG, definición y generador de las dos piezas:
0 coincidencias. Recortes en `revision-hc-recortes/`.

**Conforme.** Caso, ejemplo vial, configuración y base de las filas 14 y 15 son literales del anexo (L38, L39); las
líneas citadas de `SALIDA.md` dicen lo que el corte afirma (L2000, L2001, L2002-L2008, L2011, L2071, L2073, L2077,
L2078, L2094-L2095). LG-01E 1.3 → 1.4: la definición sólo suma `obra.remite`, versión y fecha; los píxeles cambian
en las dos celdas (5760-6920 · 468-526) y en los dígitos del rótulo (1064-1365 · 4832-4867). Letra mínima 46 px
(11 pt a 300 ppp), código de 60 y 64; nada ilegible. Mismo estilo que el póster.

## Hallazgos (primero lo que decide los 10 segundos)

1. **P1 · Quien entra al póster por la necesidad no llega a la hoja.** `lg14-panelE.png`: el panel E «leer lo que
   calcula la base, con una función» lleva a las cabezas 14 y 15 con «→ T-N2.7.6», sin remisión; sólo el tablero
   dice «E → HC-01E». Esa entrada termina en el tema, no en la línea. El pedido limita el cambio a las celdas: decide
   la presidencia. Opciones: (a) sumar la remisión en la zona E sin mover cajas; (b) dejarlo y declararlo.
2. **P2 · La consulta de la fila 15 no produce el SQL que se muestra.** `hc-12-poste15.png`: la tarjeta dibuja
   `Tramos.Select(…)` y el SQL trae `ORDER BY t."Codigo"`. El código que corrió es `.OrderBy(t => t.Codigo)` y
   después `.Select(…)` (`Fila15FuncionMapeada.cs` L64-L65); L2072 es un rótulo que lo omite. Opciones: (a) dibujar
   L64-L65 del `.cs` con «(ad.)»; (b) una nota «el ejemplo ordena antes por `Codigo`». El rótulo del ejemplo (L66), a su dueño.
3. **P2 · `HasDbFunction(…)` no dice qué va adentro ni cómo es el método.** Necesidad nueva (abajo): la declaración
   `public static decimal AreaBacheadaM2(Guid tramoId) => throw new NotSupportedException(…)` (L30) y el argumento
   (L39) no están. Dirección: sumarlos a la tarjeta del 15 (ad.); hay lugar libre bajo ese
   poste (2500-4885 · 1950-2457).
4. **P2 · Suelta, la hoja no dice dónde seguir.** «→ T-N2.7.6» va sin su nombre («SQL propio desde EF Core», que es
   como se pidió el tema) ni su documento; la leyenda corta L11 antes de «El código completo… está en EJ-N2.15
   (`Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/`)». Dirección: el nombre del tema en la leyenda del dueño y la segunda
   oración de L11, literal; la tercera columna de la leyenda tiene un solo renglón.
5. **P2 · El 19 de la LG-01E da rojo con el anexo publicado.** La leyenda del A2 dice «…tal como la compiló
   EJ-N2.15» y L11 dice ahora «muestra la configuración esencial…»; la hoja ya usa el texto nuevo, así que póster y
   hoja explican distinto la misma placa. Viene de la 1.3. Opciones: (a) publicar la 1.4 con el rojo declarado
   y una 1.5 para la leyenda; (b) sumar ese renglón a la 1.4.
6. **P2 · Un renglón empieza con coma.** `hc-11-cabeza-poste14.png`: «, y la lectura con». Dirección: dibujar
   «y la lectura con» y dejar la coma sólo en la unión de la definición.
7. **P3 · El póster no explica «HC-01E».** La leyenda no nombra la hoja ni su título. Dirección: un renglón, junto con el 5.
8. **P3 · El SQL de la fila 14 perdió la sangría** del `SELECT` interior (L2006).
9. **P3 · «(L10)» y «(L6)» en la leyenda** son líneas del anexo, y la misma leyenda dice que entre paréntesis va la
   línea de `SALIDA.md`. Igual que en el póster: en las dos o en ninguna.
10. **P3 · Herramienta.** El verde de la hoja es ciego a 2 y 6: el control 4 compara con el rótulo de `SALIDA.md`,
    no con el `.cs`. El LEEME de la LG dice «30 controles» en una tabla y 33 en otra.

## Los 10 segundos, con dos necesidades nuevas

Estimado por mí sobre los PNG, un solo lector; no se midió con personas.

| Necesidad | Recorrido | Resultado |
| --- | --- | --- |
| «¿Cómo paso un valor a mi SQL sin pegarlo al texto?» | En la hoja: poste 14, `FromSql($"…({tramoId})")` → `bacheos_de_tramo(@p0)` y «con el `Guid` como parámetro» | unos 7 s en la hoja. Desde el póster no hay palabra que lleve: ni «SQL propio» ni `FromSql` están en el tablero |
| «¿Qué va dentro de `HasDbFunction(…)` y cómo declaro el método?» | Poste 15 → `HasDbFunction(…)`, «sobre un método estático» | llega a la línea en unos 5 s y la línea no responde; hay que salir a EJ-N2.15, cuya ruta no figura (3 y 4) |

Las dos entradas del pedido llegan desde las celdas en menos de 10 s, como dice la nota del compositor; desde el
panel E, no (1).

**Sin verificar por mí:** el contraste (tomé el del verificador, 5,95) y la impresión en papel.
