# Armado P001 (0.4.1)

2026-12-20 15:36. Rama `construccion/2.5`, HEAD `04ec1d8`. Status al comenzar: 10 M (CHANGELOG, README, Guion, LEEME, 01-Portada.png, LP-portada .def.json/.mapa.json/.svg, los dos Plan-Ejecucion .md), del Cotejo y los Ajustes; sin archivos nuevos.

## Versión

- CHANGELOG:5-6: `<a id="cl-0-4-1">` y «0.4.1 · 2026-12-20 · temario 2.2». Comprobado.
- README:78: vigente 0.4.1 con enlace a `#cl-0-4-1`; dice que las guías no cambian (cierto: Guias/ sin cambios). El README raíz no sale de armar.py (no está en sus pares): se cambió en RG. No hay `00-Como-Leer.md`.
- Frontmatter de las guías: sin cambios.

## Armado (en orden)

- armar.py rc 0: 27 documentos, 12 copias, 0 remisiones sin destino.
- laminas_rg.py rc 0: 14 láminas, 0 BLOQUEO, generador_reproduce_svg true en las 14.
- temario.py rc 0: 0 ids sin destino, V1 0, V2 vacío; 98 unidades y 347 temas (primera celda de las tablas). 00-Temario sin diff.
- prueba_identidad.py rc 0: 26 documentos, 0 distintos.
- comprobar.py rc 1 (por diseño, cuenta): V1 7 en 3 archivos (Agentes 2 y SDD 1 «quien pidió»; Entorno 4 «ancla») = D11; V2 3 en Guion = D13 (renglones 180/190 de HEAD, hoy 183/193: los corrió el texto agregado). Enlaces rotos 0, anclas repetidas 0. Sin rojo.
- Status tras el armado: idéntico al del comienzo.

## Verificación

- correr_todo.py rc 0: V1 a V9 VERDE. V1 0 (12 por excepción, = D87); V2 0 (3 por excepción D13); V4 0 rotos; V8 CHANGELOG 91 enlaces, 0 rotos.
- probar.py rc 0: 16 de 16 PASA. Carpeta borrada.
- Laminas/Generadores/verificar.py rc 0: `RESULTADO: ok` (22 archivos, 987 textos sin prohibidos, 0 celdas pendientes).
- control-rg.py rc 0 sobre los 10 archivos: RECUENTO vacío, 0 avisos. Barrido extra del diff (fechas, bitácora, rutas): 0.
- Guion: los 5 trozos tocados caen dentro de 3.1, 3.6, 3.7, 3.9 y 4; ningún encabezado ni minuto cambió.
- armar.py otra vez rc 0: status igual.

## Lista

`P001/lista.txt`: 10 rutas, relativas a RG.

## Rojos

Ninguno. Quedan las pendientes del Cotejo (lámina 04, cuenta de ejemplos SIN VERIFICAR; recorte LG-06 «A CONSTRUIR»), que no son de esta parte.
