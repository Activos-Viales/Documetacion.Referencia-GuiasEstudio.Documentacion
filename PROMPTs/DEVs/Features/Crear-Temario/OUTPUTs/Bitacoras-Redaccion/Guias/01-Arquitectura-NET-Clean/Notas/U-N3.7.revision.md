Fecha: 2026-12-09 · Quién: mesa de revisión de U-N3.7 (cap. 33, fase 1214) · Voces: revisor de seguridad web que no escribió, V-EDL, V-NOV

# U-N3.7 · revisión

**Contraste.** `TAUTH` L56-L60, L70, L84, L105, L113-L115 y `TEM-CONSUMO` L112-L123, en `19fa5b9` (en origin/main): dicen lo citado. RFC 6749, OIDC Core 1.0 errata 2 y RFC 10017 (§6.1), reabiertos el 2026-12-09: citas literales. `PC:L177`, `L178`, `L231` y `L232` y `Caso-De-Estudio.md` §3.2 y §6 sostienen lo que se les atribuye. EJ-N3.7: `Guides/RestAPI/` da `??` en el clon y no está en origin/main.
**G1:** la apertura está completa, con un prerrequisito por línea. La forma de unidad sin temas es la de U-N1.8, pendiente para `PL` 0.5. El mermaid es válido. **G2:** no hay hosts, datos reales, fuentes privadas nombradas ni salidas. Sin P0. Falla la ruta y la revisión de EJ-N3.7 (H1).
**G4** (lectura crítica, umbral PROPUESTA PP-2, sin veredicto): con el nombre tapado, el novato separa API key, mTLS, BFF y MAUI, pero no OIDC del servidor independiente (H3).
**Largo:** 18.399 caracteres, ×4,6 de `TR` §3. No se recorta (M13), pero `N` §8, ítem 6, lo quiere como lámina de una página.

## Hallazgos

**H1 · P1 · EJ-N3.7 no tiene ruta ni revisión (G2).** Ancla: `L4`, `L68-L82`.
El estado «E, sin revisión publicada» no es una marca de `PL` §5.1. El párrafo «Estado de la fuente» le habla al lector de «ese clon», que es una cosa de la bitácora. Y falta la cuarta dirección del emisor, `/auth/validate` (`AuthEndpoints.cs:L49`).
Dirección: **pendiente de la presidencia**, junto con EJ-N3.1 y EJ-N3.4, decidir entre esperar la publicación o retirarlo. Mientras tanto, el párrafo pasa a las notas y en la guía queda «ruta y revisión: A CONSTRUIR, al publicarse». Sumar `/auth/validate` o escribir «entre otras».

**H2 · P1 · Da por resuelta P-12 sin fuente.** Ancla: `L58` («guarda las cuentas dentro de la propia aplicación»; «El Plan pide lo contrario»), `L60` («el ingreso vive dentro de la aplicación»).
`PC:L232` cita su [8], la página de Microsoft Learn «Blazor authentication and authorization», y no dice dónde viven las cuentas. Que el sistema sea ASP.NET Core Identity está SIN VERIFICAR (despacho; `ART:L818`).
Dirección: «el Plan no lo pide» en lugar de «pide lo contrario». Las cuentas dentro de la aplicación van como criterio de esta guía o SIN VERIFICAR (P-12), con remisión a [T-N3.3.3].

**H3 · P2 · G4: OIDC y el servidor independiente no se distinguen.** Ancla: `L58` y `L60`, columna «Frase del Plan».
«Una sola cuenta para varios sistemas» y «varias aplicaciones comparten las mismas cuentas» dicen lo mismo.
Dirección: OIDC es el protocolo con el que una aplicación acepta un ingreso que hizo otro, a menudo otra organización («la cuenta del organismo»). El servidor independiente es una decisión de despliegue propia. Que las frases lo reflejen.

**H4 · P2 · La fila de MAUI contradice a la guía 7.** Ancla: `L64` («no se actualiza cuando se actualiza el servidor»); `ART:L1241` (U-N13.1, «la app que se actualiza sola»), `ART:L1255` (T-N13.1.2).
Dirección: «otro cliente, con su propio ciclo de entrega: el contenedor por la tienda y el contenido por el canal (ver [U-N13.1]<!-- etapa 6 -->)».

**H5 · P2 · V-NOV: siglas sin explicar.** Ancla: `L57`, `L63` (`LD`, que nunca se define; `TAUTH` y `TEM-CONSUMO` se usan antes de las Fuentes, `L113-L114`), `L64` (MAUI), `L90` (ADR).
Dirección: en el primer uso, el nombre de la guía y su tema. MAUI y ADR, en una frase cada uno, y al glosario.

**H6 · P3 · BFF: el «qué no es» no tiene ancla y exagera.** Ancla: `L63`, columna 3; `LD` `95-Transversales/Arquitectura-y-REST.md:L140` (`19fa5b9`).
`LD` define el BFF como «una API diseñada para un cliente concreto», no como un endpoint por pantalla. El BFF de OAuth es una forma de ese patrón.
Dirección: anclar en L140 y escribir «mismo nombre, otro foco» en lugar de «otro problema».

**H7 · P3 · BFF: el argumento no es el del caso.** Ancla: `L63`, última columna.
`TEM-CONSUMO` L123 habla de un token que no llega al navegador. En la subcadena, por la decisión del 9/12 07:3x, el panel reenvía la cookie y no hay token.
Dirección: decirlo con el caso: la cookie queda en el navegador y la llamada sale del servidor. Aviso para U-N3.3: `TEM-CONSUMO` L125 advierte que un `DelegatingHandler` no ve el circuito de Blazor.

**H8 · P3 · Rótulos en la columna «Frase del Plan».** Ancla: `L59` y `L61`, sin «Criterio de esta guía». En `L62`, las frases entre «» parecen literales de `TAUTH` L115, que dice «número acotado de servicios» y «cuando la contraparte lo exige».
Dirección: rotular las dos filas y citar L115 literal, o quitar las «».

**H9 · P3 · El mermaid ubica mal dos mecanismos.** Ancla: `L45` (OAuth del celular directo a la API), `L48` (una flecha rotulada «BFF»).
En OAuth el token se pide al emisor, y el BFF es un componente, no una flecha.
Dirección: un nodo «Emisor» para el celular y un nodo «BFF» entre `W` y `A`.

**H10 · P3 · «Sin escenario propio» sin explicar.** Ancla: `L4`; `N` §4 U-N3.7 («se conserva y se explica»); `ART:L167` (E5).
Dirección: una línea en «Para quién»: ningún escenario de E1 a E7 usa estos mecanismos, y E5 entra por la guía 7 (fila MAUI).

**H11 · P3 · V-NOV: la primera pregunta guía confunde.** Ancla: `L86`.
Es la identificadora, seguida de una aclaración («la respuesta es el problema, no el nombre») que el novato no sabe aplicar.
Dirección: rotularla como identificadora o reescribirla como pregunta de producción: «Elegí una fila y escribí el problema sin nombrar el mecanismo».

**H12 · P3 · El Plan no está en las Fuentes, a diferencia de U-N1.7.** Ancla: `L109-L115`; `U-N1.7.md:L240`.
Se cita `PC` siete veces. Con la regla de la carta 019 §5 (01:59), U-N1.7 lo lista y U-N3.7 no.
Dirección: sumar «Plan de Trabajo de la PPS: cuerpo, L177, L178, L231 y L232», o que la presidencia fije una forma para toda la guía.

**Lo que está bien:** el criterio «entra cuando el Plan plantea el problema», atado a HC-7 y HC-8; la familia OAuth declarada.
