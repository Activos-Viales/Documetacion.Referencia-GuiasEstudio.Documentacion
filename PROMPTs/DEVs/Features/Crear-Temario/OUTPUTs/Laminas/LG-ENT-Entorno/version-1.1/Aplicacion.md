Método: aplicación de la revisión (carta `EXP2/evidencia/014`, §3.3)
Fecha-hora: 2026-12-08
Quién: aplicador de la LG-ENT

# Aplicación · LG-ENT 1.0 → 1.1

Los siete hallazgos eran P3. Se aplicaron seis enteros y uno (H7) en parte. Todo se cambió en `LG-ENT.def.json`; el generador y el verificador no se tocaron.

| # | Decisión | Qué se hizo y por qué |
| --- | --- | --- |
| H1 | Aplicado | Caja 5: «U-N6.2 · T-N6.2.1 y T-N6.2.2»; caja 11: «U-N6.6 · T-N6.6.1 · opcional». Se cotejó en `ART`: la pregunta de T-N6.2.1 es la de la caja 5 (L1314) y la de T-N6.6.1, la de la caja 11 (L1328) |
| H2 | Aplicado | Cabecera de la parte 3: «Parte 3 · la CI, después de la integración contra PostGIS real (U-N5.4)», con el título de la ficha (`ART:L910`). Se escribió «la CI» y no «la integración continua» para que entre en los 270 px de cabecera de D11 (medido: 264 px; con la sigla expandida, 324). La sigla está expandida en la caja 11 y en el pie |
| H3 | Aplicado | La franja 3 termina en y = 1760, 25 px debajo de la caja 11, en lugar de bajar hasta 2900. La flecha 10 → destino pasa ahora por el fondo crema, no por la parte 3. De paso, desaparece el vacío de la franja 3 debajo de la CI (parte de H7) |
| H4 | Aplicado | K5-6 y K8-9 entran a la altura de la «→» de la caja siguiente (`C6-F.cy` y `C9-F.cy`). Flecha y flechita quedan en una sola línea (recorte a 4961 px revisado) |
| H5 | Aplicado | Se quitó el «·» final de «Antes de la guía 1» y «Después de la guía 1» en la leyenda |
| H6 | Aplicado | Insignia «N6» en azul parador (`#1D3F6E`, 90 × 70 px) delante del antetítulo. Es el mismo icono `servicio` con que LC-00 marca el complemento |
| H7 | En parte | **Aplicado:** las cajas tienen alto por fila (590, 470 y 530 px, en lugar de 580 en todas) y las calles crecen de 85 a 160 px. Cada fila mide lo que pide su caja más llena, con un margen chico. El blanco al pie de las cajas baja de 142 a 32 px en la 3 y la 9, de 212 a 102 px en la 6 y de 142 a 92 px en la 4; en la 10 pasa de 212 a 162 px, y en la 5 y la 8 sube de 142 a 152 px. El monitor sube de 600 a 700 px y se achica el blanco de arriba del destino. **Rechazado:** subir un nivel las pastillas. Se midió (R4) con T2 en las pastillas: la caja 1·2 pide 690 px (si sube también la pregunta, 722) y no entra en la columna, mientras las demás crecen apenas unos 20 px. El vacío lo marca la caja más llena de cada fila, no el cuerpo de letra |

## Cómo quedó

- `python3 Generadores/lgent.py`: 96 formas, 113 renglones y 10 trazos (antes, 94 y 111: la insignia y su grupo, y un renglón más en la etiqueta de la caja 11).
- `verificar_lgent.py`, con la lista de términos privados por `LGENT_PRIVADOS` (nombres de hosts, el asistente privado, el sistema de despacho, la base de conocimientos privada y «de la casa»): **verde** en los 13 controles.
- Render con la regla 5: impresión, 4961 × 3508, en 1,3 s; pantalla, 2400 × 1697, en 0,6 s. Se miró el PNG de pantalla entero y dos recortes de impresión: la entrada de K5-6 y K8-9, y la insignia.
- `LEEME.md`: zonas Z0 y F3, el alto de las cajas, la entrada de las flechas, el resultado 1.1 y el control de cambios (1.0 compositor, 1.1 esta aplicación).

## Lo que queda

- La etiqueta de la caja 11 ocupa dos renglones («U-N6.6 · T-N6.6.1 ·» / «opcional»). Se lee bien y el verificador da verde; no se tocó.
- Las cajas 5, 8 y 10 siguen con un blanco abajo: la 5 y la 8, porque la caja 1·2, de su misma fila, necesita 577 px; la 10, porque la 7 pide 507. Si se quiere sacar, hay que acortar el texto de la caja 1·2, y ese texto es del concepto (Trazado §6).
