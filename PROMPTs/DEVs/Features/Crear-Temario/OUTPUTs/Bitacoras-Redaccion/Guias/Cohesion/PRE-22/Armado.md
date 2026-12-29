# PRE-22 · Armado (2026-12-18 15:56-16:02)

Al empezar: rama construccion/2.2 · HEAD 2a2d099 · status: 10 M ajenos (CHANGELOG, 9 de Ejemplos/). Respaldo en scratchpad/pre22-respaldo/armado/.

## Versión 0.2.0 · 2026-12-19
- Documentos con frontmatter que cambian contra origin/main: 4 (guía 1 índice y parte 2, guía 6, guía 7). Partes 1, 3 y 4 de la guía 1 siguen en 0.1.0.
- Fuente: guía 6, `06-Capa-IA/00-Frontmatter.md` L5 y L10. Guías 1 y 7 arman el encabezado desde TR §7 con `HOY` común y la guía 1 comparte trazado: `armar.py` suma la tabla `PUBLICADOS` (después de HOY) y la aplica al escribir.
- `CHANGELOG.md` (no es armado): ancla cl-0-2-0, título «0.2.0 · 2026-12-19 · temario 2.2», sin la frase del número. cl-sin-publicar: 0 en git. `README.md:L78`: vigente 0.2.0 (enlace a #cl-0-2-0); los demás, 0.1.0. `00-Como-Leer.md` no existe en RG.

## Scripts
- armar.py rc 0 (27 docs, 0 remisiones sin destino). laminas_rg.py rc 0, 0 BLOQUEO, 14 láminas con generador_reproduce_svg true (LG-01E: 29 fuentes podadas).
- temario.py rc 0, V1 0, V2 {}; 00-Temario sin diff (98 unidades, 347 temas). prueba_identidad.py rc 0, 26 distintos 0.
- comprobar.py rc 1: V1 7 en 3 archivos, V2 3: los mismos de D11 y D13.
- Preliminar (U-N2.7 y Anexo-Mapeos de la guía 1 más nuevos): armar.sh rc 0, --comprobar rc 0, Guia-1 sin diff.

## Verificación
- correr_todo.py rc 0, V1-V9 VERDE. probar.py 16/16 (carpeta borrada).
- verificar_todas.py LG-01 rc 0 VERDE 13; --vacia rc 1 ROJO; LG-01E: KeyError (rojo de abajo). En su lugar, `verificar_lg01e.py` (inventario G1-MAP/Poster/Carta.md, anexo armado, png): VERDE 32; lista vacía ROJO 14.
- control-rg (21 archivos) rc 0: 57 avisos «bitácora»: 53 coordenadas del LG-01E.svg; 4 en `tools/laminas/LG-01E/lg01e.py` L36, L37, L66 (anchos de DejaVu 1233 y 1300) y L597 (ancho 1200 px): no son de la bitácora.
- armar.py otra vez: status y diff iguales. Aviso de git en Ejemplos.sln (eol=crlf al sacar): índice y origin/main en LF, sin efecto.

## Rojos
- `armado/laminas/verificar_todas.py:L36-L50`: VERIF no tiene LG-01E. Hace falta la fila y pasar `--inventario` y `--anexo` a su verificador.

## Para la presidencia
lista-ejemplos.txt (9) y lista-resto.txt (12). Sin commit.
