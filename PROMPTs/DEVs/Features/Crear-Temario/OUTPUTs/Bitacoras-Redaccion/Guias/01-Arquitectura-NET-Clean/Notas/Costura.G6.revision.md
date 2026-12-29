Método: revisor de costura (carta 027 §2.2), fase 1234, G6 (U-N2.9, U-N3.1, U-N3.2) · 2026-12-09 10:2x

# Costura G6 · revisión

**Veredicto: OBSERVADA.** El ejecutor no corrió nada y no dejó `Costura.G6.ejecutor.md`: el turno 1176 quedó en cola (i9dev sin techo) y el proceso terminó; `g6-1234/out/` está vacío. Sin contenedores `guias-g6*`.

**Remisiones (Edit, sólo esas líneas).** U-N1.10 L10 y L1359: `[U-N3.1](#u-n3-1)` pasa a `[T-N3.1.2](#t-n3-1-2)`, parte 4 (1215, EJ-N1.20, 12a). G2 ya había cerrado con CONFORME. El ancla `u-n2-5` existe (U-N2.5 L1): no se cambia nada. Las remisiones por id de los tres capítulos apuntan a algo que existe. Las de N5 a N13 llevan `<!-- etapa 6 -->`.

| Pendiente | Estado |
| --- | --- |
| `AltasConDao.cs` L11, «las usings» | Hecho en `RG/`; la copia de U-N2.9 es igual |
| Revisión de EJ-N2.17 y EJ-N3.2 | Fijada `264647b`. Ojo: `AltasConDao.cs` cambió después; al commit, se actualiza |
| EJ-N1.20 H1/H6, comentarios y README en `RG/` | Hecho, igual en U-N3.1. **No se volvió a correr el paso 2** |
| EJ-N1.20, orden del paso 7 en `SALIDA.md` (y la espera, opcional) | No hecho: sin corrida |
| U-N3.1: `[Required]`, `rn9999`, alta sana por `curl`, tramo sin código | No hecho: sin corrida |
| U-N3.2: sin `ProducesResponseType` (H4), `null` (H6b), `required` (H3), `ClockSkew` (H12) | No hecho: sin corrida |
| `EJ-N3.6/SALIDA.md` paso 4 (24 → 23) | Hecho |
| `EJ-N3.6/SALIDA.md` L48, «El 200 sale del tipo que devuelve la acción» (H4) | No hecho: falso, los dos 200 están declarados; espera la corrida de H4 |
| EJ-N3.1 y EJ-N3.4, «Ext pendiente» (P-7) | Hecho en el texto |
| EJ-N1.20 sin revisión en U-N3.1 L398 y L665 | Al commit (`822ea31` + lo de hoy) |
| «Por omisión» en U-N3.2 (1214, U-N3.4 P2) | **No se aplicó.** «Política por omisión» = `FallbackPolicy` sale 13 veces en la prosa. También en el mermaid L706, en `SeguridadDeCadaOperacion.cs` L9 (copiado en L744), en README y `SALIDA.md` de EJ-N3.6 y 5 veces en U-N3.3. U-N3.4 L766 dice que U-N3.2 y U-N3.3 la llaman así. Cambiar sólo U-N3.2 deja esa frase en falso y el capítulo distinto de `RG/`. Va de una vez a «de respaldo» en U-N3.2, U-N3.3, U-N3.4 L766 y `RG/` (código y `SALIDA.md`, con corrida). Hay que coordinarlo con G8 o con el barrido |

**Marcas.** Sin «ola 3», sin comentarios a la presidencia y sin comentarios HTML en prosa (el de U-N3.2 L559 está en código). Quedan 6 «pendiente de corrida» sin corrida: U-N3.1 L388, L777, L1315 y U-N3.2 L61, L530, L1271. Se quitan con las corridas de arriba.

**Código.** 21 bloques con archivo nombrado, contra `RG/` del día: iguales. En U-N2.9, los fragmentos A y D están sin la sangría de clase y la B, con `// …`. Los bloques de U-N3.2 están literales en `RG/`.

**Bitácora en `RG/`** (`grep` en EJ-N1.20, EJ-N2.17, EJ-N3.2, EJ-N3.3, EJ-N3.6 y EJ-N3.16): nada. `Bitacora.cs` de EJ-N2.17 es código del ejemplo.

**Para cerrar G6:** un ejecutor con turno (SDK y PostGIS) que corra lo de las filas «no hecho» y escriba su nota.
