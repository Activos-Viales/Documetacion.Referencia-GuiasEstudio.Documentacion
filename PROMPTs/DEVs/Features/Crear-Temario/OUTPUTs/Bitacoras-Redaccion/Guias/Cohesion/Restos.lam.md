# Restos · lam (D45, marcas «A CONSTRUIR»)

2026-12-12 17:30. Al empezar: HEAD `5b1cb19`; status vacío. Al terminar, el status sigue vacío: no copié nada a RG/.

**Control nuevo:** `armado/laminas/marcas.py`, que corre `verificar_todas.py` en cada lámina (un renglón más; cada rojo dice la lámina, el elemento, lo que nombra y la cadena). Construido sigue la regla del obrador. Una pieza está publicada si tiene su carpeta en `Guias/`; la «guía aparte» da rojo si todas las del temario están publicadas. Las excepciones van en la definición (`excepciones_a_construir`, con motivo). Una excepción sin motivo o que no se usa da rojo.

**Marcas en rojo por lámina, antes → después** (marcas en total entre paréntesis): LG-01 30 → 0 (36 → 6) · LG-02 1 → 0 (2; excepción N7) · LG-05E 1 → 0 (1 → 0) · LG-07 1 → 0 (2; excepción T-N13.8.4) · LG-08 1 → 0 (1 → 0) · LG-ENT 0 (1) · LG-MAP 0 (1) · LC-00, LG-03, LG-04, LG-05 y LG-06: 0 (0).

| Cambio | Dónde |
| --- | --- |
| 30 cajas «A CONSTRUIR» → «existente(s)», como las vecinas; rótulo 2.2 · 2026-12-12 | LG-01 (def, verificador, LEEME) |
| Rótulo 2.0 · 12-08 → 2.1 · 12-12; excepción N7 | LG-02 (def, LEEME: fila 2.1 y «Marcas») |
| «→ guía aparte, A CONSTRUIR» → «→ guía 8»; control 12 acepta la remisión a la guía 8; rótulo 1.5 | LG-05E |
| Excepción T-N13.8.4 (EJ-N4.18; la marca es la pregunta U-2); rótulo 2.1 | LG-07 |
| «El caso: A CONSTRUIR» → ejemplo ILUSTRATIVO con la idea y el veredicto de EJ-N14.4 (needs-clarification); rótulo 1.1; controles 11 y 14: forma del trazado, con versión y fecha de la definición | LG-08 |
| «la parte de la matriz de EJ-N5.12: A CONSTRUIR…» → «está en EJ-N8.9 (AC, guía 5), corrido el 2026-12-09», la forma de U-N5.8 L23 | `02-Pruebas/00-Frontmatter.md` (no está en U-*.md) |

**Verificadores:** las 12, verde (LG-05E con `LG05E_SPECKIT`, clon en 37ab63b). `--vacia` en las 5 cambiadas: rojo. PNG mirados donde cambiaron (cajas de LG-01, remisión de LG-05E, caso de LG-08, rótulos): se leen bien. **Falla plantada:** en `LG-02-Pruebas.prueba-restos`, X2 «(A CONSTRUIR)»: el verificador de la lámina, directo, da verde; `verificar_todas` da rojo: «X2 · EJ-N5.7 (construido)». En `LG-08….prueba-restos`, «El caso: A CONSTRUIR»: rojo, «EJ-N14.4 (construido)». Las copias, borradas. Pruebas aisladas en memoria (9 casos): sin excepción, sin motivo, excepción sin uso, guía aparte, guía 5, id no construido, trozo con id, borde EJ-N1.1/EJ-N5.70. Todas dan lo esperado.

**Inventario:** `Restos.lam.inventario.md`: 62 marcas, 59 de clase (a) y 3 de clase (b).

## Para la presidencia
1. Viejas (b): U-N1.5 L736 y L805 (el caso de uso del bacheo está en EJ-N4.11), U-N3.1 L53 (el PUT de tramos está en EJ-N4.20). A revisar: U-N2.5 L91 y L638 (ID-1 lo hace; la frase dice «de esta guía»). El marco, Caso-De-Estudio HC-5 L130, dice «el caso de uso y el endpoint, A CONSTRUIR»: también quedó viejo.
2. N7 de LG-02: U-N5.7 L809 da EJ-N1.11 (guía 1) como la prueba de arquitectura propia; «la versión en .NET 10, A CONSTRUIR» puede estar vieja. Quedó como excepción.
3. LG-01 dice «existente» de EJ-N1.6/1.8 y EJ-N2.2/2.3, que no tienen carpeta: vienen del laboratorio. No se tocó.
4. Al LEEME de LG-05E le faltaba la fila 1.4. El rótulo de LG-08 sigue con «borrador». La definición de LG-02 trae `estado` con «quien pidió».
5. Sin `LG05E_SPECKIT`, `verificar_todas` da rojo en LG-05E (control 16). Venía de antes.
6. Falta que el armado copie a RG/ LG-01, LG-02, LG-05E, LG-07 y LG-08, y la guía 2.
