# 1869 · verificacion · jue 17/12/2026 07:46-08:00 · VERDE

**Al empezar:** `construccion/2.2`, HEAD `c0919ba`; status: 10 `M` (00-Temario/README.md, Anexos/Glosario.md, CHANGELOG.md, la guía 1 parte 2 y los 6 de Ejemplos/ EJ-N2.15/.17/.19).

**Corridas**
- `correr_todo.py`: rc 0. V1-V9 VERDE. V7: 0 rojos, 115 fuera de banda (alarma). V9: 11 preguntas, CON-11 con 5 enlaces y CON-12 con 4, 0 rojos.
- `probar.py`: rc 0, 16 de 16 True y 0 False. Carpeta `probar` borrada.
- `verificar_todas.py LG-01-Arquitectura-NET-Clean`: rc 0, VERDE en los trece controles. Con `--vacia`: rc 1, ROJO (1 falla). Si se le pasa la ruta entera da KeyError: toma sólo el nombre de la carpeta.
- `Generadores/verificar.py --pizarras … --prohibidos …`: rc 0, «RESULTADO: ok»..

**Comprobaciones**
- Revision-Ejemplos: 0 P0 y 0 P1.
- P1-1 (EF1002): aplicado. Guía P2 L3244 remite a T-N2.2.2 (GeometriaTests L13-L15), «con `+` no avisa» (EJ-N2.17 SALIDA L246), y sólo `FromSqlRaw` interpolado queda SIN VERIFICAR. El antipatrón L3384 coincide. CHANGELOG L10 nombra sólo «EF1002 con texto interpolado en `FromSqlRaw`»: coincide.
- P1-2: aplicado. L5130 dice «antes de la reposición (paso 6, L710-L716) y otra vez después (paso 8d, L936-L942)».
- P1-3: aplicado. Glosario L468 limita el «No es» al valor puesto dentro del texto, y en las `…Raw` va como parámetro el que se pasa aparte.
- CHANGELOG L10 (ExcludeFromMigrations): corregido (lo ve la prueba de la función; la de migración y modelo, no). La guía L3352 dice lo mismo.
- Status: los 10 archivos son los que declaran las notas..
- `git diff`: 0 palabras de bitácora en las líneas agregadas.
- Contenedores `ej-n2-apl*` (docker ps -a): ninguno.

**Rojos:** ninguno.

**Para la presidencia (sin cambios):** P2-4 (la lista SIN VERIFICAR del CHANGELOG está presentada como cerrada) es una decisión. LEEME LG-01 L101 describe 12 de los 13 controles. Después del commit hay que rearmar las 6 «revisión `022dbbd`» de EJ-N2.15/.17/.19.
