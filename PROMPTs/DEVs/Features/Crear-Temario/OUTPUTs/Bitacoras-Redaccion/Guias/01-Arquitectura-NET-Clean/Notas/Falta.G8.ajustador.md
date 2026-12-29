# Falta, G8 (U-N3.3, U-N3.4): el ajustador (fase 1236)

Script propio (reemplazos exactos, cada uno con su única aparición comprobada) y `diff` en `Notas/diffs/U-N3.3.1236.diff` y `U-N3.4.1236.diff`. Comprobado con el script: los bloques de código originales siguen iguales y en orden (47 de 47; 31 de 31), no se perdió ningún destino de enlace ni ninguna cita «…», y no queda ningún ancla `PC:`/`PA:`/`ART` fuera de un comentario.

## Caracteres (`wc -m`)

| Capítulo | Antes | Después | Diferencia |
| --- | --- | --- | --- |
| U-N3.3 | 138.549 | 143.152 | +4.603 |
| U-N3.4 | 137.076 | 143.338 | +6.262 |

## Pistas

- **U-N3.3:** 12 de 12 con pista (T-N3.3.1: 3; T-N3.3.2: 5; T-N3.3.3: 4). La de la migración `Cuentas` dice que las columnas no están en la guía: se leen en el archivo de la migración de EJ-N3.9.
- **U-N3.4:** 14 de 14 (T-N3.4.1 a T-N3.4.4: 3 cada uno; T-N3.4.5: 2). La de la variante del ADR dice que eso lo responde el ADR del proyecto, no la guía. La de la prueba negativa con el panel en el mismo proceso remite al modelo de EJ-N3.11, porque T-N3.4.5 no tiene ejemplo.
- Las 8 viñetas «¿Cuándo no aplica?» no llevan pista: ya traen la respuesta.

## Órdenes

**Sumadas** (copiadas de la `SALIDA.md`, con las comillas que piden `|` y `;` en bash):
- U-N3.3: los contenedores, la compilación y el paso 5 de EJ-N3.9 (antes de «Lo medido»), y el arranque de la API y el panel del paso 7 (antes de 7.1).
- U-N3.4: los contenedores, `dotnet tool restore`, la compilación, el `export` y el paso 5 de EJ-N3.11 (T-N3.4.1), y otra vez el paso 5 en T-N3.4.2. La prueba y el `cp` que deshace cada falla (pasos 6, 7 y 8 de EJ-N3.11, y paso 6 de EJ-N3.12). Las tres `dotnet ef` del paso 10.

**Para la presidencia (no se inventó nada):**
1. Las `dotnet ef` de los pasos 7 (EJ-N3.9) y 10 (EJ-N3.11) están resumidas con «…» en la salida. Se completaron con `--project` y `--startup-project` del paso 2 de la misma salida. A las `dotnet run` de EJ-N3.9 se les sumaron `ASPNETCORE_ENVIRONMENT=Development` y `--no-launch-profile`, que la salida declara en «Qué se corrió». Falta una corrida que lo confirme.
2. Ninguna salida tiene la orden que crea las copias `/tmp/….original` que el `diff` y el `cp` de cada falla usan (EJ-N3.9 paso 6, EJ-N3.11 pasos 6 a 8, EJ-N3.12 paso 6). EJ-N3.9 paso 6 tampoco trae el `cp` que la deshace.
3. EJ-N3.9 no muestra cómo reciben sus pruebas con base `ConnectionStrings__TramosPruebas` (EJ-N3.11 la exporta en su paso 4) ni `dotnet tool restore`.
4. Las líneas `sed` de las fallas, dentro de los bloques que no se tocan, van sin comillas, como las imprime la salida. Copiadas tal cual, fallan en bash.

## Ajuste mecánico

- **Fuentes:** `TAUTH` va completa la primera vez en cada capítulo, con el mismo destino de enlace. Las otras tres citas repetidas de Microsoft Learn pasan al título. Salen 5 fechas de consulta del cuerpo y 8 de «Fuentes» posteriores (queda la primera de cada URL en el capítulo).
- **Versión y entorno:** sin cambios. Fuera del código, sólo aparecen en «Precondiciones», o ya en forma corta.
- **«En C1 no hay diferencia»:** sale un párrafo (T-N3.3.3). Los otros cinco dicen qué cambia, y quedan.
- **Siglas:** E1-E7, C1-C5, B y C se explican en «Para quién», con remisión a `#mr-escenarios` y `#mr-contextos`. Las 21 anclas `PC:`/`PA:` pasan a `<!-- etapa 6: … -->`. Donde la fuente no se nombraba, ahora dice «Plan de Trabajo de la PPS».
