Método: investigación con evidencia (carta 034 §1.1, fase 1250)
Fecha-hora: 2026-12-09T11:55-03:00
Quién: Inv-1, el estándar y las críticas

# Inv-1 · El estándar (pregunta 1) y las críticas

Ángulos: la herramienta, los analistas y las críticas. `Fnn` y `Bnn` son las `I1-Fnn` de `IS/Fuentes.md` (con «entera» o «parcial») y las `I1-Bnn` de `IS/Busquedas.md`. Todo se leyó el 9/12/2026: el clon `v1.4.9` directo, y las páginas bajadas completas y pasadas a texto, sin resumidor.

## 1. La decisión, documentada (lo que dicen las fuentes)

- **Lo creó GitHub.** El anuncio es del blog de GitHub, 2/9/2025, de Den Delimarsky, «Principal Product Manager» (F01): «Spec Kit, our new open sourced toolkit for spec-driven development»; «Spec Kit is our experiment in making that transition real. We open sourced it because this approach is bigger than any one tool or company». La fecha la confirma F11: «GitHub announced Spec Kit on Sept. 2, 2025».
- **El repositorio y su historia** (F02, `docs/overview/history.md`): está en la organización `github`. «Den Delimarsky and John Lam conceived Spec Kit»; «Den authored the initial commit on August 21, 2025». «Manfred Riem took over as lead maintainer on January 22, 2026». «Spec Kit turned one and released version 1.0.0 on August 21, 2026». La etiqueta `v1.4.9` es del 8/12/2026 (`CHANGELOG.md`).
- **La licencia** (F02, `LICENSE`): «MIT License / Copyright GitHub, Inc.».
- **Quién lo mantiene** (F02, `SUPPORT.md`): «**Spec Kit** is under active development and maintained by GitHub staff and the community. We will do our best to respond […] as time permits». La misma historia llama al período actual «Community stewardship: January 2026–present». F11 presenta a Riem como «GitHub principal software engineer and Spec Kit lead maintainer».
- **La documentación** está en https://github.github.io/spec-kit/ (`CITATION.cff`), no en GitHub Docs (§5).
- **Cómo se define** (F02, `README.md`): «Spec Kit is an open source toolkit». No se llama «estándar» en ningún `.md` del clon (B13).

## 2. Cómo lo nombran

- **Böckeler** (F03, 15/10/2025): «Spec-kit is GitHub's version of SDD». Lo ubica como «spec-first only, not spec-anchored over time». Del término dice que «isn't very well defined yet».
- **Thoughtworks, Radar:**
  - técnica SDD, Assess, nov. 2025 (F04): lo nombra «GitHub's spec-kit», junto a Kiro y Tessl;
  - «GitHub Spec Kit», Assess, abr. 2026 (F05): «Several of our teams are experimenting with spec-driven practices using GitHub Spec Kit, mostly in brownfield environments». Aviso de la página: «This blip is not on the current edition of the Radar»;
  - OpenSpec, **Trial**, nov. 2026 (F06): «OpenSpec's key differentiator over competitors like GitHub Spec Kit and Kiro is that it centers on a spec-anchored workflow».
- **InfoQ** (F08, artículo de H. Krishnan, 19/2/2026): lo nombra «GitHub SpecKit», una herramienta entre varias: «Each SDD tool takes a different approach to specifications».
- Ninguna de las 13 páginas leídas lo llama «standard» (B14).

## 3. Las críticas publicadas

**Cascada.**
- Zaninotto, Marmelab (F09, 12/11/2025): «SDD reminds me of the Waterfall model, which required massive documentation before coding»; «Big Design Up Front has proven to fail most of the time because it piles up hypotheses».
- Böckeler (F03): «I'm very skeptical that lots of up-front spec design is a good idea, especially when it's overly verbose».
- Yeret, Scrum.org (F16, 9/6/2026), condicional: si la spec es un documento entre negocio y desarrollo, «It invites mini-waterfall behavior: write a lot, hand it off, let the builders build, and review the mess later».
- InfoQ (F08): sin cambio cultural, «we risk "SpecFall" (the equivalent of "Scrumerfall")».
- La respuesta del autor de Spec Kit (F10, blog de Microsoft, 15/9/2025): «It's also not about waterfall planning or trying to predict the future through extensive planning exercises».

