# T24 · T-N4.1.3 (texto)

Arranque 18:40: rama construccion/2.7, HEAD 6b9b028, status --porcelain vacío. Sin commit ni git de escritura.

## Archivos (respaldo previo en scratchpad/t24-respaldo/T-N4.1.3/)
- BR/Guias/01-Arquitectura-NET-Clean/U-N4.1.md: T-N4.1.3 al final (ancla, complementario, pregunta, 7 partes: tabla de los 3 modos, panel por la API, cómo decidir el modo, plantillas de acceso por modo, remite a EJ-N4.22, T-N13.3.1, T-N13.6.1); «Temas» lo suma.
- ARTIFACTs/Tematrio…: 2.4, 2026-12-21; fila T-N4.1.3; U-N4.1 suma el tema y 4.22; siglas MS-EF y MS-API (§1); fila 2.4 del control de cambios.
- BR/Piezas/Anexos/Glosario.md: Auto, Fábrica de contextos, Interactive WebAssembly, Sandbox (→ T-N4.1.3). Modo de render y Prerenderizado ya estaban.
- BR/Piezas/02-Mapa-Conceptual/Preguntas-De-Consulta.md: CON-15 (fila y sección); §5 pasa a «CON-4 a CON-15»; Fuentes dice de dónde sale.
- RG/CHANGELOG.md: creé la sección 0.6.0 con 3 viñetas; el enlace de la 0.5.0 a CON-13/14 pasa al ancla nueva (…con-4-a-con-15).
- RG/00-Temario/README.md, por temario.py: 101 unidades y 357 temas.

## Citas (todas abiertas el 2026-12-21, vista aspnetcore-10.0, actualizadas el 2026-12-02)
- https://learn.microsoft.com/en-us/aspnet/core/blazor/blazor-ef-core: «the instance is shared across components within the user's circuit», «isn't thread safe and isn't designed for concurrent use», «The recommended approach to create a new DbContext with dependencies is to use a factory», «…sandbox that prevents most direct database connections», «…beyond the scope of this article». COMPROBADAS.
- https://learn.microsoft.com/en-us/aspnet/core/blazor/call-web-api («Service abstractions…»): «the recommended approach is to abstract…», «Injecting an HttpClient on the server that makes calls back to the server isn't recommended…», BlazorWebAppCallWebApi. COMPROBADAS.
- https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes: tabla de los 4 modos (Auto «Server, then client»), «Prerendering is enabled by default…». COMPROBADAS.

## Queda para la presidencia
1. temario.py da 1 id sin destino (T-N4.1.3) hasta correr armar.py; armar.py --seco: 0 remisiones sin destino. No lo corrí de verdad: hay otras partes en curso y marcaba 171 revisiones cambiadas.
2. Cotejar con EJ-N4.22 la frase de la parte 4 («pone los dos caminos en proyectos que compilan»). Los fragmentos del tema son plantillas, no salen del ejemplo.
3. Microsoft desaconseja que el servidor se llame a sí mismo por HTTP. El tema lo resuelve diciendo que el panel y la API son dos aplicaciones (según PdC-2 y EJ-N4.20, que usa AddHttpClient<ClienteDeTramos>). Confirmar.
4. La tabla de temas tiene 3 columnas: la marca va en el título, «(2.4, nuevo; complementario)».
5. Lo que ya estaba: §1 de Preguntas dice «La única que no es textual, CON-8», y no lo es desde CON-13.
6. D109: la viñeta del §5.5 del temario de partida, en el PR del .Documentacion, no es parte de esto.
