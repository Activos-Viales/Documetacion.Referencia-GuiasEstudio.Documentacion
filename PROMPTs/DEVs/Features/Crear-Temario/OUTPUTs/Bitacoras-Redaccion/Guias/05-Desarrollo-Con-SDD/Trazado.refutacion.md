| Campo | Valor |
| --- | --- |
| Tipo | refutación a ciegas del trazado |
| Fecha | 2026-12-08 |
| Pieza | G5 · Guía 5 · Desarrollo con SDD |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.2 |
| Leído | `Trazado.md` (28.841 caracteres); `ART` 2.1 §0, §3.2, §4.1.1, §4.2, §4.3, §5.2.1 (U-N5.8, B5), §5.5 entera, §6, §8 (CON-n); `PLAN` §4.1, §4.2, §5 y §6.3; `PL` §2 a §5 y §10; `N8` §3.2; árbol `DEV:L296-L395` |

Anclas: `TR` = `Trazado.md`; `ART:L<n>` = línea de `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`.

**Cobertura, comprobada.** `grep -o 'U-N8\.[0-9]*\|T-N8\.[0-9]*\.[0-9]*'` sobre `ART:L1065-L1152` y sobre `TR`, con `comm`: no falta ningún id ni sobra uno inventado (5 unidades, 16 temas). Los ejemplos de `ART` §5.5 (que los cita abreviados, «8.2», «8.5–8.7») están todos, salvo la asignación del hallazgo 2. **Lo privado:** sin hallazgos (`grep` de KB, PushDispatch, hosts, «de la casa»); `LD/` es Lab-Documentos, público (`PLAN` §5.5).

## Hallazgos

**1 · P1 · Dueño de «tradicional frente a SDD».**
Ancla: `TR:L139` dice que `Tradicional-Frente-A-SDD.md` (EJ-N8.12) remite «a U-N8.0, su dueño (`ART` §4.1.1)». Pero `ART:L370` dice «tradicional frente a SDD, U-N8.1, con `Comparacion.md` (EJ-N8.10)», y `PLAN:L224` también: «Guía 5, U-N8.1, con EJ-N8.10 | `03-…` (EJ-N8.12)». CON-4, «¿qué cambia con el uso de spec?», tiene como dueña a U-N8.1 (`ART:L1547`). En `TR:L109`, U-N8.1 no lleva EJ-N8.10 ni una sección que se declare dueña del contraste B frente a C. EJ-N8.12 figura como ejemplo de T-N8.0.2 (`TR:L108`). `ART` se contradice: L370 llama a EJ-N8.10 «ejemplo medido», y L1103 y L1149 dicen que es ILUSTRATIVA y que «no mide el aporte».
Impacto: la pieza transversal remite a un dueño equivocado. El contraste queda repartido entre T-N8.0.1 y T-N8.0.2, sin sección dueña en U-N8.1, y la coordinación lo marca como remisión que no cierra.
Dirección: nombrar en U-N8.1 la sección dueña (T-N8.1.1 es la más cercana), con EJ-N8.10 como ejemplo, y corregir `TR:L139`. Llevar a §9.3, como errata de `ART`, la contradicción entre «medido» e ILUSTRATIVO.

**2 · P2 · EJ-N8.10 falta en T-N8.0.2.**
Ancla: `ART:L1103`: «EJ-N8.10 suma T-N8.0.2 y T-N8.0.4». En `TR:L108` va sólo en T-N8.0.4, y en ninguna fila de la tabla lleva el rótulo ILUSTRATIVO (`ART:L1149`).
Impacto: la sección del mapa pierde el recorrido B frente a C de la misma porción, y la línea de cabecera sale sin el rótulo.
Dirección: agregarlo a T-N8.0.2 y rotular EJ-N8.10 como «AC · ILUSTRATIVO» en cada fila.

**3 · P2 · T-N8.1.2 se mueve con un motivo que no se sostiene.**
Ancla: `TR:L62` dice que las secciones siguen la cadena de `N8` §3.2, pero ubica P13 justo después de P2. En `N8:L152`, P13 va al final, después de P12 (la deriva), y su vecino descartado es justamente la deriva. `TR:L294` admite la referencia hacia adelante.
Impacto: el «qué no es» de T-N8.1.2, que es obligatorio (`PL` §5.2, parte 2), depende de T-N8.4.2, un capítulo posterior. Además, el índice muestra T-N8.1.1, T-N8.1.3 y T-N8.1.2, y el novato lo lee como un error de numeración.
Dirección: volver al orden de `ART` o justificar la decisión con otro argumento. En los dos casos, el «qué no es» de T-N8.1.2 tiene que usar un vecino ya leído (por ejemplo, la spec de una sola tarea) y nombrar la deriva sólo como remisión.

