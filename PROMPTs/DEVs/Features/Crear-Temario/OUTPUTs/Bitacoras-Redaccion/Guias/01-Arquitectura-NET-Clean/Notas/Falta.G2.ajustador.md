# Lo que le falta a la guía 1: grupo G2, ajustador (fase 1236)

Capítulos U-N1.10, U-N1.2 y U-N1.3. Script: `diffs/G2.ajuste.1236.py`; diffs: `diffs/<capítulo>.1236.diff`. Los bloques de código existentes no cambiaron (comparados uno por uno); se sumaron 4 bloques de órdenes.

## Caracteres (`wc -m`)

| Capítulo | Antes | Después | Diferencia |
| --- | --- | --- | --- |
| U-N1.10 | 132.899 | 135.392 | +2.493 |
| U-N1.2 | 50.477 | 52.507 | +2.030 |
| U-N1.3 | 60.119 | 61.557 | +1.438 |

## Pistas

Todas las preguntas guía llevan su pista debajo, con ancla a la sección y la parte. No hay preguntas sin pista.
- U-N1.10: 34 de 34. U-N1.2: 16 de 16. U-N1.3: 15 de 15.
- La pista dice que la guía no trae la respuesta, o no la mide:
  - T-N1.2.3: en qué se diferencian la hexagonal y la cebolla (SIN VERIFICAR en la parte 4).
  - T-N1.10.2: qué hace .NET con un registro escrito después de `builder.Build()`. No se corrió.
  - T-N1.10.5: cuántos `AltaDeTramo` se crean con `pedidos.sh`. La corrida no los cuenta: se razona desde el ciclo de vida.

## Órdenes

Sumadas, copiadas de la `SALIDA.md`:
- U-N1.2, T-N1.2.1, vuelta atrás de la falla 2 (EJ-N1.11, paso 6): `dotnet remove … reference …` y `rm …/Atajo.cs`.
- U-N1.3, T-N1.3.3, la corrección (EJ-N1.14, paso 5): el `sed` de vuelta a `AddScoped` y `dotnet test`.
- U-N1.10, T-N1.10.7, falla 1 (EJ-N1.22): el `sed`, el `dotnet build` y la corrida en `Production`. Falla 2: el `sed`.

Faltan, para la presidencia:
- **EJ-N1.22:** entre una falla y otra, la `SALIDA.md` repone `Program.cs` con `cp /tmp/Program.cs.original …`, pero no trae la orden que crea esa copia. Por eso la guía no da la orden para reponer, y quien haga la falla 2 después de la 1 tiene las dos a la vez.
- **EJ-N1.22:** en la `SALIDA.md`, los `sed` de las fallas van sin comillas y así no corren en `bash`. En la guía se pusieron entre comillas simples, como los correría el lector.
- **Falla 3 de EJ-N1.22, y EJ-N1.2 y EJ-N1.7 (E\*, salida capturada):** el texto no manda reproducirlas. No se les sumaron órdenes.

## Ajuste mecánico

- **Fuentes.** Sale la fecha de consulta de 29 líneas del texto: queda en «Fuentes». La única que no estaba allí, la de `…DependencyInjection.Abstractions` en T-N1.10.4, se pasó a «Fuentes».
- **Sigla desde la segunda «Fuentes».** Cada fuente repetida queda con su título y un ancla a la sección donde está completa, sin la URL visible: 13 líneas de «Fuentes». `ARQ` va completa la primera vez, y en U-N1.2 se la nombra en su primera mención del texto.
- **Fórmula de C1.** Salen 5 párrafos que no decían otra cosa (3 en U-N1.10, 1 en U-N1.2 y 1 en U-N1.3). Quedan los que dicen qué cambia con C.
- **Versión y entorno.** Sin cambios: las menciones completas están en «Precondiciones», «Dónde» o «Fuentes», y las demás ya van cortas («con el SDK 10.0.403»).
- **Siglas internas.**
  - `PC:`, `PA:`, `PG:` y `ART` pasan a `<!-- etapa 6 -->`: 15 casos: 10 en U-N1.2 y 5 en U-N1.3. U-N1.10 no tenía ninguno a la vista.
  - En «Fuentes» queda la descripción en palabras. «Alcance del compromiso» para `PC:L178` y «fila de estructura y definición de terminado» son lectura del texto que las usa.
  - Cada «Para quién» remite E1 a E7, C1 a C5, los núcleos (N) e I1 al marco (`#mr-escenarios`, `#mr-contextos`, `#mr-lectura`, `#mr-incrementos`), y dice qué son B y C.
