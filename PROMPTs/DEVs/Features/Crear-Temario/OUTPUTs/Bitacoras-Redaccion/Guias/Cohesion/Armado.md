Método: carta 037 §3.5 y decisiones 5 a 8 y 13; despacho 1163 · Fecha: 2026-12-10 · Quién: armador (fase 1163)

# Armado de `RG/Guias/` y de `00-Temario/`

Scripts, salidas (`salida/*.json`) y diffs en `COH/armado/`. Sin commit ni push.

## 1. Las notas de la 1325 y la errata §3 (antes de copiar)

| Nota | Arreglo | Prueba |
| --- | --- | --- |
| LG-06: el gateway, fuera de «Tu máquina» | El generador suma el tipo `recuadro`; el gateway y la red interna van adentro. LG-06 2.2 | Control 12 nuevo; falla plantada (gateway afuera): rojo |
| LEEME de la LG-06, renglón 7 | Medidas leídas de los PNG: 2400 × 10922 y 3600 × 16383 | `leeme_1163.py` |
| `verificar_lc00.py` y `verificar_lg05e.py`, verdes con la lista vacía | Ahora rojo, con mensaje | `verificar_todas.py --vacia`: rojo; con la lista, verde |
| LG-03 no dice qué es C | La nota 20 dice «C es el desarrollo con SDD de la guía 5, con Spec Kit…». LG-03 2.2 | Control 14 nuevo; falla plantada: rojo |

También: la decisión 13 en LG-05E 1.4 (título «Guía 5 · C · SDD (Spec Kit)» y la línea de qué es Spec Kit), LG-03 y LC-00; la decisión 6 en LG-05 2.1 («Variante: SDD continuo»). El rótulo de las doce pierde «quien pidió». Hice lo mismo con la nota de entrada de la LG-08, la rama de la LG-01 y la leyenda de la LG-MAP (regla 1). En la LG-06, `LG06_PRIVADOS` vacía también da rojo, y el control 1 acepta T-N12.3.6 en el trazado. Los LEEME lo asientan. Renders de 1 a 8 s, sin BLOQUEO. Resultado: once verificadores verdes con la lista y la LG-05 en rojo (§4).

**Presentación 001:** guion, LEEME y los recortes 02, 16, 17, 28 y 29 regenerados. El 28 tenía texto cortado, porque la LG-05E cambió en la 1251: su zona se corrió a y = 2838. Verificador: `ok`.

## 2. Por pieza: archivos, caracteres y remisiones reescritas o con ruta

| Pieza | Documento(s) | Caracteres | Remisiones | Plantillas |
| --- | --- | --- | --- | --- |
| Guía 1 | Índice común y 4 documentos (N1 a N4), más `Anexo-Mapeos-EF-Core.md` | 4.654 · 682.267 · 632.664 · 667.189 · 933.663 · 15.721 | 1 · 1.069 · 871 · 628 · 880 · 23 | falta `Plantilla-ADR.md` |
| Guía 2 | `Pruebas.md` | 639.019 | 677 | 2 |
| Guía 3 | `Desarrollo-Tradicional.md` | 411.808 | 651 | 1 |
| Guía 4 | `Agentes.md` | 419.747 | 464 | faltan las tres de `PLAN` §5.3 |
| Guía 5 | `Desarrollo-Con-SDD.md` (LG-05E, más la LG-05 complementaria) | 347.148 | 468 | 3 |
| Guía 6 | `Capa-IA.md` | 1.013.900 | 1.005 | — |
| Guía 7 (parte 1) | `Aplicaciones-Moviles-UICascaron.md` | 531.279 | 581 | 2 |
| Guía 8 | `SDD-En-Equipo.md` | 590.707 | 738 | 4, en `Plantillas/` |
| Entorno | `Complemento-Entorno-Contenedores-Git-CI.md` | 359.543 | 371 | — |
| Mapas | `Complemento-Mapas-Y-GIS.md` | 531.317 | 551 | — |

