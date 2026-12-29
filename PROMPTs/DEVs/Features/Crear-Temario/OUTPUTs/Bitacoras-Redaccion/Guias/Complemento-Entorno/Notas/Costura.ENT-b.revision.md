Método: revisor de costura (carta 039 §2.2; despacho 1328, grupo ENT-b), sin cómputo · Fecha: 2026-12-09

# Costura ENT-b (U-N6.6) · Revisión

**Veredicto: CONFORME.**

**Remisiones de la pieza.** La lista no pide ninguna para U-N6.6. Las internas (`#u-n6-1`, `#u-n6-5`, `#t-n6-1-2`, `#t-n6-5-1`, `#t-n6-6-1`, `#t-n6-6-2`) apuntan a encabezados que existen. Las que van a otras guías llevan `<!-- etapa 6 -->`, como en U-N6.1 a U-N6.5. No se tocó nada.

| Pendiente (lista y nota del ejecutor) | Comprobación |
| --- | --- |
| H1: `ci.yml` | `git status` de RG: `ci.yml` sin cambios. La copia del capítulo (L385-L428) es igual a la de RG (`diff` vacío). La condición de la lista no se cumplió |
| H8: `SALIDA.md` §2 | `git switch -c prueba/rojo` y `git restore`, `git switch main` y `git branch -d`, con su salida, en el `diff` de RG. Los mensajes coinciden con el `git.mo` en español del host («Cambiado a nueva rama '%s'», «Eliminada la rama %s (era %s).») |
| H8: `README.md` L52 | Las mismas órdenes, en dos bloques. Remite a `SALIDA.md` §2 |
| H10: código propio | `ci.sh` L57: `rm -f "$VARIABLES"; exit 66`. `EX_NOINPUT 66` está en `/usr/include/sysexits.h` L98. El `trap` todavía no está puesto en esa línea, así que el `rm` hace falta. La copia del capítulo (L96-L181) es igual a la de RG (`diff` vacío; 86 líneas). L66 dice 66 y ningún pasaje sigue diciendo «sale con 2». La corrida la hizo el ejecutor (turno 1461): no se vuelve a correr |

**Marcas de otra fase en el capítulo:** no hay «A CONSTRUIR», «pendiente de corrida» ni comentarios a la presidencia. Los tres SIN VERIFICAR (L365 y L438) son los que siguen hasta la publicación (1165) y están en la lista.

**Tramos de salida en el capítulo:** las líneas copiadas de §1 y §2 aparecen en `SALIDA.md` (2,4533 s; 2,7459 s; el `Failed` del bacheo; `23502`).

**Bitácora en RG:** un `grep` de presidencia, bitácora, despacho, fase, turno, hallazgos, ejecutor y SIN VERIFICAR en `EJ-N6.15/` no da nada.

**Corregido (forma, en `RG/…/EJ-N6.15/SALIDA.md` L730):**
- «(20:4x)» pasa a «(20:42 a 20:52)», como en el encabezado.
- «del commit de `main` del clon en que se creó» pasa a «…en que se creó: en cada clon, el suyo». El hash que se ve (`a632426`) no está en RG y no es el `a9d26fc` del encabezado, porque es un commit del clon.

El capítulo no copia esa línea.

**Para el barrido o la cohesión (no se tocó):**
- L209: «menos de un minuto» vale para la corrida de §1. Con el host al 96 %, la repetición pasó el minuto (nota del ejecutor). Hay que decir que depende de la carga o quitarlo.
- `README.md` L3, «Estado: A CONSTRUIR, construido…»: la misma forma está en 13 README de RG (Entorno, Mapas y EJ-N5.12). Se decide para todos juntos, no en un solo grupo.
- Que `ci.yml` pase a filtrar sólo en `push` lo decide la presidencia. Si cambia, desmiente T-N6.6.2 parte 2, la pregunta de la parte 5 y U-N5.8 L244.

**Encendido:** `docker ps -a` y `docker volume ls` con `name=guias-ci` no devuelven nada. Sin commit.
