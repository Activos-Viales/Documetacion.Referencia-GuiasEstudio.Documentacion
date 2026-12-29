Método: barrido, sin cómputo (carta 039 §3; despacho 1328), fase 1328 · 6 capítulos, 427.005 caracteres · 2026-12-09 21:1x

# Costura · barrido de la guía 4

**Veredicto: OBSERVADA.** Las remisiones y los `traces` están bien. Las observaciones son tres: falta el frontmatter, que es así por decisión; hay tres secciones de más de 30.000, y quedan corridas que piden modelo o red. No edité ningún capítulo.

## 1. Remisiones por id

Usé un script que excluye los bloques de código (``` y ~~~) y los comentarios.
- **Anclas.** Hay 23 `<a id>` (6 `## U-` y 17 `### T-`), ninguna repetida. Cada encabezado tiene la suya.
- **Enlaces `](#…)`.** Hay 408 y ninguno está roto. De ellos, 62 van a otras guías o al marco: todos existen (en `02`, `05`, `06`, en la guía 1 o en `MR`) y todos llevan `<!-- etapa 6 -->`.
- **Ids en prosa.** Los 57 `U-`, `T-` y `EJ-` existen en la pieza, en `ART` o en `RG/Ejemplos/`.
- **El ancla `#t-n11-4-3`** (H7 de la 1220) ya está en U-N11.1, porque U-N11.4 cerró.
- **Marcas de otra fase.** Fuera de `<!-- etapa 6 -->` no quedan «pendiente de corrida», «revisión pendiente», `<rev>`, «presidencia» ni números de fase. Los «A CONSTRUIR» que quedan son marcas de estado válidas: U-N11.3 L22, que explica la sigla, y EJ-N11.14 en U-N11.5.
- **Los grupos.** G4-a y G4-b quedaron CONFORME. Todo lo de «Para la 1328» quedó hecho, salvo dos opcionales: H4 de U-N11.4 y H8 de U-N11.5 (§4).

## 2. Frontmatter (`PL` §3)

**No existe `00-Frontmatter.md`.** Es por decisión: según la carta 037, decisión 5, la guía 4 cerró sin él y lo arma el armador desde `TR` §7.
- Comparé los `traces` del borrador de `TR` §7 con lo escrito: coinciden exactamente. Son 6 U, 17 T y los mismos EJ (EJ-N11.1, .2 y de .8 a .16; EJ-N12.8, .11, .12, .13 y .14).
- Para `sdk_validado`, el borrador trae «<SDK de global.json>». Lo corrido en la 1328 usó `sdk:10.0.403`, `python:3.13.18-slim` y `node:26.14.0-slim`; esta última es la fija de la guía (P-NODE.1), aunque no está en la lista de la carta 039.

## 3. Alarma de largo (carta 026, línea 13)

Medí con caracteres desde cada `###` hasta el siguiente `##` o `###` fuera del código.
- **Más de 30.000:**
  - T-N11.4.3: 46.110;
  - T-N11.3.1: 32.669 (tenía 32.378 y G4-a le sumó 291);
  - T-N11.4.1: 31.639.

  Según la 1220, no se parten: se busca paráfrasis y lo que pueda remitir a `RG/`.
- **Entre 26.000 y 30.000:** T-N11.5.3 (28.841) y T-N11.4.2 (27.925).
- **El resto:** de 15.655 (T-N11.3.3) a 25.714 (T-N11.5.1).

## 4. Lo que pide una corrida y no se hizo

Las filas están en `Guias/Cohesion/Corridas-Pendientes.md`, en la sección «04-Agentes». Son:
- los dos opcionales de la lista;
- el `|` y el `>` del README de EJ-N11.8;
- `skills-ref`;
- las verificaciones que piden un modelo o una sesión de agente.

## 5. A la cohesión (1163)

- **Paráfrasis entre capítulos** (tejas de 12 palabras):
  - el «orden de las seis preguntas» de los marcos: U-N11.4 L102 ← U-N11.5 L20, que es el solapamiento mayor;
  - la definición de *hook*: U-N11.6 L383 ← U-N11.3 L714;
  - el «Para quién» y los escenarios: U-N11.6 L10 ← U-N11.4 L10; U-N11.1 L12, U-N11.4 L12 y U-N11.6 L12;
  - menores: U-N11.1 L227 ↔ U-N11.6 L367; U-N11.2 L223 ↔ U-N11.4 L123; U-N11.4 L129 ↔ U-N11.5 L60; U-N11.5 L513 ↔ U-N11.6 L350.
- **Ya derivado** (Pendientes-G4, «Para la 1163»):
  - de U-N11.1: el puente sobre `T-12` (H2), el «Dónde» indirecto (H7) y la pregunta guía de la parte 5 (H8);
  - el nombre único de BMAD (H11 de U-N11.6): hoy es «BMad Method» en `RG/` y «BMAD Method» en los capítulos;
  - H12 de U-N11.2: la respuesta escrita en «¿Cuándo no aplica?».
- **Observado y no aplicado:** en T-N11.3.2, parte 7, falta «unless you set **Project instructions** to `claude-md-and-agents-md`» (`U-N11.3.aplicacion.md` L25).
- **Lo que suma texto:** el pedido de U-N11.5 para que T-N11.3.1 diga que «la CLI `skills add --list` la encuentra» (nota de G4-b).
- **Erratas a la 2.1.3:**
  - `MR` L61: «todo ejemplo corre también sin modelo». Los tres de U-N11.4 no lo hacen (H6 de U-N11.4).
  - `ART`, fila U-N11.4, «Metodología»: admite la clave de OpenAI, frente a los tres proveedores de `PLAN` §5.5 (`TR` §9).
- **Propuestas de G4, sin aplicar (PP-2):**
  - U-N11.1: la pregunta del programa no identifica (H2);
  - U-N11.2: H1 y H4 dan señales contrarias sobre el escalón;
  - U-N11.3: la primera pregunta de T-N11.3.1 admite «`CLAUDE.md`», y la de T-N11.3.3 mide la elección, no la identificación;
  - U-N11.4: que «Qué deja» pida la columna «Qué lo muestra en la corrida», con líneas de una corrida propia;
  - U-N11.5: las dos preguntas de H6;
  - U-N11.6: H3 es el único punto que confunde.
- **`RG/`, para el cierre:** `Ejemplos/README.md` no indexa `08-Lab-Documentos/`.
