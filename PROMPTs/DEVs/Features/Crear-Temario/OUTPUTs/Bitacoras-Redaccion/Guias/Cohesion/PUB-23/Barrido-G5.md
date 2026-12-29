# Barrido G5 · publicación 0.3.0 · PASA

Barrido independiente (g5), 2026-12-19 19:16. Rama construccion/2.3, HEAD auditado **6806730**, origin/main a46539e, status vacío al empezar. Alcance: `git diff origin/main...construccion/2.3`: 119 archivos (+3111/−616), 6 commits.

| Punto | Qué miré | Cuántos | Resultado |
|---|---|---|---|
| 1 V1–V9 | correr_todo.py sobre el árbol (= HEAD) | 5156 archivos | 9 VERDE; V1 0 (+12 aceptadas D87), V2 0 por clase (+3 D13) |
| 2 Commits | `%B` con la lista privada V2 (en memoria), los 16 patrones de V1, IP, rutas, av-, turnos | 6 mensajes | 0; autor noreply |
| 3 Imágenes | todas abiertas: teléfono 1080×2400, navegador 412×915, LG-07 y LG-07-pantalla; fragmentos tEXt | 57 (+2 borradas) | 0. Barra de estado fija 12:00, sin operador, notificaciones, cuentas, lanzador ni teclado; sólo localhost; nombres de ejemplo (Ana Pérez, Eva Vencida, encuestador); tEXt sólo «Software: inkscape» |
| 4 PIN | orden dada (archivo:cuenta) en lo que se publica y en los commits | 115 archivos + 6 mensajes | 0 y 0 (no hay variable de serie en el .env) |
| 5 Tamaños | `git cat-file -s` de A/M | 115 | >50 MB: 0; suman 15,28 MB, de ellos PNG 13,78 MB; mayor LG-07.png 5,3 MB; neto +4,02 MB |
| 6 Etiquetas | git grep id1-i*/id2c-i*, ls-remote | 8 | todas en local y en origin, mismo SHA; 7 ancestros de main; id1-i1 (fd95a76) fuera de main, ya así en origin (D87, no cuenta). v0.x.y citadas son de UICascaron (V5) |
| 7 README/CHANGELOG | diff y cabeceras | 2 | 0.3.0 · 2026-12-19 · temario 2.2; README vigente 0.3.0; «Sin publicar»: 0; sin construcción |
| 8 Guía 7 | líneas agregadas de Guias/07-*, Ejemplos/07-Movil, 00-Temario | 3100 | IP sólo 127.0.0.1 (17.0.21.1 es OpenJDK); av-, turnos, rutas personales, serie/adb, .local/.lan, tokens: 0; «moto g42» es el modelo, no dato del dueño |

Observación, no bloquea: los encabezados de 0.2.0 y 0.3.0 llevan la misma fecha (así son).

Nada que arreglar.

Cierre:
- `git status --porcelain | wc -l` → 0
- `git rev-parse --short HEAD` → 6806730
