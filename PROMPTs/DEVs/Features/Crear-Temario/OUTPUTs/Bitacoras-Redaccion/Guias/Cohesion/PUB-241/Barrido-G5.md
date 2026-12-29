# Barrido G5 de la publicación 0.4.1 (etiqueta g5)

**Veredicto: PASA.** HEAD auditado: `d40d88d` en construccion/2.5, status vacío, origin/main es ancestro. Fecha: 2026-12-20 15:43.
Se publica 1 commit, 10 archivos (+21 / −11 líneas).

| # | Qué se miró | Cuántos | Resultado |
|---|---|---|---|
| 1 | V1 a V9 (correr_todo.py) sobre el estado actual | 9 controles, 5167 archivos | 9 VERDE. V1: 0 hallazgos (las 12 aceptadas, D87). V2: 0 por clase (las 3 aceptadas, D13) |
| 2 | Mensaje del commit: 16 patrones de V1_bitacora y la lista V2 del despacho 1163 (5 expresiones, en memoria) | 1 mensaje | 0 y 0 |
| 3 | Imágenes nuevas o cambiadas, abiertas con el lector de imágenes | 1 (01-Portada.png, 1920×1080) | Texto de la portada sin versión del temario; sin hosts, IP, rutas, personas, tokens ni pantallas. No es captura de teléfono. Metadatos PNG: sólo «Software: inkscape» |
| 4 | PIN del teléfono, con la orden de conteo (variable definida, valor no visto) | 10 archivos + mensajes | 0 en todos |
| 5 | Tamaños | 10 blobs | Mayor: 0,129 MB (la portada). Total que agrega: 0,254 MB, de los cuales PNG 0,129 MB. Ninguno > 50 MB |
| 6 | Etiquetas citadas (git grep `id*-i*`; no hay otras citadas) | 8: id1-i1..i5, id2c-i1..i3 | Las 8 existen en local, resuelven a commit y están en origin con el mismo commit. Faltan en origin: ninguna. id1-i1 (fd95a76) no es ancestro de main, como ya estaba en origin: lo decide quien lleva ID-1 (D87) |
| 7 | README y CHANGELOG | 2 | README L78: «versión vigente es la 0.4.1» con enlace a cl-0-4-1. CHANGELOG L6: «0.4.1 · 2026-12-20 · temario 2.2». Sin «Sin publicar» ni nada de la construcción en esos dos |
| 8 | Diff entero y alcance | 10 archivos | Fuera de Presentaciones/, CHANGELOG.md y README.md: 0 (las guías no cambian). Líneas agregadas: 0 enlaces externos, 0 IP, 0 hosts, rutas personales, contenedores, turnos, fecha de la reunión ni nombres de personas. Lista V2 sobre lo agregado: 0 por clase. Menciones de RelevamientoVial: 4 en origin/main y 4 en construccion/2.5, mismas líneas (diff vacío): ninguna nueva |

Notas (no frenan):
- «sin publicar» aparece en 14 SALIDA.md de Ejemplos/, que ya estaban así en main y no se tocan; no es el README ni el CHANGELOG.
- UICascaron pasa de 1689 a 1692 menciones; es la base que ya nombra la guía 7 en main, no es un repositorio de RelevamientoVial.

Nada que arreglar.

Cierre:
- `git status --porcelain | wc -l` → 0
- `git rev-parse --short HEAD` → d40d88d
