Método: mesa de escritura (carta 019 §2.3; despacho 1221, unidad 1)
Fecha-hora: 2026-12-09 · Quién: escritura de U-N5.8 (fase 1221)

# U-N5.8 · Escritura

**Largo (`wc -m`).** Apertura 6.904 (con el ejemplo base y el mermaid); T-N5.8.1 23.554; T-N5.8.2 12.922; total 43.380. Las dos secciones, dentro de 11.000–26.000 (carta 026, línea 13). Sin cómputo.

**Lo que `PL` no resolvió.**
1. Marca de T-N5.8.2: `ART` no le da una propia; va la partida de la unidad, con la parte de spec «en la línea C».
2. EJ-N5.12 atraviesa los dos temas: va como «Ejemplo base» en la apertura (`PL` §4), como U-N5.4 y U-N6.6.

**V-NOV.** Se perdía en: «spec» (glosada en «De qué va» con remisión a U-N8.4); el montaje del `.slnx` en el lugar de otro y `VSTestTestCaseFilter` (una línea cada uno, en la parte 4); «suite», «categoría», «filtro de pruebas», «rojo provocado», «falso verde» (términos de apoyo, al glosario). El montaje queda declarado como lo que corrió, sin juzgarlo; la pregunta guía 4 lo deja pensar.

**Decisiones técnicas (se avisan).**
1. Criterio de esta guía: «lo que no pide nada no lleva categoría; lo caro, sí». Lo malo que lo pasaría: una suite que se saltea entera. Por eso la sección pide leer los totales y ningún `Skipped`.
2. «Lab-E2E separa por proyecto, no por categoría, en su CI» (cierra el SIN VERIFICAR de `ART:L954`): `git grep 'filter'` en `ci.yml` vacío en `59399ba` y `1f02f40`; cuatro `dotnet test` por proyecto (L65, L73, L80, L97); categorías sólo `LLM` y `Capturas` en `*.cs` (`1f02f40`). Se escribió acotado a lo leído.
3. T-N5.8.2 sin modelo y sin `KB-MESA`: criterio de esta guía, apoyado en T-N5.2.1 y en el rojo de EJ-N5.12. No se afirma que EJ-N5.7 se haya generado con IA. El ejemplo de prueba espejo va ILUSTRATIVO.
4. EJ-N5.11 tiene `[Category("E2E")]` y no está en la solución: «el filtro la dejaría afuera» queda SIN VERIFICAR.

**Fuentes abiertas (R1, R3).** 1 búsqueda y 3 páginas: Microsoft Learn *Run selected unit tests* (2026-11-06), NUnit *Category* y Fowler *Self Testing Code*, que no dice «verla fallar» y no se citó. La cita de MSBuild (*Use environment variables in a build*) y la línea de `Microsoft.TestPlatform.targets` salen de la nota del ejecutor: no las reabrí. Docs de Copilot: sólo se vio el resumen de búsqueda, así que no se cita ni se afirma ninguna ausencia (carta 019 §6).

**Para la presidencia.**
(a) El `paths` de `ci.yml` (EJ-N6.15) no incluye EJ-N5.7, EJ-N3.16 ni EJ-N5.12. Con las suites, un cambio en `Tramo.cs` no dispararía la CI en GitHub (SIN VERIFICAR). Es carpeta de la 1150; en el texto va como pregunta guía.
(b) Apoyo lo del ejecutor: `SOLUCION` y `FILTRO` en `ci.sh` quitan el montaje; si se aplica, la parte 4 de T-N5.8.1 cambia.
(c) Revisión de EJ-N5.12: pendiente del commit (comentario `etapa 6`).
(d) G1 y G2 aplicadas: siete partes, ids de `ART`, mermaid revisado a mano (sin validador: no corrí contenedor).
