# Barrido G5 · publicación 0.7.0 (construccion/2.8)

**Veredicto: PASA.** HEAD auditado: `6b3486c` (construccion/2.8, status vacío al empezar). Base: origin/main `532e643` (fetch al empezar). Fecha: 2026-12-21 20:09.

| Punto | Qué miré | Cuántos | Resultado |
| --- | --- | --- | --- |
| 1 | V1 a V9 (correr_todo.py) | 5188 archivos | 9 VERDE; V1 12 por excepción (D87, aceptadas); V2 0 por excepción (D13 retirada por D114) |
| 2 | Mensaje del commit origin/main..2.8 con patrones de V1, lista de V2 (en memoria) y hosts, IP, rutas | 1 commit, 12 renglones | 0 coincidencias; autor y committer genéricos |
| 3 | Imágenes abiertas: LG-01 (10 trozos), LG-03 (3 trozos), láminas 08 y 13; las de 3600 px comparadas con las de pantalla (dif. media 0,7/255: mismo dibujo) | 6 PNG | Sin teléfono ni capturas; sin hosts, IP, rutas, tokens ni servicios privados. «Ana, Luis, Eva» de LG-03 paso 4: ILUSTRATIVO y ya en main |
| 4 | PIN contado por archivo (sin verlo; variable no vacía) | 27 archivos + mensajes | 0 y 0 |
| 5 | Tamaños | 27 archivos | ninguno > 50 MB (mayor LG-01.png 15,0 MB); total publicado 35,7 MB (+1,8 MB sobre main), PNG 33,7 MB (+1,7 MB) |
| 6 | Etiquetas citadas id1-i1..i5, id2c-i1..i3 | 8 | todas en local, alcanzables y en origin con el mismo commit; faltan en origin: ninguna. id1-i1 no es ancestro de main (D87, no cuenta) |
| 7 | README y CHANGELOG | 2 | 0.7.0 · 2026-12-21 · temario 2.5, RL-8 en el README (ocho rutas); sin «Sin publicar» ni construcción |
| 8 | Diff entero (2817 renglones +): V1, lista V2, PO, del PO, SDD estándar, quien pidió, IP, rutas, hosts, turnos, contenedores, fechas | 21 archivos | 0 hallazgos («contenedor» sólo didáctico; fechas 2026-12-09/10 son corridas de las etiquetas). relevamientovial: 4 = 4 en las dos ramas, ninguna nueva. TRASPASO.md: sólo roles ILUSTRATIVOS; claves por nombre de variable, sin valores |

Nada que arreglar.

`git status --porcelain | wc -l`: 0 · `git rev-parse --short HEAD`: 6b3486c
