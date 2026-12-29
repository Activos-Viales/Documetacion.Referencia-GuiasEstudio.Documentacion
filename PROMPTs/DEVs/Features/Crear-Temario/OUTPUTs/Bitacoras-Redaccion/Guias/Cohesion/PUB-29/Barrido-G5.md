# Barrido G5 · PUB-29 · versión 0.7.2 (Presentación 002)

**Veredicto: PASA.** HEAD auditado: 41dddc7 (construccion/2.10; un commit sobre origin/main tras fetch). Barrido g5, 2026-12-24.

| Punto | Qué miré | Cuántos | Resultado |
|---|---|---|---|
| 0 | rama, HEAD, status | construccion/2.10, 41dddc7, 0 | ok |
| 1 | correr_todo.py V1 a V9 | 5205 archivos | 9 verdes; V1 0 (+12 aceptadas D87); V2 0 |
| 2 | mensajes de origin/main..construccion/2.10 con V1 y lista V2 (en memoria) | 1 commit, 11 líneas | 0 y 0 |
| 3 | imágenes nuevas, abiertas las 3 (01, 31, 32) | 3 PNG, ninguna del teléfono | sin hosts, IP, rutas, personas, tokens ni servicios privados |
| 4 | PIN del teléfono, sólo cuenta | 21 archivos + mensajes | 0 y 0 (variable no vacía) |
| 5 | tamaños | 21 archivos | mayor 0,29 MB; total 0,77 MiB, PNG 0,62 MiB |
| 6 | etiquetas citadas (id1-i1..i5, id2c-i1, id2c-i3; repo: id2c-i2) | 8 | todas en local y en origin, mismo commit; id1-i1 fuera de main (D87, no bloquea) |
| 7 | README y CHANGELOG | 2 | 0.7.2 · 2026-12-24 · temario 2.5; sin «Sin publicar» ni construcción |
| 8 | diff entero, líneas agregadas | 2281 | 0 IP, hosts, rutas personales, turnos, «PO», «SDD estándar», «quien pidió»; RelevamientoVial 4 en main y 4 en la rama, idénticas (0 nuevas) |

Detalle del 8:
- «contenedor» (85) es la clave de diseño de los *.mapa.json, no un nombre de contenedor. En el guion hay 3 menciones genéricas a Docker.
- 3 http: el xmlns de los SVG.
- «reunión» sin fecha. La única fecha es la de la versión en el CHANGELOG.
- Claves: el guion dice dónde viven (cero.env, .env.example), sin valores.
- Personas: 0 nombres, sólo roles.
- Presentacion-001: sólo Guion.md (1+/1-).
- Guias/ y 00-Temario/: 0 cambios.

Observación, no bloquea: el README corrige la fila de la guía 3 de U-N7.7 (7) a U-N7.8 (8). El ancla u-n7-8 ya existe en main y el CHANGELOG lo dice.

Nada que arreglar.

Cierre:
- status --porcelain | wc -l = 0
- rev-parse --short HEAD = 41dddc7
