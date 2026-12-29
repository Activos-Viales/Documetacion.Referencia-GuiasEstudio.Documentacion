Método: revisión de la lámina (carta `EXP2/evidencia/014`, §3.2)
Fecha-hora: 2026-12-08
Quién: revisor de la LG-ENT

# Revisión · LG-ENT · Complemento de entorno

**Lo que se miró.** `LG-ENT-pantalla.png` entero; recortes del PNG de impresión (4961 × 3508) en `recortes-revision/`; `LG-ENT.def.json`; `LEEME.md` (decisiones D1 a D11). Se cotejó contra el concepto (Trazado §6) y contra `ART` 2.1 (fichas U-N6.1 a U-N6.6, temas T-N6.1.1 a T-N6.6.2, L1300-L1331).

**Verificador.** `python3 Generadores/verificar_lgent.py`: 13 comprobaciones en ok, «verificación: verde» (94 formas, 111 renglones, 10 trazos, 20 elementos de inventario).

**Juicio general.** Los 16 elementos del concepto están, con su texto exacto. La pregunta que abre se entiende en menos de 30 s: está en la banda verde de arriba y la caja destino, la más grande, la contesta a la derecha. No hay nada privado. Las cifras «6 unidades · 20 temas» coinciden con `ART` (seis fichas U-N6 y veinte temas T-N6). Los apartamientos del boceto (D1, D2) están declarados y se apoyan en el elemento 14. No tiene hermana (`PLAN` §5.2), así que la familia se mide sólo contra LC-00: comparte el fondo crema, el cartel verde de la pregunta, las pastillas oscuras del mapa-simple y la DejaVu Sans. **No hay hallazgos P0, P1 ni P2.**

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Dirección de la corrección |
| --- | --- | --- | --- | --- |
| H1 | P3 | La caja 5 cita sólo T-N6.2.2, pero su pregunta es la de T-N6.2.1 («¿Cómo hago que la base corra igual en dos equipos sin instalarla?», `ART:L1314`). Lo mismo pasa con la caja 11: la pregunta es la de T-N6.6.1 (`ART:L1328`), y la etiqueta dice sólo «U-N6.6 · opcional». | `def.json:511` «U-N6.2 · T-N6.2.2»; `def.json:828`; recorte `r3-cajas5y8.png` | «U-N6.2 · T-N6.2.1 y T-N6.2.2»; «U-N6.6 · T-N6.6.1 · opcional» |
| H2 | P3 | La cabecera de la parte 3 dice «después de U-N5.4». Para el novato es un código sin nombre, y es la única cabecera que nombra una unidad de otra guía. | `def.json:778`; recorte `r4-parte3.png` | «…después de la integración contra PostGIS real (U-N5.4)» (título de la ficha, `ART:L910`), o dejar «con la guía 2» y quitar el código |
| H3 | P3 | La flecha de la guía de instalación al destino (K11-12) cruza a lo ancho la franja «Con la guía 2», debajo de la CI. A primera vista, el camino al sistema desde cero parece pasar por la guía 2, y no es así: U-N6.5 cierra la parte 2 (`ART:L1304`). | `def.json:1113` (K11-12); pantalla, y ≈ 1195 | Llevar el tramo por debajo de las franjas, o bajar el contraste de la franja 3 en ese tramo, o un rótulo chico sobre la flecha. Lo decide el aplicador; es un matiz de lectura |
| H4 | P3 | En las cajas 5 y 8, la punta del conector (K5-6, K8-9) entra pegada al «→» propio de la caja, 25 px más abajo. Se ven dos flechas casi juntas, desalineadas. | recorte `r3-cajas5y8.png`, borde izquierdo de las dos cajas; `def.json:1065`, `def.json:1089` | Que el conector entre a la altura del «→», o que entre por arriba de la caja, como entran las flechas verticales |
| H5 | P3 | La leyenda de franjas deja un «·» colgando al final de las dos primeras etiquetas, antes de la muestra siguiente. | recorte `r1-leyenda.png`; `def.json:949` «Antes de la guía 1 ·» | Quitar el «·» de los textos: las muestras de color ya separan |
| H6 | P3 | En LC-00, el complemento de entorno es un «parador» azul (`#1D3F6E`) con la insignia N6. La LG-ENT tiene el color en la paleta pero no lo usa en ninguna forma, así que no hay nada que la ate a su caja del mapa del conjunto. | `def.json:49` «parador» (una sola aparición); LC-00, caja «Complemento · Entorno» | Una insignia «N6» o una franja azul parador junto al antetítulo «Complemento de entorno (N6)» |
| H7 | P3 | Sobra espacio. El tercio de abajo de las cajas 3, 6, 9 y 10 queda vacío, igual que la franja 3 debajo de la CI y los ~140 px de arriba del destino. Se lee bien, pero la lámina se ve rala al lado de LC-00. | pantalla: cajas 3 (y 920-1020), 6, 10 (y 1220-1330); franja 3 (y 780-1340) | Achicar el alto de las cajas o subir un nivel el cuerpo de las pastillas. Al hacerlo, mantener verde el verificador (texto y superposición) |

## Lo que se comprobó y está bien

- **Inventario:** título, pregunta de apertura, cajas 3 a 13, flechas, leyenda de franjas y nota al pie, todos con el texto de la tabla del concepto. PR y CI van expandidos (V-NOV).
- **Qué se ve primero:** el destino es la caja más grande y va a la derecha; el repositorio va a la izquierda; hay tres franjas, una por parte.
- **`ART`:** las unidades y los temas de las etiquetas existen. «Ensayo de E4 entre pares» está en `ART:L1331`. La cláusula E4 viene de Trazado §1 (`PA:L205`) y está declarada en D6.
- **Legibilidad en impresión:** en los recortes, las etiquetas grises U/T y las siglas al pie se leen con nitidez (≈ 40 px de alto a 300 ppp).
- **Rótulo:** «LG-ENT · borrador para la revisión de quien pidió · 2026-12-08», como pide la carta.
- **Privado:** ni hosts, ni MyAI, ni PushDispatch, ni `IA.Knowledge.Base`.

## Recortes

En `recortes-revision/`: `r1-leyenda.png` (3600×450+120+2970), `r3-cajas5y8.png` (1500×620+1090+960) y `r4-parte3.png` (700×300+3040+640), todos sacados de `LG-ENT.png` con `magick -crop` (regla 5).
