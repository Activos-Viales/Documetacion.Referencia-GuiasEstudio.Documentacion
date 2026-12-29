# Costura G6-a · ejecutor (fase 1328, 2026-12-09)

Lista: `Pendientes-Presidencia-G6.md`, «Para la 1328» (U-N12.1 y U-N12.2), y los «pendiente de corrida» de `U-N12.1.aplicacion.md` y `U-N12.2.aplicacion.md`. `00-Como-Leer` no tiene fila. Las de corridas con modelo son de G6-c y G6-e. Imagen: `dotnet/sdk:10.0.403`, en i9dev.

| Pendiente | Estado | Qué se hizo / por qué no |
| --- | --- | --- |
| U-N12.1 H1 | hecho | Nuevo `RG/Ejemplos/06-Capa-IA/EJ-N12.2-SALIDA.md`: la orden y la salida de la corrida de la 1154 (turno 1329), sin vocabulario de bitácora. Citada en T-N12.1.2, parte 4 y «Fuentes»; sale la marca. Sin corrida nueva |
| U-N12.1 H2 | hecho | `ConModeloTests.cs` sin los `??`: sin `IA__Endpoint` o sin `IA__Modelo`, `Assert.Ignore` con el motivo. **Turno 1440** (terminado): 18/18 y la prueba LLM se salta con su motivo. El bloque del capítulo quedó igual a `RG/`. La `SALIDA.md`, paso 1, se reemplazó por esta corrida, hecha tal cual con `/repo`; en el capítulo, la línea nueva y el tramo del salto. `README.md` L24 y L61 |
| U-N12.1 H3 | en parte; **BLOQUEO, turno 1480** | La dirección sale de la salida ya registrada de EJ-N12.25, pasos 7 y 8 (`--network guias-ia-publica`, `http://gateway`), y el texto de la parte 4 la cita. La orden de `ConModeloTests` pasó a esa red y esa dirección, rotulada «no se corrió». El paso 3, que tiene su registro pegado, no se repitió: turno 1480 en cola 20 min (§7), cancelado. Además pide levantar la red del compose de `servidor-local`, y `ollama` y `nginx` no están en la lista de la carta 039. La marca queda, con el turno |
| U-N12.1 H12 | **BLOQUEO, turnos 1455 y 1480** | 1455: estuvo ~20 min en cola y, al activarse, `127.0.0.1:8080` estaba ocupado por un contenedor de otro grupo; `docker run` falló y el turno se canceló. 1480: 20 min en cola, cancelado. Queda «así no se corrió», y la marca dice los turnos |
| U-N12.2 H4, H5 (`RG/`) | hecho | Mapa: copiadas del capítulo las filas T-13, T-14, I-02, I-20, G-06 y G-10 (89 de 89 filas `X-nn` idénticas); L79 (sólo T-12 *no se hará*) y L162 (B-06 cercano). `README.md` L4 y L6 |
| U-N12.2 H4: `verificar.sh` y fallas | hecho | Corrido sin contenedor, como en la 1154: bash 5.2.37, GNU awk 5.2.1, sed 4.9 y grep 3.11. `sin fallas`, código 0; sólo cambian T-13 y T-14 («1 intención(es)»). Las 3 fallas salen idénticas. sha256 nuevo del mapa en la `SALIDA.md`. El panel está sin cambios desde `73a6603`: la `SALIDA.md` decía `aa7a889`, y se corrigió. Reemplazado el tramo del control 2 en T-N12.2.1; salieron las 4 marcas |
| U-N12.2 H6 | hecho | `SALIDA.md`: sección «La revisión de un compañero», con fecha, sobre H4, H5 y H7, sin ids de la bitácora |
| 00-Como-Leer L127 | hecho | Cotejado con EJ-N12.I `README.md` L5 y L13: `95c5fdd`, con `git archive`. El comentario quedó como fuente |

**Comprobado:** todas las líneas de salida pegadas en U-N12.1 y U-N12.2 están en alguna `SALIDA*.md` de `RG/` (salvo el árbol de carpetas). En lo que toqué de `RG/`, un `grep` de bitácora (fase, turno, presidencia, H\d, 1154, 1328) da 0.

**Para el barrido / Corridas-Pendientes:** U-N12.1 H12 (paso 2 tal cual, con los `curl` desde el host) y H3 (paso 3 con la red del compose). `Ejemplos/README.md` general no lista `EJ-N12.2-SALIDA.md`: no lo toqué.

**Caracteres (`wc -m`):** U-N12.1, 101.940 → 102.598; U-N12.2, 108.169 → 107.709.

**Al cerrar:** no levanté ningún contenedor `guias-g6a-*` y no queda ninguno; borré los `bin/` y `obj/` del paso 1 en EJ-N12.20; no creé volúmenes ni redes.