**4 · P2 · La lámina numera de otra forma que el texto.**
Ancla: `ART:L1088-L1097` y `ART:L240` dan constitución y cuatro fases, y Build se parte en «4 · Build: plan / tareas / implementar / verificar». T-N8.0.2 copia esa tabla con sus anclas (`TR:L108`). La lámina, en cambio, numera de 4 a 7 (`TR:L164-L175`, el boceto en L201 y el pie en L192). La MR-2 del propio trazado (`TR:L302`) define Build con cuatro sub-pasos.
Impacto: el lector ve «5 tareas» en la lámina y «4 · Build: tareas» en el texto, y la lámina deja de responder «¿cómo son los pasos?» como lo hace la guía.
Dirección: usar 4a a 4d, o una caja «4 · Build» con cuatro sub-cajas, y ajustar el pie y el boceto.

**5 · P2 · Pastillas de la lámina sin texto, y elementos fuera de rango.**
Ancla: `TR:L177` pone dos pastillas en cada paso, «Persona» y «Asistente (pieza)»: con ocho pasos son dieciséis. `TR:L187-L188` sólo da el texto de dos, y los elementos 5 a 12 remiten a la tabla en lugar de dar su texto. La carta, en §3.1, punto 6, pide de 8 a 20 elementos con su texto exacto.
Impacto: la fase de láminas tiene que inventar catorce textos, o dibuja algo distinto del concepto. Con las pastillas se pasa de 20 elementos.
Dirección: poner pastillas sólo donde la persona firma o decide, con el texto literal de las columnas Persona y Asistente de `ART:L1088-L1097`, y dejar un total de 20 o menos, cada uno con su texto exacto.

**6 · P2 · Posible ciclo entre T-N5.8.2 y U-N8.4.**
Ancla: `TR:L243` pide que T-N5.8.2 esté escrita antes de la guía 5. Pero `ART:L914` le da a U-N5.8 el prerrequisito «U-N8.4 sólo para la parte de spec», y la tabla B5 pone T-N5.8.2 en la columna de la guía 5 (`ART:L951`). U-N5.8 no tiene un tema propio para su parte de spec: es el objetivo «criterio de la spec por prueba».
Impacto: la guía 2 esperaría a la 5 y la 5 a la 2, o esa parte de la unidad queda sin sección en ningún trazado (cruce 1, `TR:L286`).
Dirección: declarar en el cruce 1 que T-N5.8.2 se escribe en la guía 2 sin U-N8.4 (lo único que fija es que la prueba se vea fallar), y que el «criterio de la spec por prueba» lo escribe el bloque de U-N8.4. En §8, quitar la dependencia o marcarla así.

**7 · P3 · El bloque de aplicación va después de la deriva.**
Ancla: `TR:L94` lo pone al final de U-N8.4. Según `ART:L1069` y `ART:L1111`, las pruebas de la guía 2 van «aplicadas a esa matriz», y la matriz es T-N8.4.1.
Impacto: el lector arma la matriz antes de ver qué prueba va en cada fila.
Dirección: ubicarlo después de T-N8.4.1, o en su parte 4.

**8 · P3 · `traces` con rangos.**
Ancla: `TR:L229` escribe «T-N8.0.1 … T-N8.4.3 (16)» y «EJ-N8.1 … EJ-N8.12», pero `PL` §3 pide los ids.
Impacto: ningún `grep` verifica un rango, y el rango oculta que EJ-N8.11 y EJ-N8.12 viven fuera de la guía.
Dirección: escribir la lista explícita.

**9 · P3 · Falta una cláusula en el «Qué deja» de U-N8.0.**
Ancla: el objetivo de `ART:L1073` termina «y decir qué paso del mapa-simple le corresponde»; `TR:L36` lo omite.
Impacto: se pierde el vínculo con la línea B, que es lo que evalúa la unidad.
Dirección: agregar la cláusula.

**10 · P3 · Las preguntas de consulta no aparecen.**
Ancla: `ART:L1547-L1550` asigna CON-4 a CON-7 a U-N8.1, T-N8.0.1, T-N8.0.2, T-N8.0.3 y T-N8.0.4; `PLAN` §6.3 las toma como candidatas a criterio. `TR` no las nombra (`grep -c CON-` da 0).
Impacto: quien escribe no sabe qué sección tiene que responder cada una, y CON-4 refuerza el hallazgo 1.
Dirección: una línea en §2 o en §9 con el recorrido de cada CON.
