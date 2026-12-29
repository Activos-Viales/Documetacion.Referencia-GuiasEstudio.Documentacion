# U-N2.1 · Ejecución (fase 1145, caps. 14 y 16)

Fecha: 2026-12-09. Rol: ejecutor (carta 019 §2.2). **Nada que correr:** U-N2.1 no tiene ejemplos AC ni E\* propios (TR §3, filas 14 y 16; despacho 1145). No se pidió turno ni se lanzó ningún contenedor.

## Ejemplos y estado

| Ejemplo | Estado | Dónde está la salida | Revisión |
| --- | --- | --- | --- |
| EJ-N2.1 (cap. 14) | E, con salida registrada: no se vuelve a correr | `LAB/capturas/L16-paquete-agregar-efcore.txt`, `L16-compilar-con-efcore.txt`, `L17-mismo-contrato.txt` (SDK 10.0.400, 2026-09-18); texto en `ARQ` §5.3 | `LD/` (hdcm-dev/Lab-Documentos, público según `VIS`), `main` `19fa5b9b4edd788e3c94485f5fa160e2df16af5d`; último commit que toca el laboratorio: `203ebd7` (2026-09-20) |
| EJ-N2.2 (cap. 16) | E, con salida registrada | `LAB/capturas/L18-sin-savechanges.txt` y `L18-corregido-con-savechanges.txt` (SDK 10.0.400, 2026-09-18); texto en `ARQ` §5.5 | la misma |
| EJ-N2.3 (cap. 16) | E, con salida registrada | `LAB/Variantes/Pedidos/` (con `Application/Common/IUnitOfWork.cs`); salida en `LAB/Variantes/capturas/V02-registrar-pedido.txt` y `V02-build-pedidos.txt` (SDK 10.0.400, 2026-09-19), transcrita en `ARQ` §4.10 | la misma |
| EJ-N2.7, primera parte (cap. 14) y lectura sin seguimiento (cap. 16) | cadena (1202/1213): no se reconstruye ni se edita | `RG/Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`: pasos 1 a 7 (modelo y configuración sin base; falla provocada del atributo de EF Core en `Tramo`, paso 6) | `RG/` rama `construccion/escritura`, `883da15` (2026-12-09 03:41) |

## Lo que sirve a la escritura

- La lectura sin seguimiento (`ConsultaDeRutas.DeLaZonaAsync`) ya tiene salida en la **segunda parte** de `SALIDA.md` de EJ-N2.7 («Segunda parte · Lo que sirve a quien escribe»: tabla `AsNoTracking` frente a con seguimiento; `SaveChangesAsync` devuelve 0 sin SQL como falla provocada). TR §3 dice que su salida se captura en el capítulo 19: el capítulo 16 muestra el código y remite por id a T-N2.3 / cap. 19 para la salida, o la cita de la segunda parte si la mesa lo decide; no se predice nada.
- Las capturas de `LAB` usan la imagen `mcr.microsoft.com/dotnet/sdk:10.0` (SDK 10.0.400, digest `sha256:e1ffd2a9…a64c`), distinta de la fijada para las guías (`sdk:10.0.403`): se citan como salida registrada del repositorio de origen, con su SDK.
- `LD/` es público (`VIS`, 2026-12-09): se puede nombrar y enlazar.

Sin BLOQUEO.
