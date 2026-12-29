# Despacho de la fase 1350 (anexo de la carta 019) — G8-b, los capítulos de la guía 8, «SDD en equipo»

Presidencia, 9/12 13:5x. Rigen la carta 038 entera, con sus decisiones y la de quien pidió de las 13:50, y la carta 019 (§1, §2.2 a §2.5, §5, §6, §7 y **§8: todo contenedor con turno, también la sonda**). Donde choquen con la carta 019, manda la 038.

## 1. La pieza, el trazado y el orden

- **Pieza:** guía 8, núcleo N14. `GE` = `BR/Guias/08-SDD-En-Equipo/`.
- **TR:** `GE/Trazado.md`, **versión 1.4, aprobada por quien pidió** (9/12 13:50). Rigen su §3 (capítulos, temas y ejemplos), §5 (plantillas), §7 (documento y frontmatter), §8 (orden) y §9 (lo pendiente).
- **Capítulos:** U-N14.1 a U-N14.7, en `GE/U-N14.k.md`. Las notas van en `GE/Notas/` y las plantillas en `GE/Plantillas/`.
- **Orden** (`TR` §8; lo hace cumplir el workflow):
  - tanda 1, en paralelo: U-N14.1, U-N14.2 y U-N14.3;
  - tanda 2: U-N14.4 y U-N14.5, con la tanda 1 escrita;
  - tanda 3: U-N14.6, con U-N14.5 escrita;
  - tanda 4: U-N14.7, con las otras seis aplicadas.
- **Lo escrito que se usa** (`ls` al lanzar; si falta, BLOQUEO): las guías 3 (1151) y 5 (1153) en `BR/Guias/`; el repo de EJ-N8.5 con su `SALIDA.md` en `RG/Ejemplos/05-SDD/`; `IS` (`BR/Guias/05-…/Notas/Investigacion-SDD/`), con `Fuentes.md` y `Busquedas.md`, que suman las filas `GE-`. U-N6.6 se remite por id.

## 2. Los ejemplos y quién los construye (`TR` §3), en `RG/Ejemplos/08-SDD-En-Equipo/`

- **Un solo ejecutor para las tres corridas locales** (`TR` §8), al abrir la fase:
  - EJ-N14.1 (AC): la cuenta sobre el clon de Spec Kit `v1.4.9`, con todos los términos;
  - EJ-N14.4 (AC): `assess` sobre una idea dudosa del caso, en una copia del repo de EJ-N8.5. La sesión la corre el agente como en el despacho de la 1153, decisión 13, con la compuerta R2: `claude -p --setting-sources project,local --strict-mcp-config`, la consigna escrita antes y la sesión copiada, no redactada. `SALIDA.md` dice qué etapas corrió y con qué acceso a la web;
  - EJ-N14.6 (b) (AC): dos clones de un remoto local (`git init --bare`), sin `push` entre ellos, cada uno con su spec, y la repetición con `branch_numbering: timestamp`.

  Spec Kit corre en `python:3.13.18-slim` con turno (git dentro, como en la 1153, decisión 4). El repo de trabajo va en `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/sdd-1350/` y se borra al terminar. Ninguna orden corre con `RG/` como raíz git. Escribe `GE/Notas/Corridas-Locales.ejecucion.md`, de 3.000 caracteres como máximo.
- **Los de texto los escribe la mesa de su capítulo:** EJ-N14.3 (U-N14.3), EJ-N14.5 (U-N14.4) y EJ-N14.6 (a) (U-N14.5).
- **EJ-N14.2 (Ext):** se cita con URL y etiqueta. Nadie lo construye.
- **EJ-N14.7 (AC):** queda «se captura con la publicación» (1165), como EJ-N6.3 (carta 038, decisión 3). Nada se corre contra GitHub ni se usa una credencial.
- **Las cuatro plantillas de `TR` §5** las escribe la mesa del capítulo donde se presentan, en `GE/Plantillas/`. Las claves del JSON del ruleset salen de una página oficial de GitHub que se abre y se registra en `IS` con `GE-`; si no aparecen, van SIN VERIFICAR.

## 3. Imágenes y cómputo

- **Imágenes:** sólo `python:3.13.18-slim`, para Spec Kit. No se trae ninguna otra; si hace falta, BLOQUEO.
- **Cómputo:** todo contenedor con `Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d liviano 1 1 <h> "1350 <ejemplo>" -- …` (perfil liviano), con los nombres `guias-g8-…`. Nunca un contenedor ajeno.
- **Al terminar no queda nada encendido.** El ejecutor corre `docker ps --filter name=guias-`, frena lo suyo y borra el repo de trabajo; su nota lo dice en una línea.

## 4. Reglas de texto

- **La regla del largo:** las 13 líneas de la carta 026 §3, enteras.
- **La evidencia** (carta 038 §2): cada afirmación con su clave de `IS`. Las ausencias, con su búsqueda. Lo inferido, rotulado «Inf.», y la convención de la guía, «convención de la guía».
- **Sólo GitHub.** La hipótesis de quien pidió va como convención, nunca como prescripción.
- **En `RG/` no va nada de la bitácora.** Ningún secreto, host ni repositorio privado.
- **GitHub según el plan que tenga la cuenta** (quien pidió, 13:50): T-N14.6.4 enseña `CODEOWNERS` y el ruleset y dice qué se hace cumplir en un repositorio privado gratuito, en uno de pago y en uno educativo, cada caso con su página. La lámina EQ-8 lo dice igual.

## 5. Decisiones de quien pidió que tocan la pieza

- **P-10 aprobada** (13:50), con la convención de issues y los cinco temas complementarios.
- **P-4, rama (a):** no hay claves. La guía 8 no las usa.
- **P-9 (el título de la guía 5, vence a las 14:30):** si cambia «estándar», la apertura de la guía 8 dice lo mismo que la guía 5. Lo asienta la presidencia antes de lanzar.

## 6. La revisión y el cierre

- **Por capítulo:** la mesa de revisión y el aplicador de la carta 019 §2.4 y §2.5, con G4 como lectura crítica (PP-2).
- **Al final:**
  - el redactor de `GE/00-Frontmatter.md` (`TR` §7: es la única fase de escritura de la pieza);
  - el verificador de la guía de la carta 038 §3.3.2, que escribe `GE/Notas/Verificacion.md`.

## 7. Cotejo con `TR` §3 y §8

Son 7 capítulos y 23 temas. Los 7 ejemplos:
- EJ-N14.1, EJ-N14.4 y EJ-N14.6 (b) los corre el ejecutor;
- EJ-N14.3, EJ-N14.5 y EJ-N14.6 (a) los escriben las mesas;
- EJ-N14.2 es externo;
- EJ-N14.7 se captura en la 1165.

Más las cuatro plantillas, el frontmatter y el verificador.

**Faltaba y se sumó:**
- un solo ejecutor para las corridas locales;
- el agente con la compuerta R2;
- el plan de GitHub según la cuenta;
- la verificación al final.
