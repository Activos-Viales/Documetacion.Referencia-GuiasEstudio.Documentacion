Método: aplicador (carta `EXP2/evidencia/017-carta-piloto.md` §1.4), sobre `PI/Escritura.notas.md`, `PI/Revision.md` y `PI/Aplicacion.md`
Fecha: 2026-12-08 · Quién: aplicador (fase 1141)

# Molde: lo que `PL` tiene que cambiar después del piloto

Diferencias contra `PL`, que no se editó. Sale de **un solo tema** (T-N1.1.2): lo que es medida se marca como tal y no se generaliza (R4).

| # | Dónde en `PL` | Hoy dice | Cambiar a | Por qué |
| --- | --- | --- | --- | --- |
| M1 | §1, tabla de siglas | `REST`, `ARQ` sin ruta; no hay `LAB` | `ARQ` = `LAB/Lab-Documentos/Lab-Documentos/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`; `LAB/capturas` = las capturas del laboratorio de `ARQ`, con revisión. Y en la guía publicada, cada sigla citada va en una lista de fuentes al final | `REVI` H12; notas 6 |
| M2 | §5.1, línea de cabecera | Un estado por ejemplo | Permitir estado por tramo: «EJ-N1.1 (E: pasos con 10.0.403; falla con 10.0.400)» | Notas 1: dos salidas con dos SDK |
| M3 | §5.2, parte 4, «Dónde» | «ruta y revisión, o `SALIDA.md`» | «la ruta en `RG/` (o A CONSTRUIR) y la revisión de cada captura, en una línea; nunca una ruta de la bitácora». La salida de trabajo de la bitácora se copia a `RG/…/SALIDA.md` antes de G2 | `REVI` H3 y H11; notas 2 |
| M4 | §5.2, parte 4 | No dice si el código va en la sección | «Los archivos que el lector escribe a mano van completos en la parte 4; lo que genera una plantilla (`dotnet new`) no se copia» | `REVI` H3: el novato no podía reproducir |
| M5 | §7, nueva regla | — | «**No predecir la salida.** Un código de error, un mensaje o un valor que no salió de una corrida del mismo caso no se escribe como resultado: se cita la captura con su caso, y lo propio va SIN VERIFICAR hasta correrlo» | `REVI` H1: el par CS0234/CS0246 se trasladó de dos bibliotecas a una consola |
| M6 | §7, «Lo existente se cita…» | Ancla por documento | Sumar: «el ancla apunta a la línea que dice lo citado, y la cita conserva los calificativos de la fuente (p. ej., "públicos")» | `REVI` H2 y H5 |
| M7 | §5.1, remisiones | El enlace se pide para el ancla | Sumar: «toda mención de otro T- o U- en prosa o tabla va como enlace `[T-…](#t-…)`; no dentro de bloques de código» | `REVI` H8; `PI/Aplicacion.md`, H8 |
| M8 | §5.2, parte 3 | Siete filas siempre | Mantener las siete filas (§10, ítem 4), pero permitir juntar las «No aplica» en una fila: «E3, E6 · No aplica: …» | Notas 5: 1.200 caracteres en un tema conceptual. Propuesta, no medida |
| M9 | §5.2, parte 2 | Sólo los conceptos del tema | Sumar: «los términos de apoyo (SDK, ensamblado, código de salida…) se definen en una frase la primera vez y van al glosario común»; crear la ruta del glosario | Notas 4 y V-NOV |
| M10 | §4, «Qué hay que saber antes» | Prerrequisitos por id | Sumar: «lo que ninguna unidad enseña se declara "se da por sabido" y se anota como deuda del temario» | `REVI` H6: la terminal no tiene dueño (`ART:L642`, L1305) |
| M11 | §4, «Qué es» | Dos o tres frases | Sumar: «si el título nombra un concepto que ningún tema del capítulo trata, una frase dice dónde se trata» | `REVI` H7 |
| M12 | §3, `sdk_validado` | Un entorno por salida | Ejemplo explícito con dos SDK: `"SDK 10.0.400 (capturas L); SDK 10.0.403 (EJ-N1.1, 2026-12-08)"` | `REVI` G2 |
| M13 | §10, «Quedan abiertos» | Largo del capítulo abierto | Registrar la medida: T-N1.1.2 = 11.649 caracteres con código y trampa (rango del trazado 4.000 a 8.000, SIN MEDIR). No fijar un rango con una sola muestra | `PI/Aplicacion.md`, largo |
| M14 | §9, G2 | — | Casilla: «lo escrito a mano está en la parte 4 o en `RG/…/SALIDA.md`» | M4 |

## Lo que el piloto confirma de `PL`

- Las siete partes en orden, el bloque por concepto con pregunta, respuesta y «qué no es», y el ancla explícita `<a id>` (§10, ítems 1, 7 y 8): la revisión no los objetó.
- La parte 7 con tabla de campos sirve aun con un artefacto de una línea.

No decide los umbrales de G4 (`REVI` §3, PROPUESTA) ni la partición de la guía 1.
