Método: mesa de escritura (carta 019 §2.3; despacho 1153, tramo 1)
Fecha-hora: 2026-12-09T16:2x-03:00

# U-N8.2 · escritura

**Largo (`wc -m`).** Apertura 2.671; T-N8.2.1 16.254; T-N8.2.2 16.231; T-N8.2.3 16.192; capítulo 51.348. Las tres, dentro de 11.000-26.000 (carta 026 §3.13), con 2 o 3 definiciones cada una. `Plantillas/Plantilla-Spec.md`: 12.448.

**Partí de** `Cadena-1.ejecucion.md` y las tres `SALIDA.md`; no corrí nada. Cité el clon `SK` `v1.4.9` (`37ab63b`, confirmado con `ls-remote …^{}`) para las líneas citadas.

**Lo que `PL` no resolvió.**
- `TR5` §5 pone las plantillas en `RG/Guias/05-…/` y el despacho, en `BR/…/Plantillas/`. Escribí en `Plantillas/`; el texto cita la ruta de `RG/`.
- El mermaid de la apertura no figura en `PL` §4.
- La parte 7 de T-N8.2.2 comenta la plantilla en corto y remite al archivo (§5.2, parte 7).

**V-NOV.** Marcó: `SK-n` sin explicar (se definió en «Qué hay que saber antes»); `/speckit.x` y `/speckit-x` (una línea en T-N8.2.1); *Given/When/Then* y `FR-###` (términos de apoyo en T-N8.2.2); «¿por qué la lista de control bajó?» (bloque 2 de T-N8.2.3). Quedó resuelto en el texto.

**Decisiones técnicas (se avisan).**
1. **Plantilla-Spec (d. 9):** el bloque copia `templates/spec-template.md` byte a byte (`diff` vacío). Al pie, la licencia MIT entera, también cotejada con `diff`, como pide la licencia.
2. **VIS:** sumé la fila de `github/spec-kit`, pública (carta 019 §1.5).
3. **Superposición:** `Cadena-1` dice que SK-2 «inventó 4 reglas» contra `Caso-De-Estudio.md`. El caso no trae la superposición (`grep -i superpon`: 0). El texto dice: tres contradicen al caso y la cuarta agrega una regla que el caso no tiene.
4. **Ancla:** `TR5` cita `agentic-sdd.md:55`; lo citado está en la línea 53.
5. **Identificadoras:** las de T-N8.2.1 y T-N8.2.3 son las de `ART` («asistente» → «agente»); la de T-N8.2.2, la de `RN8`. Los bloques 2 y 3 son conceptos del tema, con pregunta propia.
6. **EJ-N8.7:** pegué entero `respuestas-clarify.md` (regla 1 de la carta 026: la salida depende de él) y, en una línea, la instrucción que lo envolvía. La orden para ver los cambios es `git diff --stat`, la de `SALIDA.md`; `README.md` usa `diff -u`.
7. **Lo que no entró al texto** (regla 8): `--ignore-agent-tools`, los tiempos de reloj y el commit de trabajo. Están en `SALIDA.md`.
8. **«Puntos a revisar» de SK-1**, como tarea de la persona: el panel solo referencia `Contracts`, licencias y registro de avance. El comentario de borrador quedó dentro de `constitution.md` de EJ-N8.5,; el texto lo muestra como antipatrón.

**SIN VERIFICAR en el texto:** cómo carga cada agente la constitución (`TR5` §9.1.5); si la constitución alcanza para las tareas de prueba (§9.1.2, EJ-N8.9).

**No leí** `DET` ni `N`: la fila no nombra secciones y `DET` §3.2 está desactualizado (`ART`).

**Para la cohesión.** Los enlaces a `t-n8-0-3` y `t-n8-0-5` esperan U-N8.0. Las dudas de 400 o 422 que dejó clarify son de la presidencia, antes del tramo 2 (`Cadena-1`).
