# Lo que falta: G6, ajustador (fase 1236)

Capítulos U-N2.9, U-N3.1 y U-N3.2. Script: `diffs/G6.1236.ajuste.py` (cada reemplazo con su cuenta esperada: si no coincide, no escribe). Diffs: `diffs/<capítulo>.1236.diff`. Comprobado con script: los bloques de código originales están intactos, no se perdió ningún destino de enlace ni ninguna cita literal («…» de 20 caracteres o más), y todas las anclas nuevas existen (`t-n…`, `mr-…`).

## Caracteres (`wc -m`)

| Capítulo | Antes | Después |
| --- | --- | --- |
| U-N2.9 | 62.342 | 65.585 |
| U-N3.1 | 116.430 | 120.073 |
| U-N3.2 | 104.310 | 106.364 |

## Pistas

- **U-N2.9:** 17 de 17. Una, sin respuesta en la guía: T-N2.9.1, «si cambiás el orden de las dos escrituras»; la pista remite a la corrida de EJ-N2.17 con las llamadas invertidas.
- **U-N3.1:** 25 de 25. La segunda mitad de T-N3.1.3, «dos altas del mismo código a la vez», remite a «Lo que este ejemplo no mide» (SIN VERIFICAR).
- **U-N3.2:** 17 de 17. Dos sin respuesta: T-N3.2.2, «¿y si borra el transformer?», y T-N3.2.4, «si no se registra» `EsquemaBearer`; las dos remiten a una corrida de EJ-N3.6 que no está hecha.

## Órdenes

- **Sumadas:** U-N2.9, al final de la parte 4 de T-N2.9.1: los dos contenedores, `dotnet build` y `dotnet run` de EJ-N2.17 (el capítulo no tenía ninguna orden y la parte 3 manda provocar el fallo y correr las siete variantes). U-N3.1, T-N3.1.2: los dos contenedores de EJ-N3.3, donde el texto remitía a `SALIDA.md`; y el `dotnet ef database update` completo, que estaba sin argumentos.
- **Faltan (para la presidencia):** las tres corridas que piden las pistas sin respuesta, porque no están en ninguna `SALIDA.md`. Las fallas provocadas de EJ-N3.3 (pasos 7 y 8) se cuentan y no se mandan reproducir: no les sumé orden. Si se suman, la copia previa (`cp … /tmp/Program.cs`) no está en su `SALIDA.md`. El `docker exec` de U-N3.1 usa `ej-n3-3-pg`, y el paso 11 de `SALIDA.md`, `tramos-pg`: el texto sigue el nombre de «Qué se corrió».

## Ajuste mecánico

- **Fuentes:** U-N2.9, 12 «consultado el…» que salen del cuerpo y de una tabla, más la de las cinco páginas de PL/pgSQL («Fuentes» trae todas); 3 repeticiones en «Fuentes» pasan a sigla. U-N3.1: RFC 9110, *Create web APIs*, `TMIN` y `ARQ` repetidos pasan a sigla, sin URL ni fecha. U-N3.2: la especificación OpenAPI (3), *Customize OpenAPI documents* y la ruta de EJ-N3.6 (2), en sigla; sale la fecha de consulta de «Paquetes». Los destinos de los enlaces `[texto](url)` no se tocaron.
- **Versión y entorno:** sin cambios. Todas las menciones están en «Precondiciones», «Dónde» o «Fuentes», o son una medida que depende de la versión (B-1 con Npgsql 10.0.3; el SQL de EF 10.0.12).
- **«En C1 no hay diferencia»:** queda la única que hay (U-N3.1, T-N3.1.4), porque el párrafo dice por qué no la hay.

## Siglas

En cada capítulo, al primer uso, una frase explica E1 a E7, C1 a C5 (y en U-N3.1 y U-N3.2, I0 a I7) y remite al marco (`#mr-escenarios`, `#mr-contextos`, `#mr-incrementos`). `ART` se explica como el temario de las guías. `PA:L239` (4), `PC:L232` y `PLAN` pasan a `<!-- etapa 6: … -->`.

## Fuera del ajuste

U-N3.2, T-N3.2.3: la pregunta decía «no se midió en EJ-N3.6», pero la parte 2 y la parte 4 de T-N3.2.1 dan la medida (paso 12). Ahora dice «medido en EJ-N3.6, paso 12 de `SALIDA.md`».
