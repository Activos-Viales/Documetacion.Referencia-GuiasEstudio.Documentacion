# LG-06E · Revisión (paso 6, pieza §2.7) · revisor

Mar 15/12/2026 14:25. No compuse. Sin contenedores. Recortes en `revision-recortes/` (`rev-*`).

## Verificadores (su verde no alcanza)

| Verificador | Con la lista (26 términos, en memoria) | Con la lista vacía |
| --- | --- | --- |
| `verificar_lg06e.py` | VERDE, 19 controles; gris 47/48 | ROJO, 14 privado |
| `verificar_proyeccion.py` | VERDE 14; con `--medir`, VERDE 15 (0,968) | ROJO, 13 privado |
| `verificar_lg06.py` | VERDE, 14 controles; 35 temas; +776 px | ROJO, [11] |

Mi barrido de lo privado (las expresiones V2 enteras, más fase/turno/sesión/carta/mesa/presidencia/costos/despacho): 0 en SVG, definiciones y generadores del póster y de la proyección. En la LG-06 aparecen «turno», «sesión» y «costo»: son contenido de la guía y ya estaban en la 2.2. La cita la reabrí hoy: «Anthropic does not offer its own embedding model.» está literal en la URL. No hay cifras de calidad.

## 30 segundos

- **Póster:** 1) el título y las dos tarjetas oscuras (embeddings / chat), con «un modelo por función»; 2) tres franjas: Indexar en azul, la tabla «Donde viven los vectores» en el centro y Preguntar en ocre, con la cadena listas → evidencia → fusión → k primeros; 3) la banda de R1 a R7. El encuentro lo señalo por el texto «aquí se encuentran…» de la caja del coseno, no por el dibujo (H1).
- **Proyección:** 1 dos modelos y la cita; 2 Indexar llena la tabla; 3 cuatro lugares, con Origen tildado; 4 Preguntar llega a la misma tabla; 5 la fusión por puesto, en la que B le gana a A; 6 garantías frente a medición. Hay una idea por hoja, la letra mínima es de 40 px y tiene 6 hojas.
- **LG-06 2.3, paso 5:** la escalera baja hasta «RAG con citas» y se abre en tres preguntas; debajo, la ficha; a la derecha, FL-3 → términos y «grietas» → coseno, con el malo frente al bueno.

## Conformidad con el inventario (`Contrato.md` → `Carta.md` §1), en el póster

| § | Cuenta | Estado |
| --- | --- | --- |
| 6.1 | 2 + cita | ✓ «redacta» / «da los vectores», cita con URL y fecha 2026-12-14 (Δ3), Voyage AI SIN VERIFICAR, regla y «No es» |
| 6.2 | 4 + 6 | ✓ fuente, fragmentos, vector y la tabla; pregunta, permiso, dos listas, evidencia, fusión y k. Δ8 ✓ (brazo al coseno). Δ5: H1 y H3 |
| 6.3 | 4 | ✓; «memoria, a mano» tildada; `InMemory` «× No es memoria, a mano» |
| 6.4 | 5 | ✓ en orden; decide Origen, con su frase |
| 6.5 | 14 | ✓ los 14 literales; Δ1 (recorte marcado) y Δ2 ✓ |
| 6.6 | 1 | ✓ literal; «la constante de RRF» (Δ6); cálculo marcado ILUSTRATIVO |
| 6.7 | 7 | ✓ R1 a R7, separadas de «Lo que se mide» |
| 6.8 | 4 | ✓ contexto y chat, medición, carril aparte y lo que corre; Δ7 completo |
| 6.9 | 2 | ✓ literales y ILUSTRATIVOS |

La proyección cubre lo que el veredicto le asigna en §5; la LG-06 cubre lo que pide `Diseno.md` §5. Anclaje: no hay P0, y su P1 (revisiones de las citas) no se dibuja. **La LG-06 no movió nada aprobado:** el texto del SVG cambia sólo en el paso 5 y en el rótulo; en píxeles, la 2.3 corrida +776 coincide con la 2.2 (desplazada 776: 2.670 píxeles distintos en 4.000 filas; con 775 o 777, más de 400.000). Las diferencias son de suavizado del texto (`rev-lg06-comp-7474-…`), salvo el rótulo (`rev-lg06-comp-rotulo-…`).

