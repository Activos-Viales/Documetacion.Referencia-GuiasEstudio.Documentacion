# D37 · presentación (pres) · 2026-12-11 00:01 · HECHO

**Al empezar (23:57):** HEAD `9bf0c52`. El status tenía sólo lo del armado (16 M, como dice su nota). Ningún V015 «EN CURSO».

**Recortes.** Hice un ensayo en una copia y después corrí en el lugar: los 23 ids de D37 y una corrida sin ids, las 28 «ok». LC-00 sigue en la 2.1 (BLOQUEO de lc00), así que sus 16 recortes no cambian. 08, 09, 11, 13, 19 y 23 salen idénticos byte a byte: lo que cambió cae fuera de su área. No ajusté ningún rectángulo; abrí 09 y 11 y encuadran su paso. Sólo cambia el **29** (LG-05). Lo comparé con el de HEAD: mismo encuadre, y «Antes:» pasa de dos píldoras a una, «→ guía 4, U-N11.2 y U-N11.3». Se lee bien.
Fuera de D37, 15, 17, 21, 24 y 28 salen idénticos. Cambia sólo `recortes.medicion.json`, que estaba viejo: 28 tenía escala 1,876 y 21 textos, y ahora 1,914 y 14; la vista tenía 441 textos, y ahora 438.

**LP-rutas.** RL-1: «Si empezás: el caso, 1, 2 y 3; / 4 y 5 con SDD; 8 en equipo». RL-2: «De tradicional a SDD: 1, 2, 4 y 5; / 8 en equipo» (el corte de renglón está en la definición). Entra: la columna termina en y≈779 y la nota empieza en 790. La miré: se lee bien, con poco aire sobre la nota.

**verificar.py** (--pizarras y --prohibidos): rc 0, «RESULTADO: ok». Falla plantada en una copia, con la zona de LG05-paso1 achicada: rc 1, «FALLA LG05-paso1: 2 textos cortados». La copia está borrada.

**Guion L37:** «Son ocho guías y dos complementos. En total, noventa y ocho unidades.» Son las cifras del temario (97 «| [U-N» más U-N13.8). La agenda no cambia.

**PNG (bytes):** 05-Rutas-de-lectura 274206 → 292164; 29-LG-05 181691 → 170126.

## Para la presidencia
- La 02 (vista) y los recortes de LC-00 muestran 7 ciudades y «91 unidades», y el guion ya dice ocho y 98. Cuando se rehaga LC-00: correr recortes.py y revisar sus rectángulos.
- El guion no presenta la guía 8 (§3, agenda «guías 1 a 7»). Lo decide el PO.
- La nota de LP-rutas, «no nombra las guías 4, 5 y 6», no incluye la 8. No la toqué.

```
 M Presentaciones/Presentacion-001/Guion.md
 M Presentaciones/Presentacion-001/Laminas/05-Rutas-de-lectura.png
 M Presentaciones/Presentacion-001/Laminas/29-LG-05-mapa-en-dos-niveles.png
 M Presentaciones/Presentacion-001/Laminas/fuentes/LP-rutas.def.json
 M Presentaciones/Presentacion-001/Laminas/fuentes/LP-rutas.mapa.json
 M Presentaciones/Presentacion-001/Laminas/fuentes/LP-rutas.svg
 M Presentaciones/Presentacion-001/Laminas/fuentes/recortes.medicion.json
```
