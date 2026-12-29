Método: mesa de escritura (carta 019 §2.3; despacho 1149; carta 026 §3) · 2026-12-09 · voces V-QA (técnica), V-EDM, V-ACA, V-NOV

# U-N5.6 · Escritura

**Caracteres (`wc -m`).** Apertura 3.639 · T-N5.6.1 37.594 (15.139 en bloques) · T-N5.6.2 10.742 · T-N5.6.3 15.074 · T-N5.6.4 29.721 (16.186 en bloques) · archivo 96.770. `Plantillas/Plantilla-Caso-De-Prueba.md` 4.362.
**Alarma (026 §3, 13):** T-N5.6.1 pasa de 30.000; se señala. Motivo: es la sede de EJ-N5.9 y M4 pide enteros `criterios.psv`, `matriz.psv` (27 filas), los dos `.cs` nuevos y el `.csproj`. T-N5.6.2 queda bajo 11.000: complementaria, sin código. Ninguna sección tiene cinco definiciones (máximo, tres).

**Lo que `PL` 0.4 no resolvió.**
- T-N5.6.1 no tiene pregunta propia y usa la de dos temas posteriores (`ART:L932`); abre con «Pregunta: la de T-N5.6.3 y la de T-N5.6.4», y sus tres bloques llevan un rótulo en lugar de pregunta (como U-N5.1, T-N5.1.3).
- T-N5.6.2: `ART` dice «sin pregunta propia (complementaria)» y no dice de cuál; se escribió «no tiene una propia; sirve a la de T-N5.6.3».
- Ejemplo usado en tres temas: seis campos en T-N5.6.1 y «ver T-N5.6.1» en los otros (`PL` §5.1).

**V-NOV marcó y quedó.** `.psv`, `.trx`, `[Property]`, `<Compile Link>`, *problem details* y «argumento» de un `[TestCase]`, en una frase cada uno; «criterio de aceptación», «evidencia de un punto» y «acto» como términos de apoyo. «Caso de prueba» choca con U-N5.1, que lo definió como el método `[Test]`: aquí se separan caso (`TC-`) y prueba, y se dice en el texto.

**Decisiones técnicas (se avisan).**
1. `Program.cs` (11.166) va entero en T-N5.6.4: es apoyo (026 §3, 3). `ApiConBase.cs` no va: `diff` vacío con el de EJ-N3.16, que T-N5.3.1 trae entero.
2. Encabezados con E2 y E7 (`ART:L913`) aunque HC-2 es E1; la fila E1 lo explica.
3. T-N5.6.2 aplica P1 a P5 a HC-5 en papel, sin corrida, y deja «Ejemplos: ninguno».
4. Las órdenes de A y B (con `dotnet`) se mandan correr dentro del contenedor, con `docker compose run --rm pruebas bash`. La `SALIDA.md` corrió esas fallas en el contenedor, pero esa forma de abrirlo no está capturada.
5. Plan: textual, con el ancla en `<!-- etapa 6 -->` y fuera de «Fuentes» (carta 019 §5; como U-N5.1).
6. Investigación: 0 búsquedas y 1 página abierta, *The Scrum Guide* (2020). El texto literal se verificó con `curl`. No dice «acceptance criteria»: lo comprobé con `grep -i` sobre el texto de la página, y no se usa como afirmación.
7. Escribí `Plantillas/Plantilla-Caso-De-Prueba.md` (decisión 3 del despacho), con los campos de `TR` §5 y una sección de matriz y de criterios, que son criterio de esta guía.

**Para la presidencia.**
(a) T-N5.6.1 pasa de 30.000.
(b) EJ-N5.9 no tiene commit: «Dónde» no lleva revisión, y su informe dice «23a8c99, con EJ-N5.9 sin confirmar».
(c) Queda SIN VERIFICAR `--filter "Historia=HC-2"`.
(d) La cohesión tiene que ver la definición de «caso de prueba» en U-N5.1.
(e) No hay mermaid.
