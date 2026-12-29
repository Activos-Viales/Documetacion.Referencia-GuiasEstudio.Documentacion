Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T10:4x-03:00
Quién: presidencia de la mesa

# Carta — la investigación del SDD con evidencia (fase 1250) y el ajuste de la guía 5 (fase 1251)

**Qué es.** El plan que aprobó quien pidió («aprobado», 9/12, por Mi-Claudia): `BR/Guias/05-Desarrollo-Con-SDD/Notas/Investigacion-SDD/Plan.md`, que leés entero. **Lo que dice el plan rige; esta carta lo pone en roles.** `IS` = esa carpeta.

**Lo que ya decidió quien pidió:**
- **El estándar de referencia es Spec Kit, porque lo creó y lo mantiene GitHub.** Kiro y BMAD quedan como contraste, no como referencia.
- **Sólo GitHub:** PR, Issues, Projects y la documentación oficial. Nada de GitLab.
- **La regla de la evidencia, también para las ausencias** (carta 019 §6): cada búsqueda queda registrada, y las páginas se leen enteras.

**Insumos:**
- `NR` = `BR/Guias/05-…/Notas/Rediseno/`, que trae `SpecKit.investigacion.md`, `Equipo.investigacion.md` y `Guia-Equipo.semilla.md`, con las fuentes de Mi-Claudia en su §7. **Son un punto de partida a verificar, no fuentes ya leídas.**
- El clon de Spec Kit en la etiqueta `v1.4.9`: hacelo en tu scratchpad si no hay uno (`git clone --depth 1 --branch v1.4.9 https://github.com/github/spec-kit`).
- El MCP de Chrome no conecta en esta sesión: se lee con el lector web.

## 1. Fase 1250 · la investigación

**Cada investigador:**
- trabaja desde dos ángulos por lo menos;
- registra cada búsqueda en `IS/Busquedas.md` (consulta, buscador, fecha, qué miró y qué abrió), **sumando sólo sus filas, con su prefijo**, sin borrar las de otros;
- suma sus fuentes a `IS/Fuentes.md` con el tipo y el peso del plan §2;
- escribe su nota, de 8.000 caracteres como máximo, con citas literales, URL y fecha, separando lo que dicen las fuentes de la inferencia.

**Los cuatro investigadores:**
1. **Inv-1, el estándar y las críticas.**
   - Documenta la decisión: el anuncio de GitHub, el repositorio y su historia, la licencia y la documentación de Spec Kit.
   - Cómo lo nombran Böckeler, Thoughtworks e InfoQ.
   - Las críticas publicadas: cascada, costo de revisión, specs que envejecen.
   - Kiro, BMAD y Tessl, sólo como contraste.

   Escribe `IS/Inv-1.md`.
2. **Inv-2, el equipo: coordinar y relevar** (preguntas 2a y 2b).
   - Cómo un equipo reparte y sigue el trabajo con specs.
   - Cómo se relevan los requerimientos antes de la spec.
   - Experiencias de empresas con sus datos: Microsoft, Asana, AWS con Kiro y las que encuentres.
   - La bibliografía académica (arXiv, ACM, IEEE).

   Escribe `IS/Inv-2.md`.
3. **Inv-3, el requerimiento nuevo y la hipótesis** (preguntas 2c y 4).
   - Cómo entra un requerimiento nuevo (spec nueva, spec modificada, evolución).
   - La hipótesis de quien pidió: una spec, un issue, un desarrollador con su agente. Busca a favor y en contra, y las herramientas para hacerlo: las extensiones de Spec Kit para Issues, la asignación de issues de GitHub a una persona o al agente de código, y el reparto de specs en Kiro como contraste.

   Escribe `IS/Inv-3.md`.
4. **Inv-4, GitHub: el PR y los issues** (pregunta 3), sólo con la documentación oficial de GitHub y sus guías.
   - El PR: tamaño, plantilla, vínculo con issues («closes #n»), revisiones, reglas de rama y rulesets, CODEOWNERS y criterios para aprobar.
   - Los issues: formularios y plantillas, etiquetas, sub-issues, tipos.
   - Projects: tableros, campos, iteraciones y automatizaciones.
   - La asignación, a una persona o al agente.
   - Para el tamaño del PR y la revisión de código, un estudio o guía reconocida, con su peso.

   Escribe `IS/Inv-4.md`.

**Después de los cuatro:**
5. **Refutador.** Busca contraevidencia para las conclusiones de las cuatro notas y **revisa cada ausencia con búsquedas propias**, registradas. Marca lo que cae y lo que se sostiene. Escribe `IS/Refutacion.md`, de 5.000 caracteres como máximo.
6. **Síntesis.** Responde las cinco preguntas del plan con lo que sobrevivió. Escribe `IS/Sintesis.md`, de 9.000 caracteres como máximo, con:
   - qué cambia en la guía 5 (`TR5` 2.1 y LG-05E 1.2), en una lista lista para aplicar;
   - la semilla nueva de la guía de equipo (la 1239), con su estructura tentativa de capítulos;
   - las filas para la errata 2.1.3.

## 2. Fase 1251 · el ajuste de la guía 5

1. **Ajustador.** Aplica a `TR5` (que pasa a 2.2) la lista de `IS/Sintesis.md`. **Además, siempre, en la LG-05E** (que pasa a 1.3): suma al árbol los siete archivos que `specify init` deja en `.specify/` y que faltan (`NR/Verificacion-3.md`: `integration.json`, `integrations/claude.manifest.json`, `integrations/speckit.manifest.json`, `.gitignore`, `memory/.constitution-template.json`, `scripts/bash/markdown_sections.py` y `workflows/workflow-registry.json`), agrupados si no entran, para que «de punta a punta» sea cierto. El clon de v1.4.9 está en el scratchpad de la sesión (`LG05E_SPECKIT`). Como mínimo, la línea de qué entiende la guía por «estándar», con su fuente oficial. Si la lista lo pide, también la LG-05E (que pasa a 1.3), con su generador y su verificador. Escribe `NR/Ajuste-2-2.md`, de 3.000 caracteres como máximo.
   **El título «SDD estándar de la industria» no se toca:** lo eligió quien pidió y está en pregunta (P-9, vence 14:30; `IS/Sintesis.md` §5). Se suma la línea que define «estándar» (la referencia que elegimos: Spec Kit, abierto, que creó y mantiene GitHub; no es una norma) donde dice la lista. Si llega la respuesta, la aplica la presidencia.
2. **Verificador.** Comprueba que cada punto de la lista quedó, que las citas nuevas existen en `IS/Fuentes.md` y que no quedó ninguna ausencia sin su evidencia. Escribe `NR/Verificacion-4.md`, de 2.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

Cada rol termina con un texto de 3 líneas como máximo.
