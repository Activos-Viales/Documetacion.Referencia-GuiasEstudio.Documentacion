# Revisión de la LG-04 2.0 · pizarra (carta 018, §3)

Revisor de la LG-04, 2026-12-08. La revisión de la 1.1 está en `version-1.1/Revision.md`.

**Qué corrí y miré.**
- `verificar_lg04.py`, con la lista de lo privado de la carta en `LG04_PRIVADOS`: verde en los diez controles. Son 177 cajas, 25 ids y 32 entradas.
- `lg04.py`, corrido sobre una copia: el SVG sale igual byte a byte al entregado.
- `LG-04-pantalla.png`, entera y en ocho recortes de 950 px, contra `LC/insumos/mapa-simple-referencia.png`, la §2, §3, §5 y §6 del trazado y `ART` §5.4.1.

**Lo que está bien.**
- Los 6 pasos y los 17 temas están, en el orden de la §2 del trazado.
- Cada tema lleva su qué es y su qué no es, que salen de `ART`.
- Las cajas grises tienen sus campos, con las fuentes del trazado §5.
- Las dos ramas salen de P9 y vuelven a juntarse en P10.
- Están las dos realimentaciones y los malo/bueno, cada uno con su fuente.
- No encontré nada inventado sin la marca ILUSTRATIVO, nada privado ni nada ilegible: ningún texto baja de 22 px.

## Hallazgos

**H1 · Faltan los ejemplos del caso en los pasos 4 y 5** (frente al molde, §1.2). A la derecha de las dos ramas no hay un «En el caso»: sólo están la caja de la familia, las carpetas y las remisiones. El novato ve los nombres de los marcos, pero no qué cambia para el asistente de tramos.
- *Propuesta para el paso 4:* «En el caso: los tres marcos registran `consultar_defectos` como herramienta del agente; en MAF, la herramienta envuelve el caso de uso de la guía 1 (T-N11.4.3)», con la marca ILUSTRATIVO.
- *Propuesta para el paso 5:* «En el caso: un agente de código construye el mismo asistente (E7); Agent Skills deja `consultar/SKILL.md` y `registrar/SKILL.md`». La segunda parte sale del trazado §3, EJ-N11.15.

**H2 · La grilla de `Comparacion.md` está vacía** (falta frente a `ART`; molde §1.7). Es el cierre de la guía, y el novato no ve en ella ningún contraste. `ART` §5.4.1 ya da celdas con fuente, sin inventar nada:
- **versión:** las seis filas, que son las de D10;
- **orquestación:** LangGraph; *handoffs* en el Agents SDK; en MAF, «sequential, concurrent, handoff, group-chat, Magentic»;
- **memoria:** *Sessions* en el Agents SDK y `AgentSession` en MAF;
- **se apoya en:** Microsoft.Extensions.AI para MAF, y Agent Skills (el CLI `skills`) para BMAD;
- **skill:** en Agent Skills y en BMAD, el `SKILL.md`.

Las demás celdas siguen punteadas, «por completar en el capítulo 6».

**H3 · El caso del paso 2 no muestra una decisión** (frente al molde, §1.2). Repite la pregunta y la consigna de la evaluación: «¿Quién decide…? Anoto el escalón y su motivo…». El mapa-simple pone a la derecha una respuesta concreta. *Propuesta:* «Registrar el bache: escalón 1, con herramientas. Alcanza `registrar_defecto`, así que no hace falta agente ni un segundo agente». Va con la marca ILUSTRATIVO y se apoya en la guía «Si alcanza una función, no se usa un agente» y en la «Metodología» con B, de `ART`. Hay lugar libre debajo de los malo/bueno.

**H4 · «Elegir el mecanismo» (T-N11.3.3) empieza por MCP.** La primera línea dice «MCP: de dónde vienen las herramientas» (elemento 11), y el novato entiende que el tema es MCP. *Propuesta:* abrir con «Para fijar un comportamiento: regla en el prompt, memoria, `CLAUDE.md`, hook, skill, agente definido, servidor MCP o plugin», seguir con el quién, el cómo y el de dónde, y dejar después la frase del elemento 11, textual. El inventario sigue en verde.

**H5 · «Los siete conceptos» no se dicen** (nota de la bifurcación, pregunta 3). El novato no sabe cuáles son, y además la pizarra muestra ocho piezas. *Propuesta:* «Cómo nombra los siete conceptos (modelo y contexto, herramienta, agente, subagente, orquestación, skill y memoria)». La lista sale de `ART` §5.4.1, «Propósito».

**H6 · Hay siglas sin explicar para el novato:** E1, E2 y E7 (cabecera y paso 5), «con B» (remisión de T-N11.3.1) y la marca PPS. *Propuesta:* una línea en la leyenda, «E1 consultar, E2 registrar, E7 del problema a las tareas (`ART` §2); B y C son las dos formas de trabajo que compara la guía 3». O bien sacar los códigos de la lámina.

**H7 · Nit: el arco y la pregunta de apertura repiten el final,** «y dónde pone esas piezas cada marco», en dos renglones seguidos. *Propuesta:* que el arco termine en «…y cómo lo arma o lo organiza cada marco».

**H8 · Nit: algunas remisiones explican** (molde §1.9, «sin explicarlas»). Por ejemplo, «(con B, la skill redacta una historia)» y «(cómo lo expone una aplicación .NET)». *Propuesta:* dejar el id y, como mucho, el nombre corto del tema.

**H9 · Nit: el id de la unidad no va siempre en el mismo lugar.** En el paso 3, «U-N11.3» va en la línea del título; en los demás pasos, debajo. *Propuesta:* ponerlo en el mismo lugar en los seis.

**H10 · Opcional: casi no hay ramas dentro de los conceptos** (molde §1.4). Sólo se abre la familia. Hay dos aperturas naturales:
- la memoria, en la de la conversación y la del proyecto;
- el subagente, en el efímero y el definido.

Las dos están en `ART`. Si se dibujan como el «Análisis funcional / técnico» del mapa-simple, el paso gana parecido con el molde. El compositor decide.

## ¿Lo entiende un novato que la recorre de arriba abajo?

**Sí en los pasos 1 a 3 y en el 6:** cada paso deja su artefacto, su ejemplo y su qué no es, y el hilo del tramo T-12 los une.

**A medias en la bifurcación y en las ramas 4 y 5.** El novato entiende que hay dos familias y cuál es la pregunta que las separa. Sin el caso (H1) y con la grilla vacía (H2), no ve qué cambia de un marco a otro, que es lo que la guía promete en su apertura.

Con H1 a H3 aplicados, la pizarra cuenta la guía entera.
