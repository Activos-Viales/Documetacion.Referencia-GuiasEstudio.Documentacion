# Veredicto del jurado sobre el temario (WF3)

## Índice
1. [Cabecera](#1-cabecera)
2. [Voto por pregunta Q1–Q7](#2-voto-por-pregunta-q1q7)
3. [Restricciones duras](#3-restricciones-duras)
4. [Rechazos y parciales de la aplicación final](#4-rechazos-y-parciales-de-la-aplicación-final)
5. [Veredicto global](#5-veredicto-global)

## 1. Cabecera

| Campo | Valor |
| --- | --- |
| Carta | `evidencia/019-carta-jurado-veredicto.md` |
| Objeto | `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` 1.1, 984 líneas (`ART:Ln`) |
| Insumos | `001` entero; `002` §1–§5; `CC`, `RF` y `AF` (los tres de `CT/OUTPUTs/Bitacoras/Integracion/`) enteros; `ART` §0, §4.3–§4.6, §5 por fila, §6–§12 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice y §3.3 (L282-L295) de `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`; `Rule-Escalas-De-Juicio.md` §3.3 |

`CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. Siglas de fuentes: las de `ART` §0. Comandos del 2026-12-06: `ls`, `grep`, `sed`, `wc`, `git status`; para filtrar columnas usé además `awk` y `cut`, que sólo leen.

```mermaid
flowchart LR
  Q[Q1–Q7 · 002 §3] --> V{Voto}
  ART[ART 1.1] --> V
  CC[CC · RF · AF] --> V
  V --> D[Deuda D1–D7] --> G[APROBADO CON DEUDA]
```

## 2. Voto por pregunta Q1–Q7

| Q | Voto | Sección | Motivo y ancla |
| --- | --- | --- | --- |
| Q1 | RESPONDIDA | §4.1–§4.3; §9 (`ART:L889`) | 60 unidades en los tres focos y sus derivados [E1: `grep -cE '^\| U-N'` = 67, de las que 7 son filas de la tabla de comprobación de §4.3]. La tabla «prerrequisito → tramo» (`ART:L298-L311`) resuelve las 10 filas de H-INT.1, y `ART:L283` pone la marca «corte T-22» [E2] |
| Q2 | PARCIAL | §5; §9 (`ART:L891`) | Los 191 temas tienen «qué es» y nivel, pero 57 no dicen «qué no es», la condición 2 de §3.1 (`ART:L401`) [E2]. H-1 y H-2 son fichas A CONSTRUIR (`ART:L635`, `L723`). Por `002` §4, un tema sin contenido delimitado es P1 [E4]. Va declarado para la segunda instancia, con G1 como compuerta |
| Q3 | RESPONDIDA | §3.1–§3.3; §9 (`ART:L893`) | Didáctica, B y C sobre la misma arquitectura (`ART:L173-L175`) y producción con G1–G5, más V-OPS y V-ACA [E1: `grep -c 'V-OPS'` = 3] |
| Q4 | RESPONDIDA | §6; §9 (`ART:L895`) | Hay 126 ejemplos: 64 existentes (60 locales y 4 sin ruta local) y 62 A CONSTRUIR (`ART:L802`). Las rutas corregidas existen [E1: `ls` de `JWT/src/RestApiJwt.Auth`, `Tus-Service/Demos/Dockerfile` y `Home.razor`: OK] |
| Q5 | PARCIAL | §5; §9 (`ART:L897`) | 168 temas con pregunta propia y 23 con la marca [E1: 23 filas `^\| T-N` con «sin pregunta propia»; las 2 filas restantes sin «¿» son de la tabla de §4.3, L305-L306]. Entre los 23 está T-N1.2.2, el foco A (`ART:L431`). La pregunta de la prueba de arquitectura, esencial por K-I.2, está A CONSTRUIR (`ART:L703`) [E2] |
| Q6 | PARCIAL | §7; §9 (`ART:L899`) | El árbol, los incrementos y las PdC están. Pero I1 (36 h) incluye U-N3.3 (`ART:L839`), que pide U-N3.1 (`ART:L503`), y U-N3.1 recién entra en I2, a las 39 h (`ART:L840`) [E2]. Además, §4.3 la pone en T6–T7. `ART:L849` declara la diferencia y se la deja al jurado, pero esta carta no le da al jurado esa decisión. Es una lectura divergente entre autores: P1 (`002` §4) [E4] |
| Q7 | PARCIAL | §8; §9 (`ART:L901`) | Hay plan, orden y compuertas (`ART:L855-L885`), y los umbrales de G4 se miden en el piloto. Pero §8, paso 2, asigna la elección del tema piloto «al jurado (carta `evidencia/019`)», y la carta no lo manda [E1: `grep -c piloto` en `019` = 0]. El paso queda sin quien lo decida |

## 3. Restricciones duras

**Ninguna queda violada: sin P0.**

| Restricción (`002` §5) | Comprobación |
| --- | --- |
| 1. No inventar | Abrí las anclas de las correcciones de `AF`. `ARQ:L2722-L2724` dicen «RPL-1.5 o comercial» y «No disponible para agencias de gobierno», como `ART:L450`. `PC:L221` limita «Sin excepciones» a «lenguaje, marco de trabajo y librería de mapa». `PM:L13-L14` dicen T-22 y T-24. `PC:L345` y `PA:L392` contienen el manual y la guía [E1: `sed -n`]. Ya no queda «136 h (`PC:L179`)» [E1: `grep -c` = 0]. Lo no verificado lleva su marca: RPL-1.5 y P-12 quedan SIN VERIFICAR |
| 2. Archivos del PO | `git status`: el tool-prompt e `INPUTs/` están sin seguimiento. `ls` da fechas iguales o anteriores a 12:01 del 2026-12-06, antes de la copia de las 12:07 (`001`, L2) [E1] |
| 3. Fuentes | Ninguna salida de la fase escribe en `LAB/`, el Plan ni la `IA.Knowledge.Base`. `AF` §3 sólo edita `ART` [E2] |
| 4. Sin cómputo | Nada se compiló ni se ejecutó. `AF` §5 y `RF` §2 declaran que usaron herramientas extra de sólo lectura [E2] |

Los tres focos se mantienen en §5.1–§5.4 (`ART:L405-L619`).

## 4. Rechazos y parciales de la aplicación final

| Hallazgo | Decisión de `AF` | Voto | Por qué |
| --- | --- | --- | --- |
| H-INT.2 | En parte | Fundado | Aplica la «solución más chica» de `RF`: el criterio de `ARQ:L2424` con las dos variantes (`ART:L449`; §4.4, K-I.1) |
| H-INT.5 | En parte | Fundado | Hay tema (T-N5.7.3) y T-N1.6.2 está corregido. Inventar la pregunta o el ejemplo violaría la regla 1 de la carta. La pregunta y el ejemplo en .NET 10 pasan a deuda (D3) |
| H-INT.12 | Pregunta | Fundado | Un C sólo funda una pregunta (`Rule-Escalas` §3.3). Va como PP-1 |
| H-02 | A PRODUCIR | Fundado | `002` §1, «Agregados», dice que no son condición. La carta `evidencia/020` existe [E1: `ls`] |
| H-04 | En parte | Fundado | Copió las 8 negaciones que traían los núcleos. Las 57 restantes no tienen fuente en esta corrida (D2) |
| H-06 | En parte; frontmatter rechazado | Fundado | §3.1 pide el frontmatter a los temas (`ART:L152`, `L872`). Glosario, listas, README y mapa por contexto quedan A PRODUCIR (D5) |
| H-10 | En parte | Fundado | Es P3 y la falta queda declarada en §5 |
| H-11 | En parte: elige el jurado | **No fundado en la asignación** | La carta `019` no le da esa elección al jurado (§2, Q7). Mover la decisión a otro agente no la resuelve (D1) |
| Para el jurado: U-N3.3 en I1 o en T6–T7 | No elige | **No fundado** | La carta no le pide esa decisión al jurado, y `002` §4 trata las lecturas divergentes como P1 (§2, Q6; D1) |

## 5. Veredicto global

**APROBADO CON DEUDA.** Las siete preguntas tienen respuesta separada, no hay P0 y los P1 de `CC` y `RF` fueron aplicados (§4.3 y fichas H-1 y H-2). La deuda es esta:

- **D1 · Presidencia, antes del cierre:**
  - elegir el tema piloto de §8, paso 2;
  - decidir dónde va U-N3.3: en I1, sumando U-N3.1 a I1, o fuera de I1, alineado con §4.3.

  Las dos son P1 (§2, Q6 y Q7).
- **D2 · Segunda instancia, G1:** los 57 temas sin «qué no es» (`ART:L401`).
- **D3 · Segunda instancia:**
  - preguntas propias para los 23 temas marcados, empezando por T-N1.2.2;
  - la pregunta y el ejemplo .NET 10 de la prueba de arquitectura (T-N5.7.3).
- **D4 · Segunda instancia:** las fichas H-1 y H-2, A CONSTRUIR en I5.
- **D5 · A PRODUCIR:**
  - los 10 documentos por tema (carta `020`);
  - glosario, listas de verificación, README y mapa por contexto y artefacto (`ART` §8).
- **D6 · Presidencia:** P-6, sobre `ESQ` (`ART` §4.6).
- **D7 · Quien pidió:** L-1 a L-5 (`ART` §10). N8 sigue «sin fuente» hasta que responda L-1.

Sigue: resolución y cierre · presidencia
