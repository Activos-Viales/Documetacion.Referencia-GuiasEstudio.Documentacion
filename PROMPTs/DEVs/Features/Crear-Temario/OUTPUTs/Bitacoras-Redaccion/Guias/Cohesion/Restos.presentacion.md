# Restos · Presentación 001 (pres) · 2026-12-12 17:53–18:00 · HECHO

**Al empezar:** HEAD `5b1cb19`. Status: las 27 M del armado (su nota), nada en `Presentaciones/`. Respaldo en `restos-respaldo/pres/`.

**Guion:** en la agenda, «guías 1 a 7 (la 8, dentro de la 5)»: los minutos y el total (120) no cambian. 3.1, 3.4, 3.6 y 3.8 pasan a «Hoy está escrita (escrito) y armada, con sus ejemplos», con los capítulos del README §5 (37, 6, 9 y 6). El cierre: ocho guías y dos complementos escritos y armados; la parte 2 de la 7, trazada (README §8); todo en borrador (README L78).
**LEEME L10:** «la guía 8 tiene una sola, un paso de su pizarra, porque se presenta dentro de la guía 5».

**Recortes** (29, rc 0; sin ids, 29 ok, se reescribió la medición). Textos viejo contra nuevo por zona: en LC-00 ninguna se movió. LG-05E sí cambió: el paso 2 subió 30,7 y la 17 daba «texto cortado», así que la zona pasó a [30,2934,870,496]. **16 y 22:** la insignia N6 de G5 ([4286,1848,84,60]) quedaba entre las dos zonas. Ahora cada una lleva una escalera con [4286,1846,84,62] y la insignia entra entera (16: escala 1,517 → 1,406; 22: 1,385 → 1,362). Miré 02, 04, 16, 17 (contra HEAD), 18 y 22: encuadran lo que dice su nombre y se leen.

**verificar.py:** rc 0, «RESULTADO: ok». En una copia con la zona vieja de la 17: rc 1, «FALLA LG05E-paso2: 1 textos cortados». Copia y temporales, borrados.

**Bytes** (antes → después): 02 854420→855191 · 04 166809→166852 · 16 238994→228350 · 17 211070→211164 · 18 244217→244559 · 22 177452→177934.

## Para la presidencia
1. **La 18 corta la insignia nueva G6-N6.** Arriba asoma su borde inferior: la insignia va de 2444,8 a 2504,8 y la zona empieza en 2494. Para que entre entera, la escala baja a 0,822 y el cuerpo, a 37,8 px; con margen 0, a 38,6 px. Las dos quedan bajo el mínimo de 39,3 (lo medí con `controlar`). No toqué la zona. Salidas: aceptarla, tapar el borde con una muesca o mover la insignia en LC-00.
2. En la 22 queda la insignia de G5, suelta, abajo de los complementos; si se prefiere, sale de esa zona.

`git status --porcelain -- Presentaciones/` (P = Presentaciones/Presentacion-001):
```
 M P/Guion.md
 M P/Laminas/02-LC-00-vista-entera.png
 M P/Laminas/04-LC-00-caso-E5-a-E7.png
 M P/Laminas/16-LC-00-guia-5.png
 M P/Laminas/17-LG-05E-especificar.png
 M P/Laminas/18-LC-00-guia-6.png
 M P/Laminas/22-LC-00-complementos.png
 M P/Laminas/LEEME.md
 M P/Laminas/fuentes/recortes.def.json
 M P/Laminas/fuentes/recortes.medicion.json
```
