# D37 · armado · 2026-12-10 23:56 · HECHO, con LC-00 en BLOQUEO

**Al empezar (23:55):** HEAD `9bf0c52`; status vacío; ningún V015 «EN CURSO». Notas: lc00 BLOQUEO, con la lámina igual a `version-2.1/` (cmp de los 7 archivos); lgs hecha.

| Script | rc | Resumen |
|---|---|---|
| armar.py | 0 | 27 documentos · 12 copias · 0 sin destino · 0 ambiguas · 0 ids repetidos; 159 revisiones, 6 por D10. Ningún Guias/*.md cambia |
| laminas_rg.py | 0 | 12 «generador reproduce el SVG»; ningún BLOQUEO; laminas.json a las 23:55:50; quedan 0, v1 gen 0 en las 12 |
| temario.py | 0 | 171706 caracteres · ids sin destino 6 · V1 0 · restos 0 · reescrituras 6; 00-Temario sin diff |
| prueba_identidad.py | 0 | 26 documentos · 0 distintos · 0 «etapa 6» · 0 comentarios · 8 Blazor |
| comprobar.py | 1 | V1 7 en 3 archivos (D11) · V2 3 en Guion.md (D13) · 0 rotos · 0 repetidas: lo de antes |
| armar.sh / --comprobar | 0 / 0 | 287874, 106984, 94216; rótulos 42/9/9; 0 rotos, hosts, comentarios; orden igual; los .md idénticos (md5) |

**Cambian en RG/ (status --porcelain, todas M):** `01-Marco-De-Referencia/Marco-De-Referencia.md`, `02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md`, `02-Mapa-Conceptual/Rutas-De-Lectura.md`; `Guias/01-…/LG-01` y `Guias/02-Pruebas/LG-02` y `Guias/05-…/LG-05` (def.json, svg, png, pantalla.png); `tools/laminas/LG-01/lg01.py`. Ningún renglón de revisión.

**Comprobado:** cifras nuevas en 01 (L213 «de la 1 a la 8») y 02 (Rutas L3; Estoy-Aca «5 · SDD (Spec Kit)», 2 filas). SVG y PNG de LG-01/02/05 en RG iguales a LAM.

**BLOQUEO (LC-00, heredado):** 02-Mapa-Conceptual/ no tiene la LC-00 nueva ni el README nuevo: LC-00 es la 2.1 (svg y png iguales a `version-2.1/`) y el README no cambió (último commit `e06c32b`).

## Para la presidencia
- El mapa se contradice: README L72 «ocho guías… 98 unidades», y la lámina, «7 guías · 2 complementos · 91 unidades»; README L87 «5 · Desarrollo con SDD».
- La preliminar vuelve a copiar LG-01 y LG-02 pantalla a su Images/ (fuera de RG).
