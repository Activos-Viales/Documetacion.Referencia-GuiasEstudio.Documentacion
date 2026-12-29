# T25 · armado · 0.7.0 (temario 2.5)

19:57. Rama `construccion/2.8` · HEAD `532e643` · status: 23 entradas de las otras partes (19 M y 4 ??). Respaldo: scratchpad t25-respaldo/armado/.

## Cambios míos
- `armado/verificar/V8_readme.py`: RL-1 a RL-8. Rojo con siete (copia sin la fila RL-8: «7 de 8 rutas»), verde con ocho, rojo con `--vacia`.
- `CHANGELOG.md` L21 y L34: dos anclas viejas `#5-las-candidatas-con-4-a-con-16` → `…con-17` (el ancla cambió con CON-17; sólo el destino, sin texto).
- `armar.py`, PUBLICADOS: el índice de la guía 1 (`Arquitectura-NET-Clean.md`) pasa a 0.7.0, 2026-12-21: su `traces` suma T-N1.7.4 y seguía en 0.6.0.

## Versión
CHANGELOG `cl-0-7-0` «0.7.0 · 2026-12-21 · temario 2.5» con apertura; README L81 vigente 0.7.0 y temario 2.5; 00-Temario «Versión 2.5 del temario, 2026-12-21». Frontmatter 0.7.0: marco, guía 1 (índice y parte 1), guía 3.

## Corridas
- armar 0 (28 documentos, 0 remisiones sin destino, 0 ids repetidos); laminas_rg 0, 15 láminas con el generador que reproduce el SVG, sin BLOQUEO; temario 0 (102 unidades y 361 temas en sus tablas, ids sin destino 0); prueba_identidad 0 (27, distintos 0); comprobar 1 por V1 = 7 en tres archivos que no cambian (Agentes, SDD, Entorno): viene de antes; enlaces rotos 0.
- correr_todo: V1 a V9 VERDE (V1 0 más las 12 de D87; V2 0; V8 8 de 8, CHANGELOG 0 rotos).
- probar.py: PASA; carpeta borrada.
- verificar_todas: LG-03-Desarrollo-Tradicional VERDE 16/16; `--vacia` rojo.
- control-rg sobre lista.txt (24): 150 avisos, todos coordenadas numéricas de LG-01.svg (88) y LG-03.svg (62): falso positivo.
- armar.py otra vez: status y sha1 iguales.

## Rojo (1)
**verificar.py --pizarras: FALLA (2)**, `LG03-leer` y `LG03-paso1`, un texto cortado cada uno. La LG-03 2.3 bajó todo 30,4 px (renglón nuevo en «Cómo leer»): «Terminado: …» pasa de y 432 a 462 y el pie del paso 1, de 971 a 1002. Las zonas de recorte siguen las de la 2.2: `Presentaciones/Presentacion-001/Laminas/fuentes/recortes.def.json:9` `[1596, 36, 768, 437]` y `:14` `[30, 530, 880, 480]`. Haría falta llevarlas a alto 468 y a y 560 (o alto 511), regenerar los dos recortes y volver a verificar; o dejarlo para la Presentación 002. No lo toqué: la Presentación 001 no es del armado.

Sin commit.
