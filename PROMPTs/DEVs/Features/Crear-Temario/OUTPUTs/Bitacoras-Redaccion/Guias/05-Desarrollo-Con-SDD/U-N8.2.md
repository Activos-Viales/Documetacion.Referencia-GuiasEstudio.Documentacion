<a id="u-n8-2"></a>
## U-N8.2 Constitución y especificación

Marca PPS: sin fuente en el Plan<!-- etapa 6: ART:L497; TR5 §3 -->

**Qué es.** Con el repositorio ya preparado por `specify init` ([T-N8.0.5](#t-n8-0-5)), empieza el trabajo sobre el caso. Este capítulo escribe los dos primeros artefactos del ciclo: la constitución, con las reglas que valen para todo el proyecto, y la spec de la primera funcionalidad, el alta de un tramo. Cierra con clarify, el paso opcional que encuentra lo que la spec dejó sin decidir, antes de que nadie lo diseñe.

**Para quién.** El practicante de cualquiera de los tres perfiles que va a construir el alta de un tramo con un agente de código. Es el escenario E1 del [Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->, «alta de un tramo con superficie y consulta de sólo lectura», en la línea C (SDD) del contexto C1, el método. Un segundo contexto cambia la spec: C4, la superficie del tramo ([§3](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Escribís la constitución del proyecto vial con `/speckit.constitution`, especificás el alta de un tramo en `spec.md` a partir de una frase con `/speckit.specify`, y corrés `/speckit.clarify` hasta que lo que falta decidir quede a la vista. Se comprueba con la prueba de identificación (la pregunta de cada sección, con el término tapado) y con el punto 1 de la definición de terminado del Plan de Trabajo en su parte escrita: los criterios de aceptación quedan escritos, listos para demostrarse ante un compañero<!-- etapa 6: ART §5.5.2, U-N8.2, «DoD 1 en su parte escrita»; PA:L239 -->.

**Qué hay que saber antes.**
- [U-N8.1](#u-n8-1) (esta guía): qué es una spec y el ciclo de Spec Kit, cuyos pasos la guía numera de SK-0 a SK-9.
- [T-N8.0.5](#t-n8-0-5) (esta guía): el paso SK-0, que deja el repositorio listo para el agente. Pide Python 3.11 o más, `uv`, git y el agente de código instalado.
- [U-N1.2](#u-n1-2)<!-- etapa 6 --> y [U-N1.6](#u-n1-6)<!-- etapa 6 --> (guía 1): la regla de dependencia y las carpetas del esqueleto, que la constitución nombra.
- La frase del alta de tramo se da hecha en `Caso-De-Estudio.md`, historia HC-2; escribir historias se aprende en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->, que no es requisito.

**Temas.** [T-N8.2.1 Constitución](#t-n8-2-1) · [T-N8.2.2 Specify](#t-n8-2-2) · [T-N8.2.3 Clarify](#t-n8-2-3)

```mermaid
flowchart LR
  K0["SK-0 · specify init<br/>(T-N8.0.5)"] --> K1["SK-1 · constitution.md<br/>una vez por proyecto"]
  K1 --> K2["SK-2 · spec.md<br/>por funcionalidad"]
  K2 --> K3["SK-3 · clarify (opcional)<br/>spec.md corregida"]
  K3 -->|otra vuelta si quedó algo| K3
  K3 --> K4["SK-4 · plan<br/>(U-N8.3)"]
```

<a id="t-n8-2-1"></a>
### T-N8.2.1 Constitución

Paso: SK-1 · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1 · Ejemplos: EJ-N8.5 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué reglas van en la constitución de un proyecto y cuáles no, cómo se escriben para que otro pueda comprobarlas, y cómo se le pasan al agente con `/speckit.constitution`.

**Qué se necesita.** El repositorio preparado con `specify init` ([T-N8.0.5](#t-n8-0-5)) y las decisiones del proyecto. En el caso vienen del Plan de Trabajo de la PPS.

Si cada vez que le pedís algo al agente tenés que recordarle que el proyecto es C# sobre .NET 10, que las reglas van en el centro de la arquitectura y que las pruebas corren contra una base real, alguna vez te lo vas a olvidar, y el agente va a decidir por su cuenta. La constitución escribe esas reglas una vez, en un archivo del repositorio, y los pasos que siguen la leen. Se escribe una vez por proyecto, antes de la primera funcionalidad, y se enmienda cuando cambia un principio. La persona decide qué entra; el agente la redacta y avisa lo que no le cierra.

#### 2. Definición

En los comandos, esta guía usa el punto (`/speckit.constitution`); la forma de cada agente está en [T-N8.0.4](#t-n8-0-4).

**¿Qué principios valen para todas las funcionalidades y contra cuáles se evalúa cada fase?**

**Respuesta: las de la constitución del proyecto, el archivo `.specify/memory/constitution.md`, que escribe `/speckit.constitution` (constitución) y que leen los pasos siguientes.**

Resuelve que las decisiones del proyecto se escriban una sola vez y que cada paso se pueda contrastar con ellas. La referencia de Spec Kit la define como los principios rectores «that every later phase is evaluated against» (contra los que se evalúa cada fase posterior), y pide correrla «once up front and update it whenever your principles change» (una vez al principio, y de nuevo cuando cambian los principios). Es la regla del ciclo que cita [T-N8.1.3](#t-n8-1-3): la constitución, una vez por proyecto. El plan trae una sección para contrastarse con ella, «Constitution Check», que se ve en [T-N8.3.1](#t-n8-3-1). En los ejemplos del capítulo, specify y clarify abren la constitución antes de escribir: sus sesiones la leen, y la spec del alta de tramo toma de ella quién pone la fecha y el autor. **Qué no es:**
- **La spec de una funcionalidad.** «El código del tramo tiene diez caracteres» vale sólo para el alta de tramo: va en su spec ([T-N8.2.2](#t-n8-2-2)). La pregunta que separa una de otra: ¿esta regla vale para todas las funcionalidades, o sólo para una?
- **El archivo de memoria del agente.** `CLAUDE.md`, en Claude Code, es el mecanismo con que el agente carga instrucciones en cada sesión, y es tema de la guía 4 ([T-N11.3.2](#t-n11-3-2)<!-- etapa 6 -->). La constitución es un artefacto del método: la decide la persona, se versiona en el repositorio y la leen los comandos de Spec Kit. Cómo la carga cada agente junto a su archivo de memoria queda SIN VERIFICAR.
- **Una skill.** Una skill empaqueta un procedimiento que el agente usa cuando hace falta ([T-N11.3.1](#t-n11-3-1)<!-- etapa 6 -->). En Claude Code, los comandos de Spec Kit se instalan como skills (`.claude/skills/`); la constitución es lo que esas skills leen.

**¿Cómo se escribe una regla para que otro pueda decir, sin preguntarle al autor, si se cumplió?**

**Respuesta: como principio: una afirmación declarativa y comprobable, con DEBE (*MUST*) donde no hay opción, y con su razón.**

Resuelve que la regla se pueda revisar. El comando lo pide al agente: «Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate)» (los principios son declarativos, comprobables y sin lenguaje vago; donde diga «debería», va DEBE con su razón). En EJ-N8.5 cada principio trae viñetas declarativas, con DEBE en los principios I, III, IV y IX, y cierra con una línea «Razón:». **Qué no es:**
- **Una preferencia.** «El código tiene que ser prolijo» no se puede comprobar; «toda regla de Domain y Application tiene pruebas unitarias, sin base ni pantalla» sí.
- **Un criterio de aceptación.** Un escenario «dado, cuando, entonces» también se puede comprobar, pero describe un caso de una funcionalidad y va en su spec ([T-N8.2.2](#t-n8-2-2)); el principio vale para todas.
- **Una decisión de diseño de una funcionalidad.** Qué tabla guarda el tramo lo decide el plan ([T-N8.3.1](#t-n8-3-1)).
- **Un pedido de trabajo.** El comando sólo escribe la constitución. Si la consigna trae algo más, lo aparta: «If the input includes feature implementation, code generation, refactoring, building, or deployment requests, you **MUST NOT** execute them» (no los ejecuta y los deja anotados como pendientes, con el comando que corresponde).

El artefacto que deja esta sección es `constitution.md`. La pregunta siguiente lo usa: qué debe hacer la primera funcionalidad, sin repetir lo que la constitución ya fija ([T-N8.2.2](#t-n8-2-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta de tramo hereda los principios sin que nadie los repita: la spec de EJ-N8.6 toma de la constitución que la fecha y el autor los pone el sistema (principio VII) | C1: en B no hay constitución (abajo). C4: la superficie no va en la constitución; su catálogo es un dato del alta de tramo y va en la spec |
| E2 | No aplica en este capítulo: el bacheo entra en [U-N8.3](#u-n8-3) y [U-N8.4](#u-n8-4), con la misma constitución; si pidiera una regla para todo el proyecto, se enmienda y sube la versión | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En la línea tradicional (B), las mismas decisiones están en el Plan de Trabajo y en la definición de terminado, que el equipo conoce; no hay un archivo que un agente lea antes de cada paso, y por eso este tema no tiene versión B<!-- etapa 6: ART §5.5, T-N8.2.1 -->. La tabla B ↔ C de [T-N8.1.1](#t-n8-1-1) trae la fila «Reglas de siempre», rotulada allí como inferencia.

#### 4. Ejemplos concretos

**EJ-N8.5 (AC).** Demuestra la constitución del proyecto vial, escrita por el agente a partir de diez principios. Precondiciones: el esqueleto EJ-N1.11 (AC, guía 1) en un repositorio git, preparado con Spec Kit (SK-0, [T-N8.0.5](#t-n8-0-5)); Claude Code instalado. Resultado esperado: `.specify/memory/constitution.md` con los principios, sin marcadores de la plantilla. Dónde: `Ejemplos/05-SDD/EJ-N8.5-Constitucion/`; la constitución, en `.specify/memory/constitution.md`, y las dos corridas, en `SALIDA.md`.

**El entorno de los ejemplos del capítulo**, el 9/12/2026: Spec Kit 1.4.9 (`specify-cli`, etiqueta `v1.4.9`, commit `37ab63b`), instalado con `uv` 0.13.13 sobre Python 3.13.18; git 2.47.3; el agente, Claude Code 2.1.310 con el modelo `claude-opus-5-5`, corrido sin interfaz interactiva (`claude -p`). Una corrida con un agente no es determinista: la misma consigna puede dar otro texto. Los datos del caso son ILUSTRATIVOS.

**SK-0, en la terminal** (lo explica [T-N8.0.5](#t-n8-0-5); acá, sólo las órdenes):

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.9
specify version
specify init --here --force --integration claude --script sh
```

**SK-1, en el chat del agente.** La consigna es lo que escribe el lector; va entera. Los diez puntos salen del Plan de Trabajo de la PPS: su tabla de decisiones técnicas, la forma de escribir los requisitos y la definición de terminado<!-- etapa 6: PC:L221, L229-L237, L338; PA:L239 -->. Que el orden regla → API → pantalla sea un principio de la constitución es criterio de esta guía; el orden lo da el Plan.

```text
/speckit-constitution Principios del sistema de activos viales del organismo (los datos del caso son ILUSTRATIVOS). Escribí la constitución en español.
1. Código abierto, sin excepciones: lenguaje, marco de trabajo y librerías.
2. Plataforma: C# sobre .NET 10, la versión de soporte extendido.
3. Arquitectura limpia: las reglas de negocio se escriben una vez, en el centro (Domain y Application), se prueban sin base ni pantalla, y las comparten el panel y la API. Las capas son las del esqueleto que ya está en el repositorio.
4. Regla, después API, después pantalla: cada caso de uso se expone en la API (ASP.NET Core Web API documentada con OpenAPI) y se prueba antes de construir su pantalla en el panel (Blazor en modo Interactive Server).
5. Datos en PostgreSQL con PostGIS.
6. Pruebas: unitarias de las reglas, y de integración contra PostgreSQL con PostGIS real, porque parte de las reglas viven en la base.
7. Trazabilidad: fecha y autor en toda escritura, sin depender de que el cliente los informe.
8. Los requisitos se escriben como historias con criterios «dado, cuando, entonces».
9. Definición de terminado: (1) los criterios de aceptación se demuestran ante un compañero; (2) la regla está en la capa de aplicación con pruebas unitarias; (3) está expuesta en la API y, si escribe, tiene su prueba de integración contra PostGIS antes de construir la pantalla; (4) está revisada, integrada, y el sistema levanta desde cero; (5) fecha y autor en toda escritura; (6) la documentación y el registro de avance están al día.
10. Empaquetado: base, API y panel en contenedores Docker, levantados juntos e iguales en cada equipo.
```

Un tramo de lo que escribió el agente (el archivo entero, en la carpeta del ejemplo):

```markdown
### VI. Pruebas unitarias y de integración contra PostGIS real

- Toda regla de Domain y Application tiene pruebas unitarias, sin base ni pantalla.
- Toda operación que escribe, y toda regla que dependa de la base, tiene pruebas de integración
  contra PostgreSQL con PostGIS real (en contenedor), nunca contra una base en memoria ni un
  sustituto, porque parte de las reglas viven en la base.
- La API se prueba como la ve quien la llama (en proceso, sin puerto).
- Una prueba que falla bloquea la integración del cambio.

Razón: una base simulada no ejecuta las restricciones ni las funciones espaciales; sólo la
base real demuestra que la regla se cumple.
```

```markdown
**Version**: 1.0.0 | **Ratified**: 2026-12-09 | **Last Amended**: 2026-12-09
```

**Lo que se ve** (la sesión entera, en `SALIDA.md`, §2):
- Los diez puntos quedaron en nueve principios, I a IX, y en dos secciones: «Pila y capas del esqueleto» y «Flujo de trabajo y definición de terminado», que copia el punto 9 con sus seis condiciones. Cierra «Governance»: cómo se enmienda y cómo se versiona (mayor, menor, parche). Los títulos de la plantilla, como «Core Principles», quedaron en inglés; el texto, en español.
- Antes de escribir, el agente leyó el esqueleto (`grep -H "ProjectReference" src/*/*.csproj`). Por eso el principio III describe la regla de dependencia como está en el código, y el informe pide confirmar una deducción: «en el esqueleto, `Tramos.Panel` solo referencia `Contracts`. Por eso redacté que el panel usa las reglas *a través de la API*». Confirmarla o corregirla es tarea de la persona.
- El informe deja dos dudas más: confirmar la licencia de algunos paquetes fijados en `Directory.Packages.props` frente al principio I, y dónde vive el registro de avance, que el repositorio todavía no tiene.
- El agente dejó un informe de impacto como comentario al principio del archivo, con la nota «se quita antes del commit». En la carpeta del ejemplo sigue adentro: quitarlo antes de incluir el archivo en el commit es tarea de la persona.

#### 5. Preguntas guía

- Querés agregar «la superficie es `Pavimentada` o `NoPavimentada`». ¿Va a la constitución o a la spec del alta de tramo?
  *Pista:* el primer «qué no es» del primer bloque de la parte 2, y la fila E1 de la parte 3.
- Un compañero propone el principio «El código debería ser prolijo». ¿Qué le falta para entrar a la constitución?
  *Pista:* la cita del comando en el segundo bloque de la parte 2.
- Leés la constitución de EJ-N8.5. ¿Qué deducción del agente tenés que confirmar antes de seguir, y contra qué archivos del repositorio la comprobás?
  *Pista:* el segundo punto de «Lo que se ve», en la parte 4.
- A la consigna de SK-1 le agregaste «y creá el proyecto de pruebas de tramos». ¿Qué hace el comando con ese pedido?
  *Pista:* el tercer «qué no es» del segundo bloque de la parte 2.
- ¿Cuándo no aplica? Cuando el proyecto ya tiene su constitución y la funcionalidad nueva no cambia ningún principio: no se vuelve a correr. Spec Kit tampoco la exige para planificar; esta guía la escribe porque el caso ya tiene sus decisiones en el Plan.
  *Pista:* la cita «only `/speckit.specify` is strictly required before `/speckit.plan`», en [T-N8.1.3](#t-n8-1-3), parte 2.

#### 6. Criterios de calidad

Los pares sin fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «Usamos buenas prácticas de pruebas» | «Toda regla de Domain y Application tiene pruebas unitarias, sin base ni pantalla» (principio VI de EJ-N8.5) |
| «El código del tramo tiene diez caracteres», en la constitución | Esa regla en la spec del alta de tramo; en la constitución, sólo lo que vale para todas las funcionalidades |
| Un principio sin su razón | Cada principio con «Razón:» |
| Los principios de ejemplo de otra herramienta o de otro proyecto | Los del propio proyecto, y se sabe de dónde sale cada uno (en el caso, del Plan) |
| Aceptar el archivo sin leer el informe del agente | Leer «Puntos a revisar» y confirmar o corregir cada deducción |
| Cambiar un principio y dejar la misma versión | Enmienda con su motivo, versión nueva y fecha de última enmienda |

**Antipatrones.** Una constitución que es una lista de deseos; meter en ella el stack o los datos de una sola funcionalidad; tratarla como el archivo de memoria del agente; pedirle en la misma consigna que construya algo; incluir el archivo en el commit con el comentario de borrador adentro.

**Puntos clave.**
- La constitución reúne lo que vale para todas las funcionalidades; lo de una sola va a su spec.
- Se escribe una vez por proyecto y se enmienda con versión.
- Cada principio es comprobable, con DEBE y su razón.
- La persona decide qué entra; el agente redacta y avisa lo que dedujo.

#### 7. Anexo

La constitución no tiene plantilla propia en esta guía: `specify init` copia la de Spec Kit a `.specify/templates/constitution-template.md`, y SK-1 la llena en `.specify/memory/constitution.md`. Sus campos, con la pregunta que completa cada uno:

| Campo de la plantilla | Pregunta que lo completa | En EJ-N8.5 |
| --- | --- | --- |
| `# [PROJECT_NAME] Constitution` | ¿De qué proyecto es? | «Constitución del Sistema de Activos Viales» |
| `## Core Principles`, con `### [PRINCIPLE_n_NAME]` y su descripción | ¿Qué vale para todas las funcionalidades, dicho de modo que se pueda comprobar? | Nueve principios, I a IX, cada uno con «Razón:» |
| `## [SECTION_2_NAME]` y `## [SECTION_3_NAME]` | ¿Qué más necesita el proyecto como regla: restricciones, flujo de trabajo? | «Pila y capas del esqueleto»; «Flujo de trabajo y definición de terminado» |
| `## Governance` | ¿Cómo se enmienda, cómo se versiona y quién revisa que se cumpla? | Enmienda escrita y revisada; versión mayor, menor o parche |
| `**Version**`, `**Ratified**`, `**Last Amended**` | ¿Qué versión es, y desde cuándo rige? | 1.0.0, 2026-12-09 |

**Lista de verificación.**
- [ ] Cada principio vale para todas las funcionalidades.
- [ ] Cada principio es comprobable y tiene su razón.
- [ ] Se sabe de dónde sale cada principio.
- [ ] No quedan marcadores `[…]` ni el comentario de borrador del agente.
- [ ] Las deducciones del informe del agente están confirmadas o corregidas.
- [ ] La versión y las fechas están puestas.

**Fuentes.** Consultadas el 9/12/2026.
- Spec Kit (GitHub), etiqueta `v1.4.9`: https://github.com/github/spec-kit/tree/v1.4.9. En esta sección: `README.md` (línea 105), `docs/reference/agentic-sdd.md` (línea 39), `templates/commands/constitution.md` (líneas 28-29 y 125), `templates/constitution-template.md` y `templates/plan-template.md` (línea 39).
- EJ-N8.5: `Ejemplos/05-SDD/EJ-N8.5-Constitucion/SALIDA.md`.

<!-- etapa 6: TR5 §3 (fila U-N8.2), §5 (sin archivo propio) y §9.1.5; RN8 §2 (T-N8.2.1); ART §5.5, T-N8.2.1 (guía de la pregunta «¿esta regla vale para todas…?»; B no aplica) -->

<a id="t-n8-2-2"></a>
### T-N8.2.2 Specify

Paso: SK-2 · Marca PPS: sin fuente en el Plan (ruta C: esencial) · Escenarios: E1 · Ejemplos: EJ-N8.6 (AC), EJ-N8.16 (Ext)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir la frase que pide una funcionalidad, a leer la spec que devuelve `/speckit.specify` sección por sección, y a encontrar lo que el agente supuso sin preguntar. También, por qué las pruebas se piden acá.

**Qué se necesita.** La constitución del proyecto ([T-N8.2.1](#t-n8-2-1)) y la frase de la funcionalidad. En el caso, la frase la da la historia HC-2 de `Caso-De-Estudio.md`.

La spec es el centro del método: dice qué debe hacer la funcionalidad y por qué, y todo lo que sigue (el plan, las tareas, el código y las pruebas) se contrasta con ella. Spec Kit la escribe a partir de una frase, con una plantilla de secciones fijas: historias con prioridad, escenarios «dado, cuando, entonces», requisitos, criterios de éxito y supuestos. El agente llena lo que la frase no dice, y ahí está el riesgo: lo supuesto se lee igual que lo decidido. Esta sección muestra la misma funcionalidad pedida de dos maneras, con una frase completa y con un pedido suelto, y lo que el agente supuso en cada caso.

#### 2. Definición

**¿Qué debe hacer el sistema, y por qué, sin decir cómo?**

**Respuesta: lo dice la spec de la funcionalidad, el archivo `specs/NNN-nombre/spec.md`, que escribe `/speckit.specify` (especificar) a partir de una frase.**

Resuelve que el comportamiento quede escrito antes del diseño y en palabras de quien lo pide. La referencia de Spec Kit: «Focus on the **what** and **why** — the user-facing behavior and goals — not the tech stack, which belongs in `/speckit.plan`» (el qué y el porqué, lo que ve el usuario; el stack va en el plan). El comando agrega para quién se escribe: «Written for business stakeholders, not developers». La plantilla tiene cuatro bloques, tres de ellos obligatorios: «User Scenarios & Testing», con historias priorizadas (P1, P2…), cada una con su prueba independiente («Independent Test») y sus escenarios de aceptación, más los casos borde; «Requirements», con los `FR-###` y las entidades; «Success Criteria», con los `SC-###`, medibles; y «Assumptions», los supuestos. Está copiada y comentada en `Plantilla-Spec.md` (parte 7). **Qué no es:**
- **Diseño.** Las tablas, las capas y los paquetes son del plan ([T-N8.3.1](#t-n8-3-1)).
- **El pedido suelto.** «Agregá el alta de tramos» produce una spec, pero el agente inventa casi todo (parte 4).
- **La historia de usuario de la línea tradicional.** En B, la historia con sus criterios la escribe la persona y la refina el equipo (guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->). Acá el agente escribe la spec desde una frase y la persona la revisa. La equivalencia entre las dos es una analogía, en la tabla B ↔ C de [T-N8.1.1](#t-n8-1-1).
- **Una sección «fuera de alcance».** La plantilla no la trae: lo que queda afuera va en los supuestos.
- **Un requisito suelto.** Un `FR-###` dice una sola capacidad; la spec las reúne con las historias, los escenarios, los criterios de éxito y los supuestos de la funcionalidad.

Dos términos de apoyo. Un **criterio de aceptación** es una condición que la funcionalidad tiene que cumplir para darse por hecha; en la spec se escribe como escenario «dado (*Given*) una situación, cuando (*When*) pasa algo, entonces (*Then*) se ve un resultado». Un **requisito funcional** es una capacidad que el sistema DEBE tener, dicha sin tecnología; en la spec lleva un id, `FR-001`, `FR-002`…

**Si la frase no dice algo, ¿qué hace el agente con ese hueco?**

**Respuesta: lo completa con una suposición, y sólo marca `[NEEDS CLARIFICATION]`, tres veces como máximo, lo que cambia mucho el alcance o la experiencia, admite varias lecturas y no tiene un valor por defecto razonable.**

Resuelve que la spec salga completa aunque la frase sea corta. Las instrucciones del comando dicen: «Make informed guesses based on context and industry standards» (completar con suposiciones razonables, según el contexto y la práctica habitual). Marca sólo si se cumplen las tres condiciones juntas: «The choice significantly impacts feature scope or user experience», «Multiple reasonable interpretations exist with different implications» y «No reasonable default exists» (la decisión cambia mucho el alcance o la experiencia; hay varias lecturas razonables, con consecuencias distintas; no hay un valor por defecto razonable). Y pone un tope: «LIMIT: Maximum 3 [NEEDS CLARIFICATION] markers total». La seguridad entra después, en el orden con que elige qué marcar: «scope > security/privacy > user experience > technical details». El costo es que una suposición queda escrita como si fuera una decisión. En EJ-N8.6, con la frase completa, el agente no marcó nada y supuso cuatro reglas que no salen del caso; la lista de control de la spec las dio por buenas. **Qué no es:**
- **Una pregunta a la persona.** Preguntar es clarify ([T-N8.2.3](#t-n8-2-3)). Specify sólo pregunta si dejó marcas.
- **La lista de control de la spec** (`checklists/requirements.md`). La escribe el mismo comando y revisa la forma (que no haya detalles de implementación, que los criterios se puedan medir), no si los datos coinciden con los del caso.

**Si el ciclo no tiene un paso para las pruebas, ¿dónde se piden?**

**Respuesta: en la frase de la funcionalidad, para que la spec las vuelva requisitos; si no, como TDD al pedir las tareas.**

Resuelve que las pruebas existan después. La plantilla de tareas de Spec Kit avisa: «Tests are OPTIONAL - only include them if explicitly requested in the feature specification» (las pruebas son opcionales: sólo entran si la spec las pide). El comando de tareas suma una sola salida más: «Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach» (o si la persona pide trabajar con TDD, primero la prueba, al correrlo). Esta guía las pide en la frase, para que queden escritas en la spec, con su criterio. En EJ-N8.6 la frase las pide, y la spec las convierte en cuatro requisitos, `FR-013` a `FR-016`. Con el pedido suelto, sobre el mismo repositorio y con la misma constitución, que tiene un principio de pruebas, la spec no pidió ninguna. Si esa constitución alcanza para que después aparezcan tareas de prueba queda SIN VERIFICAR: haría falta planificar y pedir las tareas (SK-4 a SK-6) sobre la spec del pedido suelto. **Qué no es:**
- **Converge.** No corre pruebas: contrasta el código con la spec, el plan y las tareas ([T-N8.4.4](#t-n8-4-4)).
- **Decir con qué se construye.** Pedir pruebas contra la base real nombra una tecnología. En EJ-N8.6 el agente lo dejó anotado como excepción en la lista de control: «FR-015 nombra PostgreSQL con PostGIS porque quien pidió la funcionalidad lo exige explícitamente para las pruebas de integración y la constitución (principios V y VI) lo fija».

El artefacto que deja esta sección es `spec.md`. La pregunta siguiente lo usa: qué quedó sin decidir en esa spec antes de planificar ([T-N8.2.3](#t-n8-2-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La spec del alta de tramo: tres historias, veinte criterios con su clase de prueba y dieciséis requisitos, cuatro de ellos de pruebas (EJ-N8.6). Su historia P1 es la que usa la prueba de punta a punta de [U-N8.4](#u-n8-4) | C1: en B, la historia HC-2 con sus criterios (abajo). C4: la superficie entra como requisito y su catálogo sale del caso; el agente supuso cinco valores (asfalto, hormigón, adoquín, ripio y tierra), y el catálogo del caso tiene dos, `Pavimentada` y `NoPavimentada` |
| E2 | No aplica en este capítulo: el bacheo cambia la spec por la vuelta de [T-N8.4.2](#t-n8-4-2) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En B, la historia HC-2 la escribe una persona, con sus criterios, y el equipo la refina antes de elegirla. En C, una frase con esa historia entra a `/speckit.specify`, y la spec que sale trae además requisitos, criterios de éxito y supuestos, que la persona revisa contra la hoja de requisitos del caso.

#### 4. Ejemplos concretos

**EJ-N8.16 (Ext).** Demuestra la forma de la spec. Precondiciones: ninguna; se lee. Resultado esperado: las secciones obligatorias y opcionales de la plantilla. Dónde: `templates/spec-template.md` de Spec Kit, en https://github.com/github/spec-kit/blob/v1.4.9/templates/spec-template.md; copiada y comentada en `Plantilla-Spec.md` de esta guía.

**EJ-N8.6 (AC).** Demuestra la spec del alta de tramo escrita desde una frase que pide las pruebas, y al lado, la misma funcionalidad pedida con un pedido suelto. Precondiciones: el repositorio de EJ-N8.5, con la constitución. Resultado esperado: `specs/001-alta-tramo/spec.md` y su lista de control, `checklists/requirements.md`. Dónde: `Ejemplos/05-SDD/EJ-N8.6-Spec-E1/`; la versión mala, en `version-mala/001-alta-tramos/`; las dos sesiones, en `SALIDA.md`. El entorno es el de EJ-N8.5 ([T-N8.2.1](#t-n8-2-1)).

**La frase**, que escribe el lector, en el chat del agente. Es la historia HC-2 del caso, dicha con otras palabras para la acción, más el pedido de las pruebas:

```text
/speckit-specify Como persona de carga, quiero dar de alta un tramo de una ruta con su código, su superficie y sus progresivas, para que quede en la red y se pueda consultar; cada criterio de aceptación tiene que quedar cubierto por una prueba automatizada que se pueda correr (unitaria para las reglas del tramo, y de integración contra PostgreSQL con PostGIS real para lo que se guarda), y la spec tiene que pedir esas pruebas.
```

**El pedido suelto**, en una copia del mismo repositorio:

```text
/speckit-specify Agregá el alta de tramos.
```

Un tramo de la spec que salió de la frase (entera, en la carpeta del ejemplo):

```markdown
### User Story 1 - Dar de alta un tramo válido (Priority: P1)
...
**Independent Test**: se da de alta un tramo con datos válidos y se verifica que queda guardado
con los mismos datos, con fecha y autor asignados por el sistema.

**Acceptance Scenarios**:

1. **CA-1.1** [U][I] — **Dado** que no existe en la red ningún tramo con el código `RN3-T001`,
   **cuando** la persona de carga da de alta el tramo `RN3-T001` de la ruta `RN 3`, con
   superficie «asfalto», progresiva inicial 12,350 km y progresiva final 18,900 km, **entonces**
   el alta se acepta y el tramo queda guardado en la red con exactamente esos datos.
...
- **FR-013**: Cada criterio de aceptación de esta especificación (`CA-1.1` a `CA-3.4`) DEBE
  quedar cubierto por al menos una prueba automatizada que se pueda ejecutar con un único
  comando, y cada prueba DEBE nombrar el criterio que cubre para poder trazarla.
```

Las dos specs, medidas con `wc -c` y `grep -c` (`SALIDA.md`, §3):

| | Frase con las pruebas | Pedido suelto |
| --- | --- | --- |
| Tamaño | 14.206 bytes | 10.022 bytes |
| Escenarios «dado, cuando, entonces» | 20, de `CA-1.1` a `CA-3.4`, cada uno marcado `[U]` (unitaria) o `[I]` (integración) | 11 |
| Requisitos `FR-…` | 16 | 13 |
| Requisitos de pruebas | `FR-013` a `FR-016` | ninguno |
| `[NEEDS CLARIFICATION]` | 0 | 3 |

**Lo que se ve:**
- Las pruebas están porque la frase las pidió. Con el pedido suelto no hay ningún requisito de pruebas.
- Con el pedido suelto, el agente inventó los datos del tramo (un trazado como línea, una denominación, observaciones) y dejó tres marcas `[NEEDS CLARIFICATION]`, con preguntas de opciones.
- Con la frase, el agente no preguntó nada: listó seis decisiones en su informe como «Decisiones que tomé por mi cuenta». Cuatro son reglas que no salen de la hoja de requisitos del caso: tres la contradicen y la cuarta agrega una regla que el caso no trae:

| Lo que supuso el agente | Lo que dice el caso (HC-2, el diccionario y el catálogo) |
| --- | --- |
| Código de 1 a 20 caracteres: letras, dígitos y guion | Exactamente 10: los 6 de la ruta y 4 dígitos de orden |
| La ruta, un texto que se carga con el tramo (`RN 3`) | Los 6 primeros caracteres del código, y la ruta tiene que existir |
| Cinco superficies | Dos: `Pavimentada` y `NoPavimentada` |
| Tramos de la misma ruta sin superponerse | El caso no trae esa regla; en EJ-N8.7, la respuesta del practicante es que no se controla en esta versión |

- La lista de control de la spec dio 16 de 16 igual, y anotó una sola excepción: PostGIS en `FR-015`.
- La spec dice `Feature Branch: 001-alta-tramo`, pero no se creó ninguna rama: en Spec Kit 1.4.9 la rama la crea una extensión que no se instaló («Branch creation is handled by the `before_specify` hook (git extension)»). La carpeta y `.specify/feature.json`, que apunta a ella, las crea el comando igual.
- Los títulos de la plantilla quedaron en inglés y el contenido, en español, como la frase y la constitución.

#### 5. Preguntas guía

- Vas a especificar la consulta de tramos (HC-3). ¿Qué le agregás a la frase de la historia para que la spec pida las pruebas?
  *Pista:* el tercer bloque de la parte 2, y la frase de EJ-N8.6 en la parte 4.
- Recibiste una spec con cero marcas `[NEEDS CLARIFICATION]` y la lista de control en 16 de 16. ¿Ya la podés planificar? ¿Qué revisás antes?
  *Pista:* el segundo bloque de la parte 2 y la tabla «Lo que supuso el agente», en la parte 4.
- Un compañero escribió en un requisito «el alta se guarda con Entity Framework en la tabla `tramos`». ¿Qué está mal, y a qué paso lo mandás?
  *Pista:* el primer «qué no es» del primer bloque de la parte 2.
- ¿Dónde anotás que el alta desde QGIS queda fuera de esta funcionalidad?
  *Pista:* el último «qué no es» del primer bloque de la parte 2.
- ¿Cuándo no aplica? A un cambio chico que no cambia el comportamiento, como un texto o un nombre interno: ahí una spec sobra. Spec Kit dice que un cambio chico puede quedar en un issue y un PR; qué son y cómo decidirlo es tema de [T-N8.0.3](#t-n8-0-3).
  *Pista:* la cita de `agentic-sdlc.md` en [T-N8.0.3](#t-n8-0-3).

#### 6. Criterios de calidad

Los dos primeros pares salen de EJ-N8.6; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «Agregá el alta de tramos.» | Rol, acción, para qué y las pruebas pedidas, en una frase (la de EJ-N8.6) |
| Una spec sin ningún requisito de pruebas | `FR-013` a `FR-016`: cada criterio con su prueba, de qué clase y que falle bloquea la integración |
| «El sistema guarda el tramo en la tabla `tramos` con EF Core» | «El sistema DEBE permitir a una persona de carga autenticada dar de alta un tramo…» |
| Escenarios sin datos («cuando el código es inválido, falla») | Escenario con dato de partida, acción y resultado que se puede ver (`CA-1.1`) |
| Los supuestos del agente aceptados porque la lista de control da verde | Cada dato comparado con la hoja de requisitos; lo que no coincide, a clarify |
| «Fuera de alcance» como sección inventada | Lo que queda afuera, en «Assumptions» |

**Antipatrones.** Pedir la funcionalidad con un verbo y un sustantivo; dejar que la spec nombre tablas, clases o paquetes; olvidar las pruebas y esperar que aparezcan después; tomar la lista de control como aprobación; repetir en la spec lo que ya fija la constitución.

**Puntos clave.**
- La spec dice el qué y el porqué; el cómo va al plan.
- El agente completa lo que la frase no dice: lo supuesto hay que buscarlo.
- Las pruebas se piden en la frase, o como TDD al pedir las tareas; si nadie las pide, no aparecen.
- La lista de control revisa la forma, no los datos del caso.

#### 7. Anexo

La plantilla es un archivo de la guía: `Plantilla-Spec.md` trae `templates/spec-template.md` de Spec Kit `v1.4.9` copiada sin cambios, con la licencia MIT de GitHub al pie, la pregunta que completa cada sección y lo que esa sección dice en la spec del alta de tramo. Lo esencial, para revisar una spec:

| Sección | Pregunta que la completa |
| --- | --- |
| Historia (`User Story n`, con prioridad) | ¿Qué recorrido de un usuario entrega valor por sí solo, y cuál importa más? |
| `Independent Test` | ¿Cómo se prueba esta historia sola? |
| `Acceptance Scenarios` | ¿Qué dato, qué acción y qué resultado se puede ver? Uno por regla |
| `Functional Requirements` | ¿Qué capacidad DEBE tener el sistema, sin tecnología? |
| `Success Criteria` | ¿Cómo se mide que la funcionalidad sirve? |
| `Assumptions` | ¿Qué se dio por supuesto, y qué queda afuera? |

**Lista de verificación.**
- [ ] La frase trae rol, acción, para qué y las pruebas pedidas.
- [ ] Cada historia tiene prioridad, su prueba independiente y sus escenarios.
- [ ] Ningún requisito nombra lenguaje, marco ni estructura de código, salvo una excepción anotada.
- [ ] Están los requisitos de pruebas.
- [ ] Cada dato del caso coincide con la hoja de requisitos, o está anotado para clarify.
- [ ] Lo que queda afuera está en los supuestos.

**Fuentes.** Las de [T-N8.2.1](#t-n8-2-1), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `templates/spec-template.md` (EJ-N8.16), `docs/reference/agentic-sdd.md` (línea 53), `templates/commands/specify.md` (líneas 127-133, 282 y 288), `templates/tasks-template.md` (línea 12) y `templates/commands/tasks.md` (línea 148). EJ-N8.6: `Ejemplos/05-SDD/EJ-N8.6-Spec-E1/SALIDA.md`. La plantilla comentada: `Guias/05-Desarrollo-Con-SDD/Plantilla-Spec.md`. El caso: `01-Marco-De-Referencia/Caso-De-Estudio.md`, HC-2.

<!-- etapa 6: TR5 §3 (fila U-N8.2) y §5 (Plantilla-Spec.md, parte 7); RN8 §2 (T-N8.2.2, identificadora nueva) y §7; TR5 §9.1.2 (la constitución y las pruebas); I2-F2 (specify.md y clarify.md, leídas por IS) -->

<a id="t-n8-2-3"></a>
### T-N8.2.3 Clarify

Paso: SK-3 (opcional) · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1 · Ejemplos: EJ-N8.7 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A correr `/speckit.clarify` sobre una spec, a responder sus preguntas con la hoja de requisitos a mano, y a leer su informe: qué cambió, qué quedó pendiente y si hace falta otra vuelta antes del plan.

**Qué se necesita.** La spec de la funcionalidad ([T-N8.2.2](#t-n8-2-2)) y lo que el caso dice de ella: en E1, la historia HC-2, el diccionario del tramo, el catálogo de superficie y la matriz de permisos de `Caso-De-Estudio.md`.

La spec del alta de tramo salió completa y con la lista de control en verde, y aun así tenía cuatro reglas que no salen del caso. Clarify es el paso que cierra lo que quedó sin decidir: el agente relee la spec, elige hasta cinco preguntas sobre lo que encuentra incompleto, te las hace de a una y escribe cada respuesta en la misma spec. Una regla que el agente escribió con firmeza puede no parecerle una duda: la corrección la trae la persona, con la hoja de requisitos. Es opcional, pero conviene correrlo antes del plan: diseñar sobre una regla equivocada obliga a rehacer el diseño. Cinco preguntas no siempre alcanzan, y el informe dice qué quedó afuera.

#### 2. Definición

**¿Qué quedó sin decidir en la spec, y quién lo detecta antes de construir?**

**Respuesta: lo detecta clarify (aclarar), `/speckit.clarify`: el agente revisa la spec, hace hasta cinco preguntas, la persona responde y cada respuesta queda escrita en la spec.**

Resuelve que las dudas se cierren cuando cambiar una regla cuesta una línea de texto y no un diseño. La descripción del comando: «Identify underspecified areas in the current feature spec by asking up to 5 highly targeted clarification questions and encoding answers back into the spec» (encontrar lo que la spec deja sin precisar, con hasta cinco preguntas puntuales, y escribir las respuestas en la spec). Las respuestas quedan en una sección nueva, `## Clarifications`, con una subsección por sesión, `### Session AAAA-MM-DD`, y además corrigen las historias, los requisitos y los supuestos que tocan.

Qué pregunta, lo decide la revisión que hace el comando: clasifica cada categoría (alcance, datos, errores, seguridad…) como «Clear / Partial / Missing», y saca las preguntas sólo de las que quedan «Partial or Missing». Una regla que la spec dice con firmeza, aunque sea un supuesto equivocado, puede quedar como resuelta. En EJ-N8.7 las cuatro reglas supuestas se corrigieron porque la persona trajo las respuestas de la hoja de requisitos y la consigna pedía tratar como pregunta todo supuesto que las contradijera. Si clarify las habría preguntado sin esa consigna queda SIN VERIFICAR. **Qué no es:**
- **Revisar el código.** Todavía no hay código: clarify trabaja sobre la spec.
- **Las marcas de specify.** `[NEEDS CLARIFICATION]` también señala lo que falta decidir, pero lo pone specify mientras escribe, tres veces como máximo, y no pregunta ([T-N8.2.2](#t-n8-2-2)). Clarify revisa la spec ya escrita, haya marcas o no, y pregunta.
- **Checklist ni analyze.** Checklist (SK-5) revisa si los requisitos están bien escritos, y analyze (SK-7), si la spec, el plan y las tareas dicen lo mismo; los dos corren más adelante ([T-N8.3.4](#t-n8-3-4)). La lista de control que deja specify, `checklists/requirements.md`, es otra: viene con la spec y clarify la vuelve a evaluar.
- **Que el agente decida.** El agente elige qué preguntar y propone opciones; la respuesta es de la persona. En EJ-N8.7, lo que las respuestas no contestaban el agente lo dejó pendiente, como le pedía la consigna.

**Se terminaron las preguntas y todavía hay dudas: ¿qué hacés antes de planificar?**

**Respuesta: otra vuelta de clarify, enfocada en lo que quedó pendiente; o llevás la duda al plan sabiendo que sube el riesgo de rehacer.**

Resuelve que el límite de cinco preguntas no deje dudas escondidas. La referencia de Spec Kit lo prevé: «Run it as many times as needed before planning, each time tackling a different area» (correrlo las veces que haga falta antes del plan, cada vez sobre un área distinta), y admite un foco como argumento: `/speckit.clarify Focus on…`. El comando avisa qué pasa si se saltea: «If the user explicitly states they are skipping clarification (e.g., exploratory spike), you may proceed, but must warn that downstream rework risk increases» (se puede seguir, pero con la advertencia de que aumenta el riesgo de rehacer). **Qué no es:** esperar a que la lista de control dé verde. En EJ-N8.7 la lista bajó de 16 a 13 ítems aprobados después de aclarar, y las reglas del caso quedaron corregidas. Los tres ítems que bajaron piden dos decisiones distintas: los pendientes, otra vuelta; los códigos de respuesta que entraron a la spec, una decisión de la persona (parte 4).

El artefacto que deja esta sección es la spec corregida, con su sección `## Clarifications`. La usa el plan, que agrega la tecnología ([T-N8.3.1](#t-n8-3-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Corrige las cuatro reglas que el agente había supuesto en el alta de tramo, y suma los permisos y las respuestas de la API (EJ-N8.7) | C1: en B no aplica (abajo). C4: la superficie queda como el catálogo, `Pavimentada` o `NoPavimentada`, comparada tal como está escrita |
| E2 | No aplica en este capítulo: el cambio del bacheo entra por la spec en [U-N8.4](#u-n8-4) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. Este tema no tiene versión B<!-- etapa 6: ART §5.5, T-N8.2.3 -->: en la línea tradicional no hay un agente que interrogue la historia. La tabla B ↔ C de [T-N8.1.1](#t-n8-1-1) pone clarify junto al refinamiento de la guía 3, como analogía: los dos cierran dudas antes de construir, pero en el refinamiento pregunta el equipo.

#### 4. Ejemplos concretos

**EJ-N8.7 (AC).** Demuestra clarify sobre la spec de EJ-N8.6, con las respuestas del practicante escritas antes de la sesión. Precondiciones: el repositorio de EJ-N8.6 y el archivo de respuestas. Resultado esperado: la spec con su sección `## Clarifications`, las historias y los requisitos corregidos, y un informe de lo que quedó pendiente. Dónde: `Ejemplos/05-SDD/EJ-N8.7-Clarify-E1/`; la spec aclarada, en `specs/001-alta-tramo/spec.md`; la sesión, en `SALIDA.md`. El entorno es el de EJ-N8.5 ([T-N8.2.1](#t-n8-2-1)).

**Cómo se corre.** En una sesión interactiva, el lector escribe en el chat del agente:

```text
/speckit-clarify
```

y contesta cada pregunta cuando aparece. La corrida del ejemplo fue sin interfaz interactiva, así que las respuestas se escribieron antes, sin ver las preguntas, a partir de la hoja de requisitos del caso, y se le pasaron al agente. Las respuestas, que son lo que escribe el lector (`respuestas-clarify.md`, ILUSTRATIVO):

```markdown
# Respuestas del practicante para clarify (ILUSTRATIVO)

Escritas antes de correr /speckit-clarify, sin ver sus preguntas. Salen de la hoja de requisitos del caso (la historia del alta del tramo, el diccionario v1, el catálogo de superficie y la matriz de permisos). Los datos son inventados.

1. **Código del tramo.** Exactamente 10 caracteres: los 6 primeros son el código de su ruta y los 4 últimos, dígitos de orden. El código de ruta es `RN`, `RH` o `RI` seguido de cuatro dígitos. Antes de validar se quitan los espacios del principio y del final y se pasa a mayúsculas (`rn99990040` se acepta y se guarda `RN99990040`). Ejemplo válido: `RN99990040`; inválidos: `RX12`, `RN9999004` (9 caracteres).
2. **La ruta.** No se carga aparte: son los 6 primeros caracteres del código, y tiene que existir. Si no existe (por ejemplo, `RN12340010`), el alta se rechaza como una regla más, igual que el código repetido.
3. **Código repetido.** No se puede repetir en todo el sistema. Si ya existe, el alta se rechaza y el mensaje dice que el código ya existe.
4. **Superficie.** Un valor del catálogo: `Pavimentada` o `NoPavimentada`, con esa palabra exacta (sin pasarla a mayúsculas ni recortarla). Otro valor se rechaza sin guardar nada.
5. **Progresivas.** En kilómetros, con hasta tres decimales (resolución de un metro). La de origen no puede ser negativa; la de destino tiene que ser mayor que la de origen (igual o menor se rechaza). La longitud no se carga: es destino menos origen.
6. **Que se superpongan tramos de la misma ruta** no se controla en esta versión.
7. **Quién puede.** Sólo el usuario de carga. Uno de consulta recibe «sin permiso» (403) y uno sin identificar, «no identificado» (401). El panel pasa por la API, así que vale igual para los dos.
8. **Respuestas de la API.** Alta correcta: 201. Pedido mal formado o sin un dato obligatorio: 400. Una regla del alta que no se cumple (código repetido, ruta que no existe, progresivas): 422. En ningún rechazo se guarda nada.
9. **Fecha y autor.** Los pone el servidor al guardar: la fecha y hora, y el nombre de la cuenta que hizo el alta. Nunca salen del cuerpo del pedido.
10. **Qué se ve después del alta.** El tramo se puede consultar con su código, ruta, superficie, progresivas y longitud.
11. **Fuera de alcance.** Geometría, baja, modificación, bacheos y el alta desde QGIS.
12. **Pruebas.** Una o más pruebas por criterio de aceptación: unitarias para las reglas del tramo y del alta, y de integración contra PostgreSQL con PostGIS real para lo que se guarda (código único, ruta que existe). Cada prueba nombra el criterio que cubre.
```

La consigna de la corrida fue el comando, una instrucción para usar ese texto y el texto entre dos líneas `---`. La instrucción, literal: «Sin interfaz interactiva: no puedo contestarte en vivo. Las respuestas del practicante, escritas antes de esta sesión, están abajo, entre las líneas «---». Para cada pregunta que te hagas, tomá la respuesta de ese texto y registrala en la spec como pide el comando. Si un supuesto de la spec contradice esas respuestas, tratalo como una pregunta más y aplicá la respuesta. Si una pregunta no tiene respuesta en el texto, no la contestes vos: dejala como pendiente en el informe final.»

Lo que agregó clarify a la spec, literal:

```markdown
## Clarifications

### Session 2026-12-09

- Q: ¿Qué formato tiene el código del tramo y cómo se relaciona con la ruta a la que pertenece? → A: Exactamente 10 caracteres: los 6 primeros son el código de la ruta (`RN`, `RH` o `RI` seguido de cuatro dígitos) y los 4 últimos, dígitos de orden. Antes de validar se quitan los espacios del principio y del final y se pasa a mayúsculas. La ruta no se carga aparte: se toma del código y tiene que existir; si no existe, el alta se rechaza como una regla más, igual que el código repetido.
- Q: ¿Qué valores de superficie se admiten y cómo se comparan con lo que se carga? → A: Sólo `Pavimentada` o `NoPavimentada`, con esa palabra exacta (sin pasarla a mayúsculas ni recortarla); cualquier otro valor se rechaza sin guardar nada.
- Q: ¿Se controla que dos tramos de la misma ruta superpongan sus progresivas? → A: No, en esta versión no se controla.
- Q: ¿Quién puede dar de alta un tramo y qué recibe quien no puede? → A: Sólo el usuario de carga. Un usuario de consulta recibe «sin permiso» (403) y uno sin identificar, «no identificado» (401). El panel pasa por la API, así que vale igual para los dos.
- Q: ¿Qué respuesta devuelve la API según el resultado del alta? → A: Alta correcta: 201. Pedido mal formado o sin un dato obligatorio: 400. Una regla del alta que no se cumple (código repetido, ruta que no existe, progresivas): 422. En ningún rechazo se guarda nada.
```

Para ver todo lo que cambió, en el repositorio de trabajo del ejemplo, donde la spec de SK-2 y la aclarada quedaron cada una en su commit (las órdenes, en `SALIDA.md`, §3; la salida se comprobó el 9/12/2026 en un repositorio nuevo con los dos árboles):

```bash
git diff --stat HEAD~1 HEAD
```

```text
 specs/001-alta-tramo/checklists/requirements.md |   6 +-
 specs/001-alta-tramo/spec.md                    | 194 +++++++++++++-----------
 2 files changed, 108 insertions(+), 92 deletions(-)
```

Si no hiciste un commit después de cada paso, comparás las dos carpetas de los ejemplos, desde la de EJ-N8.7 (la orden de su `README.md`):

```bash
diff -u ../EJ-N8.6-Spec-E1/specs/001-alta-tramo/spec.md specs/001-alta-tramo/spec.md
```

**Lo que se ve** (el informe entero del agente, en `SALIDA.md`, §2):
- Las cinco preguntas cubren las cuatro reglas que el agente había supuesto en SK-2, más los permisos y las respuestas de la API. Las cuatro reglas cayeron porque las respuestas venían de la hoja y la consigna pedía tratar como pregunta cada supuesto que las contradijera (el párrafo «Qué pregunta, lo decide…», en la parte 2). El agente dijo que las respuestas 3, 9 y 12 ya coincidían con la spec y no hizo falta preguntarlas.
- Además de la sección nueva, cambió requisitos: entre otros, `FR-002` (el código, ahora de diez caracteres), `FR-004` (la ruta sale del código y tiene que existir), `FR-005` (el catálogo) y `FR-007` (la superposición no se controla); y sumó `FR-017` (permisos) y `FR-018` (201, 400 y 422). El cambio llegó a los requisitos de pruebas: `FR-014` y `FR-015` ya no nombran la superposición. Para la lista entera, la comparación de arriba.
- El informe deja tres pendientes que las respuestas no resuelven: si un código mal formado o una superficie fuera del catálogo devuelven 400 o 422; qué se devuelve cuando un pedido tiene problemas de las dos clases; y si la consulta por ruta entra en esta funcionalidad. Señala una diferencia con la respuesta 10 (qué muestra la consulta) y la respuesta 11 sin cargar entera: faltan los bacheos y el alta desde QGIS en lo que queda afuera. Los tres se resuelven según el caso, con la frontera de [U-N5.3](#u-n5-3)<!-- etapa 6 --> (guía 2): lo que no cumple la forma del contrato es 400, y lo que viola una regla del alta es 422. En la cadena los resolvió una segunda vuelta de clarify, con respuestas sacadas de la hoja: la superficie fuera del catálogo es 400, porque la valida el contrato; el código con formato inválido es 422, porque su formato es una regla del dominio; con problemas de las dos clases, primero la forma; y la consulta entra (EJ-N8.8, `SALIDA.md`, §1).
- La lista de control pasó de 16 a 13 ítems aprobados, y el agente dijo por qué. Desmarcó dos ítems de detalles de implementación, «No implementation details (languages, frameworks, APIs)» y «No implementation details leak into specification», porque la spec ahora nombra los códigos 201, 400, 401, 403 y 422: «Lo pediste vos, pero la nota de excepción del checklist sólo cubre PostGIS». El tercero, «Requirements are testable and unambiguous», por los pendientes. Los dos primeros piden una decisión de la persona: anotar la excepción, como la de PostGIS, o llevar los códigos al contrato de la API, que es diseño y lo escribe el plan ([T-N8.3.1](#t-n8-3-1); criterio de esta guía, con la referencia: el stack «belongs in `/speckit.plan`»).
- El agente cierra recomendando otra vuelta de clarify antes del plan. Es lo que pide la referencia (segundo bloque de la parte 2).

#### 5. Preguntas guía

- Clarify te pregunta si dos tramos de la misma ruta pueden superponerse. ¿Dónde buscás la respuesta antes de contestar?
  *Pista:* el «Qué se necesita» de la parte 1; en el caso, el diccionario del tramo.
- Después de clarify, la lista de control de la spec bajó de 16 a 13. ¿Qué ítems bajaron, y qué decisión pide cada uno?
  *Pista:* el cuarto punto de «Lo que se ve», en la parte 4, y el «qué no es» del segundo bloque de la parte 2.
- El informe dice que un código mal formado no tiene definido si responde 400 o 422. ¿Dónde está la respuesta, qué corrés y con qué argumento?
  *Pista:* en el caso, el párrafo de estado de HC-2 y la columna «Dónde se valida» del diccionario del tramo (§4.3); para la orden, la cita de la referencia en el segundo bloque de la parte 2.
- ¿En qué se diferencia lo que hace clarify de lo que hará analyze más adelante?
  *Pista:* el segundo «qué no es» del primer bloque de la parte 2.
- ¿Cuándo no aplica? Cuando la spec no tiene nada sin decidir que cambie el plan; el paso es opcional. Si se saltea con dudas, el propio comando advierte que sube el riesgo de rehacer.
  *Pista:* la cita de `clarify.md` en el segundo bloque de la parte 2.

#### 6. Criterios de calidad

Los pares sin fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| Contestar de memoria | Contestar con la hoja de requisitos a mano (en E1, HC-2, el diccionario, el catálogo y la matriz de permisos) |
| Dejar que el agente elija la respuesta que propone | Elegir la opción, o escribir otra, y que quede en `## Clarifications` |
| Pasar al plan con pendientes en el informe | Otra vuelta de clarify enfocada en lo pendiente, o la decisión escrita en la spec |
| Leer sólo la sección `## Clarifications` | Revisar también los requisitos y escenarios que clarify cambió (`git diff`) |
| Tomar la lista de control en verde como fin | Leer el informe: pendientes, diferencias y respuestas sin cargar |

**Antipatrones.** Saltear clarify porque la spec «no tiene marcas»; contestar sin la hoja de requisitos; pedirle al agente que decida él lo que falta; correr el plan con el informe sin leer.

**Puntos clave.**
- Clarify pregunta por lo que encuentra incompleto en la spec; lo que el agente supuso con firmeza lo corrige la persona, con la hoja de requisitos.
- Hasta cinco preguntas por vuelta; se corre las veces que haga falta antes del plan.
- Las respuestas quedan en la spec, con fecha, y corrigen lo que tocan.
- La persona responde; el agente pregunta y escribe.

#### 7. Anexo

Clarify no tiene plantilla propia: escribe en la spec. Lo que deja, con la pregunta que completa cada parte:

| Parte | Pregunta que la completa | En EJ-N8.7 |
| --- | --- | --- |
| `## Clarifications` | ¿Hubo preguntas sobre esta spec? | Una sección, después del encabezado |
| `### Session AAAA-MM-DD` | ¿Cuándo se respondieron? | `Session 2026-12-09` |
| `- Q: … → A: …` | ¿Qué se preguntó y qué se respondió? Una línea por respuesta | Cinco |
| Los cambios en historias, requisitos y supuestos | ¿Qué partes de la spec contradecían la respuesta? | Nueve requisitos cambiados, de `FR-001` a `FR-015`, entre ellos dos de pruebas (`FR-014` y `FR-015`); `FR-017` y `FR-018`, nuevos |

Para una corrida sin interfaz interactiva, como la del ejemplo, la hoja de respuestas se escribe antes, una respuesta por tema del caso, con el formato de `respuestas-clarify.md`: tema en negrita, la regla y un ejemplo válido y uno inválido (criterio de esta guía).

**Lista de verificación.**
- [ ] Cada respuesta salió de la hoja de requisitos, no de lo que propuso el agente.
- [ ] `## Clarifications` tiene una línea por respuesta, con la fecha de la sesión.
- [ ] Los requisitos y escenarios que contradecían una respuesta están corregidos.
- [ ] El informe no deja pendientes, o hay otra vuelta de clarify para ellos.
- [ ] Lo que queda afuera está completo en los supuestos.

**Fuentes.** Las de [T-N8.2.1](#t-n8-2-1), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `templates/commands/clarify.md` (líneas 2, 60, 73, 125, 130, 141 y 185-186) y `docs/reference/agentic-sdd.md` (líneas 53, 55, 63 y 66). EJ-N8.7: `Ejemplos/05-SDD/EJ-N8.7-Clarify-E1/SALIDA.md` y `respuestas-clarify.md`. El caso: `01-Marco-De-Referencia/Caso-De-Estudio.md`, HC-2.

<!-- etapa 6: TR5 §3 (fila U-N8.2) y §5 (clarify sin registro aparte); RN8 §2 (T-N8.2.3) y §7 (EJ-N8.7 con SK-3); ART §5.5, T-N8.2.3 (identificadora; B no aplica) -->
