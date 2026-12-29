Tipo: lector de la cohesión (1163), guía 1, tramo 7 de 12 · 2026-12-10
Leído: U-N3.2, U-N4.1, U-N4.9 (288.453 car.); `TR` §1-§2, `PLAN` §4.2, Aplicacion-Cruces, Pendientes-Presidencia-G1.

| # | Tipo | Dónde y cita | Propuesta |
| --- | --- | --- | --- |
| 1 | NE | U-N3.2:L1403 «la API pide un token Bearer» contra L1656 «el panel consume la API con su cookie» (U-N3.3 elige la cookie) | Una línea en la apertura (L6): el panel usa cookie (U-N3.3); el Bearer es para clientes de afuera y pruebas. PEND 1146 H1: a medias |
| 2 | NE | U-N4.1:L535 Bueno «El modo una vez, en `Routes` y `HeadOutlet`» contra U-N4.9:L715 Malo «la app entera interactiva» y L93 | Condicionar la fila de U-N4.1: sólo si todas las páginas son interactivas; con páginas estáticas, como el ingreso, va por instancia (T-N4.9.1) |
| 3 | NE | U-N4.1:L537 Malo «El modal de la plantilla, en inglés» contra U-N4.9:L175 `<ReconnectModal />` y L230 «el ejemplo no la tocó» | Decir por qué el cascarón no lleva el aviso de EJ-N4.4, o cambiarlo (Corridas-Pendientes) |
| 4 | VOC | `FallbackPolicy`: «política por omisión» en U-N3.2:L699, L705, L718 (13 veces); «política de respaldo» en U-N3.4 (35), que usa «por defecto» para otra (U-N3.4:L77) | U-N3.2 dice «política de respaldo (`FallbackPolicy`)». PEND 1214: vigente |
| 5 | VOC | «Token»: credencial en U-N3.2, variable de CSS en U-N4.9:L57 | En el glosario: «token Bearer» y «token de diseño» |
| 6 | VOC | «repositorio de ejemplos» en U-N3.2:L24, L300 (7 en la guía) contra «repositorio de guías» (133) | Unificar en «repositorio de guías» |
| 7 | REM | U-N3.2:L79 `[U-N13.8](#u-n13-8)`; `grep -rn 'id="u-n13-8"' BR/Guias/` da 0 (es la parte 2 de la guía 7) | Sin enlace, «A CONSTRUIR», hasta su pasada |
| 8 | PEND | EJ-N3.4 «Ext pendiente» en U-N3.2:L28, L617, L671, L1395, L1646. `ls-tree origin/main Guides/RestAPI` de Lab-Documentos (`ed622b1`, 9/12, tras el fetch) da 0 | Vigente: sale de la guía, como dice la 1214 |
| 9 | NE | U-N4.9:L1222 «tres hoy; cuatro cuando se sume la del foco» contra L1857 «las cuatro tienen prueba» | Quitar el resto viejo |
| 10 | NE | `ART` a la vista en U-N3.2:L13, L75, L1656, L1673. `MS-RM` se usa en U-N4.1:L37 y se define en L589 | Enlazar `00-Temario/` (decisión 7); definir la sigla en su primer uso |
| 11 | PAR | U-N4.9:L93 vuelve a citar «The default render mode is Static» y «Prerendering is enabled…», ya en U-N4.1:L45 y L37 | Resumir en una línea y remitir a T-N4.1.1 |
| 12 | PAR | Archivos de apoyo enteros (carta 026 §3, línea 3): `panel.css`, U-N4.9:L1331-L1575 (10.683); `Fuentes.cs`, L1577; `ApiSinBase.cs`, U-N3.2:L534. Secciones de más de 30.000: T-N4.9.1 46.173, T-N4.1.1 45.775, T-N3.2.1 39.765, T-N4.9.3 39.721 | Remitir por ruta a `RG/`. Subdividir: ya en `ERR`:L88 (T-N4.9.1, T-N4.1.1) |
| 13 | Corrida | U-N4.9:L1134 «El botón del cajón… se ve: es un defecto de `panel.css`»; U-N3.2:L1644, Scalar en un navegador, SIN VERIFICAR | A `COH/Corridas-Pendientes.md` |
| 14 | PEND | 1146 y 1235: navegador de U-N4.9 (L23), menú por foco, hojas aisladas y foco (L69, L1763), el `<span>` de EJ-N4.4 (`grep 'escribiste'` da 0) y su navegador (L497) | Hecho |
| 15 | PEND | Errata a T-N4.9.1 y `ENM-E` E1 (`ERR`:L57); marcas `<!--Blazor:` de U-N4.1 | Vigentes: van a la errata y al armador |

Sin hallazgos de V1, V2 ni la 1397: `grep -n` de «SDD estándar», «del PO», «quien pidió», los hosts, las rutas, `ID-1`, `I5`, `EJ-N12.26` y `EJ-N5.13` en los tres capítulos da 0.

**Lo más grave:** 1, 2 y 3. Son contradicciones que el pasante lee seguidas, en este orden. La 1 cambia cómo entiende quién llama a la API; las 2 y 3, qué se toma como modelo del panel.
