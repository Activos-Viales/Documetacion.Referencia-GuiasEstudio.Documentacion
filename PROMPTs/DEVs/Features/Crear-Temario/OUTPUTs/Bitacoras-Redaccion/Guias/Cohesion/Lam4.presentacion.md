# Lam4 · Presentación 001 (pres) · 2026-12-12 08:28–08:39 · HECHO

**Al empezar:** HEAD `68cd591`; status: las 16 M del armado (su nota). Satélite dibujada. Temario: 98, 8 en G7, 7 en G8.

**Recortes:** 18 regenerados; cambian 4. **04**: ID-2 y el obrador bajaron → zona [[2300,4005,1490,190],[3790,4175,652,20],…]: sin ID-2, obrador entero. **16**: «SDD (Spec Kit)», una insignia menos. **22**: «…5, 7 y 8», «3 y 7», sin N9. **02**: con la satélite. LG-02/LG-05 idénticos. Sin ids: 29 ok, el resto sin diff.

**LG-08:** 17a, zona [30,995,850,345], %EH 2,40: el paso 1. La pregunta de la guía no entra legible (pide esc 1,51; caben 1,10): la dice el guion. orden.json 33; LEEME, fila y «33». Cinco PNG mirados: se leen.

**Guion:** 3.5, 4→5 min. **Cede 3.9 Mapas, 4→3:** una sola lámina propia (la del mapa ya la mostró 3.8); queda como 3.6 y 3.7. Bloque 35; agenda y 120 iguales. Cinco «Hoy está» al estado publicado.

**LP-rutas** (marco L229, Marca PPS L572–L578): «…no nombra las guías 4, 5 y 6, ni la 8 salvo T-N14.2.1, T-N14.2.4 y T-N14.6.1 a 6.3; la 7 es opcional.» Mirada.

**verificar.py:** rc 0, «RESULTADO: ok». Copia con LG08 de 600 de ancho: rc 1, «FALLA LG08-paso1: 3 textos cortados». Borrada.

**Bytes:** 02 841150→854420 · 04 181841→166809 · 05 292164→307988 · 16 242344→238994 · 22 179070→177452 · 17a →169305.

## Para la presidencia
1. Agenda: «guías 1 a 7»; no nombra la 8.
2. Estado viejo, fuera de alcance: 3.1, 3.4, 3.6, 3.8, cierre del bloque 3.
3. LEEME L10: «dos láminas» por pieza; la 8 tiene una.
4. Marco L229: sigue «4, 5 y 6».

`git status --porcelain -- Presentaciones/` (P = Presentaciones/Presentacion-001):
```
 M P/Guion.md
 M P/Laminas/02-LC-00-vista-entera.png
 M P/Laminas/04-LC-00-caso-E5-a-E7.png
 M P/Laminas/05-Rutas-de-lectura.png
 M P/Laminas/16-LC-00-guia-5.png
 M P/Laminas/22-LC-00-complementos.png
 M P/Laminas/LEEME.md
 M P/Laminas/fuentes/LP-rutas.def.json
 M P/Laminas/fuentes/LP-rutas.mapa.json
 M P/Laminas/fuentes/LP-rutas.svg
 M P/Laminas/fuentes/orden.json
 M P/Laminas/fuentes/recortes.def.json
 M P/Laminas/fuentes/recortes.medicion.json
?? P/Laminas/17a-LG-08-pedido-como-issue.png
```
