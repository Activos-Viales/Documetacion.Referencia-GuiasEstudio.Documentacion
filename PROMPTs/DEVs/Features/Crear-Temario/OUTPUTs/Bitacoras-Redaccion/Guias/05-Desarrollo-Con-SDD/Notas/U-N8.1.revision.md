Método: mesa de revisión (carta 019 §2.4; despacho 1153, decisiones 1 a 17; carta 026 §3)
Fecha-hora: 2026-12-09T16:4x-03:00 · Quién: revisión de U-N8.1, fase 1153. Voces: revisor SDD (no escribió), V-EDL, V-NOV

# U-N8.1 · Revisión

**Contraste.** EJ-N8.12: el guion de su `SALIDA.md`, corrido sobre un clon `--depth 1 --branch v1.4.9`, da 23/23 y una salida igual a la registrada en `b71537c`. La tabla B ↔ C del texto es igual a la de `Tradicional-Frente-A-SDD.md`. EJ-N8.4: `ls-tree 4510b22` da los mismos 10 archivos que el listado, y `4510b22` y `82b2fe1` están en `origin/main`. Las citas de `SK` se cotejaron en `v1.4.9` (`sdd.md`, `spec-driven.md:49`, `agentic-sdd.md`, `README.md:105-121`, `SUPPORT.md:14`, `LICENSE`, `converge.md`, `evolving-specs.md`, `persisting-specs.md`, `plan.md:114`); las de BB, CURSO, Marmelab, Delimarsky, Radar y Kiro, en los textos bajados por `IS`. Todas son literales. `VIS`: `LD/` y `MU/` son públicos. Se aplicaron el Profile y `PL` §9. **Sin P0:** no hay nada privado nombrado, ninguna salida predicha ni ningún AC dado por corrido sin `SALIDA.md`. «SDD estándar»: 0. Fuera de los comentarios no queda ninguna ancla de la bitácora.

**Caracteres antes:** 2.715 / 24.313 / 14.495 / 11.831 (53.354).

## Hallazgos

1. **P1 · L124-L142 · EJ-N8.4 sin captura.** El listado viene de una corrida de la mesa que sólo consta en las notas (`PL` M3 y G2). La orden, además, lista el HEAD de un clon nuevo, no `4510b22`. Dirección: usar `git -C Lab-Documentos ls-tree -r --name-only 4510b22 -- <ruta>` (da los mismos 10 archivos) y llevar la orden y su salida a un `SALIDA.md` de `RG/`. El lugar lo decide la presidencia: pendiente de corrida.
2. **P2 · L172, L205 y L249 · Converge, «verify».** `converge.md:148` dice «Verify current behavior against the spec, plan, tasks, and constitution», y en L153, «inspect the current code in scope». El novato que abra el archivo leerá «Verify», mientras el par malo de L172 le dice lo contrario. La ausencia sólo midió «test». Dirección: en el segundo bloque de T-N8.1.3, citar las dos líneas y decir que esa comprobación es leer el código, no correrlo («run» sólo aparece para los requisitos previos y los ganchos: L65-L66, L94, L53). Que un gancho de una extensión pueda correr pruebas queda SIN VERIFICAR. El texto propio sigue sin decir «verifica».
3. **P2 · L45, L78, L119 y L249 · Las pruebas «se piden en la spec».** Falta el calificativo y el ancla. `templates/commands/tasks.md:148` dice: «Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach». Dirección: citarlo una vez en T-N8.1.1, con «o si se pide TDD», y sumarlo a las Fuentes.
4. **P2 · L402 · La tabla de `SDDG` y Panaversity.** El texto dice que Panaversity «no se abrió». `SDDG:L79` cita otra página de Panaversity, pero el curso abierto el 9/12 trae su propia tabla «Use it when». Ahí Spec-First es «Most features. The default.»; Spec-Anchored, «Anything you will maintain for months»; y Spec-as-Source, «Mature, high-discipline teams and tooling». Contradice la fila de `SDDG` que lleva lo desechable y lo personal a spec-as-source. Dirección: nombrar la tabla del curso como contraste y mantener `SDDG` SIN VERIFICAR, ahora con el motivo medido.
5. **P2 · L17, L221 y L231 · El título «El ciclo estándar».** Lo fija `TR5` 2.3 §2, pero quien pidió quiso separar este SDD del «de la industria» (decisión 17). Va a la presidencia y a la cohesión: «El ciclo de Spec Kit», como propone la escritura. El texto no se toca hasta que cambie `TR5`.
6. **P2 · L36, L237 y L391 · G4, lectura crítica (PROPUESTA; no aprueba ni rechaza).** Las identificadoras son las de `ART`.
   - T-N8.1.1: quien viene de la guía 3 responde «la historia de usuario», que también se escribe antes del código y fija qué y por qué, y ningún «qué no es» la nombra. Dirección: una viñeta «la historia de B», que remite a la tabla.
   - T-N8.1.3: «el SDLC» también responde a «orden y vuelta».
   - T-N8.1.2 contiene «spec», que es parte de los tres nombres.
   - Las tres preguntas nuevas discriminan bien.
7. **P3 · L42 · «El autor de Spec Kit».** `docs/overview/history.md:30-32` dice que lo concibieron Delimarsky y John Lam. Dirección: «uno de sus dos creadores» (M6).
8. **P3 · L400 · «Una versión anterior a la 1.0» va sin ancla.** `history.md:155` da la 1.0.0 el 21/8/2026. Dirección: citarla y sumarla a las Fuentes.
9. **P3 · L412, L468 y L478 · Persistencia.** En Flow-back, «con un equipo chico» no está en la fuente, que dice «close collaboration». El par bueno y los puntos clave dicen «en la constitución», y la fuente, «constitution or team onboarding notes» (L417 ya lo dice bien). Dirección: alinearlos.
10. **P3 · L63 · «y al mismo resultado».** No está medido: es lo que compara EJ-N8.10, A CONSTRUIR, y en Cadena-1 SK-2 inventó cuatro reglas. Dirección: «apuntan a la misma funcionalidad sobre la misma arquitectura».
11. **P3 · Forma.**
    - L258: T-N8.1.3 da contenido en E2, pero su cabecera dice E1 (las otras dos secciones la marcan «No aplica»).
    - L59 y L257: C4 aparece en U-N8.1, y `TR5` §1 lo da sólo en U-N8.2.
    - L59: el enlace a «§3.2» va a `#cde-historias`, que es la §3.
    - L86: la línea del equipo «A CONSTRUIR» va fuera de la línea de estado (carta 026, regla 8). `TR5` §4 la admite sólo en la apertura y en T-N8.3.2.
12. **P3 · L88-L93 · EJ-N8.12.** El lector tiene que sacar el guion de un `.md`. Dirección, para la presidencia: un archivo `ej-n8-12.sh` junto al documento, en `RG/`. El «Dónde» todavía no lleva la revisión de `RG/`, que fija el commit de cierre.

**V-NOV.** Clarify, converge, `plan.md` y `tasks.md` aparecen en la tabla de T-N8.1.1 antes de su glosa (T-N8.1.3). Alcanza con una remisión «ver T-N8.1.3» bajo la tabla. El mermaid de L293-L309 no se validó con un renderizador.
