Método: mesa de escritura del capítulo (carta 019 §2.3; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T12:xx-03:00
Quién: escritura de U-N5.3 (fase 1149). Voces: V-QA (técnica), V-ACA, V-EDM, V-NOV

# U-N5.3 · Escritura

**Largo (`wc -m`).** Apertura 3.164; T-N5.3.1 37.677 (11.964 en bloques de código y salida); archivo 40.841. **Alarma (026 §3, 13): la sección pasa de 30.000; se señala a la presidencia.** Motivo: es la única sección del capítulo y concentra el 201/400 (I2) y la matriz (I4); M4 exige `ApiConBase.cs` y `ContratoDelTramoTests.cs` enteros. Parte 2: tres bloques y dos términos de apoyo.

**Fuentes y corridas.** Sin cómputo. EJ-N3.16 y EJ-N3.3 en `883da15`; EJ-N3.15 y EJ-N3.11 en `aa7a889`; LE en `59399ba`. Sólo pasos con commit: los pasos sin commit de esas `SALIDA.md` (12; 11-12) no se citan. `MS-IT` abierta con `curl` el 2026-12-09 (`updated_at` 2026-12-03): citas literales. Mvc.Testing 10.0.11 (2026-08-11), 11.0.1 vigente, y NUnit 4.3.2 (2024-12-28), leídas en la API de nuget.org el 2026-12-09: coinciden con la sonda.

**Decisiones técnicas (se avisan).**
1. Despacho: «201 y 400 … con `ApiConBase` de EJ-N3.16». El 400 que esa `SALIDA.md` muestra caso por caso es el de la consulta sin `ruta` (paso 4), no el de un alta. El 400 del alta va por cita de EJ-N3.3 paso 6, el mismo `AltaYConsultaTests` (`diff`: un comentario y una prueba). La distinción 400/422 va con HC-2.
2. Falla provocada del 201 y del 400: EJ-N3.3 paso 7 (sin `MapControllers`, 404) y EJ-N3.15 paso 8 (500), citadas en prosa, sin pegar la salida; así `AltaYConsultaTests.cs` (166 líneas) no entra entero (026 §3, 1). Pegada: EJ-N3.16 paso 6, que depende de `ContratoDelTramoTests.cs`, que va entero.
3. Matriz 200/403: tabla de resultados con puntero a EJ-N3.11 paso 5 (la de EJ-N3.15 da sólo totales; la clase es idéntica, `diff` 0). Sin salida pegada; el archivo se remite a T-N3.4.1 (completo); la base con cuentas, a T-N3.3.1 y T-N3.4.3.
4. EJ-N5.2 se describe por líneas, sin copiarlo; sin corrida en la guía: SIN VERIFICAR (EJ-N3.2 corrió la API de LE con `curl`, no estas pruebas).
5. El `.csproj` va en dos líneas (el resto es plantilla, M4). El `cp … /tmp/` previo a la falla 1 es orden para el lector: la `SALIDA.md` sólo muestra el `cp` que deshace.

**Lo que `PL` no resolvió.** El estado de un AC de otra guía en la cabecera: usé «(AC, construido, guía 1: ver …)», como U-N3.6.

**V-NOV.** Marcó: «en proceso» y «por memoria» (diagrama y `Location` sin puerto); `TestServer` y Kestrel (una frase); 400 frente a 422 (bloque con HC-2); los atributos de NUnit (glosados bajo cada archivo); «verde que no corrió» (antipatrón, EJ-N3.3 paso 9). Queda declarado: `docker run` se da por sabido y remite a U-N6.1.

**Para la presidencia.** (a) Sección de más de 30.000. (b) La línea «Sin base: ignoradas» de `ApiConBase` deja verde una suite sin base: lo toma U-N5.8. (c) Las pruebas de la API entran a la base como `postgres`: U-N5.4 y EJ-N5.8 usan la cuenta de la aplicación.