Además llevé a `RG/` el marco y las piezas de la 1160 (`02-Mapa-Conceptual/`, `03-Metodos-Y-Marcos/README.md`, `Anexos/`): las remisiones llegan a ellos (despacho 1160, L5: «La 1163 los lleva a `RG/`»). La LC-00 está en `02-Mapa-Conceptual/`. Los 12 generadores están en `tools/laminas/<ID>/`; su `RAIZ` apunta a la carpeta de la lámina. No hay `Images/` en ninguna pieza de `BR/`.

**Frontmatter armado desde `TR` §7 y las `SALIDA.md`** (decisión 5): guías 1 (índice y cuatro partes) y 4, y la 7, mientras la 1180 no lo escriba. Las demás usan su `00-Frontmatter.md`.

## 3. Pruebas

- `prueba_identidad.py`: comparé 26 documentos con los capítulos de `BR/` sin comentarios y no hay diferencias. Quedan 0 «<!-- etapa 6» y 8 marcas Blazor. Las plantillas conservan sus comentarios: son instrucciones de la plantilla.
- `comprobar.py`: hay 0 anclas repetidas y 5 enlaces rotos. Son las remisiones a `u-n13-8`, la parte 2 de la guía 7, que no está escrita: `02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md` (4) y `Rutas-De-Lectura.md` (1). Prueba aislada con cinco fallas plantadas en una copia: las cinco dieron rojo. V2 da rojo si la lista no trae sus cinco clases.
- Remisiones: 0 ambiguas. Las anclas automáticas de encabezado, sólo en el mismo documento (SIN VERIFICAR en GitHub, decisión 8).
- Revisiones: 171 «revisión `h`» pasaron a la última de la carpeta (`git -C RG log -1`). Otras 14 no tienen ruta en su renglón y quedaron como estaban (`salida/armado.json`, `sin_ruta`).

## 4. Para la presidencia

1. **El 1 % (§3.5).** En 61 de 114 capítulos y piezas, quitar sólo los comentarios ya resta más del 1 % (el máximo, 20 %, en `Estoy-Aca-Que-Aplico.md`; 124.385 caracteres en total). Entendí que la regla protege el texto visible, y la prueba de identidad muestra que no se perdió nada visible. Por eso seguí. ¿Va?
2. **V1 en el texto de los capítulos** (no lo corrijo: es de los aplicadores):
   - anclas: `Complemento-Entorno-Contenedores-Git-CI.md:L748` y 11 renglones más; `Marco-De-Referencia.md:L20` a L80 (anclas, «carta» y «fase»);
   - «quien pidió» en el sentido del dominio: `Agentes.md:L3747` y `L3787`, y `Desarrollo-Con-SDD.md:L1527`.
3. **V2:** `Presentaciones/Presentacion-001/Guion.md:L176` y `L186` nombran un repositorio privado de la lista. Alineé el texto a «la evolución» (decisión 13), pero no lo quité.
4. **`00-Temario/README.md`** (171.369 caracteres) lleva las tablas de unidades y temas de `ART` §5, limpias: sin anclas, rutas ni siglas de fuente. Cada id enlaza a su sección. No va la prosa de §5 ni las secciones §0, §1, §3, §4 y §6 a §12: limpiarlas pide redactar, y §6 trae rutas privadas.
   - Quedan 3 «quien pidió» (L148, L333 y L336) y 9 restos de la limpieza («de :», paréntesis abiertos).
   - 8 ids no tienen sección en la guía: T-N2.9.4, T-N11.3.4, T-N13.4.4, U-N13.8 y T-N13.8.1 a T-N13.8.4.
5. **Láminas:**
   - La LG-05 da rojo en cobertura contra `TR5` 2.2 (faltan T-N8.0.5, T-N8.0.6, T-N8.3.4 y T-N8.4.4). Esa cobertura ahora es de la LG-05E.
   - Con la lista vacía siguen verdes LG-02, LG-04 y LG-ENT. LG-07 y LG-MAP no leen la lista: la escriben en su verificador. Ningún verificador va a `RG/`.
6. Decisión 10: EJ-N1.16 no tiene carpeta en `RG/Ejemplos/`, y el enlace de U-N1.5 queda para su aplicador.
