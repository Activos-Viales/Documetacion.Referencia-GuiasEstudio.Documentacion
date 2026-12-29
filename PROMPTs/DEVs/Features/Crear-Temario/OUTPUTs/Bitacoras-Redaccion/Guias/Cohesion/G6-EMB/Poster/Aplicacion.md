# LG-06E · Aplicación (paso 7, pieza §2.8) · aplicacion

Mar 15/12/2026, 14:27-14:45. No revisé. Sin contenedores: Python, los generadores e Inkscape (`taskset`). Respaldo previo en el scratchpad (`g6emb-respaldo/aplicacion/`); la 1.0 del póster, entera, en `LG-06E/version-1.0/`, y la de la proyección en `proyeccion/version-1.0/`.

## Hallazgos

| H | Decisión | Qué se hizo |
| --- | --- | --- |
| H1 · P2 | Aplicado, (b) adaptada | Trazo K4 (ocre fino, 8 px, rayas 24/14), dibujado **encima** de las cajas: sale de «aquí se encuentran», en la fila del glifo azul, cruza la barra R4 y llega al glifo ocre de la lista por coseno, a su altura. El rótulo pasó de la caja de Preguntar a la tabla (Δ5), corto porque la fila mide 80 px. No lo puse «encima de la barra», como decía (b): no cabe y lo alejaba del trazo. La barra entra en la leyenda («= el permiso, un paso»). Generador: conexiones `encima` y con `ancla_desde`/`ancla_hasta` |
| H2 · P2 | Aplicado, (a) | `HybridSearchAsync` sale de «fusión por puesto» a una nota con placa común, unida por un hilo: «o `HybridSearchAsync`: el conector arma las dos listas y su fusión, sólo si el conector la trae» (L809, L554). Rechacé (b) porque afirma de más: el capítulo dice que los órdenes difieren, no que la fórmula sea otra. (c) sobra: ya no hay placa a trazos |
| H3 · P3 | Aplicado, (a) | La pestaña dice «`VectorStoreCollection<TKey, TRecord>` · si es un almacén» |
| H4 · P3 | Aplicado | El rótulo de los brazos es la R1: «el mismo modelo indexa y consulta», en el póster y en la hoja 4 (allí, con la fuente 37 admitida, con su motivo en el verificador) |
| H5 · P3 | Aplicado, (a), y (b) por el trazo | Hoja 4: «permiso antes» arranca en la barra y deja de estar sobre la tabla («pregunta» se corre a la derecha). La frase no cabe entre los glifos, que están a 110 px: el encuentro lo dibuja el trazo K2g, del glifo del registro al de la lista por coseno, cruzando la barra (§5 pedía K4 en esta hoja) |
| H6 · P3 | Rechazado (a); queda declarado (A9, A17) | Mover el borde C1-C2 corre la tabla, la barra, el tronco, los brazos y las reservas, que miden los controles 9, 12 y 20. C3 se alivió con H1 y H2 |
| H7 · P3 | Aplicado | Hoja 1: «Anthropic does not offer its own embedding model.», entre «» |
| H8 · P3 | Aplicado, (a) | Sin `--medir`: «VERDE: 17 controles (14 medir: no corrió; con --medir, 18)». El de la 1.0 decía «VERDE: 14 controles» |
| H9 · P3 | Aplicado, (a) | La fila «Consulta» de la ficha suma «¿qué cuenta como evidencia?» (L966). Ocupa una línea más: el paso 5 mide 1356 px y el corrimiento declarado pasa de +776 a +805. Lo aprobado no se mueve (14g, contra `version-2.2/`) |

## Controles nuevos (rojo contra la versión anterior, después verde)

- **Póster, `verificar_lg06e.py`, 19 → 22.** El 20 controla el encuentro dibujado: el trazo va encima de las cajas, a la altura de los glifos y cruzando la barra, el rótulo está en la fila y la barra en la leyenda. El 21 controla `HybridSearchAsync`: fuera de los pasos y del panel, unido a la fusión y sin placa a trazos sin leyenda. El 22 controla el vocabulario: ni «brazo», la R1 literal y «si es un almacén». Contra `version-1.0/` dio **ROJO: 8 fallas en 20, 21 y 22**, con el resto verde. Además, el 5 admite anclas y el 11 lee la versión de la definición.
- **Proyección, `verificar_proyeccion.py`, 15 → 18.** El 16 controla el encuentro de la hoja 4 (trazo y «permiso antes»), el 17 las comillas de la hoja 1 y el 18 el vocabulario. Dos trazos del mismo camino (K2…) pueden cruzarse. Contra la 1.0 dio **ROJO: 5 fallas**.
- **LG-06, `verificar_lg06.py`, 14h.** La fila «Consulta» tiene que preguntar por cada cosa que el capítulo enumera, y la enumeración se lee del capítulo. Sobre la 2.3 anterior dio **ROJO** («qué cuenta como evidencia»).

## Versiones finales

| Salida | Versión | Verificación | Medidas |
| --- | --- | --- | --- |
| Póster | **LG-06E 1.1**, «en revisión» | VERDE · 22 (gris 47/48). Con la lista vacía, rojo en el 14. El generador sin `fuentes` reproduce el SVG byte a byte | 7016 × 4961 y 2400 × 1697; render de 2,8 s. Recortes `recortes/apl-01` a `04` |
| LG-06 | **2.3** (aplicada) | VERDE · 14 (corrimiento +805), también con `verificar_todas`; con la lista vacía, rojo | 2400 × 11727 (impresión 3600 × 17591); render de 2,2 s y 3,9 s. Recortes `apl-23-01` y `02` |
| Proyección | **1.1** | VERDE · 17; con `--medir`, 18. Lista vacía: rojo | Cambian las hojas 1 y 4; las hojas 2, 3, 5 y 6 tienen el SVG idéntico. Recorte `proyeccion/recortes/apl-01-hoja04-encuentro.png` |

Miré enteros los PNG que cambiaron y también en recortes. En el póster, el ocre del encuentro se ve sobre la barra; en la hoja 4, lo medí píxel a píxel (181, 86, 10). La lista privada se usó sólo en memoria. Las filas nuevas del control de cambios están en `LG-06E/LEEME.md` (1.1, A17 y A18), en `LAM/LG-06-Capa-IA/LEEME.md` (2.3, aplicación) y en `Proyeccion.nota.md` (1.1).
