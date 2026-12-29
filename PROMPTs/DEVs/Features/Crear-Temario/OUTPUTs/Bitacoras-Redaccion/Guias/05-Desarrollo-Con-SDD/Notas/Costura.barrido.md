Método: barrido de la pieza, sin cómputo (carta 039 §3; despacho 1328) · 2026-12-09T21:3x-03:00 · guía 5, U-N8.0 a U-N8.4

# Costura · barrido de la guía 5

**Veredicto: OBSERVADA.** Las remisiones están bien, los `traces` coinciden y ninguna sección pasa de 30.000. Lo único observado es que el frontmatter quedó viejo en una frase: EJ-N8.4 ya tiene su `SALIDA.md`. Los dos grupos dieron CONFORME.

## 1. Remisiones por id

- Hay 29 anclas y ninguna está repetida: 5 `u-n8-*`, 23 `t-n8-*` y `g5-pruebas`.
- Hay 411 enlaces `](#…)` y ninguno está roto. Los 316 internos apuntan a anclas de la pieza. Los 95 que van a otro documento existen en las guías 1, 2, 3 y 4, en el Entorno o en el marco (`mr-*` y `cde-*` en `01-Marco-De-Referencia/`). Todos llevan `<!-- etapa 6 -->` en su línea.
- Todos los `U-N…` y `T-N…` en prosa son los mismos ids enlazados. Todos los `EJ-N…` existen en `RG/`, salvo dos:
  - EJ-N8.16 es externo (Spec Kit `v1.4.9`, con URL);
  - EJ-N8.10 está A CONSTRUIR: `RG/Integracion/ID-2-…/Comparacion.md` no existe todavía. Es de otra fase y no es una marca vieja (lo confirma la revisión de G5-a).

## 2. Frontmatter (`00-Frontmatter.md`)

- El archivo existe (1153). `traces` coincide con lo escrito: 5 U, 23 T en el orden de los capítulos, y EJ-N8.4 a EJ-N8.10, EJ-N8.12, EJ-N8.16, EJ-N8.17 y EJ-N8.18, que son exactamente los EJ-N8 que se nombran.
- **Desactualizado (para la presidencia o el armador, no lo toqué):** `confidence` dice «EJ-N8.4 tiene pendiente su SALIDA.md (el listado consta sólo en las notas)». G5-a la creó en `RG/Ejemplos/05-SDD/EJ-N8.4-Documentacion-Desde-El-Codigo/`. Hay que quitar esa frase.
- Los SIN VERIFICAR de `confidence` siguen en el texto. El texto suma otros que `confidence` no nombra (U-N8.2 L52 y L393, U-N8.4 L387 y L668), y eso no contradice nada.

## 3. Alarma de largo (carta 026, línea 13)

Medí con caracteres, de `<a id>` a `<a id>`.
- **Más de 30.000: ninguna.** La mayor es T-N8.1.1, con 25.123. T-N8.4.1 tiene 20.296 sin el bloque G5-Pruebas, que suma 16.802 aparte.
- Por debajo de 11.000: T-N8.0.1 (9.958) y T-N8.0.6 (9.065). Es un dato para la cohesión, no una alarma.

## 4. Para la cohesión (1163)

**Costuras entre capítulos (paráfrasis o remisión):**
- U-N8.3 L464 dice «se comprueba en T-N8.4.4, y hasta entonces queda SIN VERIFICAR». U-N8.4 L743 ya lo comprobó: converge no devolvió CO1 (G5-b dejó lo mismo en EJ-N8.8 `SALIDA.md`). Propuesta: que L464 remita al resultado.
- «Las pruebas se piden en la spec, o pidiendo TDD» (`tasks.md:148`) aparece en U-N8.1 y en U-N8.2 (U-N8.2 revisión, hallazgo 6). Hay que mirar que no se repita la explicación.
- U-N8.2: «Lo trata U-N8.4» (la enmienda).
- La ruta de las plantillas: el texto dice `Guias/05-Desarrollo-Con-SDD/Plantilla-*.md` (U-N8.2 L368, U-N8.3 L199 y L352), y en `BR` están en `Plantillas/`. Al copiarlas, la ruta tiene que quedar igual a la del texto.

**Erratas a la 2.1.3 (`ART`/`TR5`/`RN8`), como propuesta:**
- el título de U-N8.1, «El ciclo de Spec Kit» (decisión 3 de `Pendientes-Presidencia-G5`);
- la pregunta de T-N8.2.1 (es de `ART`): «sin que se las repitan» la responde `CLAUDE.md`, y la de SK-1 de `TR5` §6 discrimina mejor;
- con las corridas SK-4 a SK-6 pendientes, la presidencia ajusta `TR5` §9.1.2.

**Propuestas de G4 (lectura crítica, PP-2):**
- T-N8.0.1: la pregunta la fija `RN8` L57 (U-N8.0 aplicación, fila 11);
- T-N8.1.1, T-N8.1.3 y T-N8.1.2: vecinos «historia de B» y «SDLC» (U-N8.1 revisión, hallazgo 6, aplicado en parte);
- T-N8.2.2: hay que sumar un «qué no es»; T-N8.2.3 tiene el vecino «marcas de specify» (U-N8.2 revisión, hallazgo 8);
- T-N8.3.4: «Qué no es: clarify» (U-N8.3 revisión, hallazgo 7);
- T-N8.4.4 y T-N8.4.3: «Converged» no es terminado, y L701 (U-N8.4 aplicación, fila 6).

**Apertura de la guía 5** (`TR5` §2), la fila BMAD de `VIS` y el aviso de la guía 4: siguen en «Para la 1163» de `Pendientes-Presidencia-G5.md`.

## 5. Lo que pide una corrida y no se hizo

Va a `Cohesion/Corridas-Pendientes.md`, en la sección de la guía 5:
- SK-4 a SK-6 sobre el pedido suelto: pide un modelo;
- clarify sin la instrucción sobre supuestos (opcional): pide un modelo;
- el render de los 8 mermaid: lo toma la 1165.

Siguen SIN VERIFICAR por decisión, sin pedido de corrida: la causa del 139, la de las 35 en rojo y la versión de Python de la matriz. El «Dónde» de EJ-N8.12 todavía no tiene la revisión de `RG/`, que sale del commit de cierre.

No hay «pendiente de corrida» en las notas `*.aplicacion.md` que la lista no recoja.
