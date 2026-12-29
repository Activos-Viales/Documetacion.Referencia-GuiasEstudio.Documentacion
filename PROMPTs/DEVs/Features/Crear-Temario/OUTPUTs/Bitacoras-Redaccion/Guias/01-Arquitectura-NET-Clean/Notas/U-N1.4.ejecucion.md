Método: ejecutor del capítulo (carta 019 §2.2; despacho 1144)
Fecha-hora: 2026-12-09
Quién: ejecutor de U-N1.4 (cap. 8), fase 1144

# U-N1.4 · Ejecución

El capítulo no tiene nada que correr: sus dos ejemplos ya tienen salida registrada. No se pidió turno ni se corrió ningún contenedor.

| Ejemplo | Estado | Salida | Revisión | Turno |
| --- | --- | --- | --- | --- |
| EJ-N1.12 | cadena (no se reconstruye, despacho) | `RG/Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/SALIDA.md` | `RG` rama `construccion/escritura`, último commit de la carpeta `883da15` (2026-12-09 03:41) | el de la cadena (Cadena.1, Cadena.panel-y-validaciones) |
| EJ-N1.4 | E (existente) | `LAB/capturas/L09-domain.txt` y `L10-setter-privado.txt` | `LD/` @ `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` (HEAD; las capturas, sin cambios desde `203ebd7`, 2026-09-20) | no se corre |

## Lo que sirve a quien escribe

- **EJ-N1.12** trae `Tramo`, `CodigoDeTramo`, `Superficie`, `DomainException` e `ITramoRepository` en Domain, con SDK 10.0.403. Pruebas: Domain 21/21, Application 1/1, Infrastructure 1/1, WebAPI 2/2, más las del diccionario (rango y decimales de las progresivas, formato del código y de la ruta). Falla provocada medida: `CS0200` (asignar `ProgresivaDestinoKm` desde afuera) y `CS1729` (crear un `Tramo` con `new`), no CS0272 ni CS0122. Esas reglas dan 422 en el alta (carta 021 §2.2); el texto describe el código de la carpeta.
- **EJ-N1.4** es de otro dominio (`MyProject`, entidad `Producto`): L09 es la compilación de Domain sola, sin dependencias (`Build succeeded`, 0 errores); L10 es la falla `CS0200: 'Producto.Precio' cannot be assigned to -- it is read only` al asignar desde Application. Las capturas se hicieron con la imagen `mcr.microsoft.com/dotnet/sdk:10.0` (SDK 10.0.400, digest `sha256:e1ffd2a9…a64c`), el 2026-09-18, no con la 10.0.403 de `RG/`: si se cita, se cita con su SDK y su fecha. Sirve de contraste o de segunda prueba del mismo código de error; la prueba del tramo es EJ-N1.12.
- `LD/` es público (`VIS`, 2026-12-09): se puede nombrar y enlazar.
- T-N1.4.3 («qué regla vive en la base») no tiene ejemplo propio en TR §3 ni en el despacho: lo que la base hace con la precisión 9,3 y los índices queda en la cadena (EJ-N2.7, capítulo 14). Si la sección quiere una salida de la base, va SIN VERIFICAR o remite a ese capítulo.

Sin BLOQUEO.
