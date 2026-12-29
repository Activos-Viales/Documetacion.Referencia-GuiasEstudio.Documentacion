Método: revisor de costura (carta 039 §2.2; despacho 1328), fase 1328, grupo G4-b, sin cómputo
Fecha: 2026-12-09 20:4x · Capítulos: U-N11.5, U-N11.6

# Costura G4-b · revisión

**Veredicto: CONFORME.** No hubo nada que corregir: ni remisiones ni forma.

**Remisiones dentro de la pieza.** Las 17 anclas `#t-n11-…` y `#u-n11-…` de los dos capítulos existen en la pieza (comparadas con los encabezados de `U-N11.*.md`). Los EJ-N11.8 a EJ-N11.16 existen en `RG/Ejemplos/04-Agentes/`.

**Pendientes del grupo, contra la lista y la nota del ejecutor:**
- U-N11.5 H5: hecho. Turno 1431, `terminado`, salida 0 (en `infra.turno`). La fila del paso 4 dice «La encuentra con `--list`», y la lectura deja como SIN VERIFICAR que la instale.
- U-N11.5 H8 (opcional): no se hizo, con motivo. Ya está anclado en los `SKILL.md` de `v7.2.1` (aplicación de la 1152).
- U-N11.6 H2: hecho. Turno 1432, `terminado`, salida 0. Ya no queda SIN VERIFICAR, y se pegó la salida. Coincide con `01-LangChain/SALIDA.md`, L106-113.
- U-N11.6 H1: hecho. «Cotejo» al final de `Comparacion.md`, con la forma de `PL` §5.2, parte 4. Lo comprobé por muestreo contra las `SALIDA.md`: los 4 y 8 elementos, los 5 mensajes, las 24 + 2 skills y `809fb4e`. Ahora la línea de EJ-N11.16 (L243) remite al cotejo. La celda de Agent OS dice lo mismo en el capítulo (L254) y en `RG/`.
- H8 y H11 de U-N11.6 y EJ-N11.14 completa no son de esta fase (decisiones de la 1220 y de las 11:22).

**Marcas de otra fase.** No queda ningún «pendiente de corrida», número de fase ni comentario a la presidencia. Los «A CONSTRUIR» de EJ-N11.14 (L291 y L351) marcan el estado de la instalación completa, que no está construida: son una marca AC válida. Los `<!-- etapa 6 -->` son los de todas las guías.

**El código del capítulo contra `RG/`.**
- Los bloques nuevos son idénticos (`diff`): `U-N11.5` L819-820 contra `06-Agent-Skills/SALIDA.md` L500-501, y `U-N11.6` L116-133 contra «Cotejo».
- En `U-N11.5` hay cuatro líneas de órdenes que no aparecen literales en `RG/`: L148-149, L422 y L799. Son las versiones con `docker run` que pidió H9 de la 1152 (`~` = `/tmp`), no código copiado. No es de esta fase.

**La bitácora en `RG/`.** `grep` de fases, turnos, presidencia, despacho y H<n> en `Ejemplos/04-Agentes/`: 0. Sólo cambiaron `06-Agent-Skills/SALIDA.md` y `Comparacion.md`.

**Encendido.** `docker ps --filter name=guias-` muestra sólo contenedores de G2-c.

**Caracteres (`wc -m`).** U-N11.5 79.311 · U-N11.6 55.602 · `Comparacion.md` 18.536. T-N11.5.3 tiene 28.841, por debajo de 30.000.

**Uso de la imagen.** El ejecutor usó `node:26.14.0-slim`, que no figura en la lista de la carta 039. Ya estaba en i9dev y es la imagen fija del capítulo, así que no se trajo nada. Lo anoto para el cierre.
