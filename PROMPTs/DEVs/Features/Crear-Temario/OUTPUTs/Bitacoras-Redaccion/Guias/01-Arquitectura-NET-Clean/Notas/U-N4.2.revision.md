# U-N4.2 · Revisión (fase 1147, cap. 34)

2026-12-09 · mesa de revisión (carta 019 §2.4; despacho 1147). Voces: revisor Blazor/ASP.NET que no escribió, V-EDL y V-NOV. G4: lectura crítica, umbral PROPUESTA (PP-2).

**Cotejo.** El código de la parte 4 coincide con `RG/` (`diff`: 7 archivos, `Alta`, `Program.cs` y `FLU-ALTA-TRAMO.md`). Las salidas citadas y los 8 textos del 422 coinciden con `SALIDA.md`: pasos 7 y 9. Las citas de `DOC-UX` en `19fa5b9` son literales. Abrí MS-FV y react.dev hoy: las citas son literales. EJ-N4.3 y EJ-N4.9 coinciden con su `SALIDA.md`. `VIS`: `LD/` y `LE/` son públicos. **Sin P0:** ninguna fuente privada ni host (grep), ninguna salida predicha, y los tres ejemplos tienen `SALIDA.md`.

## Hallazgos

1. **P1 · L831-L833, L911-L974 · el 422 con campo tiene dos formas en el núcleo.** EJ-N4.10 y EJ-N4.14 usan `errors{"Codigo":[…]}` con `DomainException.Campo`. EJ-N4.11 (`BacheosController.cs:L41-L46`) y EJ-N4.20 (`TramosController.cs:L128-L132`) usan `Extensions["dato"]` con `.Dato`. U-N4.3 enseñaría otra forma para el mismo rechazo (Profile, «Consistente»). **Dirección:** unifica la presidencia. Recomiendo `errors`: es la forma del 400 y la de MS-FV, y está medida aquí. También fija el dueño: T-N3.1.3 vía la cadena, o U-N4.2 con remisión desde U-N4.3. El aplicador marca «pendiente de la presidencia».
2. **P2 · L53 · «siete de sus ocho ramas» no está medido.** L60 enumera 7 respuestas, y el diagrama tiene 10 aristas rotuladas. **Dirección:** contarlas con `grep`, como en EJ-N4.9, o escribir «seis de sus siete respuestas».
3. **P2 · L132 · el cotejo con HC-2.** a) «Sin permiso» sí tiene criterio: la matriz dice «Dar de alta un tramo | 403 | Sí (201) | 401 | HC-2, HC-7» (`Caso-De-Estudio.md:L281`). b) El código que falta da 422, no 400 (fila «El código vacío»; T-N3.1.3, `U-N3.1.md` L82). **Dirección:** anclar `SinPermiso` a la matriz y escribir «400, salvo el código (422)».
4. **P2 · L985-L996 · la captura viene del paso 4, no de la API.** El paso 4 corre sin API, con un manejador falso (`SALIDA.md:L167-L174`, de 20 a 31.5). El texto dice «contra esa API». El paso 9 trae otro bloque (L573-L580). **Dirección:** rotular «sin API (paso 4)» o usar el bloque del paso 9.
5. **P2 · L528-L537 · la región viva nace junto con su texto.** MS-FV dice: «Keep the wrapper rendered even when there are no errors, so the live region exists before its content changes». EJ-N4.3 la deja siempre presente (`Localidades.razor:L17`). **Dirección:** cambiar el código queda «pendiente de corrida». Mientras tanto, una línea en la parte 6 de T-N4.2.3 con la cita. El anuncio sigue SIN VERIFICAR (L25).
6. **P2 · L47 · G4: la pregunta 1 de T-N4.2.1 se aparta de `ART:L861`.** Le suma «y dónde queda escrita para que otro la pueda probar». HC-2, con sus «dado, cuando, entonces», también la responde, y es el vecino que L54 excluye. **Dirección:** volver al texto de `ART`. El «dónde» va en la respuesta.
7. **P3 · L376, L856 · lo que se cita de EJ-N4.3 es el anuncio, no la pantalla.** `Localidades.razor.cs:L166-L167` es `_announcement`, para el lector de pantalla. Lo visible es `EmptyState` (`Localidades.razor:L194`, `L202-L203`), con un cuerpo que dice qué pasó: «Hay localidades cargadas; ninguna cumple lo que buscaste.». **Dirección:** citar los dos, cada uno con su papel.
8. **P3 · L931, L672 · M4 y ubicación.** Los cambios a `CodigoDeTramo.cs`, `Tramo.cs` (incluida la firma de `RevisarPrecision`) y `AltaDeTramoHandler.cs` van en prosa: son 10 líneas, medidas con `diff` contra EJ-N4.19. El CSS no entra «al final» de `panel.css`, sino después de L204. **Dirección:** mostrar esas líneas antes y después, y corregir «al final».
9. **P3 · L594 · falta `NotifyValidationStateChanged`.** MS-FV dice: «Clear or replace the affected messages and call `NotifyValidationStateChanged`». Hoy funciona porque el padre se vuelve a dibujar (la prueba «corregir el campo» está en verde), pero eso es una inferencia. **Dirección:** sumar la llamada («pendiente de corrida») o explicar por qué alcanza, SIN VERIFICAR.
10. **P3 · L262, L333 · V-NOV: hay ids del laboratorio sin explicar.** `ACT-05` y `CTX-1` no son del marco, y `CTX-1` se confunde con C1. **Dirección:** explicarlos entre corchetes.
11. **P3 · Fuentes (L307, L797, L1084) · faltan datos en las fuentes.** `DOC-UX` aparece 18 veces y no se presenta. §15.5.1 de RFC 9110 está en la lista pero no se cita. bUnit y NUnit van sin versión. **Dirección:** rotular `(DOC-UX)`, citar §15.5.1 en L129 o quitarla, y dar las versiones de `Directory.Packages.props` con su fuente y la fecha.
12. **P3 · para la presidencia · un dato incoherente en `RG/`.** En la prueba sin API, lo tipeado es `RN12340010` y el mensaje dice «Ya existe un tramo con el código RN99990040.» (`SALIDA.md:L279`, `L334`). **Dirección:** alinear el dato («pendiente de corrida»). La revisión de «Dónde» (L24) va después del commit.

## G1 y G2

G1 pasa: están la apertura y el ejemplo base, las cabeceras, las siete partes en orden, las siete filas, los ids de `ART`, las preguntas sin el término y la marca de etapa 6. El mermaid no se dibujó (SIN VERIFICAR). G2 queda abierta con los hallazgos 2, 4 y 11. Que falte el contraste AS-IS es correcto: su fuente no está en `VIS`.

## G4 (lectura crítica, PROPUESTA)

- **T-N4.2.1.** La pregunta 2 discrimina. La 1, ver el hallazgo 6.
- **T-N4.2.2.** La pregunta 1 es la de `ART`, y el «qué no es» separa el mockup. A la pregunta 2 la pasa quien contesta «un `enum`»: la clave debería pedir «una sola variable, sin combinaciones imposibles».
- **T-N4.2.3.** La pregunta 1 (`ART:L863`) trae el criterio adentro: «qué pasó y qué hacer». «Un mensaje de error» acierta. Propuesta para el temario: «¿Qué lee la persona cuando el alta no se guardó, y cómo sabe qué hacer después?».
