Método: aplicador de la errata del cierre (carta 037 §3.4; D7 y D22) · 2026-12-10 · sin cómputo · Diff: `diffs/cierre-errata.diff`

## 1. ART (sigue en 2.1.3; fila fechada en §12, L1859)

- L772 T-N2.9.4 y L1070 T-N11.3.4: de A CONSTRUIR a escritos, con contenido y pregunta tomados del capítulo (U-N2.9 §2 y U-N11.3 §2) y su ejemplo.
- L738 U-N2.9: EJ-N2.17 y EJ-N2.18. L1053 U-N11.3: suma EJ-N11.17.
- Estado (L6), L386 (§4.1) y la tabla de capas de §5.5 (L1116): sin «A CONSTRUIR» para estos dos temas.
- §6: N11 suma EJ-N11.17 `09-Prompt-Estructurado/` (L1516). Carpeta EJ-N2.18 `EJ-N2.18-Niveles-De-Aislamiento/` en N2 (L1549).
- Recuento: 202 ejemplos (63 E, 24 E\*, 4 Er, 3 Ext, 2 Ext pendiente y 106 A CONSTRUIR; L1518). La lista (L1538) dice «(106)»: decía «(97)», que era la cuenta de la 2.1.2, aunque la lista ya sumaba 104. También cambian las citas de esa cuenta en L273, L1565 y L1615.
- Comprobado: 98 U y 342 T distintos, los mismos de antes. Los 8 U repetidos ya estaban en la copia previa (fichas en varias tablas).

## 2. Trazados

- Guía 1: §2 L176 (T-N2.9.4); §3 fila 24, L303 (secciones .9.1 a .9.4; EJ-N2.18 AC; fuente PostgreSQL 18 §13.2; largo medido 43 mil); el encabezado de §3 dice «EJ-N2.14 a 2.18»; control 1.5 (L497). Además, la fila 1.4 estaba pegada a la 1.3 con `||` y se separó.
- Guía 4: §2 L68 (T-N11.3.4; «dieciocho secciones»); §3 fila U-N11.3, L102 (EJ-N11.17 AC, que se presenta en T-N11.3.4; las tres páginas abiertas en la 1398; 26.300 caracteres); control 1.3 (L325).

## 3. Para el armador de láminas (corre después)

- **LG-01:** la §2 da 37 unidades y **124 temas**. `verificar_lg01.py`:L143-L144 espera 123: da rojo. El paso 24 tiene que listar T-N2.9.4 (L135-L136 compara los temas de cada paso). `LG-01.def.json` y `lg01.py` no la tienen.
- **LG-04:** la §2 suma T-N11.3.4. `verificar_lg04.py` (cobertura, L141-L146) pide que esté en la definición, dibujada y escrita. `LG-04.def.json` y `lg04.py` no la tienen: da rojo.
- `traces` de la guía 4 (`Trazado.md`:L237) no la nombra. Con `armar.py`, que arma los traces desde el contenido, no hace falta tocarlo. H-1 en los traces de la guía 1 queda para el armador (D22).

## 4. Corridas y BLOQUEO

No hace falta ninguna corrida y no se sumó ninguna fila a `Corridas-Pendientes.md`. Sin BLOQUEO. No se tocaron `RG/` ni los archivos de otros roles. No hay commit.
