# Falta: G9, el ajustador (fase 1236)

Capítulos: U-N3.5, U-N3.6, U-N3.7, U-N4.2. Script: `Notas/diffs/ajuste-G9.1236.py`, con reemplazos exactos y la cantidad esperada de cada uno. Si una cuenta no da, corta sin escribir nada y no entra en los bloques de código. Diffs: `Notas/diffs/<capítulo>.1236.diff`. Comprobado contra la copia previa: ningún bloque de código cambió (U-N3.5 suma uno nuevo); no se perdió ninguna URL de enlace, ninguna cita «…» ni ningún ancla `#`; no queda ningún ancla de la bitácora fuera de `<!-- etapa 6: … -->`.

## Por capítulo

| Capítulo | Preguntas con pista | Sin pista | Órdenes sumadas | Caracteres (`wc -m`) |
| --- | --- | --- | --- | --- |
| U-N3.5 | 15 de 15 (ya estaban; revisadas) | 0 | 1: la base y el SDK de EJ-N3.14, copiadas de «Qué se corrió» (T-N3.5.2, parte 4), donde el texto remitía a `SALIDA.md`; y en la apertura, a dónde están las de los pasos 7.4 y 7.5 | 72.892 → 73.583 |
| U-N3.6 | 11 de 11 (ya estaban) | 0 | 0: las dos fallas («para reproducirla») ya traen su orden | 72.328 → 72.406 |
| U-N3.7 | 5 de 5 (nuevas) | 0 | 0: no manda reproducir nada | 20.532 → 21.492 |
| U-N4.2 | 15 de 15 (nuevas) | 0 | 1: las 15 pruebas del flujo (`SALIDA.md`, paso 4), para la demostración ante el compañero | 86.765 → 88.629 |

Total: 252.517 → 256.110 (+3.593).

## Ajuste mecánico

- **Fuentes.** U-N3.5: la fecha de consulta sale de las 7 citas en el texto. *Options pattern*, *App secrets* y *Externalized Configuration* van completas la primera vez y después por sigla: en el texto y en las «Fuentes» de T-N3.5.2 y T-N3.5.3. Los enlaces conservan su URL. U-N4.2: en T-N4.2.2 y T-N4.2.3, `DOC-UX`, Lab-E2E y `MS-FV` pasan a sigla con un ancla a la primera cita completa. U-N3.6 y U-N3.7 ya cumplían.
- **Versión y entorno.** Fuera de «Precondiciones», «Dónde», «Fuentes» y los bloques de código no había repeticiones. No se tocó nada.
- **«En C1 no hay diferencia».** Ningún párrafo de C1 la usa sola: todos dicen qué cambia con B o con C. Quedan.
- **Siglas.** E1-E7 y C1-C5 remiten por id al marco (`#mr-escenarios`, `#mr-contextos`, `#mr-actores`) en los cuatro capítulos. `PA:L…`, `PC:L…`, `ART:L…`, `ART` §5.1.4 y `TR-G1` §1 pasan a `<!-- etapa 6: … -->`: 6 en U-N3.5, 12 en U-N3.7 y 3 en U-N4.2. `RG/Ejemplos/` pasa a `Ejemplos/` en las «Fuentes» de U-N3.5.

## Para la presidencia

1. U-N4.2, T-N4.2.1, pregunta 2 («abandona el flujo y vuelve mañana»): la guía no la responde. La pista lo dice y remite a HC-2.
2. U-N4.2: la `SALIDA.md` de EJ-N4.10 no trae como orden la copia a `/tmp/w`, el arranque de la API aparte (paso 8) ni el del panel (paso 10). Están sólo en el `README.md`. El texto no los manda reproducir, así que no se inventó nada; para la corrida completa del compañero hacen falta.
3. U-N3.5 y U-N3.6: las pistas que ya estaban nombran la parte («la parte 2») sin ancla. Están dentro de la misma sección, así que quedan como estaban.
4. U-N3.7, «Fuentes»: `TAUTH`, `TEM-CONSUMO` y `TEM-ARQ` son tres archivos del mismo repositorio, cada uno con su fecha. Se dejaron así porque son tres fuentes distintas.
