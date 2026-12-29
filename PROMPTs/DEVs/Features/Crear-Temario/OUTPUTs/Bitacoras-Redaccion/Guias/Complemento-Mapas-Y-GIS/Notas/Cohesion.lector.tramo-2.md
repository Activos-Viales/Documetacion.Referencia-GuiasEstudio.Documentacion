Lector · Mapas y GIS, tramo 2 de 3 (U-N9.3, 148.637 car.) · fase 1163 · 2026-12-10
Leído antes: TR §1-§2, PLAN §4.2, Aplicacion-Cruces.md, Pendientes-Presidencia-MAP.md, Costura.barrido.md.

| # | Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | VOC | U-N9.3:L8, L556, L1128 | «el usuario de consulta (nivel 1)» para `tramos_consulta`; L506: «Los niveles son de las personas que usan la aplicación… no llegan a la base» | El marco (Marco-De-Referencia.md:L111) define nivel 1 como cuenta de la aplicación. Decir «la cuenta de consulta de la base», sin «nivel 1» |
| 2 | NE | U-N9.3:L8 | «el alcance C3 de los Bloques 1 y 2 (§3): el compromiso no trae datos espaciales» | «Bloques» (12 veces), «compromiso» (6), «tarea 3/4/7/9» y «Encuentro 2» no se definen. Una línea en «Para quién» que remita al marco §3 |
| 3 | REM | U-N9.3:L90, L1137 | «revisión `372f648`» | `git -C RG log -1`: EJ-N9.4 = fa24733, EJ-N9.5 = dbde341. V5 da rojo. Hay que actualizarlo al cerrar. EJ-N9.3 (L986) no cita revisión: sumar 372f648 |
| 4 | REM | U-N9.3:L1625, L1628, L1948 | «(`Caso-De-Estudio.md` §8)» | Sin ruta ni enlace: el pasante no lo encuentra. Enlace a `01-Marco-De-Referencia/Caso-De-Estudio.md` (armador) |
| 5 | VOC | U-N9.3:L86, L979, L1659, L1799 | «método tradicional (B)… SDD (C)»; «con B o con C»; «A y B cambian la línea» | La C ya es perfil C, Anexo C, sección C y C1-C5. En L86 y L979, «tradicional» y «SDD» en palabras; en L1659 y L1799, «técnico 1» y «técnico 2» |
| 6 | NE | U-N9.3:L506 | «como el del alta de la aplicación del cuarto bloque» | Choca con «Bloques» del Plan y adelanta. Mejor: «como el de la aplicación (pregunta «¿Puede la aplicación dar de alta…?», más abajo)». Las pistas «parte 2, segundo bloque» tienen el mismo cruce: usar «segunda pregunta» |
| 7 | REP | U-N9.3:L607-L630 | `CREATE FUNCTION tramos_trazabilidad()` entero | El dueño es la guía 1 (U-N2.5.md:L310, T-N2.5.1). Dejar la línea `pg_has_role…` (L632) y remitir |
| 8 | PAR | U-N9.3:L372-L483 y L1459-L1590 | `correr.sh` y `paso-qgis.sh` enteros, casi iguales entre EJ-N9.4 y EJ-N9.5 | Son 6.586 y 8.290 car. Remitir a `RG/` por ruta y dejar sólo `como()` y `qgis()` |
| 9 | VOC | U-N9.3:L10, L22, L964 | «registro de decisión», «ADR» | Se usa desde L10 y se define recién en L964. Definir o remitir a T-N1.7.2 en la primera mención |
| 10 | VOC | U-N9.3:L970, L1623, L1625, L1949 | «Esta guía tampoco la da… este complemento»; «Criterio de esta guía» | «Esta guía» (5 veces) y «este complemento» (4) nombran lo mismo. Dejar «este complemento» |

**REM, control.** Las 22 remisiones `](#…)` resuelven con `grep -rln 'id="<id>"' BR/Guias/`: un archivo cada una (`t-n2-2-3` aparece además en `Notas/diffs/hashes.1324.diff`). Hay 44 comentarios `<!-- etapa 6 … -->` para la limpieza del armador. V1: `grep -c` da 0 para «quien pidió», «del PO», «SDD estándar», «presidencia», «1328» y «1163». Las carpetas citadas existen (EJ-N5.8, EJ-N5.13, EJ-N2.12).

**PEND (Para la 1163 y lo de la 1328 que toca U-N9.3).**
- Secciones de más de 30.000: **vigente.** Con awk por `### T-`: T-N9.3.1 30.606, T-N9.3.2 33.521 y T-N9.3.3 35.218. Con la fila 8 bajan a unos 24.000 y 26.900. T-N9.3.2 necesita la fila 7 y la remisión de `editar-como-tecnico.py`.
- 1328, los dos `CHECK` SIN VERIFICAR: **hecho.** Ver L1636 (paso 3b), `SALIDA.md`:L245 de EJ-N9.5 y `git status` limpio.
- 1328, `.env.example` con `../../../../`: **hecho** (`grep '\.\./'` vacío).
- VIS, `related` del frontmatter y la cláusula de Google: **no son de este tramo.**

**Los tres más graves:** 1 (contradice el marco y a la propia L506), 3 (V5 en rojo) y 2 (el pasante no sabe qué son Bloques y compromiso).
