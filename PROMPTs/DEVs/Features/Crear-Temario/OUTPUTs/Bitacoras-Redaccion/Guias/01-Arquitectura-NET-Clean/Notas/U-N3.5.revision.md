# U-N3.5 · Revisión (fase 1214, cap. 31)

2026-12-09. Mesa de revisión (019 §2.4). Voces: V-NET (no escribió), V-EDL, V-NOV. Contra `ART:L801,L824-L826`, `TR` fila 31, `SALIDA.md` y código de EJ-N3.14, `VIS`, `PRF`, `PL` §9. G4: PROPUESTA. Anclas: `U-N3.5.md:L<n>`. **P0: ninguno.**

## Hallazgos

1. **P1 · L690, L708-L711, L840; `Program.cs:L111-L113`.** «La prueba da lo mismo en cualquier computadora» no se sostiene. `WebApplicationFactory` arranca en `Development` («the environment defaults to `Development`», Learn *Integration tests*, act. 2026-12-03), así que lee Secret Manager, donde 7.1 guardó `AdministradorInicial`. `PrimerAdministrador` corre antes de `app.Run()`, y por lo tanto antes de la validación al arrancar (inferencia de lectura: SIN VERIFICAR), y consulta la base (`Users.Any()`). Esperado, no medido: ArranqueSinSecreto y las de `ApiSinBase`, en rojo. Los pasos 3 a 5 corrieron antes de 7.1 o en un contenedor nuevo. → **Pendiente de corrida:** repetir los pasos 3 y 5 después de 7.1, con el mismo `HOME`. Si se confirma: tapar `AdministradorInicial` en las fábricas o validar antes de L111, y ajustar el texto. Ídem L20 y L24: con `AdministradorInicial__*` y sin la cadena, el error lo da `Cadena()` (`DependencyInjection.cs:L48`), con otro mensaje.
2. **P2 · L622, L802.** «Sin `ValidateOnStart`, el error saldría en el primer pedido» va como hecho en la fila «Malo». En EJ-N3.14 nadie pide `IOptions<OpcionesDeLaBase>` (L616): sin `ValidateOnStart` no se validaría nunca. → La fila, como criterio general con la cita de Learn («occurs at runtime»), sin atribuírsela al ejemplo; lo del ejemplo, SIN VERIFICAR.
3. **P2 · L598, L4.** `ART:L826` da a T-N3.5.3 la marca «sin fuente hasta K-N1.a (JWT)». La «heredada» de `PL` §5.1 vale sólo si `ART` no da marca. La marca partida cambia `ART`, y eso no lo decide la mesa. → La marca de `ART`, con un paréntesis: el ejemplo usa la cadena de conexión, parte esencial de la unidad (`ART:L801`, `L454`). Decide la presidencia.
4. **P2 · L202.** `PC:L221` dice «Sin excepciones: lenguaje, marco de trabajo y librería de mapa»; el texto dice «las librerías» y de ahí deduce que el almacén de nube queda fuera. Pierde el calificativo (M6) y la deducción no se sigue. → Cita literal, y «fuera del compromiso» rotulado «criterio de esta guía».
5. **P2 · L10, L77.** El texto del lector cita «`ART` §5.1.4». Es una sigla de la bitácora: no está en `RG/` ni en `VIS`, y en `RG/` no va nada de la bitácora (despacho). → El criterio en prosa, con el ancla `PA:L239`, que ya está.
6. **P2 · G4, PROPUESTA · L610, L614.** La pregunta de `ART:L826`, «¿Cómo lee el código la clave sin saber de dónde viene?», no discrimina: `builder.Configuration[…]`, el vecino del «qué no es», también lee sin saber la fuente (L179 lo dice). → Sin cambiar la pregunta de `ART`, el «qué no es» dice que la diferencia es tipo, grupo y validación. Para la presidencia: «¿Cómo recibe el código un grupo de valores con su tipo, y se entera antes de usarlos de que falta uno?».
7. **P3 · L250, L313, L356, L370, L379, L546.** Las líneas `$` van sin comillas: `SALIDA.md` lo avisa, el capítulo no. Quien copia `curl … -H Content-Type: application/json -d {…}` falla, y el despacho pide la orden como la correría el lector. → Una línea antes del paso 1 que lo diga y remita a las órdenes de L226-L238, o recaptura con comillas (presidencia).
8. **P3 · V-NOV.**
   - L196, L292: `dotnet ef` lee Secret Manager sin fijar el entorno, tras «sólo en `Development`»; el porqué, SIN VERIFICAR (EF *Design-time DbContext Creation* no lo dice).
   - L247, L346-L347, L359-L361: «verifying workloads» y el aviso de Data Protection aparecen sin explicar. Una línea: ruido (`SALIDA.md`).
   - L622: el rc 134, «porque aborta», es una interpretación de `SALIDA.md`, sin medida ni fuente: SIN VERIFICAR.
9. **P3 · L624.** El SIN VERIFICAR sobra: la página abierta, en «@ConfigurationProperties Validation», dice «Spring Boot attempts to validate `@ConfigurationProperties` classes whenever they are annotated with Spring's `@Validated` annotation». No dice que la falla impida arrancar. → Citar eso, y fijar la versión en la URL (hoy es la vigente, sin número).
10. **P3 · L23.** Learn: «The `ValidateDataAnnotations` extension method is defined in the Microsoft.Extensions.Options.DataAnnotations NuGet package». El capítulo dice que viene con el framework (medido: compiló sin agregarlo). → Una frase que concilie las dos.
11. **P3 · largo, PROPUESTA · L369-L397, L519-L540.** 69.844 caracteres: 3,9× lo que estimaba el trazado, contra 1,6 a 1,9× en la 1143. Hay salida duplicada: 7.5 repite los tres pedidos de 7.3, con `Date` y `traceId`; el paso 6 trae dos veces la lista de archivos y la traza. Recorte declarado (M5), no por número. → En 7.5, los códigos de estado y la remisión a 7.3; en el paso 6, de «Archivos revisados» a «Failed», más el resumen.
12. **P3 · forma · L214-L218, L670.**
   - Parte 3 en orden E1, E2, E4, E3: ordenar (`PRF`, «Consistente»).
   - L670: el bloque muestra las líneas 12 a 26; lo que se suma va de la 19 a la 26.

## G1 y G2

- **G1.** Siete partes, cabecera, siete filas (M8) y enlaces de etapa 6 bien, en los tres temas. Ids citados, en `ART`; mermaid válido. Quedan fuera los hallazgos 3, 6 y 12.
- **G2.**
  - EJ-N3.14 y EJ-N3.8 con `SALIDA.md`; EJ-N3.13 «Ext pendiente», como EJ-N3.7 en U-N3.3.
  - Las revisiones `<rev>` las pone el commit de la presidencia.
  - Digest de PostGIS SIN VERIFICAR; la carta §4 lo pedía (presidencia).
  - Secretos tapados, sin hosts ni datos reales.

## Lo que revisé y está bien

- Citas literales: *App secrets* (13), *Options pattern* (3), RFC 8725 §3.5 y Spring 4.2.0 (2), abiertas hoy.
- Los cuatro archivos de código copiados en el capítulo coinciden con `RG/` (`diff` vacío, sin el BOM).
- `LD/` y `LE/`, públicos (`VIS`); el Plan, según la carta 019 §5.

R5: «WebApplicationFactory default environment Development user secrets».
