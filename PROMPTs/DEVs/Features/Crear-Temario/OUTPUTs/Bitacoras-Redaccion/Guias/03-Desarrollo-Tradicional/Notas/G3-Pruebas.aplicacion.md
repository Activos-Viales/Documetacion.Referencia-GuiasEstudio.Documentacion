Método: aplicador del capítulo (carta 019 §2.5; despacho 1151) · 2026-12-09 · cada hallazgo cotejado con su fuente antes de aplicarlo

# Capítulo 8 (G3-Pruebas) · Aplicación

**Aplicados (12 de 12; ninguno rechazado).**
- **H1, ampliado.** Columna nueva «Vista en rojo» en la tabla de 8.1, y el párrafo de 8.4 con la cita de la lista de control de T-N5.6.1 (U-N5.6:L408). Medí más que la revisión: `grep "Failed.*<prueba>"` sobre las `SALIDA.md` de `Ejemplos/`. Las de TC-201, TC-202 y TC-208 fallaron en EJ-N3.3:L618, L676 y L942, EJ-N1.13 (paso 3) y EJ-N1.17:L265 y L304: «sí, en la guía 1». No encontré el rojo de TC-205 (`Crear_con_el_destino_antes_del_origen`), ni el de TC-203, TC-206 y TC-207: «no, en las salidas leídas», SIN VERIFICAR. TC-205 se suma a lo que la revisión nombraba.
- **H2.** «con las historias del compromiso», y se ejecuta «al cierre del compromiso» (U-N7.6:L55: el período va de un Encuentro al siguiente).
- **H3.** «Qué deja» pasa a «de dónde sale cada campo». Hay un párrafo nuevo para los campos 6 (informe de EJ-N5.9:L9; `global.json` 10.0.403), 7 (`FPT:L761-L762`, cotejado en `fbc6653`; EJ-N5.10) y 8 (tarea 4, `FPT:L623`). Desvío: el campo 8 remite a T-N5.7.3, como pide el comentario de la plantilla, y no a T-N5.7.1. El plan lleno de B (ID-2) no se nombra: queda para la etapa 4.
- **H4.** La línea va después de la tabla, no adentro de la fila, para no agrandar la celda. Cita `FPT:L1950-L1953`, cotejada, y R-2 (EJ-N7.10:L116).
- **H5, H8, H9, H10 y H12**, como los dirigió la revisión. El anexo de H10 está en T-N5.6.1 (U-N5.6:L366). U-N8.4 va con `<!-- etapa 6 -->`.
- **H6.** La ruta `Test-Cases.md` y `Test-Plan.md`, en `82b2fe1`, con la fecha. Medí HEAD `19fa5b9` y el último commit de los dos, `82b2fe1` (2026-09-28). *Test Plan* va a las Fuentes de 8.3.
- **H7.** EJ-N7.8, EJ-N7.10 y EJ-N5.6 en la cabecera de 8.3. EJ-N5.6 remite a T-N5.6.1, su tema dueño (Trazado G2:L93, y como lo hace U-N5.7:L24), con «aquí, *Test Plan*», y no a T-N5.7.1.
- **H11.** La línea va en 8.4, con [T-N7.6.5] (ancla en U-N7.6:L505), las 51 h y los dos tutores de EJ-N7.10:L91.

**Pendiente de corrida (para la presidencia).** Ver fallar las pruebas que cubren todo TC-203, TC-205, TC-206 y TC-207: un cambio de una línea en una copia, y registrarlo en `SALIDA.md` de EJ-N5.9. Si se corre, la columna de 8.1 y el párrafo de 8.4 cambian a «sí».

**Para la cohesión.** El comentario del campo 1 de `Plantilla-Plan-De-Pruebas.md` (guía 2) dice «historias del período». En la guía 3, el plan cubre el compromiso. No lo toqué: es de la guía 2.

**Caracteres finales (`wc -m`).** Apertura 2.978 · 8.1 4.329 · 8.2 3.363 · 8.3 4.536 · 8.4 4.123 · archivo 19.329. Antes eran 16.559: suben 2.770 (+17 %, contra el +7 % que estimó la revisión), por H1 ampliado, H3 y H4. Todo queda debajo de los 11.000 por sección, por diseño (decisión 8). Sin P0. `grep` de IDEA, SAER, Knowledge y hosts: vacío.
