# LG-06 · Revisión de la versión 1.0

Revisor de la carta `EXP2/evidencia/014`, §3.2, 2026-12-08.

**Lo que se miró:**
- `LG-06-pantalla.png`, entero.
- Recortes del PNG de impresión:
  - el de la pregunta 1;
  - el del turno Z1→Z2→Z3;
  - los de Z6, la leyenda, el puerto con K1 y Domain (`recortes/rev-*`).
- Para comparar: el concepto (Trazado §6), `ART` 2.1 §5.6.1 (L1161-L1212), la LD-01 y LC-00 1.1.

**El verificador:** `verificar_lg06.py`, con la lista de términos privados de la casa en `LG06_PRIVADOS`, dio **verde** en los doce controles (103 formas, 138 renglones, 9 trazos, 45 elementos). Los PNG miden 4961 × 3508 y 2400 × 1697.

**Lo que pasa:**
- Están los 18 elementos, con su texto exacto.
- No hay nada privado.
- Lo que afirma está en `ART`: L633, L1161-L1169, L1181, L1192, L1196-L1198 y L1202.
- La pregunta 1, en el cartel verde con su salida «No:» a trazos, se entiende en menos de 30 s.
- El puerto queda al centro del dibujo.
- Es de la misma familia que LC-00: la paleta, DejaVu, los carteles verdes y los números en círculo.
- Conserva las zonas Z1 a Z8 de la LD-01 con sus nombres.

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Dirección de la corrección |
| --- | --- | --- | --- | --- |
| H1 | P1 | K1 lleva «lo que sabe el modelo» de Z5 al **puerto**. Así dice que todo el conocimiento entra al modelo por la llamada. El primer escalón de U-N12.4 es al revés: «Una cifra va por un caso de uso, nunca por parecido» (`ART:L1187`). La LD-01 también lleva los datos a los mecanismos (C11 10→14, C15 12→18 y C18 12→19 «fragmentos + citas»), no al proveedor. Contradice además «El código elige; el modelo redacta», en la misma hoja. A9 lo dejaba para confirmar: no se confirma | def L2064-L2079 (`"a": "PUERTO"`); `recortes/rev-puerto-k1.png` | Llevar K1 a Z4. Si alcanza el espacio, partirlo en dos: Z5 → el caso de uso («el dato exacto se consulta», T-N12.4.1) y Z5 → Redacción («contexto, prefijo o RAG con citas», T-N12.4.2-3). Al cambiar el recorrido, el título de Z5 puede volver a la izquierda (ver H6) |
| H2 | P2 | El turno no llega al modelo. TR termina en el puerto y ninguna flecha sale hacia `IChatClient` o el proveedor. Hacia el puerto sólo apunta D1, la flecha gruesa que viene de Infrastructure. Un novato puede leer «Infrastructure llama al puerto» y confundir la dependencia con la llamada, que es justo lo que enseña U-N12.1 | def L2016-L2031 (TR: de MEC a PUERTO); pantalla, de x≈1490 a x≈1810 y de y≈780 a y≈990 | Sumar un paso del turno, fino y rotulado, por ejemplo «en ejecución: la llamada sale por el adaptador», del puerto a Z7. Otra salida es una línea en la leyenda que separe «llamada en ejecución» de «dependencia en compilación» |
| H3 | P2 | La explicación de la flecha gruesa está dentro de la caja **Domain**, bajo «lo que es verdad del tramo». Se lee como si fuera contenido del dominio y ocupa la capa | def L1360; `recortes/rev-domain.png` | Pasarla a la leyenda, que ya tiene «dependencia, hacia adentro», o a una nota fuera de las capas. Domain queda con su sola línea (A12 ya marcaba el aire) |
| H4 | P2 | El subtítulo dice «Nombra los tres proveedores que decidió quien pidió». «Quien pidió» es lenguaje de la mesa: el lector de la guía no sabe quién es. El rótulo lo exige la carta; el subtítulo no | def L735 | Dejar «Nombra tres proveedores: uno local y dos en la nube», o simplemente «Nombra los tres proveedores de la guía» |
| H5 | P3 | «Cómo se lee» dice que el número en círculo marca, en el dibujo, «dónde vive cada respuesta». La 1 no tiene parte en el dibujo (A5) | def L757 | Agregar «de la 2 a la 10; la 1 decide si hay capa» |
| H6 | P3 | El título de Z5 va alineado a la derecha, y los demás títulos de zona, a la izquierda. Parece que se corrió para no cruzar K1 (x0+200) | def L1641-L1644 (`rect` 3800-4835) | Si H1 cambia el recorrido de K1, alinearlo a la izquierda como los otros |
| H7 | P3 | «k de M» no se explica en la hoja. Es el texto exacto del concepto y está en `ART:L1192`, pero el lector no lo descifra | pantalla, Z8 ⑧ y pregunta 8 | Sumar a Siglas: «k de M: aciertos sobre corridas, con el rótulo de la corrida» (`ART:L1192`) |
| H8 | P3 | Hay aire que llama la atención: debajo de Domain y de Z7, y la caja de E18, que es grande y verde claro, pesa casi como el cartel de la pregunta 1 | pantalla, (50,1440)-(785,1580) y (1815,800)-(2225,990) | Achicar E18 a una franja y devolver el alto al recorrido o a Z8. Si H2 suma texto, puede ir en el hueco de Z7 |

**Lo que no se objeta:**
- A1 a A8, A10 y A11, con sus motivos.
- La fidelidad al boceto. Las preguntas en columna (A2) mejoran la lectura de la 1 a la 10.

## Para el aplicador

- H1 es el que cambia lo que la lámina enseña. Después de corregirlo, conviene mirar el PNG otra vez, porque el verificador no juzga hacia dónde va un trazo, sólo que llegue a una caja que existe. Es el caso que el `LEEME.md` reconoce en su R2.
- H2 y H3 se pueden resolver juntos en la leyenda.
