# U-N1.10 · Escritura (fase 1144, caps. 4 y 7)

Fecha: 2026-12-09. Rol: mesa de escritura (carta 019 §2.3; despacho 1144). Voces: V-NET, V-EDM, V-ACA, V-NOV (`TR-G1` §1).

**Largo (`wc -m`).** Apertura 7.870 · T-N1.10.1 15.931 · .2 12.532 · .3 14.803 · .5 12.227 · .6 11.845 · .8 9.745 · cierre: encabezado 204 · .4 19.943 · .7 22.421. Total 127.521: núcleo 84.9k contra 36k del trazado (2,4×), cierre 42,6k contra 12k (3,5×). Sobre el rango 1,6–1,9 de la 1143: lo empuja el código completo que escribe el lector (M4): V1, V2 y `Tramos.cs`; los siete archivos de V3 con sus referencias; `Program.cs` y `Tramos.cs` de EJ-N1.22. No se recortó (carta 019 §5).

**Lo que PL 0.4 no resolvió.**
1. Ejemplo base en un capítulo partido: se presentó una vez en la apertura del primer bloque (EJ-N1.21) y el cierre suma EJ-N1.22 en su sección. PL §4 y §11.1 no dicen si el bloque de cierre lo repite.
2. Marca con parte opcional en la cabecera de un tema (T-N1.10.3): «esencial · opcional (servicios con clave)», por analogía con la marca partida.
3. Fuentes leídas en `ART` y no reabiertas (MS-REG, MS-FS, SPR-DI, REACT-CTX) van con la fecha 2026-12-08 de `ART`; las MS abiertas hoy, con 2026-12-09.

**Lo que marcó V-NOV y cómo quedó.**
- «Contenedor» de Docker frente a contenedor de servicios: párrafo propio en la apertura. Corregido.
- «¿Qué es 134?»: se dice que es un código distinto de 0 por una excepción no atrapada, sin explicar el número. Declarado.
- HTTP y los códigos 200/201/401/422/500 no tienen dueño antes del capítulo: «se da por sabido», deuda del temario.
- «Ripio» en EJ-N1.21 y EJ-N1.22 no está en el catálogo v1 (`Pavimentada`, `NoPavimentada`); los ejemplos no validan la superficie. Declarado en el ejemplo base.
- `switch expression` y `AddHttpContextAccessor` de EJ-N1.22: una frase cada uno.

**Decisiones técnicas que se avisan.**
1. La falla 3 de EJ-N1.22 (orden de autenticación) se usa en T-N1.10.2 y T-N1.10.7 sólo como contraste medido, con remisión a U-N3.4: `TR` §3 la asigna al cap. 30.
2. «El orden de dos registros distintos no cambia lo entregado» va como criterio de esta guía, apoyado en V2 y V3; el registro doble, como documentado y no corrido.
3. De dónde sale cada parámetro de un endpoint (servicio o cuerpo): SIN VERIFICAR como regla; sólo lo medido.
4. Términos para `RG/Anexos/Glosario.md` (no es archivo de este rol): host, servicio, contenedor de servicios, registrar, resolver, pipeline, middleware, endpoint, ámbito, entorno, fábrica.
5. **Pendiente de corrida (propuesta a la presidencia):** repetir EJ-N1.21 y EJ-N1.22 con `NoPavimentada` en vez de `Ripio`; ninguna conclusión cambia.
6. Revisiones de `RG/` «pendientes» hasta el commit de la presidencia; T-N1.10.4 cita `Directory.Packages.props` en `883da15`.

Sin BLOQUEO.
