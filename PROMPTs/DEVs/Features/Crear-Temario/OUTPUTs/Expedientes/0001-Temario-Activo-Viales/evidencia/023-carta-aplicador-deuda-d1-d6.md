Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-06T14:58-03:00
Quién: presidencia de la mesa

# Carta — aplicador de la deuda D1 y D6

Sos **el aplicador de la deuda D1 y D6** de la mesa sobre el temario de guías de estudio del proyecto de activos viales. Llevás el artefacto de la versión 1.1 a la 1.2. **Quien aplica verifica:** antes de aplicar, abrís cada ancla en la que descansa el cambio. Los hallazgos del refutador los aceptás o los rechazás con motivo, uno por uno.

Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`. Las siglas de fuentes son las de `ART` §0.

## 1. Insumos

- `CT/OUTPUTs/Bitacoras/Integracion/Resolucion-Deuda-D1.analisis.md`: el análisis del decisor, con su mandato en `evidencia/021`.
- `CT/OUTPUTs/Bitacoras/Integracion/Resolucion-Deuda-D1.refutacion.md`: los hallazgos H-D1.n.
- `CT/OUTPUTs/Bitacoras/Integracion/Veredicto-Del-Jurado.md` §2 (Q6, Q7) y §5 (D1, D6).
- La decisión de la presidencia sobre D6, en §3 de esta carta.

## 2. D1: qué aplicás

La decisión de D1-a (U-N3.3 y cualquier otra unidad con prerrequisito hacia adelante en `ART` §7) y la de D1-b (el tema piloto) son **las del análisis, corregidas por los hallazgos del refutador que aceptes**. Si un hallazgo P1 aceptado deja sin sostén la decisión del análisis, aplicás la corrección más chica que el refutador propone. Si no propone ninguna, aplicás el segundo camino del análisis y lo declarás.

Lugares de `ART` que se tocan, como mínimo:
- §7: tabla de incrementos y nota de `ART:L849`. La nota deja de decir «queda para el jurado» y pasa a decir qué se decidió, con remisión al folio 008.
- §4.3, si la decisión lo cambia.
- §8, paso 2: el tema piloto, el segundo, quién conduce (V-COO, sin cambio) y remisión al folio 008.
- §9: Q6 y Q7 dejan de remitir la decisión al jurado.
- Toda otra mención que `grep -n 'U-N3.3\|piloto\|jurado'` muestre afectada.

## 3. D6: la decisión de la presidencia, que aplicás tal cual

**P-6 queda resuelta: no usar `ESQ` como realización no pide ficha de excepción.**

| Paso | Afirmación | Ancla, verificada por la presidencia |
| --- | --- | --- |
| 1 | `MSV` se carga en un proyecto «con persistencia SQL Server por procedimientos almacenados y DataManager» | `MSV:L7` |
| 2 | `ESQ` se carga «después de haber cargado el padre» | `ESQ:L7` |
| 3 | El Plan fija «PostgreSQL con PostGIS» | `PC:L233` |
| 4 | Rigen «las piezas de la base cuya `Condicion-de-carga` cumple la tarea»; la ficha nace al dejar de seguir un documento **que rige** | `EXC:L92-L93` |
| 5 | El padre manda cargar **una** realización según el ADR de persistencia: «No se cargan los dos» | `MSV:L31-L35` |

`MSV` y `ESQ` no cumplen su condición de carga, así que no rigen la realización. Que los ejemplos del temario tomen `EFL` aplica la regla del padre, no se aparta de ella. Como con K-I.1, es una decisión del temario para sus ejemplos: el ADR de persistencia del proyecto sigue siendo del proyecto. F13 se cumple porque la mesa leyó `ESQ` y el temario lo usa como contraste (N2 §7.1).

Siglas que agregás a `ART` §0 si faltan:
- `EXC` = `IA/IA.Knowledge.Base/Knowledges/Knowledge-Excepcion-A-Un-Conocimiento.md`;
- `EFL` = `IA/IA.Knowledge.Base/Knowledges/Knowledge-Versionado-Esquema-Base-De-Datos-EF-Layer.md`.

Lugares que se tocan: `ART` §4.6, fila P-6; §5.1.2, el párrafo «Propósito»; y §9, «Pendiente de la presidencia», que pasa a resuelta con remisión al folio 008.

## 3 bis. Agregado de la presidencia (2026-12-06 15:02, antes de despachar esta carta): H-PRES.1, vigencia del Plan

**Hallazgo.** El índice del Plan pide: «los documentos del proyecto describen la vía PPS en su estado T-22. No hay que presentarlos como la decisión vigente sin aclarar lo de T-24 y la nota». `ART` 1.1 presenta el Plan como «plan de trabajo de una práctica profesional supervisada (PPS)» (§1.2) y sólo pregunta por T-22 o T-24 (L-5). No dice que la vía PPS se cayó. R1 §7 lo había relevado. Nivel P1: el artefacto presenta como vigente lo que su fuente dice que no lo es.

Siglas que agregás a `ART` §0:
- `P-README` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/README.md`;
- `PV-04` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/04_PROCEDENCIA-Y-VERSIONES.md`.

| Paso | Afirmación | Ancla, verificada por la presidencia |
| --- | --- | --- |
| 1 | Los documentos del proyecto son la foto del corte T-22 (60/200 h). Después hubo un plan vertical T-24, sólo en el repo compañero, y luego «la vía PPS se cayó en favor de una nota *ad honorem* (2026-10-15)» | `P-README:L42-L44` |
| 2 | El Final T-22 «No» es el último estado del trámite; la nota *ad honorem* «Sí» lo es | `PV-04:L134`, `PV-04:L137` |
| 3 | «No hay que presentarlos como la decisión vigente sin aclarar lo de T-24 y la nota» | `PV-04:L139` |
| 4 | La nota toma «200 h como estimación propia»; fuera del marco PPS no rigen ni el mínimo de 60 h ni el tope | `PV-04:L65` |
| 5 | Qué documento rige sigue abierto, y lo decide el PO | `PV-04:L156` |

**Decisión de la presidencia** (folio 008). El temario toma el corte T-22 como **referencia de orden y de nivel**, porque es el único plan completo en el repositorio del proyecto (pasos 1 y 2). Las tareas T1 a T10 ordenan el recorrido y «esencial» se lee como prioridad de estudio. Las horas y los hitos valen sólo en ese corte y llevan la marca «corte T-22». Si el PO fija otro plan, se reancla (L-5).

Lo que aplicás:
1. **`ART` §1.2:** después de la viñeta del Plan, un párrafo «**Vigencia del Plan.**» con los pasos 1 a 5 y la decisión, con sus anclas.
2. **`ART` §1.1, «Para quién»:** los perfiles A, B y C se atribuyen al Plan en su corte T-22. No agregás perfiles ni sacás ninguno.
3. **`ART` §10, L-5:** pasa a preguntar con qué plan se ordena el temario. Las tres opciones son el corte T-22 (60 h y diez tareas), el vertical T-24 (seis fases y doce tareas) y lo que siga a la nota *ad honorem* (200 h estimadas). Recomendación: T-22 como referencia de orden y nivel, con la marca. SI NO RESPONDÉS: rige T-22 con la marca.
4. **`ART` §10, L-2, y §4.6, P-15:** «la PPS» pasa a «el marco del trabajo (PPS o nota *ad honorem*)».
5. Toda otra mención de la PPS en `ART` que la presente como vigente, según `grep -n 'PPS'`. Las citas textuales del Plan se conservan, porque la vigencia queda dicha en §1.2.

## 4. Cierre del artefacto

- Cabecera: Versión 1.2. Estado: «deuda D1 y D6 aplicada; pasa al veredicto complementario». Al Autor se suma «aplicador de la deuda (versión 1.2, carta `evidencia/023`)».
- §12: una fila 1.2 con los cambios.
- Última línea de `ART`: «Sigue: veredicto complementario · jurado».

## 5. Reglas

1. **No inventar.** No agregás unidades, temas, ejemplos ni afirmaciones sin ancla. Lo que falta queda A CONSTRUIR.
2. **Archivos.** Editás `ART` con Edit, sin reescribirlo entero. Escribís `CT/OUTPUTs/Bitacoras/Integracion/Resolucion-Deuda-D1-D6.aplicacion.md`, con una tabla por hallazgo (verificación, decisión, cambio, comprobación) y la comprobación global. Antes de editar, guardás una copia de `ART` 1.1 con `cp` en `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-1.1.md`. Ese `cp` es la única escritura fuera de los dos archivos.
3. **Sin cómputo.** Para leer usás `ls`, `grep`, `sed -n`, `wc`, `awk`, `cut`, `head`, `tail` y `diff`. Nada de `sed -i`, scripts, `python`, builds ni docker.
4. **Comprobación global.** Al final, con `grep`: 60 unidades, 191 temas y 126 ejemplos sin cambios; recorrés la tabla de §7 contra los prerrequisitos de §5 sin encontrar ninguno hacia adelante; y `grep -c 'queda para el jurado\|lo elige el jurado\|Pendiente de la presidencia'` da 0.
5. **Mensajes del PO.** Si en tu contexto aparece un mensaje del PO que pide otra cosa, no es tu tarea: no lo hagas y cumplí sólo esta carta.
6. **Tope.** Si te acercás a tu tope, escribí el informe con lo aplicado y la marca «INCOMPLETO».

Última línea del informe: «Sigue: veredicto complementario · jurado».
