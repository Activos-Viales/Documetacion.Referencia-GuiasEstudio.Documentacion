Método: mesa de escritura (carta 019 §2.3; despacho 1153, decisiones 1 a 17; carta 026 §3)
Fecha-hora: 2026-12-09T16:20-03:00 · Quién: escritura de U-N8.1, fase 1153 (V-ACA, V-EDM, V-NOV y voz técnica SDD)

# U-N8.1 · escritura

**Caracteres** (`wc -m`, con comentarios): apertura 2.715 · T-N8.1.1 24.313 · T-N8.1.3 14.495 · T-N8.1.2 11.831 · total 53.354. Las tres, dentro del rango de alarma 11.000–26.000. T-N8.1.1 es la más larga: lleva las dos tablas de contraste (B ↔ C y SDLC ↔ SDD) y EJ-N8.4 con su listado.

**Lo que `PL` no resolvió.**
- Dónde van las dos tablas de la dueña del contraste: fueron a la parte 4 (la B ↔ C como contenido de EJ-N8.12; la SDLC ↔ SDD «en el texto», sin id), porque la parte 2 pide un bloque por concepto sin subtítulos.
- La identificadora de T-N8.1.3 junta dos conceptos (orden y vuelta): dos bloques, el segundo con pregunta propia redactada aquí. La de T-N8.1.2 suma un segundo bloque (persistencia, `persisting-specs.md`). Las dos preguntas nuevas, para G4.
- Título «T-N8.1.3 El ciclo estándar» (TR5 2.3 §2) frente a la decisión 17: se conserva el id y su título, y el resumen aclara que «estándar» es el ciclo que documenta Spec Kit. Propuesta a la cohesión: «El ciclo de Spec Kit».

**V-NOV.** Marcó: «artefacto», «agente», «funcionalidad», «comando» y «SDLC» sin definir (definidos en su primer uso, al glosario); la sintaxis `/speckit.x` frente a `/speckit-x` (aclarada); «converge» sin glosa (glosa «contrastar y completar»); las anclas de B (cada una enlazada, marcada etapa 6). Quedó sin resolver: la fila «Reglas de siempre» sigue pidiendo saber qué es la definición de terminado, que enseña la guía 2.

**Decisiones técnicas, que se avisan.**
- Las fuentes privadas o de bitácora que traían `DET` y `N` (`DOC-SDD`, `TEM07`) no se usan en el texto: `DOC-SDD` salió de la base (RN8 §0). Lo que decían se sostiene con Spec Kit `v1.4.9`, abierto en el clon del scratchpad: `docs/how-to/sdd.md:3,9,11`, `spec-driven.md:49`, `docs/reference/agentic-sdd.md:5,15`, `persisting-specs.md:7-8,26-39,153-176`, `README.md:105-121`.
- Releídas en la página el 9/12/2026 (R3): `CURSO` («the spec is the source of truth…», las cuatro fases, «That is Waterfall, not SDD») y `BB` (los tres niveles, «spec-first only», «isn't very well defined yet»). Kiro, Zaninotto, Delimarsky y Thoughtworks, por `IS` (I1-F18, F09, F10, F07).
- La tabla `SDDG:L55-L63` va resumida y SIN VERIFICAR, como pide `ART`.
- T-N8.1.2 sin ejemplo (hueco): un ejercicio ILUSTRATIVO, sin salida.
- EJ-N8.4: `ls-files` corrido por esta mesa en el clon local (10 archivos); se cita en `4510b22`, como el ejecutor. EJ-N8.12: su revisión en `RG/` la fija el commit de la presidencia (la SALIDA dice `b71537c`; hoy HEAD es `e22d41d`, con el archivo sin commit).
- El minuto del esquema `ESQ`: SIN VERIFICAR (no se miró el video).
- Ningún texto dice «SDD estándar» ni «estándar de la industria» (`grep -c` = 0).
