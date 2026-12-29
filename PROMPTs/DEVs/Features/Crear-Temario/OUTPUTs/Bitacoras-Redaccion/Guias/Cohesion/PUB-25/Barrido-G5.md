# Barrido G5 · publicación 0.5.0 · g5

**Veredicto: PASA.** HEAD auditado `1c4fb38` (construccion/2.6), contra origin/main `565c482`. 2026-12-20 17:50. Al empezar: rama construccion/2.6, HEAD 1c4fb38, status vacío.

| Punto | Qué miré | Cuántos | Resultado |
|---|---|---|---|
| 1 V1–V9 | correr_todo.py sobre el estado actual | 9 controles, 5168 archivos | 9 VERDE; V1 12 por excepción (D87), V2 0 por excepción (D13) |
| 2 Commits | `log --format=%B`: lista V2 (en memoria) y patrones de V1_bitacora | 1 commit, 14 líneas | 0 y 0 |
| 3 Imágenes | LG-05.png, LG-05-pantalla.png, recorte 29: abiertas enteras, más el título y el pie ampliados | 3 PNG | dicen «SDD ágil»; pie «LG-05 2.2 · 2026-12-20»; láminas de diagrama, sin capturas de teléfono, hosts, IP, rutas, personas ni tokens |
| 4 PIN | conteo por archivo y en los mensajes, sin ver el valor | 17 archivos + 1 mensaje | 0 (ningún archivo listado) y 0 |
| 5 Tamaños | `cat-file -s` de lo que se publica | 17 archivos | ninguno de más de 50 MB (el mayor: LG-05.png, 5,88 MB); total 10,82 MB, de los cuales 9,87 MB son PNG; neto contra main +36 KB (PNG −1,8 KB) |
| 6 Etiquetas | id1-i1..i5, id2c-i1..i3 (las demás versiones citadas son de herramientas externas) | 8 | todas en local y en origin con el mismo commit; 7 son ancestros de main; id1-i1 (fd95a76) no lo es y ya estaba así en origin (D87, no es NO PASA) |
| 7 README/CHANGELOG | versión vigente, fecha, «Sin publicar», construcción | 2 | README: «vigente es la 0.5.0», temario 2.3; CHANGELOG: «0.5.0 · 2026-12-20 · temario 2.3»; nada de «Sin publicar» ni de la construcción |
| 8 Lo nuevo | 373 líneas agregadas: V1, V2, IP, rutas, hosts, contenedores, turnos, fechas, practicantes/reunión, URL, «PO», «SDD estándar», «quien pidió», personas | 373 | 0 hallazgos; «contenedor» sólo como nombre del complemento de Entorno; fechas sólo 2026-12-20 (la de la versión); 0 URL nuevas |
| 8 SDD continuo | `git grep -i 'SDD continuo'` | 2 | sólo CHANGELOG (L10, nota del cambio de nombre en la 0.5.0; L77, histórico) |
| 8 RelevamientoVial | `git grep -i` en las dos ramas | 4 y 4 | mismos archivos y la misma cuenta (00-Temario/README.md 2, LC-00.def.json 1, LC-00.svg 1); ninguna mención nueva, ningún enlace |

Notas (no frenan): el complemento lleva `status: borrador`, como las otras guías; su `owner` es un marcador genérico, sin nombre de persona.

Lo que hay que arreglar: nada.

Cierre:
- `git status --porcelain | wc -l` → 0
- `git rev-parse --short HEAD` → 1c4fb38