**Costo de revisión.**
- Böckeler (F03): «spec-kit created a LOT of markdown files for me to review»; «I'd rather review code than all these markdown files».
- Zaninotto (F09): un cambio chico dio «8 files and 1,300 lines of text»; «review time doubles».
- Thoughtworks (F05): «overly verbose markdown outputs that increased cognitive load»; lo mitigaron con «Customizing Spec Kit templates and instructions».
- Asana (F13, 16/9/2026, con un flujo propio, no Spec Kit): «On one infrastructure team, spec review became a new blocker before implementation».

**Specs que envejecen.**
- Thoughtworks, «AI-driven documentation sprawl», **Caution**, nov. 2026 (F07), nombrando «Spec-kit or BMAD»: «repositories rapidly accumulate verbose, unmaintained and contradictory specs that developers lack the time to clean up».
- Böckeler (F03): «often it's left vague or totally open what the spec maintenance strategy over time is meant to be».
- Preprint arXiv 2602.00180 (F15): en spec-first, «the spec may become outdated as the code evolves».
- Eisele, O'Reilly Radar (F14, 17/8/2026): volver todo Markdown permanente «gives us the same stale documentation problem in a different way».
- **Spec Kit lo admite** (F02): `persisting-specs.md`, «None is the default, and none is required by Spec Kit»; `evolving-specs.md`, «Core has no dedicated command that automatically reconciles differences among `spec.md`, `plan.md`, and `tasks.md`».

**Otras.** El agente no siempre obedece la spec (F03, F09). Código existente: «Many SDD frameworks (e.g., GitHub Spec Kit) […] are better suited to greenfield projects than brownfield ones» (F06), aunque F05 lo reporta usado «mostly in brownfield».

## 4. El contraste

- **Kiro** (F18): producto de AWS. «Every spec generates three key files»: `requirements.md`, `design.md` y `tasks.md`; «All specs follow a three-phase workflow».
- **BMAD** (F21, README de `main`): licencia MIT, de la comunidad. Se presenta como «Agile Ai Driven Development»; el README no trae «spec-driven» ni «SDD» (0 apariciones).
- **Tessl:** el 23/9/2025 anunció «the Spec Registry, available now in open beta, and the Tessl Framework, which is in closed beta» (F20). Hoy la portada de su documentación dice «Tessl is a platform for building a software factory one workflow at a time. Skills teach coding agents how your team works» y no trae la palabra «spec» (F19).

## 5. Ausencias, con su evidencia

- **Spec Kit en GitHub Docs:** en las fuentes consultadas no aparece. Se buscó en `docs.github.com` con el buscador web (B11: 10 resultados, ninguno de Spec Kit) y con el buscador del sitio (B12: la frase «spec kit», 0 resultados).
- **Alguien que lo llame «estándar»:** no aparece en el clon (B13) ni en las 13 páginas (B14). No se buscó en foros ni redes.
- **Crítica en castellano:** una búsqueda (B07), sin resultados críticos.
- **Datos medidos** del costo de revisión o del envejecimiento: lo leído trae testimonios.

## 6. Inferencia (no lo dicen las fuentes)

1. La decisión se sostiene con fuente oficial en sus dos mitades, con una precisión: lo mantiene «GitHub staff and the community», sin compromiso de soporte («as time permits»), y GitHub lo llamó «experiment».
2. «Estándar» es convención de la guía. Los analistas lo tratan como una herramienta entre varias; el Radar de nov. 2026 tiene en Trial a OpenSpec, no a Spec Kit.
3. Línea propuesta: «"Estándar" quiere decir aquí la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y mantiene con su personal y la comunidad; no es una norma de un organismo ni un consenso de la industria».
4. Las tres críticas piden lo mismo a la guía: specs chicas, plantillas recortadas y decidir qué se conserva.

## 7. Sin verificar

- Estrellas y colaboradores: la API de GitHub dio límite de consultas; no se citan cifras.
- Que Tessl cambió de rumbo: lo sugiere su portada; una página no alcanza.
- El empleador de Riem: sólo prensa (F11).
- F03 es de octubre de 2025: su «creates a branch for every spec» ya no vale (`existing-projects.md`: «Git initialization and feature branches are optional»).
