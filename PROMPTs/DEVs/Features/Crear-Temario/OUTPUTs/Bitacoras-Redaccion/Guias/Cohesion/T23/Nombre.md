# T23 · nombre: «SDD continuo» pasa a «SDD ágil» (D113)

2026-12-20 17:26. RG: rama `construccion/2.6`, HEAD `565c482`, status al empezar: `?? Guias/Complemento-CDD/`. Respaldo en scratchpad `t23-respaldo/nombre/`.

## Fuentes (OUTPUTs/)
- `BR/Guias/05-Desarrollo-Con-SDD/U-N8.0.md` L18, L370 (más la línea del porqué), L416.
- `Cohesion/armado/armar.py` L310-316: «Variante: SDD ágil (origen público…)» más la línea del porqué (sale en guía 5 L70).
- `Laminas/LG-05-…/LG-05.def.json`: L4 versión 2.2, L52 título, L387 rótulo «LG-05 2.2 · pizarra · 2026-12-20».
- `Generadores/verificar_lg05.py`: L50 ROTULO, L132 comentario, L154-155 pide «Variante: SDD ágil».
- `LEEME.md`: título 2.2 y fila 2.2 en el control de cambios.
- Regenerados: SVG con `lg05.py`, PNG con `armado/laminas/render.sh` (2400 × 8995 y 3600 × 13493). `verificar_todas.py LG-05`: VERDE, trece controles; con `--vacia`, ROJO (control de la lista vivo).

## RG (a mano, permitido)
- `README.md` L69; `Presentacion-001/Guion.md` L182 y L193 (más la frase del porqué, para decir en voz alta); `Laminas/LEEME.md` L42; `fuentes/recortes.def.json` L31.
- Recorte 29 regenerado con `recortes.py --pizarras OUTPUTs/Laminas LG05-paso1` (md5 cambió; dice «Variante: SDD ágil»). `verificar.py --pizarras … --prohibidos` (lista V2 en memoria, por tubería): RESULTADO ok, 0 FALLA. Nota: `verificar.py` rechaza la tubería por `isfile`; se corrió con ese chequeo aceptando `/dev/fd/`, sin tocar el script.

## No cambiado, y por qué
- `RG/Guias/05-…/Desarrollo-Con-SDD.md` (L70, L91, L443, L489), `LG-05.def.json` y `LG-05.svg`: los escribe el armado (`armar.py` y `laminas_rg.py`); no lo corrí para no pisar el trabajo en paralelo del temario 2.3. Al armar, salen con «SDD ágil».
- `CHANGELOG.md` L65: historia publicada; la entrada 0.5.0 la escribe otra parte.
- Notas, diffs y `antes-cierre/` de la guía 5; `arreglar_laminas.py`, `leeme_1163.py` y `presentacion_1163.py` (de una sola vez, ya corridos): historia de la bitácora.
