# U-N4.3 · Revisión (fase 1147, cap. 35)

2026-12-09 · mesa de revisión (carta 019 §2.4; despacho 1147). Voces: revisor Blazor/EF Core que no escribió, V-EDL y V-NOV. G4: lectura crítica, umbral PROPUESTA (PP-2).

**Cotejo.** Los 28 bloques con ruta coinciden con `RG/` (`diff`: 0; L388, L436 y L2575 son fragmentos). Las 22 salidas y diffs están en las `SALIDA.md`; L2334 va recortada, como dice el texto. Las cuentas, los 400 y la página 3 coinciden. MS-FV, MS-NAV y EF-SQL, abiertas hoy: las 10 citas son literales. Las citas de `LE@1f02f40`, `DOC-UX@19fa5b9`, `PA:L205-L206`, `PA:L239`, `PC:L230` y `Caso-De-Estudio.md:L169` y `L209` dicen lo citado. Las copias de `LocalidadPolicy` difieren en el `using` y el `namespace`. **Sin P0:** el `grep` no encuentra KB-, hosts, turnos ni ids de bitácora, ni en el capítulo ni en `RG/`. No hay salidas predichas, y los dos AC tienen `SALIDA.md`.

## Hallazgos

1. **P1 · L39, L90, L504, L552 · EJ-N4.5 (E\*) no tiene `SALIDA.md`.** G2 lo pide, y la carta 019 §2.2 manda correr los E\*. EJ-N4.3, del mismo repo, sí tiene su corrida sin copiar (U-N4.2). No es P0: el texto no lo da por corrido. **Dirección:** «pendiente de corrida» para la presidencia: carpeta `EJ-N4.5-…/` con `README` y `SALIDA`, como EJ-N4.3.
2. **P1 · L1620-L1621, L54-L72, L2138-L2144 · el 422 con campo tiene dos formas en la guía.** T-N4.2.3, la dueña, enseña `errors` (EJ-N4.10), y este capítulo usa `dato`. Va contra «Consistente» del Profile. Es el hallazgo 1 de U-N4.2. **Dirección:** conservar el comentario «pendiente de la presidencia». Cuando decida, alinear T-N4.3.1 (parte 2) y el anexo de T-N4.3.3.
3. **P2 · L6, L1289-L1293, L2144, L2467 · la baja física no está en el caso.** La matriz (`Caso-De-Estudio.md` §6, L278-L285) no tiene una fila de baja, y ninguna historia la pide. El diccionario sólo tiene la «Baja lógica» (L222, I6). `ART:L896` sí pide «baja con guarda». L2467 cita HC-2 y HC-4 para la baja. **Dirección:** una línea en la apertura y otra en T-N4.3.3: «la baja física es del ejemplo (`ART:L896`); la matriz del caso no la fija, ni dice quién puede hacerla». Para la presidencia: una fila en la versión 0.3 del caso.
4. **P2 · L4, L6 · falta la modificación del bacheo.** `PA:L206` dice «Bacheo con valores de catálogo, modificación», HC-6 es «Modificar un bacheo» y `ART:L845` pide «Alta y modificación» en E1 y E2. El capítulo cita media fila de L206, y HC-6 no aparece en ningún U-N4.x (`grep`). **Dirección:** decir en «Qué es» dónde se construye la modificación del bacheo. Si no tiene lugar, avisar a la presidencia.
5. **P2 · L189, L232, L458, L470, L150-L152, L585-L588 · un comportamiento sin medir y dos indicaciones de MS-FV sin aplicar.** a) Ninguna de las 6 pruebas de `FormularioDeBacheoTests.cs` mide que el mensaje del servidor «se borra cuando la persona cambia ese campo». b) `OnFieldChanged` limpia el almacén y no avisa a la pantalla. MS-FV: «Clear or replace the affected messages and call `NotifyValidationStateChanged`». c) El aviso general (`role="alert"`) y el acuse (`role="status"`) están dentro de un `@if`. MS-FV: «Keep the wrapper rendered even when there are no errors, so the live region exists before its content changes». **Dirección:** a) va SIN VERIFICAR, o se suma la prueba; b) y c), «pendiente de corrida», con una línea y la cita en la parte 6 de T-N4.3.1 y en la de T-N4.3.5.
6. **P2 · L28, `SALIDA.md` L8 · falta el digest de `postgis/postgis:18-3.7`.** La carta 019 §4 lo pide: es la prueba viva de T-N6.3.4. **Dirección:** «pendiente de corrida» para la presidencia (`docker image inspect`), y después se reemplaza el SIN VERIFICAR.
7. **P3 · T-N4.3.2 · no se explica la tabla con desplazamiento.** `ART:L865` la pide. El ejemplo la tiene (`table-wrap`, L632; `panel.css:L172`, `overflow-x: auto`), pero el texto no la menciona. **Dirección:** una frase en la parte 2 o en la 4. La pantalla angosta, SIN VERIFICAR.
8. **P3 · L542 · «se muestra "sin código"» no sale de ninguna corrida.** Ninguna `SALIDA.md` trae un tramo sin código; sólo está en el código. **Dirección:** anclarlo a la línea de `AbmDeTramos.razor` y escribir SIN VERIFICAR.
9. **P3 · V-NOV · L1636, L1654 · «un área de 1.234».** En español se lee «mil doscientos treinta y cuatro», y el capítulo escribe los decimales con coma (3,25 km). **Dirección:** «1,234 m² (en el JSON, `1.234`)».
10. **P3 · L83, L2471 · el toque no se remite a su dueño.** L2471 dice «de la guía 7 ([U-N4.8](#u-n4-8))», pero U-N4.8 es de la guía 1, y T-N4.8.3 es un alias de T-N13.8.1 (`ART:L888`). **Dirección:** enlazar `[T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->` y conservar U-N4.8 como contexto.
11. **P3 · para la presidencia · `ART:L867` · la PI de T-N4.3.4 dice «ordenado por nombre», pero el tramo no tiene nombre.** L2178 ya lo aclara. **Dirección:** errata para `ART` 2.1.x: «ordenado por código».

## G1 y G2

G1 pasa: la apertura con el ejemplo base y los temas enlazados, las cabeceras con su marca, las siete partes en orden, las siete filas, los ids de `ART` y los 20 enlaces a otra guía con la marca de la etapa 6.

El mermaid no se dibujó (SIN VERIFICAR). G2 queda abierta por los hallazgos 1, 5a, 6 y 8; «Dónde» espera el commit.

## G4 (lectura crítica, PROPUESTA)

- **T-N4.3.1.** La pasa quien contesta «validando en el servidor». Propuesta: «¿Qué decide la pantalla de carga, y qué tiene que mostrar cuando el que decide es otro?».
- **T-N4.3.2.** La pasa «una tabla». No obliga a llegar a los dos vacíos ni al filtro en la base. Propuesta: sumar «…y qué ve la persona cuando no aparece ninguno».
- **T-N4.3.3.** Habla de la «regla del catálogo», pero las reglas que enseña son casi todas del diccionario (progresiva y área). La pasa «en el backend». Propuesta: «¿Dónde se escribe una regla del bacheo para que la cumpla también quien llama a la API sin el panel?».
- **T-N4.3.4.** Discrimina: F5 y el chat obligan a la URL. Sólo falta la errata 11.
- **T-N4.3.5.** Discrimina: separa el clic de la respuesta.
