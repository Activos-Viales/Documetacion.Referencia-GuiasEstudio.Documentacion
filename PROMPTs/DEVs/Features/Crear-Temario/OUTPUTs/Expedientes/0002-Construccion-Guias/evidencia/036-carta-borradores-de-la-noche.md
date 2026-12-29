Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T11:4x-03:00
Quién: presidencia de la mesa

# Carta — los borradores de la noche: la cohesión, la ID-2C y la guía de SDD en equipo (fase 1334)

**Qué es.** Tres borradores que la presidencia revisa y firma antes de lanzar cada fase. **Nadie lanza nada ni escribe en la base.** Rigen la carta 019 (con §6, las ausencias, y §7, el turno en cola), la 026 (el largo), la 030 (cómo se arma un despacho; sus modelos están en `EXP2/evidencia/019-despachos/`) y la regla de que en `RG/` no va nada de la bitácora.

## 1. La carta de la cohesión (fase 1163, hoy 20:10)

La lee un lector por guía y complemento, después un crítico, un aplicador, el `README`, el `CHANGELOG` y la verificación global, con el armado en `RG/` (el nombre de la fase en la base). **El borrador:** `EXP2/evidencia/borrador-037-carta-cohesion.md`, de 12.000 caracteres como máximo.

**Lo que tiene que traer:**
- **El armado de `RG/Guias/<guía>/`** según el árbol de `PLAN` §5.4: el documento de cada guía, que en la guía 1 son cuatro, uno por núcleo, con su frontmatter y el índice común (`PL` §2); la lámina con su fuente; las plantillas que hoy están en `BR/Guias/*/Plantillas/`, y `Images/`.
- **La errata 2.1.3 aplicada a `ART`** (`CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`): el temario pasa a la 2.1.3, con su control de cambios. Ahí entran el rediseño de la guía 5 (carta 028, `TR5` 2.2), T-N12.3.6 nueva y la guía de equipo como alcance nuevo.
- **Los pendientes que cada pieza manda a la cohesión:**
  - `BR/Guias/01-…/Notas/Pendientes-Presidencia-G1.md` (las secciones de la 1234, la 1236 y la mesa del largo: paráfrasis, marcas E/E\*/Er/AC/Ext en la apertura, secciones de más de 30.000);
  - los `Pendientes-Presidencia-*.md` de las demás piezas: lo que es de la cohesión y no de la 1328.
- **Las láminas aprobadas por quien pidió** (10:55), con los ajustes de la 1325, y la serie SDD (LG-05E como lámina de la guía 5; LG-05 como complementaria).
- **Los lectores, uno por guía y complemento.** Leen como el pasante: lo que no se entiende, lo que se repite entre guías, las remisiones por id que no existen y la paráfrasis entre capítulos.
- **La verificación global:** que no quede nada de la bitácora en `RG/`, ningún host ni repo privado, y ningún secreto; los enlaces y anclas; los hashes de las revisiones; el `README` y el `CHANGELOG`.
- **Lo que la cohesión no hace:** escribir capítulos nuevos, correr ejemplos (eso es de la 1328) o publicar (eso es de la 1165, con la revisión de quien pidió).

## 2. El despacho de la ID-2C (fase 1158, hoy 16:40)

**El borrador:** `EXP2/evidencia/019-despachos/borrador-1158.md`, de 9.000 caracteres como máximo, con la forma de la carta 030 §2.

**Lo que tiene que traer:**
- ID-2C es la porción C del caso hecha con SDD, frente a la B tradicional, con `Comparacion.md` y PdC-6 (`ART` §7, `NI`).
- **Va sobre la guía 5 rediseñada** (carta 028: el SDD estándar, Spec Kit 1.4.9, un desarrollador con su agente, por funcionalidad, sin el puente a Scrum; `TR5` 2.2 cuando lo deje la 1251). Lo que `ART` y `NI` decían de los «dos niveles» salió de la guía 5 y fue a la guía de equipo (1239): **ID-2C no lo usa.**
- **`B-Tradicional/` la construye esta fase** (revisión cruzada de la 1245).
- Las sesiones con un agente se corren con la compuerta del despacho de la 1153: la spec se escribe antes y el capítulo copia la sesión, no la redacta. El agente con suscripción es una herramienta del pasante, nunca el motor (AJ-4).
- Las imágenes, el cómputo y el turno, como en la carta 030 §2.

## 3. La carta de la guía de SDD en equipo (fase 1239, hoy 18:45)

**El borrador:** `EXP2/evidencia/borrador-038-carta-guia-sdd-en-equipo.md`, de 10.000 caracteres como máximo.

**Lo que tiene que traer:**
- Parte de `BR/Guias/05-…/Notas/Investigacion-SDD/Sintesis.md` (la 1250; si todavía no existe, se deja la sección marcada y se arma desde `Guia-Equipo.semilla.md`) y de la semilla.
- **Lo que pidió quien pidió:**
  - cómo coordina y gestiona tareas un equipo con SDD;
  - cómo releva requerimientos;
  - cómo entra uno nuevo;
  - cómo se arma un PR y cómo se gestionan los issues, **sólo con GitHub**;
  - su hipótesis: una spec, un issue, un desarrollador con su agente.
- **Las fases de la mesa:**
  1. un trazado de la guía nueva (con id propio en el temario: lo propone la mesa y va a la errata 2.1.3);
  2. sus capítulos, escritos con la regla del largo, la de evidencia y la de ausencias;
  3. su revisión;
  4. su lámina, en el molde de la serie SDD.
- **El lugar en el material:** después de la guía 5, que la nombra en una línea; con remisiones a las guías 3 (Scrum) y 4 (agentes).
- **Lo que no hace:** volver a meter el puente a Scrum en la guía 5.

## 4. Los roles

- **Tres redactores** (Fable), uno por pieza. Cada uno termina su texto final con 3 líneas como máximo.
- **Revisor cruzado.** Comprueba:
  - que los tres no se contradigan;
  - que respeten lo que decidió quien pidió hoy: el estándar es Spec Kit de GitHub, sólo GitHub para PR e issues, la guía 5 sin puente, las pizarras aprobadas;
  - que cada uno traiga lo que pide esta carta.

  Escribe `EXP2/evidencia/019-despachos/Revision-Borradores-Noche.md`, de 3.000 caracteres como máximo.
