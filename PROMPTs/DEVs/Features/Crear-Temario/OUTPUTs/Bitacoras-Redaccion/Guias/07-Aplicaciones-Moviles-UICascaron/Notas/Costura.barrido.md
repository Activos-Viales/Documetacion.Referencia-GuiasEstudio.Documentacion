Método: barrido, sin cómputo (carta 039 §3; despacho 1328), U-N13.1 a U-N13.7 (parte 1) · 2026-12-09 21:4x

# Costura · barrido de la guía 7

**Veredicto: OBSERVADA.** No hay remisiones rotas fuera de la parte 2. Falta el frontmatter, el paso 1 de EJ-N13.1 quedó sin alinear con el de EJ-N13.6 y EJ-N13.7, y G7-a y G7-b dejan tres puntos a la presidencia. No edité nada.

## 1. Remisiones por id

Script con cercos (``` y ~~~); ningún cerco queda abierto.
- 34 anclas, ninguna repetida. Cada `## U-` (7) y cada `### T-` (27) tiene su `<a id>`.
- 547 enlaces `](#…)`. 109 van a otras guías y todas las anclas existen: guía 1 66, Entorno 21, guía 2 8, guía 5 8, guía 3 6. Todos llevan `<!-- etapa 6 -->` en la línea. Los 16 a `MR` existen.
- **11 apuntan a la parte 2, que no está escrita:** `#u-n13-8` en U-N13.3 L652, U-N13.6 L6, L289, L365, L754 y L891, y U-N13.7 L553; `#t-n13-4-4` en U-N13.2 L305 y U-N13.4 L18, L143 y L238. Los ids son del temario. Sólo U-N13.2 L305 lleva `<!-- etapa 6 -->`. Se cierran cuando la 1180 los escriba.
- 91 ids `U-`, `T-` y `EJ-` en prosa, todos en `ART` o en `RG/`. EJ-N13.2, .4, .5 y .8 son E y se leen en UICascaron, sin carpeta, como dice `TR` §3. EJ-N13.13 (AC) aparece sólo en el marcador de U-N13.4 L568.

## 2. Frontmatter (`TR` §7; `PL` §3)

**No existe `00-Frontmatter.md`**, ni hay `doc_id` en la pieza. Lo escribe la última fase de la pieza (carta 019), que es la parte 2. Comparado con lo escrito, los `traces` del borrador de `TR` §7 coinciden en U-N13.1 a U-N13.7 y en los 27 temas. Lo que todavía no existe es de la parte 2: U-N13.8, T-N13.4.4, T-N13.8.1 a T-N13.8.4, EJ-N13.12 y EJ-N13.13; EJ-N13.11 y EJ-N13.15 se suman cuando existan.

Para `sdk_validado`:
- `RG/global.json` 10.0.403, y la app de la plantilla 10.0.400 con `latestPatch`;
- la imagen de compilación del framework, sobre `sdk:10.0.400-noble` (SALIDA de EJ-N13.7 y EJ-N13.9);
- emulador API 33 con WebView 109;
- Playwright `v1.62.1-noble` por digest;
- plantilla `UICascaron.Templates` 0.1.3.

## 3. Alarma de largo (carta 026), por sección

Medí 27 temas con caracteres, desde `###` hasta el siguiente `##` o `###` fuera de código. La mediana es 17.804, el mínimo T-N13.5.2 11.929 y el máximo T-N13.6.3 39.996.
- **Más de 30.000 (1):** T-N13.6.3, 39.996. La 1155 la midió en 39.796, y la costura le sumó +200 (EJ-N13.14). Ya está en `Pendientes-Presidencia-G7.md` para la 1163.
- **De 20.000 a 30.000 (5):** T-N13.1.2 22.564, T-N13.7.2 22.438, T-N13.2.1 21.356, T-N13.5.3 20.197 y T-N13.4.2 19.978 (borde).
- Ninguna tiene cinco definiciones o más (máximo 4 `**Respuesta`: T-N13.5.4, T-N13.4.3 y T-N13.3.5).

## 4. Lo que queda en el texto (presidencia)

- **Marcas de otra fase:** no queda ninguna. No hay «pendiente de corrida», «A CONSTRUIR (11xx)» ni avisos a la presidencia. Los `<!-- -->` que quedan son preguntas de plantilla, el marcador de T-N13.4.4 (U-N13.4 L568) o `etapa 6`.
- **El paso 1 no es igual en toda la pieza:** U-N13.1 L270 y `EJ-N13.1/SALIDA.md` L46 traen `dotnet nuget add source`, y EJ-N13.6 y EJ-N13.7 ya no (G7-b, alineado con `Insumos-UICascaron.md`). No lo toqué. Es la orden de una corrida y no se resuelve sin saber cómo llega `dotnet new install` a GitHub Packages, que se le pregunta a UICascaron (G7-b). Va a `COH/Corridas-Pendientes.md`, fila G7-1.
- **U-N13.4 H6:** la salida está pegada en T-N13.4.3, pero no tiene `SALIDA.md` en `RG/`. Choca con la carta 026, puntos 4 y 11. Se decide entre sumarla a `EJ-N13.10/SALIDA.md` o dejarla así (G7-a).
- **H7 y H8 de EJ-N13.14:** el token se firmó con `firmar.cs`, que está sólo en el borrador, así que el lector no puede repetir esas pruebas desde `RG/`. Además, se leyó la clave de `user-jwts`, que es de demostración, contra «ninguna clave se lee» (G7-b).
- **Punteros:** a veces `RG/Ejemplos/…` y a veces `Ejemplos/…` (U-N13.1 L519; U-N13.2 L84, L208 y L637), como en las guías 1 y 2.

## 5. A la cohesión

- **Paráfrasis entre capítulos:**
  - «Para quién» repite la frase del escenario E5 en los siete capítulos;
  - las cuatro líneas de «Con el método B… Con el método C…» (U-N13.1 L16, U-N13.4 L16, U-N13.6 L16, …);
  - la advertencia del token de GitHub Packages se repite en U-N13.1 L189 y L285, U-N13.4 L336 y U-N13.5 L92 y L277. Conviene decirla una vez y remitir.
- **Un solo cambio:** el paso 1 con token en toda la pieza (§4).
- **Erratas a la 2.1.3:** ninguna nueva de la costura. La subdivisión de T-N13.6.3 queda como propuesta, igual que en la guía 1.
- **Términos privados de V2:** sumar `UICascaron.Documentacion` (decisión de la consulta 48). En `RG/` no aparece: lo comprobaron con `grep` G7-a y G7-b.
- **Propuestas de G4:** no aplica, porque esta pieza no las tiene.
