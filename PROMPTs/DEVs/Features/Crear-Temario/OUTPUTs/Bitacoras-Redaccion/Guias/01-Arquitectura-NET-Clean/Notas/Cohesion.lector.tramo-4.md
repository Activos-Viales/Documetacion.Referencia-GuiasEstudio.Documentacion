# Cohesión · lector · guía 1, tramo 4 (U-N2.1, U-N2.7, U-N2.2)

Lo leí como pasante el 10/12. REM: busqué los 60 ids `](#…)` con `grep -rln 'id="<id>"' BR/Guias/ BR/01-Marco-De-Referencia/` y no falta ninguno. Ninguna sección pasa de 30.000 caracteres (la mayor es T-N2.2.2, con 21.715). Hashes: `git -C RG log -1` por carpeta.

| Tipo | archivo:L | Cita | Propuesta |
|---|---|---|---|
| REM | U-N2.7:L10,572,609,780,842,1040; U-N2.2:L10,84,264,266,278,280,284,408,447,487,508,746 | «(anexos, L239)», «(cuerpo, L277)» | Anclas del Plan a la vista. En U-N2.1 están en `<!-- etapa 6 -->`: hacer lo mismo. V1 no las ve si sólo busca `PC:L` |
| REM | U-N2.7:L672,766,859,1026 | «revisión `8c59f17`» (EJ-N2.15) | La última es `aa7a889`, y sólo ahí están los pasos 10 a 12 con `LogTo` que se citan en L836 y L972 (`grep -c LogTo`: 0 contra 10) |
| NE | U-N2.1:L25 | «segunda parte (pasos 8 a 19)» | Se citan los pasos 21 y 22 (L361, L546; U-N2.2:L172), que están en la «Tercera parte» de `SALIDA.md`: sumarla |
| VOC | U-N2.7:L836 | «objeto de valor es un dato hecho de varios valores» | Choca con U-N1.4:L48 y con `CodigoDeTramo`, de una columna (U-N2.1:L353): remitir a U-N1.4 |
| PAR | U-N2.7:L1171 | «Un límite al leer… `RX12`» | Repite U-N2.1:L546-553: dejar una línea y remitir |
| PAR | U-N2.7:L6; U-N2.2:L62 | «EF Core (*Entity Framework Core*…)» | Ya está definido en U-N2.1:L54 |
| PAR | U-N2.2:L62; U-N2.7:L160 | `UseSqlite`, `DependencyInjection.cs:L13` | EJ-N1.3 aparece dos veces: remitir |
| PAR | U-N2.7:L580 | clave primaria y clave foránea | Ya está en U-N2.1:L60 |
| REP | U-N2.2:L78,658 | «LINQ (definidos… aquí)» | La dueña es U-N1.0 (L90): remitir |
| VOC | U-N2.2:L78,524 | «Términos de apoyo, para el glosario común» | Es una nota para la 1160 que quedó a la vista; el mismo patrón está en otros 9 capítulos |
| NE | U-N2.1:L114,289,363; U-N2.7:L606,849; U-N2.2:L8,532 | «I0», «I7», «(I6)», «Bloques 1 y 2» | Se definen en `#mr-incrementos` y nadie enlaza ahí: sumar el enlace junto a escenarios y contextos |
| NE | U-N2.2:L90,266,284,447 | «el ADR de la tarea 3», «tarea 8» | Son tareas del Plan sin explicar |
| NE | U-N2.7:L23-85 | `UseNpgsql` y una base PostgreSQL | Esto se lee antes de U-N2.2. Falta el aviso de U-N2.1:L783 («se reproduce después de T-N2.2.1») |
| NE | U-N2.2:L522,658,682 | «Paso 6: el largo… (`SALIDA.md`, paso 9)» | Hay dos numeraciones de «paso»: renombrar las de la sección |
| NE | U-N2.1:L994 | «quien sólo consulta (nivel 1)» | Los niveles se definen recién en U-N2.2:L264 |
| REM | U-N2.7:L1005 | «`Plantilla-ADR.md`» | No existe `Plantillas/` en la guía 1 (`ls`): listarla |
| REM | U-N2.7:L590,756,1020; U-N2.2:L752 | «`Anexo-Mapeos-EF-Core.md`» | No tiene enlace, y en `BR/` el archivo se llama `Anexo-Mapeos.md` |
| REM | U-N2.7:L953,963 | «### Falla: TPT…» | Está dentro de un bloque de código, pero un `grep '^###'` lo toma por título |
| PEND | 1145, U-N2.1 H2 | el límite del conversor | Hecho: medido en el paso 22 (U-N2.1:L546) |
| PEND | 1145, U-N2.2 H1 y H4 | EJ-N2.10 entre los km 0 y 12,5; `Relational` | Hechos: U-N2.2:L679 y L172 |
| PEND | 1145, anexo H1 | `migrations add` de TPC con el registro | Hecho en `RG/` (pasos 10 a 12), pero con el hash viejo (fila 2) |
| PEND | 1145 | T-N2.1.1 no enseña `ComplexProperty` | Vigente: `ART:L767` le da T-N2.1.1 como dueña y lo define T-N2.7.4:L836. Lo decide el crítico |
| PEND | 1145 | las constantes de `CodigoDeTramo` | Vigente (U-N2.1:L579) |
| PEND | 1236 | E, AC sin explicar | Vigente: U-N2.1:L20, U-N2.2:L54 |
| PEND | 1214 | el digest de PostGIS | Vigente: falta en U-N2.1:L22 |

## Los tres más graves
1. Las anclas del Plan a la vista: 18 líneas en U-N2.7 y U-N2.2, con un formato que V1 no busca.
2. EJ-N2.15 se cita en `8c59f17`, una revisión que no tiene la evidencia del registro.
3. «Objeto de valor» tiene dos definiciones distintas.
