# T27 · Revisión de la Presentación 002 y la 0.7.2 (revision)

**Repo al empezar (2026-12-24 11:13):** `construccion/2.10`, `35fbbdb`; status: ` M CHANGELOG.md`, ` M …/Presentacion-001/Guion.md`, `?? …/Presentacion-002/`. No corregí nada.

**Cuenta:** P0 0 · P1 3 · P2 4 · P3 2. Fiel a lo aprobado. Guion = `Presentacion-002/Guion.md`.

## P1
1. **`README.md` raíz, L81 y L120-121 (sin cambio).** Dice «La versión vigente es la 0.7.1» y el árbol sólo lista `Presentacion-001/`; el CHANGELOG ya abre con 0.7.2. Corrección: L81 a 0.7.2 con `#cl-0-7-2` y sumar `Presentacion-002/` al árbol.
2. **Guion L203-207, L217, L233, L286.** El traspaso, PdC-9 y la plantilla **no están en `id1-i5`** (`git cat-file -e id1-i5:<ruta>` falla en los tres): viven en la rama. Tras el `git switch --detach id1-i5` de L217 desaparecen del clon el traspaso a mostrar, la reserva de L233 y el guion. L286 enseña «en la raíz y dentro de la etiqueta»; el que reciben está en `Ejemplos/…`, fuera de ella. Corrección: en L25 y L203, dos copias (una en la rama, para leer), o quitar el `switch` del camino de PdC-1, que clona la etiqueta solo (`desde-cero.sh` L39); y decir en L207 dónde está el traspaso.
3. **Guion L25 y L221.** Faltan las condiciones de `desde-cero.sh` (README de PdC-1, «Cómo se corre»): el directorio `cero` no tiene que existir (el paso 8 no lo borra: tras un ensayo, en vivo para en el paso 0, salida 3), ni volumen ni imágenes con `ETIQUETA_ID1`; el archivo es el cuarto argumento (`cero.env`, junto al clon), con las nueve variables; `<dirección-del-repositorio>` no se explica. Corrección: sumarlas a L25 y una línea «si dice ALTO».

## P2
4. **Guion L231 y lámina 31, columna 2.** La aceptación no la corre PdC-1 (SALIDA de PdC-9, corrida B y pregunta 7); la lámina la pone bajo «Tiene que dar» del comando, y el guion no nombra la orden (`pruebas/aceptacion.sh`, `INSTALACION.md` §8 en la etiqueta). Corrección: separar «con PdC-1» de «la aceptación, aparte: 304 · 5 · 0; sale con 1, declarado»; abajo hay lugar.
5. **Guion L279-282 y lámina 32.** El CSV trae E7 (documentación y traspaso, ya entregado), E9 y E10: no se dice dónde quedan. Corrección: E7, a hecho; E9 y E10, al backlog.
6. **Guion L245.** «Otro grupo ya construyó I6»: la fuente es ID-3 (`Integracion/ID-3-Tramo-En-El-Mapa/`); nombrarla con su ruta.
7. **Fuera del cambio, pero se proyecta en el bloque 2 (L52):** `Rutas-De-Lectura.md`, RL-8 paso 5, dice EJ-N7.11; es EJ-N7.14 (L104). También README L67 (guía 3: 7 capítulos; son 8). Va aparte.

## P3
8. L64 y L103: frases largas para leer en voz alta; partirlas.
9. Lámina 31: tercio inferior vacío.

## Comprobado, sin hallazgo
Etiquetas y `e06c32b`; 96/0, paso 7, salida 0; 304/5/0 y sus cuatro criterios; D1 a D3 contra las tres etiquetas; la pieza y 305; la firma; 13 y 5 preguntas; RL-8; 99 unidades; minutos. Enlaces y rutas del LEEME resuelven. Términos privados, hosts y nombres: 0. En la 001 cambia sólo L287. Las tres PNG nuevas se leen y coinciden con el guion.
