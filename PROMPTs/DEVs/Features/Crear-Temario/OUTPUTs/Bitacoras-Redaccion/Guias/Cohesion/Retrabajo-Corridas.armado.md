Armador del retrabajo (carta 037 §3.5; D31, D32, D33 y D34) · 1400 · 2026-12-10 · diff: `diffs/retrabajo-corridas-armador.diff`

## Corridas, en orden (con los scripts, sin copiar a mano)

- **`armar.py`** (rc 0): 27 documentos, 12 copias, 0 remisiones sin destino, 0 ambiguas; 159 revisiones y 6 renglones D10. Cambian 9 archivos: Marco, `Caso-De-Estudio.md` (`doc_id`), Mapa README, Clean-2 y Clean-4, Pruebas, Capa-IA, SDD-En-Equipo y Mapas. ID-3 pasa a `f8544cf`, su último commit.
- **`laminas_rg.py`** (rc 0): 12 láminas, todas reproducen el SVG, v1/v2 0. LG-ENT ya poda (cierra el BLOQUEO 1). Cambian LG-03, LG-05, LG-06, LG-08 y LG-ENT, y `lg03.py` y `lgent.py`.
- **`temario.py`** (rc 0): 171.706 caracteres, V1 0, restos 0, 6 ids sin destino. Sin cambios.
- **`prueba_identidad.py`** (rc 0): 26 documentos, 0 distintos, 0 comentarios fuera del código. Falla plantada en copias: comentario en `Pruebas.md`, sexta plantilla y «<!-- etapa 6» en una de las cinco: las tres en rc 1; la copia limpia, rc 0.
- **`comprobar.py`** (rc 1, como en la 1399): 0 enlaces rotos y 0 anclas repetidas. V1 7 (D11 y `Dockerfile:L` de Entorno) y V2 3 (D13).
- **Preliminar:** `armar.sh` y `--comprobar` (rc 0). Guía 1: 287.874; guía 2: 106.984; guía 3: 94.216. Rótulos 42/9/9; enlaces rotos, bitácora, hosts y comentarios: 0.

## Script (D34)

`prueba_identidad.py`: `PLANTILLAS_CON_COMENTARIOS`, con las cinco rutas exactas y la razón en un comentario. Con un «<!-- etapa 6» no las cubre.

## Pendiente

- Las revisiones son las del último commit. Las carpetas de esta fase (EJ-N4.20, EJ-N5.8, EJ-N9.4, EJ-N9.8, EJ-N9.9, ID-1 y PdC-1) se vuelven a fijar después del commit de la presidencia, con `armar.py` y las pruebas.
- Para la presidencia (descubre): los recortes de la Presentación 001 salen de LG-05, LG-06 y LG-ENT, que cambiaron. Propuesta: regenerarlos.

Turno: ninguno. Ningún contenedor (`armar.sh` sólo consulta `docker ps`). Sin fila en `Corridas-Pendientes.md`. Sin commit ni push.
