Método: ejecutor de corridas (carta 039 §2.1; despacho 1328, grupo ENT-b) · Fecha: 2026-12-09

# Costura ENT-b (U-N6.6) · Ejecutor

Lista: «Para la 1328» de la 1150 en `Pendientes-Presidencia-ENT.md`, más el «pendiente de corrida» de `U-N6.6.aplicacion.md` (H10, el único).

| Pendiente | Estado |
| --- | --- |
| H1: si `ci.yml` cambia, el capítulo vuelve a copiarlo | **Hecho, sin cambio.** La lista no pide cambiarlo y el texto se apoya en el filtro actual: T-N6.6.2 parte 2 («Con el `ci.yml` de EJ-N6.15 tal como está… queda bloqueado» y las dos salidas), la pregunta de la parte 5 y U-N5.8 L244 (otra pieza). Moverlo a sólo `push` desmentiría esos tres pasajes. `diff` entre la copia del capítulo y `RG/`: vacío. Supuesto: si la presidencia decide otra cosa, eso es de la cohesión |
| H8: órdenes en `SALIDA.md` §2 | **Hecho.** `git switch -c prueba/rojo` con su salida, antes del `diff`; `git restore`, `git switch main` y `git branch -d prueba/rojo` con su salida, al final. Corridas en un clon de `RG/` (`a9d26fc`, rama `main` local), nunca en `RG/` (las otras ramas del grupo trabajan en ese árbol) |
| H8: órdenes en `README.md` L52 | **Hecho.** Las mismas cuatro órdenes, en dos bloques; el `diff` remite a `SALIDA.md` §2 |
| H10: código propio para «no encuentro», pendiente de corrida | **Hecho.** `ci.sh` L57: `exit 66` (`EX_NOINPUT`, «An input file (not a system file) did not exist or was not readable», `/usr/include/sysexits.h` de libc6-dev, fuente local oficial). Además borra el archivo de claves: antes quedaba en el temporal. Probado sin la carpeta y sin contenedor: antes, código 2 y `ci-variables.*` en el temporal; ahora, 66 y el temporal vacío. Copia del capítulo actualizada en el mismo paso (L152) y la parte 2 de T-N6.6.1 dice 66. Sin cambio de líneas: `ci.sh` sigue con 86 |

**Repetición de las dos corridas con el `ci.sh` nuevo** (turno 1461, `prioritario` 2/4, un solo turno para el compose, override fuera de `RG/` con etiquetas, db 1 CPU/1 GB y pruebas 1 CPU/3 GB). En cola a las 20:3x (techo libre 2,3 CPU, 0 GB), activo a las 20:42:48; corrida 20:42:53–20:52:51; cerrado `terminado`. Verde: 10 de 10, `CI: VERDE`, 0. Rojo: las mismas 7 de 10 por nombre (comparado contra `SALIDA.md`), `23502`, `CI: ROJO en el paso 4 (pruebas)`, 4. Las salidas de §1 y §2 siguen siendo las de la 1150: la línea que cambió no se ejecuta en esos caminos, y el párrafo nuevo del encabezado de `SALIDA.md` lo dice. Así siguen valiendo los tramos que copia el capítulo (2,4533 s y 2,7459 s).

**Contradicción, no corregida:** con el host al 96 % (23 de 24 hilos), restaurar tardó 54 s y el verde entero pasó el minuto. El capítulo (L209) dice «menos de un minuto», que vale para la corrida de §1. Para la cohesión: decir que depende de la carga o quitarlo.

**Para el revisor:** `README.md` L3 todavía dice «Estado: A CONSTRUIR, construido…» (marca de otra fase; no estaba en la lista). U-N5.8 y EJ-N5.12 (G2-c) usan `ci.sh` y no tocan la ruta que cambió, así que no hace falta nada ahí. EJ-N5.8 tiene cambios sin commit de otro grupo; la corrida usó su versión con commit, con el mismo código que `8c097dc`.

**Archivos tocados:** `RG/…/EJ-N6.15/ci.sh`, `SALIDA.md` y `README.md`; `U-N6.6.md` L66 y L152 (51.631 → 51.765). `ci.yml`, sin cambios.

**Encendido:** `docker ps -a` y `docker volume ls` con `name=guias-ci` no devuelven nada. Los `guias-id1-4b-*` del turno 1471 no son míos. Sin commit.
