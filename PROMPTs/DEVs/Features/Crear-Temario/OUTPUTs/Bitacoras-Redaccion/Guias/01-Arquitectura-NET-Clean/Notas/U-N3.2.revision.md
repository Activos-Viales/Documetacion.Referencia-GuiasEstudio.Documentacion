# U-N3.2 · Revisión (fase 1146, cap. 26)

Fecha: 2026-12-09. Mesa de revisión (carta 019 §2.4; despacho 1146). Voces: revisor .NET/Web que no escribió, V-EDL, V-NOV. G1 y G2 de `PL` §9. G4 como lectura crítica, con umbral PROPUESTA (PP-2): no aprueba ni rechaza.

**Contrastado y bien.** Los 10 archivos completos son idénticos a `RG/` (`diff` vacío). Los 13 fragmentos de salida están en las `SALIDA.md`. Contra la página abierta hoy se verificaron las citas de MS Learn (*Generate* y *Customize*), OAS 3.1.1 §4.8.27 y §4.8.30, nuget (10.0.16 y 3.4.4, del 2026-12-08), `LE` en `1f02f40` con `Program.cs:L24`/`L38` y «ocho rutas» frente a cuatro. Sólo hay una fuente privada, `PC:L232`, que la carta 019 §5 permite. Ningún P0. G1: siete partes, siete filas y dos mermaid.

## Hallazgos

1. **P1 · coherencia K-I.1 · L17, L162-L165, L1406, L1634.** `ART:L504` y `L830` dicen que en los ejemplos el panel llama a la API por loopback con su cookie, y que Bearer va «sin fuente». EJ-N3.6 sólo acepta JwtBearer, con `FallbackPolicy`: el contrato que reciben la 1214 y la guía 2 fija como definitiva la variante sin fuente. T-N3.2.2, que es esencial, se enseña sólo con ella (`DET:L167`: «el esquema… el que fije K-N1.a»). → Presidencia: decidir antes de la 1214 si el contrato suma el esquema de cookie o si Bearer queda como provisional. En el texto, T-N3.2.2 parte 2: una frase que diga que el requisito no depende del esquema y que la identidad del panel la resuelve [U-N3.3](#u-n3-3).

2. **P1 · G2 · L33, L613, L1378, L1627.** EJ-N3.4 aparece como AC sin `SALIDA.md`, y la casilla G2 no pasa. Además, T-N3.2.2 (L663) no lo nombra, aunque `DET:L160` se lo asigna. → Presidencia: construirlo o retirarlo, como EJ-N3.1. Si se retira, sale de las tres cabeceras.

3. **P2 · exactitud · L1119-L1120, L1263, L1267.** La firma no compara `required`, y queda escondida una diferencia real: el generado declara `codigo` obligatorio (`SALIDA.md` paso 3, L385) y el contrato no. La causa es oficial: en un record con un solo constructor público, «any property with the same type and name… as a parameter to the constructor is required» (learn.microsoft.com/…/openapi/include-metadata?view=aspnetcore-10.0, 2026-12-09). L1263, «el contrato acepta que falte», choca con el generado, y el comentario de `Firma` («dicen lo mismo a quien llama») promete de más. → Nombrar la diferencia en «Lo que la firma no ve», con esa cita. Sumar `required` a la firma es una corrida nueva: pendiente de corrida.

4. **P2 · exactitud · L61, L218-L219.** «El 200 de la consulta sale del tipo que devuelve la acción» es falso en EJ-N3.6: los dos 200 están declarados con `ProducesResponseType<…>(200)` (L262, L272). → Decir que el 200 también está declarado, o pendiente de corrida si se quita el atributo. La misma frase está en `SALIDA.md`, «Lo que sirve».

5. **P2 · cifra · L1263.** «El bacheo entero (24)» está mal: son 23 (2 + 5 + 6 + 10 en L1230-L1256), y 23 + 1 + 3 = 27. El 24 de `PendienteDeCodigo` incluye el 403 del alta. → Corregir a 23. Presidencia: el mismo error está en `SALIDA.md`, tabla, paso 4.

6. **P2 · M5 · L125-L127, L1265, L1337, L388.** (a) `number|string` se apoya en «una corrida… que no está en la salida». Hay fuente oficial: la tabla de *include-metadata* da para `decimal` «[number,string]… pattern» con `AllowReadingFromString`, y «number» con `Strict`. → Citarla y sacar lo de la corrida. (b) L1337 afirma «la API rechaza el null con 400», pero L894 lo da SIN VERIFICAR, y el comentario de L388 también lo afirma. → En L1337, formularlo como condición, y marcar el comentario como pendiente de corrida (un pedido con `null` en una prueba).

7. **P2 · criterio propio sin rotular · L631, L833.** «Publicarlo detrás del token» figura como antipatrón, y Microsoft documenta esa opción: «Limit OpenAPI document access to authorized users» (*Generate*, misma fecha). → Rotularlo «criterio de esta guía» (`PRF`, «Trazable») y nombrar la opción oficial.

8. **P2 · bitácora en el texto del lector · L26, L581, L613, L1634.** Aparecen «al cerrar la fase», «la carpeta todavía no tiene commit», «la ficha lo da», «queda para la coordinación», «K-I.1» y «del temario». → Revisión: «`<rev>`» para la etapa 6. L613: «no publicado; lo cubre EJ-N3.6». L1634: «en la variante de los ejemplos de esta guía, el panel…».

9. **P3 · ancla · L49.** La cita sale de «What is the OpenAPI Specification?», al principio de la página. `#introduction` (§2) dice otra cosa: «…a standard, language-agnostic interface to HTTP APIs…». → Corregir el ancla o citar §2.

10. **P3 · apertura · L10.** «Qué deja» no nombra el punto de terminado (`PL` §4). → «el punto 3 de la definición de terminado (`PA:L239`)», como U-N3.1:L10.

11. **P3 · estados · L33, L581.** EJ-N3.5 va como «E\*… salida capturada», y E\* es «sin salida registrada» (`PL` §5.1). → «E (salida del 2026-12-09)», o un estado por tramo.

12. **P3 · V-NOV y medida · L152, L158, L1263, L24.** `MapInboundClaims` y `ClockSkew = TimeSpan.Zero` no se explican, y el segundo decide la prueba del token vencido. «El código del alta» se confunde con código fuente: escribir «el campo `codigo`». Scalar 3.4.4 no es «de la línea 10.0». Presidencia: el capítulo mide 4,1× el trazado, contra el 1,6–1,9 esperado (carta 019 §5), por el código completo (M4): es un dato para el recálculo, no un recorte.

## G4 (lectura crítica, PROPUESTA)

Con el concepto oculto, el novato llega a «un documento que describe la API» en T-N3.2.1, pero puede contestar «un README»: falta ese vecino en el «qué no es». T-N3.2.2 y T-N3.2.3 discriminan. En T-N3.2.4 la pregunta (de `ART`) lleva «interfaz» y «token»: puede contestar «Postman», y Postman no está entre los vecinos. Se propone nombrar los dos vecinos, sin tocar las preguntas.

## R5

«ASP.NET Core OpenAPI JsonNumberHandling AllowReadingFromString schema type number string» → *include-metadata* (hallazgos 3 y 6).
