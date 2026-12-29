| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N10 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera (L1-L16), §3.2 y §3.3 (L265-L295); `Rule-Escalas-De-Juicio` §3.3 y §3.4 (L105-L147) |
| Lo que cargué de ellas | Refutador último y a ciegas (§3.2); toda observación declara su clase de ancla y un `C` sólo funda una pregunta (§3.3 de Escalas); un hallazgo heredado entra como `C` (regla 4); la unidad de aplicación es el documento |

# Refutación de N10 — Método didáctico de preguntas, forma y producción

## Índice

1. [Alcance y lectura P0–P3](#1-alcance-y-lectura-p0p3)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Alcance y lectura P0–P3

Siglas: raíz `/vm_ext/workspaces/workspace-dev`; `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`; `PRF`, `CONV`, `REST`, `ARQ`, `S:`, `P:`, `R-x` y `tRC` como en N10:L12.

Objeto: N10 completo (331 líneas, 31.984 caracteres, `wc -m`). Niveles según `002` §4 (L105-L108): P0, restricción dura u objetivo imposible; P1, retrabajo o lecturas divergentes en la segunda instancia, o nivel inadecuado para noveles; P2, pérdida acotada; P3, claridad. Filas K asignadas: K11, K12, K13 y K18 (`00-Nucleos-Y-Cohesion.md:L305-L311`). No hallé P0.

## 2. Hallazgos

**H-N10.1 · P1 · E2 — El «caso único conducido» se pierde.** N10:L75 toma del mapa que «El mismo ejemplo atraviesa todos los pasos»; tRC t20 lo confirma (reclamos de punta a punta). Pero N10:L129 dice «El caso conducido de cada tema sale de los escenarios E1 a E7», y la plantilla pide «El caso conducido del tema» (L140). Cada autor puede elegir un escenario distinto por tema.
- Impacto: el lector pierde el hilo que el pedido señala como «el mejor ejemplo» (`001:L38`), y cada tema se lee por separado.
- Dirección: fijar un caso conducido común a toda la guía, anclado en la idea Relevamiento-Tramos-Viales-V1 (F8) y en la cadena E1 → E2, con los demás escenarios como variaciones. Si no, declarar con ancla por qué se abandona la propiedad.

**H-N10.2 · P1 · E2 — G4 queda sin respaldo.** N10:L259 dice que el riesgo de G4 («Preguntas triviales que repiten el término») se cubre con «La condición 2 de §3.2 (discrimina), que revisa G1». Pero G1 (L256) verifica secciones, frontmatter, IDs, índice y mermaid, no la discriminación. Además, la pregunta va «como título o primera línea» junto al concepto (L138), así que el revisor novel lee la respuesta al lado de la pregunta.
- Modelo malo que pasa G1 y G4: «¿Qué es un repositorio?» seguido de «Un repositorio es…».
- Impacto: F7 («deben servir para identificar el concepto», `002:L38`) queda sin compuerta efectiva.
- Dirección: poner las tres condiciones de §3.2 como criterio verificable de una compuerta, y hacer la prueba de G4 con el concepto oculto.

**H-N10.3 · P1 · E3 — El criterio de nivel deja fuera los fundamentos.** La tabla de §5.4 (L180-L182) clasifica por lo que «necesita el compromiso de 60 h», con el texto de `P:indexes/01_PLAN-CUERPO.md:L178`. Ese texto no nombra C# ni Git. Las dos son capacidades exigidas: R1 §3, ítems 1 y 11 (`P:…01_PLAN-CUERPO.md:L229`, `L341`). Hay dos lecturas posibles:
- «esencial, porque sin eso no hay API»;
- «opcional: no lo necesita el Plan» (L182).

Además, los cortes de 136 y 137 h ignoran los del practicante C (`L401-L403`: «C: 97–132», «C: 141»).
- Impacto: núcleos como N1 y N6 ubican igual tema en distinto nivel, y el novel (F2) recibe un fundamento como opcional.
- Dirección: anclar «esencial» también a las capacidades de R1 §3 y a sus prerrequisitos, y declarar los cortes del perfil C.

**H-N10.4 · P2 · E2 — Un estado sin salida de G2.** §6.2, punto 1, admite un ejemplo «existente “sin salida registrada”» (L207). G2 exige «Todo ejemplo existente con ruta y salida capturada» (L257), y el flujo no dice qué pasa con ese ejemplo.
- Impacto: un autor lo publica y otro lo bloquea.
- Dirección: definir su tránsito, por ejemplo que se trate como A CONSTRUIR hasta capturar su salida.

**H-N10.5 · P2 · E2 — Un agregado con el ancla del Profile.** N10:L127 y L274 dicen que el mapa conceptual va «encabezado por las preguntas identificadoras», con `PRF:L46`. Esa línea dice: «Tablas de entrada por escenario, por contexto y por artefacto: «estoy acá → qué aplico»».
- Impacto: la segunda instancia cambia la pieza del Profile, que es decisión cerrada (`002:L120`), creyendo que la cumple.
- Dirección: conservar las tres entradas del Profile y marcar la entrada por pregunta como propuesta de la comisión.

**H-N10.6 · P2 · E1 — Al frontmatter le faltan campos.** N10:L172 lista los campos de LD «[E1: `sed -n 1,16p`]» sin `title` ni `sdk_validado`. El comando `awk 'NR<=16' REST` muestra `title:` en L4 y `sdk_validado:` en L13. `R-Dual-Audience:L21` exige `title`. La lista viene de R2 §4 (R2:L90), que tiene la misma omisión: es un hallazgo heredado que no se contrastó.
- Impacto: G1 aprueba un frontmatter que incumple la regla, y G2 pierde el campo que fija el SDK de la salida.
- Dirección: completar la lista contra REST y ARQ, y evaluar `sdk_validado` para G2.

**H-N10.7 · P2 · E2 — El ejemplo ilustrativo usa un código de SigmaVial.** El «bueno» del tramo (L113) es «`RI05020010`, ruta `RI0502`», tomado de `S:indexes/03_DOMINIO.md:L57`. Pero el mismo documento resuelve en K13 que los datos «nunca se transcriben de SigmaVial (K22)» (L129). Si el código es de un tramo real, está SIN VERIFICAR.
- Impacto: el patrón que heredan los núcleos arrastra datos del sistema de referencia (riesgo 5, `00-Nucleos-Y-Cohesion.md:L323`).
- Dirección: usar un código sintético que respete el formato, citando el formato y no el valor.

**H-N10.8 · P2 · E2 — Falta el modelo para principiantes.** R2 §4 llama al capítulo para principiantes de REST «el modelo más cercano al pedido» (R2:L93): «Qué se aprende» (`REST:L47`), «Qué se necesita» (`L49`) y «Puntos clave» (`L159`). El mapa lo da como ejemplo de N10 (`00-Nucleos-Y-Cohesion.md:L229`). N10 sólo le corrige el ancla (L306): la plantilla de §4 no lo incorpora ni lo descarta.
- Impacto: se pierde la forma de apertura y cierre probada con noveles (F2).
- Dirección: incorporarla a la plantilla, como apertura y cierre, o descartarla con motivo.

**H-N10.9 · P2 · E2 — Dos roles F14 sobre una sola función.** V-EDL figura como «Corrector de estilo y editor de producción» (L222) y V-PRO como «Editor de producción» (L226), y los dos se ocupan del índice. La página de O'Reilly no habla de una «función de agenda» del editor de desarrollo, que N10 asigna a V-COO (L225): sólo dice «organization, clarity, cohesion, concision, flow» y «reviewers with various levels of experience» (https://app.oreilly.com/authors/editorial.csp, consultada 2026-12-06).
- Impacto: la segunda instancia no sabe quién publica ni quién indexa.
- Dirección: deslindar a V-EDL de V-PRO y marcar el rol de V-COO como propuesta sin fuente.

**H-N10.10 · P2 · E1 — «Integrativa» no se define.** F7 pide una «metologia integrativa» (`001:L38`). El comando `grep -n -i integrativ N10` sólo encuentra L18 y L64, que son títulos.
- Impacto: cada núcleo interpreta qué integra el método: temas, focos A, B y C, o caso.
- Dirección: declarar la lectura con ancla en el pedido, por ejemplo flechas entre temas y caso común (ver H-N10.1), o marcarla como pregunta a la integración.

**H-N10.11 · P3 · E2 — Anclas con la clase inflada.** §7.4 (L268) pone [E4] a dos convenciones de la mesa: «La unidad de aplicación es el documento» y «quien diseña un parche no lo vota» (Mesa:L280). Esas convenciones rigen la mesa, no la producción del material. §5.5 (L188) afirma que la definición de terminado «ya es el criterio con que los tutores evalúan», sin ancla: `P:…02_PLAN-ANEXOS.md:L239` define lo terminado, no la evaluación de los tutores [C → pregunta].
- Dirección: bajarlas a «propuesta de esta comisión», o anclarlas.

**H-N10.12 · P3 · E2 — Detalles de forma.** El flujo de §7.2 no le da rama de falla a G5 (L245-L246). La plantilla numera de 0 a 6, mientras CONV numera de 1 a 7 (`CONV:L67-L73`): la «sección 4» de N10 (L127) es la 5 de CONV.
- Dirección: agregar la rama y alinear la numeración con CONV.

```mermaid
flowchart LR
  Q[Pregunta trivial] --> G1{G1 Forma}
  G1 -- no mira la discriminación --> G4{G4 con el concepto a la vista}
  G4 -- pasa --> PUB[Publicado]
```

## 3. Anclas verificadas

| # | Ancla de N10 | Afirmación | Resultado |
| --- | --- | --- | --- |
| 1 | `PRF:L56-L63` | Seis secciones, «el mismo patrón» | Coincide |
| 2 | `PRF:L46` | Mapa conceptual encabezado por preguntas | **No coincide** (H-N10.5) |
| 3 | `CONV:L63-L75` | Siete secciones con resumen; la fila que no aplica se conserva | Coincide |
| 4 | `REST:L1-L15` | Campos del frontmatter de LD | **Incompleta** (H-N10.6) |
| 5 | `REST:L144-L157` | Rótulos y error del principiante | Coincide |
| 6 | `ARQ:L64`, `L164`, `L166-L168` | Pregunta con la respuesta primero; salida registrada | Coincide. Las capturas están en `…/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/` (`find`) |
| 7 | `R-Dual-Audience:L11-L14`, `L21-L24` | Resumen, sintéticos, preguntas guía, frontmatter, binarios | Coincide (L21 pide además `title`) |
| 8 | `R-Narrative-Voice:L13`, `L30`, `L41` | Voz, muletillas, prevalece la estructura | Coincide |
| 9 | `R-Markdown:L21`, `L32`, `L39`; `R-Evidences:L11`, `L33`, `L39`; `R-Indexing:L15`, `L26` | Marcas, estilo, validación, ia-db | Coincide |
| 10 | `S:indexes/03_DOMINIO.md:L51-L57`, `L256-L264` | Zona, ruta, tramo, código, tipos | Coincide (H-N10.7 sobre su uso) |
| 11 | `P:…00_MASTER-INDEX.md:L44-L45`; `01_PLAN-CUERPO.md:L178-L179`, `L398-L403` | 60 h, 200 h, bloques | Coincide; omite los cortes del perfil C (H-N10.3) |
| 12 | `P:…02_PLAN-ANEXOS.md:L205`, `L239` | Escenario E1; definición de terminado | Coincide |
| 13 | tRC t20 (imagen abierta) | Pregunta del paso 9, «No es una lista de tareas», Malo/Bueno | Coincide |
| 14 | `001:L38`, `L66`, `L74`, `L103`; `002:L38`, `L48`, `L51`, `L113-L124` | F7, F14, F17, F20, restricciones | Coincide |
| 15 | URL de O'Reilly | Roles editoriales; cita del copy editor | Coincide literal; «agenda» sin fuente (H-N10.9) |
| 16 | K18 (`ls`, `grep`) | Rutas rotas en el Profile, `Temario-Integral-Temas` y `TMP/` | Coincide: `IA/IA.Prompts/PromptFramework` y `LAB/Lab-Documentos.Documentacion` «No existe»; las reales, sí |

Rutas de los ejemplos «existentes» comprobadas con `ls`:
- existen `CT/INPUTs/mapa-simple.bmp`, las seis teselas de `EX/evidencia/local/` y `LAB/Lab-Documentos/Lab-Documentos/Guides/RestAPI/Ejemplos/RestApiJwt/capturas/`;
- `ARQ` dice `capturas/L01-nueva-solucion.txt`, que no está junto a la guía sino en `Examples/Dot-NET-Arquitectura-Lab/capturas/`. Es un dato para el rótulo «Existente» de §6.1, que pide la ruta desde la raíz.

## 4. Lo que revisé y está bien

1. **K11**, resuelta con la opción C (L121-L127). Respeta `PRF:L56` y `L61`, y `CONV:L68` ancla «qué problema resuelve» en la Definición.
2. **K12 y las marcas de §6.1**, derivadas de `REST:L148-L157` y `R-Markdown:L32`. Lo ILUSTRATIVO nunca lleva ruta ni salida, y eso previene el error que nombra `REST:L157`.
3. **K18**: la tabla de L298-L302 se comporta como dice (`ls`, `grep -n`), y la resolución no toca archivos del PO ni fuentes (`002:L114-L115`).

Sigue: aplicación · aplicador N10
