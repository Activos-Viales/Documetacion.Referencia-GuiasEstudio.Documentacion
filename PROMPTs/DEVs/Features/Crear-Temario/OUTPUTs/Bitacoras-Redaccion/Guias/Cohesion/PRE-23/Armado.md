# PRE-23 · Armado

Sáb 19/12, 19:05-19:11. RG: rama `construccion/2.3`, HEAD `2276790`. Status al empezar: 12 ` M` (CHANGELOG, README, 5 de Ejemplos/07-Movil, Guias/07: el .md, LG-07 .svg/.png/-pantalla.png/.def.json). Respaldo: `pre23-respaldo/armado/`.

## Versión 0.3.0
Ya la había dejado Correcciones; la comprobé y no edité nada:
- CHANGELOG L5-L6: `cl-0-3-0`, «0.3.0 · 2026-12-19 · temario 2.2», sin la frase de «sin número». `git grep cl-sin-publicar`: 0. README L78 enlaza `#cl-0-3-0` y dice 0.3.0.
- Frontmatter: de los 18 .md que cambian contra origin/main, sólo la guía 7 tiene `version`: 0.3.0 / 2026-12-19, desde `armar.py` L49.
- Temario: sigue en 2.2 (00-Temario L3, CHANGELOG). Las tres filas de D96 no cambian el número. No hay `00-Como-Leer.md`.

## Scripts (en orden)
- armar.py rc 0: 27 documentos, 0 remisiones sin destino, 0 ids repetidos.
- laminas_rg.py rc 0: 0 BLOQUEO, `generador_reproduce_svg` true en 14 de 14.
- temario.py rc 0: U 97 y T 342, igual que antes. 6 ids sin destino: son los 6 de la parte 2 de la guía 7 (V6, D7).
- prueba_identidad.py rc 0: 26 comparados, 0 distintos.
- comprobar.py rc 1, esperado: V1 7 en 3 archivos (Agentes 2 y SDD 1 «quien pidió»; Entorno 4 «ancla»), V2 3 (Guion.md, D13), 0 rotos. Es lo mismo que la corrida anterior, y esos 4 archivos son iguales a main. Las «12» de D87 son de correr_todo (V1: «12 por excepción»); comprobar da las 7 de D11.

## Verificación
- correr_todo.py rc 0: V1 a V9 VERDE (V1 0+12 exc., V2 0+3 D13, V4 0 rotos, V6 0 huecos+6 D7).
- probar.py rc 0: 16 de 16. Carpeta borrada.
- verificar_todas.py LG-07 rc 0 (VERDE, 11 controles); --vacia rc 1 (ROJO, 1 falla), como se espera. Recibe el nombre de la carpeta, no la ruta.
- Generadores/verificar.py rc 0: «RESULTADO: ok», 22 archivos, 0 pendientes.
- control-rg (12 archivos): 1 aviso de bitácora, LG-07.svg: `y="1347.9"`, una coordenada (falso positivo).
- armar.py otra vez rc 0: status y md5 de los 12 sin cambios.

## Para la presidencia
- `PRE-23/lista.txt`: 12 rutas.
- Rojos de esta fase: 0.
- Ya estaba en main: README L89 y L150 dicen «temario 2.1.3», y el vigente es el 2.2. No es versión de esta publicación y no lo toqué. Hace falta cambiarlas a 2.2 si se quiere coherencia.
- No escribí nada en RG. correr_todo y comprobar reescribieron `armado/salida/*.json`.
