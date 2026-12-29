# U-N1.5 (cap. 9) · Ejecución — fase 1144

El capítulo no tiene nada que correr en esta fase: no se usó turno ni contenedor.

| Ejemplo | Tipo (TR §3, despacho) | Estado | Salida | Turno |
|---|---|---|---|---|
| EJ-N1.13 | cadena (AC, construido en 1202/1213/1233) | completo; no se reconstruye ni se edita | `RG/Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md` (corrida 2026-12-09 03:27, `sdk:10.0.403`; 8+21+1+2 pruebas en verde; falla provocada: sin la regla del código repetido, 1 en rojo y 7 en verde). Commit de `RG/` 883da15 (rama `construccion/escritura`) | el de la cadena |
| EJ-N1.5 | E (existente) | tiene salida registrada: no se vuelve a correr | `LAB/capturas/L11-tests.txt` y `L12-regresion.txt` (de `ARQ`, en `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`). Repo `LD/` (público, `VIS`), `git rev-parse HEAD` = 19fa5b9b4edd788e3c94485f5fa160e2df16af5d (main); último cambio de las dos capturas: 203ebd7 (2026-09-20). L11: 2026-09-18, imagen `sdk:10.0` (SDK 10.0.400), 1 falla y 1 en verde, código de salida 1 | — |
| EJ-N1.16 | integración (ID-2, porción E1 con B y C, K-NI.1) | A CONSTRUIR para la etapa 4 (Coordinacion-Trazados.md, «Carpetas») | — ; la carpeta `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/` no existe todavía y no se creó | — |

Para quien escribe:
- EJ-N1.13 confirma el alta con `IUnidadDeTrabajo` desde el caso de uso (`src/EJ-N1.13.Tramos.Application/IUnidadDeTrabajo.cs` y `AltaDeTramo/AltaDeTramoHandler.cs`), como pide la carta 021 §2.2. Sus salidas se citan de su `SALIDA.md`, sin predecir otras.
- EJ-N1.5 corrió con `sdk:10.0` (10.0.400), no con el SDK fijado 10.0.403: si el texto muestra su salida, lo dice; no se repitió porque la carta 019 §2.2 no repite los E con salida registrada.
- EJ-N1.16 queda en el texto como A CONSTRUIR (integración, etapa 4), sin salida.
