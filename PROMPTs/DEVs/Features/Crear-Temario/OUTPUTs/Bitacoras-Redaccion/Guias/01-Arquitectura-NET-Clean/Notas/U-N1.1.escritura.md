# U-N1.1 (cap. 3) · Escritura (fase 1144)

**Caracteres (`wc -m`).** Apertura 1.561 · T-N1.1.1 12.462 · T-N1.1.2 13.163 (el piloto medía 11.815) · T-N1.1.3 14.460 · capítulo 41.646. `TR` §3 estimaba 18.000: 2,3 veces, por encima del 1,6 a 1,9 de la 1143. No se recortó (carta 019 §5).

**Lo que `PL` no resolvió.**
1. Sección sin pregunta propia que remite a otra sin pregunta: T-N1.1.3 usa «la de cada concepto de U-N1.0», pero T-N1.0.1 es «A CONSTRUIR con el material». Cada bloque abre con «Pregunta: la de T-N1.0.1 (concepto)», sin inventar ninguna.
2. Un ejemplo en dos secciones cuando su dueño (`TR` §3) va después en la lectura. `PL` §5.1 dice que se describe en la primera. Lo describe el dueño, y la otra sección remite: T-N1.1.1 → EJ-N1.1 (T-N1.1.2) y T-N1.1.3 → EJ-N1.12 (U-N1.4, cap. 8).
3. Una `SALIDA.md` sin versionar: «revisión A CONSTRUIR: se fija al versionar la carpeta». La presidencia la completa al hacer el commit.

**Lo que marcó V-NOV y cómo quedó.** SDK, runtime, banda y parche, con la forma `x.y.znn`, se definen en T-N1.1.1 (la definición del SDK salió de T-N1.1.2). `(1,7)` se explica como el `using` de la línea 1. Se explican `Task<…>`, `CancellationToken`, `= default`, `sealed` y `[..6]`. Que un JSON lleve comentarios queda citado. También se explica el `CS1729` que no dice «privado». Van al glosario común: SDK, runtime, LTS, STS, banda de funciones, parche, ensamblado, código de salida, interfaz, `record`, constructor privado y setter privado.

**Ajustes a la sección del piloto (sin reescribirla).** El error pasa de `'Tramos'`, del turno 884 y de una ruta de `PI/`, a `'Viales'` en `Program.cs(1,7)`, de la `SALIDA.md` de `RG/` (corrida 2). La trampa queda medida tres veces (paso 1.10a). Sale «A CONSTRUIR» del «Dónde» del ejemplo. Se suman: `dotnet build` después del `remove`; la precondición con la imagen; la nota de que `RN-0001-A` no sigue el diccionario (CDE §4.3); y «Fuentes» en la parte 7. En la apertura, «Qué deja» suma `global.json` y la `SALIDA.md`, y los prerrequisitos suman la línea que viene de U-N1.9.

**Decisiones técnicas (se avisan).**
- EJ-N1.1 conserva `RN-0001-A`, que está fuera del formato del diccionario. Una corrida con `RN99990020` lo alinearía: queda pendiente de corrida, si la presidencia lo quiere. Aquí no se predijo esa salida.
- T-N1.1.3 lee EJ-N1.12 en la revisión `883da15`: tres archivos, la prueba de igualdad (entre las 21 en verde del paso 2) y el `CS1729` del paso 4. No hizo falta ninguna corrida.
- El Plan de Trabajo se cita en el texto (`PC:L229`) y no entra en «Fuentes», que lista sólo las públicas.
- Cinco páginas de Microsoft, citadas literal el 2026-12-09. Lo que no se corrió va SIN VERIFICAR: el mensaje de `dotnet` cuando no hay un SDK que cumpla `global.json`.
- La parte 3 de T-N1.1.1 trata E4, aunque la cabecera dice E1, como en `TR` §3. Va rotulado «criterio de esta guía»: `latestPatch`, más estricto que el `latestFeature` del laboratorio, y la versión en la constitución con C.

