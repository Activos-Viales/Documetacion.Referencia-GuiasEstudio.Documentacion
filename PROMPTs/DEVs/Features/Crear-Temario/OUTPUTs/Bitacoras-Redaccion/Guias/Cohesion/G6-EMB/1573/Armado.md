# 1573 · Armado (etiqueta: armado)

Mar 15/12/2026, 15:07-15:12. Comienzo: `construccion/2.2`, `eee92fb`, status vacío. Respaldos: `g6emb-respaldo/armado/OUTPUTs/`.

## LG-06E
Existe el SVG: copiada la 1.1 a `Laminas/LG-06E-Embeddings/` (def, 2 generadores, SVG, 2 PNG, LEEME, 13 recortes; sin `version-1.0`). En el LEEME de `Poster/LG-06E/`, línea «La vigente es la instalada». `verificar_todas.py LG-06E-Embeddings`: VERDE · 22, 0 marcas.

Diff de los scripts (único cambio):
```
laminas_rg.py
+    ('LG-06E-Embeddings', 'LG-06E', 'lg06e.py', 'Guias/06-Capa-IA'),
laminas/verificar_todas.py
+    'LG-06E-Embeddings': ('verificar_lg06e.py', 'LG06E_PRIVADOS'),
```
(las dos, arriba de la fila de la LG-06)

## Scripts
- `armar.py` rc 0: 27 documentos, 0 remisiones sin destino; 163 revisiones fijadas, ninguna cambió un renglón del repo.
- `laminas_rg.py` rc 0, 0 BLOQUEO, `laminas.json` de 15:09: 13 láminas, todas reproducen, sin fuentes ni v1 en el generador. LG-06E: 1 fuente podada.
- `temario.py` rc 0: V1 0, V2 {}, 6 ids sin destino, 6 siglas. El diff da cabecera 2.1.3 → 2.2, 3 celdas de U-N12.4 y 2 filas nuevas. El README no escribe la cifra: contadas, 98 U y 344 T (HEAD: 342).
- `prueba_identidad.py` rc 0: 26 comparados, 0 distintos.
- `comprobar.py` rc 1: V1 7 (Agentes 2, Entorno 4, SDD 1), V2 3 (Guion 001), 0 rotos. Los mismos de D11 y D13; ninguno en la guía 6.
- Preliminar: no corrió. Ninguna entrada (guías 1 a 3, caso, LG-01 a 03) es más nueva que la salida del 12/12.

## Ejemplos/README.md
No tiene filas de EJ-N12 (ni de la guía 6: 0 coincidencias). **Para la presidencia:** EJ-N12.27 no entra suelto.

## CHANGELOG
`cl-sin-publicar-2-2`, arriba de la 0.1.0, sin número. Corrieron el almacén pgvector y el modelo (servidor Ollama local). Voyage AI y los proveedores con clave quedan SIN VERIFICAR. LG-06E «en revisión» en la carpeta de la guía. Glosario, 9 términos. Sin coincidencias de V2 ni jerga.

## Status final (porcelain)
M: 00-Temario/README.md, 02-Mapa-Conceptual/Preguntas-De-Consulta.md, Anexos/Glosario.md, CHANGELOG.md, Guias/06-Capa-IA/{Capa-IA.md, LG-06-pantalla.png, LG-06.def.json, LG-06.png, LG-06.svg}. ??: Guias/06-Capa-IA/{LG-06E-pantalla.png, LG-06E.def.json, LG-06E.png, LG-06E.svg}, tools/laminas/LG-06E/.
