# U-N3.1 · Ejecución de EJ-N1.20 (fase 1215, ola 3, pieza 1)

2026-12-09. Ejecutor (carta 019 §2.2; despacho 1215). Sin commit. Nota aparte para no pisar `U-N3.1.ejecucion.md` de la 1146.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N1.20 (AC) | construido y corrido, sin BLOQUEO | `RG/Ejemplos/01-Clean/EJ-N1.20-Program-Comentado/SALIDA.md` (14 pasos) | 1143 base y 1144 SDK, los que valen (12:37–12:39 UTC). 1136/1137: primera corrida, rehecha tras ajustar los comentarios |

~10 min de cómputo en 4 turnos. Digests en `SALIDA.md`. Base en `--tmpfs`, sin volúmenes; `bin/`, `obj/` y los `core.<n>` de los pasos 9 y 10, borrados.

**La forma.** Copia completa de EJ-N3.16, la cadena sin identidad (no la subcadena de identidad), con el prefijo `EJ-N1.20.Tramos.*`. Los otros 91 archivos, iguales a EJ-N3.16 salvo el prefijo. Lo único nuevo es el `Program.cs` de la WebAPI: 21 líneas de código iguales a las de EJ-N3.16 (paso 2, `diff` sin comentarios, rc 0) y 64 de comentario.

**Medido** (para U-N3.1, U-N1.10 y la pregunta 2 del mapa de TR):
- Lo mismo que EJ-N3.16: 74 en verde sin base y 112 con base.
- Sin cadena: arranca, `/capas` 200 y el alta 500.
- Sin `AddScoped<AltaDeTramoHandler>`: arranca. Todo `/api/tramos` da 500 (el 400 también) y 20 de 23 quedan en rojo.
- Ese registro después de `Build()`: no arranca («read-only»).
- Sin `AddProblemDetails`: no arranca; el error sale de `app.Run()`.
- Sin `UseStatusCodePages`: el 404 de la ruta y el 405 salen sin cuerpo, y el 404 del controlador no cambia.
- Sin `MapControllers`: `/capas` 200, `/api/tramos` 404 y 20 de 23 en rojo.
- `MapControllers` antes de los `Use…`: no cambia nada (23 de 23).

**Para la escritura:**
- El bloque de U-N3.1 (L398) puede citar EJ-N1.20 como «corrido», con estos tramos.
- Para la regla 11, las órdenes están en el README y en `SALIDA.md` («Cómo se abren los contenedores»).
- La remisión de U-N1.10 (L10 y L1359: «se escribe al cerrar U-N3.1, con EJ-N1.20») sigue siendo cierta. La pregunta guía de U-N3.1 (L405, «si se borra AddScoped…») tiene respuesta medida en el paso 8, además de EJ-N1.22.

**Decisiones que aviso:**
1. La API se levantó desde el `.dll` con `--environment Development` y el puerto del perfil `http`, para poder pararla entre casos. `dotnet run` no se corrió.
2. El alta a mano da 422, porque la base de la aplicación no tiene rutas. El 201 está en las pruebas (paso 4); no sembré la base de la aplicación.
3. En el registro aparece `HTTP_PORTS '8080'`, de la configuración del contenedor. Va como ruido.

**Para la presidencia:**
- La fila del catálogo (`Ejemplos/README.md`) y `dotnet sln add` en `Ejemplos.sln` no los toqué: son archivos comunes y las piezas corren en paralelo.
- Al terminar, `docker ps --filter name=guias-` no muestra nada mío (`guias-n120-pg` está parado). Quedan `guias-ej-n2-i-nueva` y el volumen `guias-ia-modelos`, que no son míos y no los toqué.

Sin BLOQUEO.
