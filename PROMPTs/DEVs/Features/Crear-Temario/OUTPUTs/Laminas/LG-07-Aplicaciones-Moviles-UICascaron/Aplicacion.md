# Aplicación de la revisión de LG-07 2.0 · pizarra (carta 018 §3, fase 1187)

Aplicador de LG-07, 2026-12-08. Se aplican los 9 hallazgos de `Revision.md`; ninguno se rechaza. La 1.1 sigue en `version-1.1/`.

| # | Qué se hizo | Ancla o motivo |
| --- | --- | --- |
| H1 | Aplicado. `elementos_del_trazado()` lee los 18 de la §6 del trazado. El control 2 da rojo si la definición no los copia igual o si uno no se dibuja. | Prueba (b) sobre copias: rojo, 2 fallas; sólo con `concepto` cambiado: rojo, 1 falla; sin cambios: verde. Queda en el `LEEME`, «Verificación». |
| H2 | Aplicado. Paso 8: «→ guía 1, U-N4.10 (bundle JS) y U-N4.9 (lista del día)». Paso 7: «→ guía 2, T-N5.7.1 (fila del puente en el plan)». | `Trazado.md` §4 (filas de la guía 1 y la guía 2). |
| H3 | Aplicado con el texto propuesto, cerrado con «del paso 5 (T-N13.5.3)». D4 del `LEEME`, reescrita. | `ART:L1273`; el trazado §5 da «corrección hacia adelante o retirada». |
| H4 | Aplicado. Paso 5: rama «Al verificar el índice» con «Firma mal: ROJO» y «Firma bien: VERDE». Salen de la caja los dos renglones de rojo y verde, y el elemento 8 pasa a la caja VERDE. Paso 6: «Cada acción tiene su clase», con SoloLocal, Encolable y SoloEnLinea en lista. La rama de hospedaje del paso 3 no se dibuja: ya está como malo y bueno y como nota. | Lo que hace cada clase: `MFG:L1346-L1348` en `e63fe48`, la fuente de T-N13.6.4. Con los rótulos «firma mal / firma bien» al lado de la flecha, en 540 px se leían como una sola frase (recorte `apl-paso5`): por eso van dentro de la caja (D12). |
| H5 | Aplicado. Nuevo arco: «cómo se desciende desde un panel que no anda sin red hasta un toque que deja el hallazgo en la API de la guía 1: el contenedor que se instala por tienda, el contenido que llega por el canal firmado, el puente, la espera sin señal y la compuerta». La franja vacía la ocupan las siglas (H7). | Los títulos de la §2 del trazado. |
| H6 | Aplicado. Paso 4: la declaración literal, con `"capabilities"` y el `rango` de cada entrada (17 renglones). Paso 2: suma `var s = builder.Services;`. | `git show e63fe48:Demo/src/UICascaron.Content/declaracion-del-contenido.json` y `MauiProgram.cs:L26`, cotejados hoy. |
| H7 | Aplicado y adaptado: las siglas van en la cabecera, «Las siglas de la pizarra», y no en la leyenda, porque RL-6 aparece arriba. E5, PdC-8, RL-6, RL-5 y RL-4, PPS, PR, runner, CI y Diagnóstico. El texto del elemento 15 no cambia. | `ART:L167`, `L1500`, `L429-L434` y `L130`; T-N13.2.3. D13. |
| H8 | Aplicado y adaptado: en vez del permiso de cámara, que ya es el ejemplo del paso, el malo y bueno usa el criterio citado. Malo: «Un solo registro para todo: MauiProgram registra también los servicios del contenido». Bueno: «Dos registros: MauiProgram, los del contenedor (AddSingleton); el Program.cs del contenido, los del puente (AddScoped)». | `ART:L1287` (criterio de U-N13.2), T-N13.2.1 y T-N13.3.5. |
| H9 | Aplicado. La rama tiene una línea continua desde la caja, y el rótulo queda a su izquierda. La flecha de cada vuelta (pasos 5 y 6) sale de su rótulo. | Recortes `apl-paso1`, `apl-paso5` y `apl-paso6`. |

**El generador.** `rama()` admite `opciones` en «columnas» o en «lista»; `vuelta()` dibuja la flecha desde el rótulo; se suman `orden_centro` y `arco.siglas`. El paso 1 no cambia de contenido.

**Lo que se corrió.**
- `python3 Generadores/lg07.py` y `python3 Generadores/verificar_lg07.py`: **VERDE**, 11 controles, 8 de 8 unidades y 32 de 32 temas, 227 cajas, 493 renglones y 20 conexiones.
- Lienzo de 2400 × 6523 px.
- Render con la regla 5: pantalla, 2400 px en 1,5 s; impresión, 3600 × 9785 px en 2,5 s.
- Se miró por recortes (`recortes/apl-*.png`): la cabecera, los pasos 1, 2 y 4 a 8, y el pie.
- Nada privado: el control 7 pasa en la definición y en el dibujo.

**El `LEEME.md`.** Al día: el molde, las zonas, la cobertura, cómo se genera, la verificación (con la prueba del control 2) y D4, D12 a D14. Suma la fila 2.0 al «Control de cambios».
