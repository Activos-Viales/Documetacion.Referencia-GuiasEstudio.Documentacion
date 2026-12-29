# U-N4.2 · ejecución (fase 1147, cap. 34)

2026-12-09. Ejecutor (carta 019 §2.2). Corrí sobre copias. Sin commit.

| Ejemplo | Estado | Salida | Turnos |
| --- | --- | --- | --- |
| EJ-N4.10 (AC) | construido y corrido: copia de EJ-N4.19 (= EJ-N3.16 + panel, `diff` sin prefijo: idénticas) + el alta | `RG/Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md` (13 pasos, 2 fallas) y `FLU-ALTA-TRAMO.md` | 1050 base + 1051 SDK (07:49–07:51); antes 1033, 1034, 1036, 1039/1041, 1046/1047 |
| EJ-N4.3 (E\*) | corrido sin copiar: `LE@1f02f40`; `SurfaceState.cs` y bloques, último commit `946d023` | `…/EJ-N4.3-Estados-De-Superficie/` (README y SALIDA) | 1051 |
| EJ-N4.9 (E\*) | medido: `LD@19fa5b9` (`git rev-parse`; local = remoto), archivo `82b2fe1` | `…/EJ-N4.9-FLU-03-Alta-De-Reserva/` | 1051 |

Los tres en `Ejemplos/README.md`; EJ-N4.10 (12 proyectos) en `Ejemplos.sln` (turno 1055). Volumen `guias-n410-pg` borrado. Cómputo ≈ 17 min de contenedor.

**Lo medido, para la escritura**
- 180 pruebas en verde con base y API (58 del panel: 15 del flujo sin API, 7 contra la API por loopback, 3 rutas nuevas del cascarón).
- El 422 llega al campo: `{"errors":{"Codigo":["La ruta RN1234 no existe."]}}`; la pantalla lo pone debajo de Código, marca el campo y deja lo tipeado. Sin `case UnprocessableEntity` cae en «…(respuesta 422)…», el error genérico (falla 1).
- El 400 de superficie trae dos textos en inglés; el panel pone el suyo.
- Con la guarda borrada y el botón deshabilitado, el segundo envío manda 2 POST (falla 2).
- EJ-N4.3: 10 valores, 5 usados, sin «sin permiso». EJ-N4.9: 6 decisiones, 12 ramas; su diagrama de estados sí tiene `SinPermiso`.

**Decisiones técnicas que se avisan**
1. **El 422 nombra el campo:** `DomainException(message, campo)` y el controlador responde `ValidationProblem` 422 con `errors` (la forma del 400). Toca Domain, Application y WebAPI de la copia; EJ-N4.14 lo hereda; EJ-N4.11 y EJ-N4.20 (otro ejecutor, en paralelo) pueden no tenerlo: conviene unificar.
2. **Semilla:** `tests/EJ-N4.10.Tramos.Semilla` (consola → Infrastructure), porque el panel no puede sembrar (Panel → Contracts).
3. **Página `/tramos/nuevo` Interactive Server**; `Api:Tramos` = `http://127.0.0.1:5071/` (puerto de la API); 10 s = indisponible. «Nuevo tramo» de `ListaDeTramos` pasa a enlace.
4. Estados propios (`EstadoDelAlta`, 7), no `SurfaceState`: el alta necesita `SinPermiso`.
5. Carpetas de los E\*: `EJ-N4.3-Estados-De-Superficie`, `EJ-N4.9-FLU-03-Alta-De-Reserva` (TR §3 no las nombra).

**Incidencias**
- NUnit 4 anota cada `Assert` fallido en `WaitForAssertion` aunque después pase: 7/7 en rojo contra la API (1041). Pasé a `WaitForState`.
- Resembrar con la API viva dio 500 (1047); causa probable, la conexión cortada: SIN VERIFICAR. El paso 13 para la API antes.
- Digest de PostGIS: no medido.
- **Falta mía:** al final leí `docker volume ls` (sólo autoriza `docker version`), para confirmar el borrado. No cambió nada.

Sin BLOQUEO.
