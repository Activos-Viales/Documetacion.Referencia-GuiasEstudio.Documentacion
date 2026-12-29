Método: aplicador del capítulo (carta 019 §2.5; despacho 1144) · Fecha: 2026-12-09

# U-N1.6 · aplicación

**Caracteres finales (`wc -m`):** apertura 2.173; T-N1.6.1 14.596; T-N1.6.2 14.875; T-N1.6.3 9.836; capítulo 41.480 (antes 37.592). Encabezados sin cambios.

| H | Decisión |
| --- | --- |
| H1 P1 | Aplicado: «en otra forma del ejemplo, con otros proyectos, señalaba `Application`». Comprobado en `RG/`: `f741df5` tenía Panel y no tenía pruebas, y señalaba `Application`; `8c59f17` no tenía Panel y ya señalaba `Infrastructure`. **La misma frase en `SALIDA.md` de EJ-N1.11 la corrige la presidencia.** |
| H2 | Aplicado: `<!-- etapa 6 -->` en T-N3.2.1, T-N3.1.5 (×2), T-N3.2.3 y U-N3.1. |
| H3 | Aplicado en L296 y en la lista de L348: SIN VERIFICAR, **pendiente de corrida** (`Domain → Contracts` sin `Atajo.cs`, build, prueba de `Domain`, `dotnet list`). L310, con H9. L183 rechazado: habla de referencias repetidas por transitividad, no del metadato. |
| H4 | Aplicado: cita de Microsoft Learn, abierta hoy (actualizada el 2026-11-19), con la cita literal y la URL; sale «no se encontró su página»; sigue «no se corrió». También va en Fuentes. |
| H5 | Aplicado: se nombran cinco adaptaciones a `ARQ` §8.3 (prefijo, panel, Infrastructure por transitividad, «sólo para registrar servicios», sin la fila del mismo proceso); la fila dice «(y `Domain`, por transitividad)». |
| H6 | Aplicado en la parte 4 y en la fila E2: Application e Infrastructure filtran `Tramos.*` con `Is.SubsetOf` (leído en sus `.cs`); EF en Application no lo ve su prueba. |
| H7 | Aplicado: `[…/EJ-N1.11.Tramos.Domain.csproj]` al final de CS0234 y `…:` delante de MSB4006, con el corte declarado. |
| H8 | Aplicado: `ARQ` con URL a `19fa5b9` y fecha, como U-N1.7 y U-N1.8 (el archivo no cambia entre `374afe9` y `19fa5b9`: `git diff` vacío); L23 con ruta y URL; `SALIDA.md` con revisión `883da15` en las tres partes 4 y en Fuentes. Sale «`LAB/capturas`». |
| H9 | Aplicado: «¿Sobra alguna referencia…?»; la pregunta 3 se parte en dos: la referencia sin uso a `Contracts` (sin dar el resultado, no corrido) y el ciclo con `Infrastructure` (remite a la falla 2). |
| H10 | Aplicado: la cita cierra fuera del código; el ADR se cita literal, «El asistente vive entero en `src/MovilidadUrbana.Web`» (leído en `1f02f40`, L12). |
| H11 | Aplicado: la pregunta sin la cláusula; «ensamblado» se define en T-N1.6.2, parte 2, donde se usa por primera vez. |
| H12 | Aplicado: OpenAPI definido en una frase, con cita literal de la especificación (3.2.1, abierta hoy); va en Fuentes. |

**Para la presidencia:** corregir `SALIDA.md` (H1); decidir la corrida de H3; medir el repo de `ART` en `VIS` y `sdk_validado` (10.0.400 y 10.0.403), como pidió la revisión.

**R5:** la página de H4 sale con «msbuild-props DisableTransitiveProjectReferences learn.microsoft.com»; la de OpenAPI, con «OpenAPI Specification latest spec.openapis.org».
