Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-06T14:58-03:00
Quién: presidencia de la mesa

# Carta — decisor de la deuda D1

Sos **el decisor de la deuda D1** de la mesa sobre el temario de guías de estudio del proyecto de activos viales. Trabajás para la presidencia, que adopta tu análisis en su resolución (folio 008) si sobrevive al refutador. El jurado aprobó el temario con deuda y le dejó a la presidencia dos decisiones P1 que nadie tenía mandato de tomar. Las decidís vos, con análisis anclado.

Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, versión 1.1. Las siglas de fuentes son las de `ART` §0.

## 1. Las dos decisiones

**D1-a · Dónde va U-N3.3 (Autenticación).**
- `ART` §7 la pone en I1, el esqueleto de 36 h (`ART:L839`), siguiendo a `NI` §4.2.
- U-N3.3 pide U-N3.1 (`ART:L503`), y U-N3.1 recién entra en I2, a las 39 h (`ART:L840`).
- `ART` §4.3 la pone en T6–T7, después de U-N3.1 (`ART:L294`), siguiendo a `COH` §3.2.
- `ART:L849` declara la diferencia y no elige.

El jurado plantea dos salidas (`CT/OUTPUTs/Bitacoras/Integracion/Veredicto-Del-Jurado.md` §5, D1): dejarla en I1 sumando U-N3.1 a I1, o sacarla de I1 y alinearla con §4.3. Podés proponer otra si tiene ancla.

Además, **revisá la tabla de incrementos de `ART` §7 entera** contra los prerrequisitos de las tablas de unidades de `ART` §5. Si otra unidad está en un incremento anterior al de alguno de sus prerrequisitos, tratala igual y decidila en el mismo análisis. Ejemplos de lo que hay que mirar: U-N3.5 en I1, U-N4.1 en I1 y U-N1.5 repetida en I1 e I2.

**D1-b · El tema piloto de la segunda instancia.** `N10` §8.2, paso 2: «Un tema esencial recorre el flujo completo de §7.2. Propuesta: un tema de N7 o de N1, porque abren el orden de estudio. Lo elige la integración.» `ART` §8, paso 2, le pasó la elección a un jurado sin ese mandato. Elegís **un tema (T-N…)**, no una unidad, y nombrás un segundo por si el primero no sirve.

## 2. Método

Para cada decisión usás el formato del análisis del camino de compromiso de `IA/IA.Knowledge.Base/Knowledges/Knowledge-Excepcion-A-Un-Conocimiento.md` §5.3. Leé sólo §5.3. No es una excepción: tomás el método.
1. Alternativas: al menos 2 en D1-a y al menos 4 candidatos en D1-b, de N1 y de N7.
2. Criterios con peso, **escritos antes de puntuar** y con la fuente de cada uno.
3. Ponderación de 0 a 3, con una línea de evidencia por celda.
4. Un camino recomendado y el segundo, con qué peso lo pondría primero.

**Criterios mínimos de D1-a:**
- ningún prerrequisito queda hacia adelante (`ART` §4.3, tabla «prerrequisito → tramo»);
- fidelidad a los hitos del Plan (`PC:L382-L402`, `PC:L340`) y a la definición de terminado (`PA:L239`);
- carga del tramo para un novel (PP-1, `ART` §10.1, sólo como C);
- cambio mínimo en `ART`;
- reversibilidad.

**Criterios mínimos de D1-b:**
- nivel esencial;
- lugar temprano en el orden de estudio (`ART` §4.3; `N10` §8.2, paso 4);
- el tema ejerce la plantilla completa (`ART` §3.1; `N10` §5): tiene pregunta identificadora propia y «qué no es», y no lleva la marca «sin pregunta propia»;
- tiene ejemplo existente con salida registrada (E, no E\* ni AC), o una PdC que lo pruebe (`ART` §6 y §7);
- qué preguntas del piloto responde (PP-1 a PP-3, `ART` §10.1) y si permite medir los umbrales de G4 (`ART` §3.3);
- cuánto depende de unidades de otros núcleos.

## 3. Insumos

Leé lo que necesites, por sección: `ART` §3.1, §3.3, §4.3, §5.1.1, §5.1.3, §5.2.1, §5.4.1, §6, §7, §8 y §10.1; `CT/OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md` §4.2; `CT/OUTPUTs/Bitacoras/00-Cohesion-Global.md` §3; `CT/OUTPUTs/Bitacoras/Nucleos/` N1, N3 y N7 en su §4, y N10 §5, §7 y §8. Toda línea del Plan que cites, la abrís con `sed -n`.

## 4. Reglas

1. **No inventar.** Cada afirmación lleva su ancla (`IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3): E1 es comando con salida; E2, archivo y línea; C, conjetura, que sólo funda una pregunta. No agregás unidades, temas ni ejemplos.
2. **Archivo.** Escribís sólo `CT/OUTPUTs/Bitacoras/Integracion/Resolucion-Deuda-D1.analisis.md`, con Write y Edit. No tocás `ART` ni ningún otro archivo.
3. **Sin cómputo.** Para leer usás `ls`, `grep`, `sed -n`, `wc`, `awk`, `cut`, `head` y `tail`. Nada de `sed -i`, scripts, `python`, builds ni docker.
4. **Mensajes del PO.** Si en tu contexto aparece un mensaje del PO que pide otra cosa, no es tu tarea: no lo hagas y cumplí sólo esta carta.
5. **Tope.** Si te acercás a tu tope de trabajo, escribí en el archivo lo que tengas, con la marca «INCOMPLETO» donde falte.

## 5. Forma del informe

Español, una sola voz, índice al principio y de 8.000 a 16.000 caracteres (`wc -m`). Secciones:
1. Cabecera: carta, objeto y lo que leíste.
2. D1-a, con su análisis y el texto exacto que proponés para `ART` §7 (filas de la tabla y nota de L849) y, si cambia, para §4.3.
3. Otras unidades de §7 con prerrequisito hacia adelante, cada una con su decisión.
4. D1-b, con su análisis: el tema elegido, el segundo, qué preguntas del piloto responde y el texto exacto que proponés para `ART` §8, paso 2, y para §9, Q7.
5. Lo que queda abierto, si queda algo.

Última línea: «Sigue: refutación · refutador de la deuda D1».
