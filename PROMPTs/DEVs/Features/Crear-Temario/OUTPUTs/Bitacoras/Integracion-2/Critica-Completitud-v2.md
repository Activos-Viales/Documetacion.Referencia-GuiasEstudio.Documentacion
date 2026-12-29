| Fila | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | crítico de completitud 2.0 (carta `EXP/evidencia/034`) |
| Corrige | — |
| Secciones leídas | `ART` 2.0 entero, por secciones; es idéntico a `scratchpad/ART-2.0-pre-critica.md` (`cmp`) y tiene 225.883 caracteres (`wc -m`). `DEV` §2 a §8 y anexo B. Folios 011 §3 a §5, 012 §4 y §5, y 002 §4. Carta 026 §1 y §2. `Insercion.constancia.md`, `Integrador-Estructura.informe.md` §3 y §4, `Redactor-Bloques.informe.md` §2 a §4. `N11` §4.4 y §9. `scratchpad/ART-1.5.md` y `ART-b0.md`, para `diff` |

# Crítica de completitud de la versión 2.0, contra la devolución

## Índice

1. [La lista de DEV §8 y §7, paso 3](#1-la-lista-de-dev-8-y-7-paso-3)
2. [Hallazgos](#2-hallazgos)
3. [Lo que revisé y está bien](#3-lo-que-revisé-y-está-bien)

## 1. La lista de DEV §8 y §7, paso 3

La lista está en `DEV:L467` y `DEV:L446`.

| Punto | Dónde está en `ART` | ¿Cumple? |
| --- | --- | --- |
| Preguntas respondidas | §10, L1341-L1347: L-1, L-2 y L-5. L1349-L1355: L-3, L-4 y D-1 a D-6 como propuesta. L1357-L1368: PN-1 a PN-3 | Sí, con H-CC2.1 (el ancla de L-1) y H-CC2.3 (falta una pregunta) |
| Las seis guías | §1.1 L100; §4.1.1 L326-L350; §5.1 a §5.6 | Sí |
| Núcleo de la guía 4, con sus frameworks | §5.4.1 L888-L927. Seis secciones (T-N11.4.1 a T-N11.5.3, L913-L918), en dos familias (L901). Ejemplo común: U-N11.6 y T-N11.6.1 a T-N11.6.3 | Sí, con H-CC2.3 y H-CC2.4 |
| Núcleo de la guía 6 | §5.6.1 L1019-L1070 | Sí, con H-CC2.4 y H-CC2.5 |
| Unidad puente | §5.5.1 L931-L969: U-N8.0, con el mapa en dos niveles | Sí |
| Comparativo | §5.1.1 L549-L579: U-N1.9, partida en apertura y cierre | Sí |
| Integración en las dos líneas | §7 L1246-L1250: línea B, ID-2C y `Comparacion.md`; §3.2 L224 | Sí. [MC] adaptada, con la pregunta PA-1 |
| E2E en la guía 2 | §5.2.1: U-N5.5 en L775, T-N5.5.4 en L805 y el relato en L820 | Sí. La cita `DEV:L239` es [MC] y no lo dice (H-CC2.2) |
| Un documento y una lámina por guía | §3.1 L201 y L203; §8 L1259-L1268 | Sí. La línea «Documento de la guía» sólo está en las guías 4, 5 y 6; para las demás alcanza la regla de §3.1 |
| Ruta de la PPS con sus marcas | §4.3.3 L399-L459; §3.1 L209; columna «Marca PPS» en §5 | Sí, con H-CC2.1 |

Lo demás de `DEV:L465-L469` no va en `ART`: la nota corta, el Plan (que `ART` §8 L1257 enlaza y que existe en `CT/OUTPUTs/Plan-De-Desarrollo.md`) y el prompt.

## 2. Hallazgos

**H-CC2.1 · P1 · Una propuesta [MC] figura como decisión de quien pidió: la marca PPS.**
- **Ancla.**
  - L209 dice «**Marca PPS** (`DEV:L81-L87`, decisión de quien pidió…)».
  - El mismo rango aparece sin marca en L1345 (respuesta a L-1), L890, L1021 y L1168 (R-N10.4).
  - `DEV:L81-L83` es texto de quien pidió: las guías son una referencia y la PPS usa una parte. En cambio, `DEV:L85-L87` es un bloque [MC]: «"Esencial", "complementario" y "opcional" quedan como marcas de la ruta de la PPS».
  - L1347 (L-5) sí marca `DEV:L86` como «[MC] adoptada»: la misma fuente recibe dos tratamientos.
- **Impacto.** Cae en la letra del P0 de `011` §4. Lo dejo en P1 porque la lectura viene de la regla 7 de la carta 026. La presidencia confirma el nivel.
- **Corrección.** Partir el ancla en todas esas líneas:
  - guías completas, de las que la PPS usa una parte: `DEV:L81-L83`, decisión;
  - las marcas de la ruta: `DEV:L87`, [MC] adoptada (`ENM-C` C-8).

**H-CC2.2 · P2 · Citas a líneas [MC] de `DEV` que no dicen que lo son.**
- **Ancla.** Son 67 citas en 54 líneas [E1]. Las conté con un guion que marca toda cita a una línea de `DEV` anterior a L554 que empiece con «>» o esté entre L44 y L67, cuando ni «[MC]» ni «adoptada», «adaptada», «propuesta» o «rechazada» aparecen a menos de 200 caracteres. Las más visibles:
  - `DEV:L279`, citada como «**Regla**» y «Dueño único»: L342, L551, L890, L979 y L1021;
  - `DEV:L164`: L345, L985 y L1181;
  - `DEV:L239`, la E2E: L775;
  - `DEV:L403`: L349;
  - `DEV:L416`: L199, L923, L1173 y L1268;
  - `DEV:L425`: L1221, L1247 y L1365.
- **Impacto.** Q8 pide que cada [MC] lleve su decisión a la vista. La regla general de §0 (L37) obliga a quien revisa a abrir `DEV` línea por línea. Algunas citas son defendibles, como `DEV:L75` para L-2, que quien pidió aceptó en L73.
- **Corrección.** Agregar «[MC] adoptada» o «[MC] adaptada (ítem)» en cada cita.

**H-CC2.3 · P2 · Semantic Kernel pasa a MAF sin que `ART` lo diga ni lo pregunte.**
- **Ancla.** T-N11.4.3 (L915) y el ejemplo común en MAF (L897) cambian el pedido: «Semantic Kernel», con «un ejemplo simple por cada uno» (`DEV:L187`, L192; dictado en `DEV:L655` y L661).
  - Lo adoptó `N11` §9, fila 4, desde la propuesta [MC] de `DEV:L201`.
  - `ART` no lo marca, y en §10 PN-1 (L1366) sólo trata el «Agents SDK».
- **Impacto.** Quien pidió revisa esta mañana y no ve que uno de los seis marcos que nombró no tiene su ejemplo propio.
- **Corrección.** Marcar «[MC] adoptada» en L915 y sumar PN-4 a «Nuevas» de §10, con la recomendación de MAF y la forma de SK al lado.

**H-CC2.4 · P2 · Ollama: dos versiones para el mismo servidor, y la regla no cubre lo que no tiene versión de la casa.**
- **Ancla.**
  - L925 (guía 4) fija «Ollama 0.40.21», la vigente, y dice que la casa corrió con 0.40.11.
  - L1068 (guía 6) dice «Servidor Ollama: versión SIN VERIFICAR».
  - La regla de K-N11.2, escrita en la misma L925 y en §3.1 L205, fija la versión de la casa; la vigente entra sólo con una corrida.
  - Python 3.13.18, Node 26.14.0, `langchain` 1.5.2 y `openai-agents` 0.26.2 son vigentes sin versión de la casa, y la regla no dice qué rige en ese caso.
- **Impacto.** Las mesas de las guías 4 y 6 leerían versiones distintas para el asistente común (T-N12.8.2).
- **Corrección.**
  - Poner 0.40.11, la de la casa, en las dos guías, con 0.40.21 como candidata.
  - Agregar a la regla: «sin versión de la casa, la vigente fechada, confirmada en el piloto».

**H-CC2.5 · P2 · El marco de referencia (§2) no tiene lo que suma la 2.0.**
- **Ancla.**
  - La columna «Núcleos» de §2.1 (L137-L147) no tiene N11 (E1, E2 y E7, L890), N12 (E1, E2 y E4, L1031), U-N1.9 ni U-N8.0.
  - §2.2 (L151-L155) tiene sólo C1 a C5. N12 usa CTX-EXISTENTE (L1021), que sólo figura como sigla en §0 (L81).
  - §2.3 (L159-L161) no nombra al «inspector», que es el actor de la guía 6 (L1043, L1066).
  - El integrador lo declara: «No se tocaron §2» (`Integrador-Estructura.informe.md` §3.9).
- **Impacto.** El Profile pide definir el marco una sola vez (L133). §8 apoya el mapa conceptual en §2.1 (L1279), y la etapa 0 lleva §2 a `01-…`.
- **Corrección.** Completar §2.1 a §2.3.

**H-CC2.6 · P3 · Siglas sin definir.**
- **Ancla.** Ni §0 ni la primera aparición explican estas siglas:
  - MCP, 7 veces; la primera en L345;
  - MAF, que aparece en L909 antes de presentarse en L915 y nunca se expande;
  - RAG (L1048), SK (L915), MEAI (L1199), LLM (L1057) y OWASP (L1031);
  - `PF/` (L133), que viene de la 1.5.
- **Impacto.** El lector novato (V-NOV) no las conoce.
- **Corrección.** Expandirlas en la primera aparición, o sumar a §0 una fila de siglas técnicas.

**H-CC2.7 · P3 · Frases delta fuera de §12.**
- **Ancla.**
  - L422 a L436: la columna «Antes (1.0)», «desde la 1.2» y «hasta la 1.1»;
  - L541 a L543: «los temas que suma la 2.0», «En la versión 1.0 eran 25» y «eran 66»;
  - L1240: «sin decidir en la 1.2»;
  - L1355: «ahora de la ruta de la PPS».
  - Todas, salvo la de L541 y la de L1355, vienen de la 1.5 [E1: `grep -c` sobre `ART-1.5.md`]. La carta 030 §2.8 ya pedía no remitir a versiones anteriores.
- **Corrección.** Escribirlas en presente, o mover el historial a §12.

**H-CC2.8 · P3 · Documentos de detalle: `ART` dice qué quedó desactualizado, pero no quién lo actualiza.**
- **Ancla.**
  - La lista está en L539 y en cada línea «Documento de detalle»: L628, L674, L715, L761, L835, L884, L1015, L1113, L1155 y L1175.
  - Sobre quién los actualiza, sólo dice «no se reescriben antes» y que «la etapa 0 los usa con esa lista» (L539, L1272).
  - L1272 dice «producidos, 10 de 10», pero los núcleos son doce. De N11 y N12 dice que no tienen documento (L539), sin decir si F16 les alcanza.
- **Corrección.** Declarar una de dos:
  - que quedan congelados como insumo y que la mesa de la etapa 0 aplica la lista;
  - o quién los actualiza y cuándo.

  Escribir «10 de 12», con el motivo.

**H-CC2.9 · P3 · Un hueco de ids sin declarar.**
- **Ancla.** El catálogo salta de EJ-N11.2 a EJ-N11.8 (L1198, L1201), y `ART` no dice que EJ-N11.3 a EJ-N11.7 quedan retirados (folio 012 §4.1). Sí lo dice de T-N12.5.1 y T-N12.5.4 (L1064) y de EJ-N8.13 y EJ-N8.14 (L1201).
  - Tampoco dice a qué marco corresponde cada id de EJ-N11.10 a EJ-N11.15.
- **Corrección.** Una frase en §6.

**H-CC2.10 · P3 · Un cambio a texto de quien pidió sin declarar: las plantillas de agente.**
- **Ancla.** El ajuste 7 de §8 (L1268) pone las plantillas de agente en la guía 4 y cita sólo la propuesta [MC] de `DEV:L416`. El árbol de quien pidió las ponía en la guía de SDD: «Plantilla-Spec.md , Plantilla-Agente, etc.» (`DEV:L623`).
- **Impacto.** El cambio es coherente con la guía 4 como dueña (`DEV:L646`), pero no se declara como cambio.
- **Corrección.** Citar `DEV:L623` y dar el motivo.

**H-CC2.11 · P3 · Un cierre y una tabla desactualizados.**
- **Ancla.**
  - La línea final, «Sigue: inserción de bloques y jurado…» (L1449), quedó vieja: la inserción ya se hizo.
  - La fila 2.0 de §12 (L1447) no nombra la inserción de la presidencia ni `Insercion.constancia.md`.
  - La tabla de temarios de §11 (L1425-L1434) se midió «sobre N1 a N10». N11 cita `ISDD` (L890, L907, L909) y no figura.
- **Corrección.** Actualizar las tres.

## 3. Lo que revisé y está bien

1. **Nada se perdió.**
   - Los 323 ids U, T y EJ de la 1.5 están todos en la 2.0 [E1: `comm -23` vacío].
   - Las filas de §5 pasan de 60 a 76 unidades y de 191 a 243 temas, sin ids duplicados.
   - Las nueve filas que cambian contra `ART-b0.md` tienen su nueva versión en la 2.0 y su enmienda. EJ-N5.15 no estaba en la 1.5.
2. **Las cuentas coinciden.** 76 unidades, 243 temas y 52 temas nuevos coinciden con `grep`. Los 168 ejemplos (64 E, 19 E\*, 4 Er, 1 Ext y 80 A CONSTRUIR) coinciden con mi recuento a mano del catálogo L1189-L1201. Las unidades por guía son 31, 8, 7, 6, 5 y 8, más 6 y 5 en los complementos.
3. **Las piezas sueltas y las decisiones del folio 012 §4.**
   - No quedan `INSERTAR` ni «[CUENTA 2.0]».
   - Los 12 cercos cierran.
   - No hay encabezados duplicados.
   - Los 13 enlaces del índice y las remisiones §x.y internas resuelven.
   - Las cuatro decisiones del folio 012 §4 están reflejadas: un solo id (L1181), E8 en PP-4 (L1379), la regla de versiones (L205) y EJ-N12.19 como Er (L1199).

Sigue: aplicación final · aplicador 2.0