**Criterio «Los dos caminos»:** 4. Los dos brazos del mismo modelo llegan a los dos caminos y los glifos quedan a la misma altura, pero el encuentro se dice y no se dibuja (H1).

## Hallazgos (ordenados por los 30 segundos)

**H1 · P2 · El encuentro se lee en el texto, no en el dibujo.** Evidencia: `rev-p-01-encuentro.png`. La barra R4 tapa el paso de la tabla a las listas y no hay trazo de la columna `vector` al glifo del coseno. La raya ocre de la pregunta corre paralela a la barra y no la cruza. «aquí se encuentran…» va en la caja del coseno (zona Preguntar), no donde viven los vectores (Δ5). «permiso antes» no es caja, aunque la leyenda diga «caja redondeada = un paso». Opciones: (a) que la raya ocre cruce la barra hacia la columna `vector` y que la flecha del coseno salga de la tabla; (b) un trazo corto ocre del primer glifo de la tabla, a través de la barra, al glifo del coseno, con el rótulo encima de la barra; (c) mover sólo el rótulo a la junta barra-tabla y declarar la barra como el paso «permiso antes» en la leyenda.

**H2 · P2 · `HybridSearchAsync` dentro de «fusión por puesto» afirma de más.** Evidencia: `rev-p-04-fusion.png`; definición `n31`. Con la fórmula colgada de esa caja, se lee que el conector fusiona con 1/(60 + puesto). El capítulo dice que el motor ordena con su propia función y que los órdenes del conector y de `FusionRrf` difieren (L809); la fusión del conector con el modelo está SIN VERIFICAR (L910). Además, la placa a trazos no está en la leyenda y se confunde con «borde punteado = se mide». Opciones: (a) sacarla a una nota al lado, «o el conector arma las dos listas y su fusión, sólo si la trae», con la placa común; (b) dejarla y sumarle «no es esta fórmula»; (c) sumar a la leyenda el estilo de la placa a trazos.

**H3 · P3 · La tabla central dice «en un almacén».** Evidencia: `rev-p-03-tabla.png`. La rotulan `VectorStoreCollection<TKey, TRecord> · en un almacén` y se suman `INSERT`, `WHERE`, `SELECT` y `TOP k`, mientras el caso responde memoria (L557). La bajada lo compensa. Opciones: (a) «· si es un almacén»; (b) dejarlo, porque la bajada ya cumple Δ5.

**H4 · P3 · «el mismo modelo (una vez por brazo)».** Evidencia: `rev-p-02-brazos.png`; `hoja-04.png`. «Brazo» no es del capítulo, y en la hoja 4 hay un solo brazo. Opción: «el mismo modelo indexa y consulta», que es la R1 literal.

**H5 · P3 · La proyección, hoja 4.** Evidencia: `hoja-04.png`. «permiso antes» queda sobre la tabla y se lee como su título; «aquí se encuentran…» queda lejos de los glifos. Opciones: (a) poner el rótulo sobre la barra o a su derecha; (b) llevar la frase entre los dos glifos.

**H6 · P3 · Aire mal repartido en el póster.** Evidencia: `rev-p-08-indexar.png`. Abajo de Indexar queda vacío cerca de un tercio de la zona, mientras C3 va apretada. Opciones: (a) angostar C1 y darle ese ancho a C3; (b) declararlo en el `LEEME`.

**H7 · P3 · La cita de la hoja 1 va sin «».** Evidencia: `hoja-01.png`. En el póster va con comillas. Opción: sumarlas.

**H8 · P3 · `verificar_proyeccion.py` sin `--medir`** dice «VERDE: 14 controles» y no avisa que el 14 no corrió; la nota dice 15. Opciones: (a) imprimir «14 medir: no corrió»; (b) medir siempre.

**H9 · P3 · La fila «Consulta» de la ficha (LG-06 2.3).** Evidencia: `rev-lg06-paso5-23.png`. Omite «qué cuenta como evidencia» (L966). Opciones: (a) sumarlo; (b) marcar el recorte con «…».

**No hay P0 ni P1.** Lo privado, la cita, los SIN VERIFICAR, los ILUSTRATIVOS y lo aprobado de la LG-06 están en orden.
