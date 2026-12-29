# Barrido G5 · publicación 0.6.0

**Veredicto: PASA.** HEAD auditado: construccion/2.7 en 4aeeb59 (1 commit sobre origin/main; 39 archivos). Fecha: 2026-12-21 19:20 -0300.

| Punto | Qué se miró | Cuántos | Resultado |
|---|---|---|---|
| 1 V1-V9 | correr_todo.py | 9 controles, 5184 archivos | 9 VERDE; V1 12 por excepción D87; V2 0 por excepción D13 |
| 2 Commits | git log --format=%B | 1 mensaje | 0 de la lista privada, 0 términos de V1 |
| 3 Imágenes | LG-01, LG-01E, HC-01E (PNG y pantalla) | 6, abiertas todas (LG-01 en 8 cortes) | ninguna es del teléfono; sin hosts, IP, rutas, personas, tokens ni servicios privados. Pies: LG-01 2.2.3, LG-01E 1.5, HC-01E 1.1, todas 2026-12-21. LG-01.png = LG-01-pantalla.png |
| 4 PIN | orden de conteo dada | 39 archivos + 1 mensaje | 0 y 0 (variable no vacía) |
| 5 Tamaños | git cat-file -s | 39 | ninguno > 50 MB; blobs nuevos 37,82 MB, PNG 33,92 MB; neto sobre main +2,95 MB (PNG +2,86) |
| 6 Etiquetas | id1-i1..i5, id2c-i1..i3 | 8; ninguna nueva en el diff | todas alcanzables y en origin; id1-i1 fuera de main (D87, no cuenta) |
| 7 README y CHANGELOG | versión y fecha | 2 | 0.6.0 · 2026-12-21 · temario 2.4; sin «Sin publicar» ni construcción |
| 8 Diff | líneas agregadas con V1, V2 y patrones de host, IP, ruta, turno, sesión, clave, PO | ~2000 líneas | 0 (2 falsos de IP: «NUnit Adapter 5.0.0.0»); cadenas de EJ-N4.22 con <clave> y <servidor>; RelevamientoVial 4 = 4, sin menciones nuevas |

Notas (no bloquean):
- Los contenedores que nombra EJ-N4.22 (ej-n4-22-red, -pg, -sdk) son los que crean las órdenes del ejemplo, no de la infraestructura propia.
- Lab-Documentos y Lab-E2E.WebBlazor en la LG-01: 3 y 3 en main y en la rama, sin cambio.
- «verificador» en CHANGELOG.md:L13 es el script público de la lámina.
- El mensaje del commit lleva Co-Authored-By, como 78 de los 85 commits de main.

Nada que arreglar.

`git status --porcelain | wc -l`: 0
`git rev-parse --short HEAD`: 4aeeb59
