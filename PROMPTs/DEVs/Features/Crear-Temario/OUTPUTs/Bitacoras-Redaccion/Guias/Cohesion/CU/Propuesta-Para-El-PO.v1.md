# Casos de uso en la guía 3: propuesta

20/12/2026. Pedido: «nos faltó integrar la temática de casos de uso en la parte de diseño de software». Hoy «caso de uso» es la clase de la capa de aplicación (guía 1, T-N1.5.1) y una lista de situaciones del issue de entrada (guía 8, T-N14.3.2). Nadie enseña a escribir uno, y la tarea 1 del Plan de Trabajo pide «registrar los casos de uso actuales» (citada en T-N7.3.2).

**Índice.** 1 Dónde va · 2 Qué enseña · 3 Dos ejemplos · 4 Lo que se toca alrededor · 5 Consulta suelta · 6 Con los demás temas · 7 Lo que decidís vos

**Palabras.** *Caso de uso*: «A UseCase specifies a set of actions performed by its subjects, which yields an observable result that is of value for one or more Actors». *Actor*: «a role played by a user or any other system» (UML 2.5.1, cap. 18). *Escenario*: un recorrido del caso, el principal o una extensión (alternativa o excepción). *Include*: un caso usa siempre a otro; *extend*: otro se le agrega sólo bajo una condición (UML). *Regla de negocio*: condición del organismo que el sistema hace cumplir.

## 1. Dónde va y con qué marca
Unidad nueva **U-N7.9 Casos de uso** (U-N7.8 está reservada), ubicada entre U-N7.3 y U-N7.4; como U-N7.7 antes de U-N7.6, la ubicación da el orden.

| Tema | Marca PPS | Porqué |
|---|---|---|
| T-N7.9.1 Actor y diagrama | esencial | tarea 1; «Un fundamento que el Plan exige nunca va como opcional» (temario, U-N1.9) |
| T-N7.9.2 Especificación | esencial | registrar un caso es escribir su flujo |
| T-N7.9.3 Caso de uso e historia | complementario | ordena, sin entregable propio |
| T-N7.9.4 Del caso de uso a la clase | complementario | lo esencial ya está en T-N1.5.1 |

Implica sumar los temas 1 y 2 a la ruta de la PPS (RL-4), junto a T-N7.3.2. La cadena SDD de Lab-Documentos (Metodologia-Prompting-SDD-Guide, §12: necesidad → CU → RN → ADR → historia) pone el caso antes de las historias; aquí va después porque HC-1 a HC-14 ya están escritas y el caso las detalla. T-N7.9.3 muestra los dos sentidos; el orden lo decidís vos (§7).

## 2. Qué enseña
- **T-N7.9.1** «¿Quién usa el sistema y para qué?» Actor principal y secundario: los usuarios de los ejemplos del marco (§4: consulta, carga, analista, administrador, técnico QGIS) u otro sistema; el practicante y el tutor de esa tabla no son actores del caso; diagrama con límite del sistema, include y extend.
- **T-N7.9.2** «¿Cómo escribo un caso de uso?» `Plantilla-Caso-De-Uso.md`: nombre (verbo + objeto), actor, nivel, precondiciones, garantías (poscondiciones, si sale bien y si falla), flujo principal, extensiones, reglas de negocio, historia de origen. Base: Cockburn, «Use 3 to 9 steps», «list the extension conditions», «preconditions and guarantees». Criterio propio (sin cita verificada): lo que el sistema comprueba es una extensión, no una precondición.
- **T-N7.9.3** «¿Historia o caso de uso?» La historia dice quién y para qué, con criterios; el caso, cómo transcurre y qué pasa si falla. Use-Case 2.0 los une: «light, agile, and lean-inspired by user stories». Sus *slices* (partes del caso que van al backlog) no se pudieron verificar en una fuente abierta.
- **T-N7.9.4** «¿Qué clase escribo?» Cada caso de nivel usuario termina en un Command y su Handler del mismo nombre (T-N1.5.1); el actor llega por la API o el panel.

## 3. Dos ejemplos (EJ-N7.12 y EJ-N7.13)
```mermaid
flowchart LR
  C[Carga] --> A([Dar de alta un tramo])
  Q[Consulta] --> V([Consultar un tramo])
```
**Alta de tramo** (HC-2). Actor: carga. Pre: sesión de carga. Garantías: queda registrado y se consulta; si falla, nada se guarda. Flujo: 1 carga da código, superficie y progresivas; 2 el sistema valida la forma; 3 verifica que la ruta existe y el código no se repite; 4 guarda y devuelve el identificador. Extensiones: 2a falta un dato o superficie fuera del catálogo; 2b código sin formato; 2c destino ≤ origen; 3a ruta inexistente; 3b código repetido. Clase: `AltaDeTramoHandler` (EJ-N1.13).

```mermaid
flowchart LR
  C[Carga] --> B([Dar de alta un bacheo])
  B -. include .-> T([Buscar el tramo])
```
**Alta de bacheo** (HC-5). Actor: carga. Pre: sesión de carga. Garantía: queda detectado, colgado del tramo. Flujo: 1 carga da tramo, progresiva y área; 2 el sistema busca el tramo; 3 crea el bacheo; 4 guarda. Extensiones: 2a tramo inexistente; 3a progresiva fuera (dice el rango); 3b área ≤ 0. Clase: `AltaDeBacheoHandler` (EJ-N4.11). El caso de estudio (§3.2) aún dice «A CONSTRUIR» de este handler: hay que corregirlo.

## 4. Lo que se toca alrededor
LG-03: un nodo entre U-N7.3 y U-N7.4. Glosario: caso de uso, actor, escenario, include, extend y regla de negocio (hoy no están). Preguntas de consulta: CON-13 «¿Cómo escribo un caso de uso?» y un paso más en CON-2. RL-1 lee la guía entera: sólo nombra la unidad. `Historia-Clase-Capa-Pregunta.md`: una columna «caso de uso». Temario: la unidad y sus cuatro temas. Marco (fila I0) y Estoy-Aca-Que-Aplico (fila de la guía 3): sumar U-N7.9. La plantilla va junto a Plantilla-Historia-De-Usuario.md.

## 5. Consulta suelta
Quien entra por CON-13 cae en T-N7.9.2: definición en dos líneas, plantilla, EJ-N7.12 para copiar y adaptar, y su handler con enlace al código. Cada tema redefine actor y escenario en una línea.

## 6. Con los demás temas
| Tema | Aporta el caso de uso | Aporta el otro | Dueño | Ejemplo |
|---|---|---|---|---|
| Historia, épica | flujo y extensiones | quién, para qué, criterios; la épica agrupa historias, no casos | T-N7.3.1, T-N7.3.3/4 | 6 criterios de HC-2 = 1 flujo + 5 extensiones |
| Reglas de negocio | en qué extensión se aplica | qué dice y dónde se valida | caso de estudio §4.3; T-N7.4.1 | código repetido → 3b |
| Tarea técnica | pasos que cubre la tarea de aplicación | reparto por capa | T-N7.4.2 | HC-2-t2 |
| Clean | nombre y borde del handler | reglas repartidas: formato en dominio; ruta y repetido en el caso de uso; la base, segunda defensa | T-N1.5.1; T-N7.4.1 | `AltaDeTramoHandler` |
| Pruebas | precondiciones y garantías | «dado, cuando, entonces» es el criterio; la prueba lleva precondiciones, pasos y resultado | T-N5.6.1; Plantilla-Caso-De-Prueba | «nada se guarda» = resultado esperado |
| Panel | ramas del flujo | estados de pantalla | U-N4.2 | rama «código repetido» |
| Issue de entrada | el nombre | su «Casos de uso» son escenarios de un caso | T-N14.3.2 | 4 ítems de HC-5 |
| Spec Kit | contraste | spec.md sin casos de uso (escenarios y Edge Cases cubren parte); su formulario de issue sí pide «Use Cases» | Plantilla-Spec; T-N14.2.1 | — |
| CDD | contraste | no tiene casos de uso: épicas, historias y reglas con criterio y prueba; la tradicional encadena requisito funcional, caso de uso y caso de prueba | el complemento de CDD, que se publica en estos días: la fila entra con él | — |

**Fuentes verificadas.** OMG UML 2.5.1, https://www.omg.org/spec/UML/2.5.1 · Cockburn, *Writing Effective Use Cases*, 2000, https://www.informit.com/store/writing-effective-use-cases-9780201702255 · Jacobson, Spence, Kerr, CACM 59(5), 2016, https://doi.org/10.1145/2890778 · Jacobson, OOPSLA '87, https://doi.org/10.1145/38765.38824.

## 7. Lo que decidís vos
| Decisión | Recomendada |
|---|---|
| Lugar | U-N7.9, entre U-N7.3 y U-N7.4 |
| Orden caso/historia | después de la historia; la cadena SDD lo pone antes |
| Marcas | temas 1 y 2 esenciales; 3 y 4 complementarios |
| Diagrama | Mermaid, como el resto del repo |
| *Slices* de Use-Case 2.0 | fuera, salvo verificarlas antes |
| Ejemplos | alta de tramo y alta de bacheo |
| Corregir «A CONSTRUIR» de HC-5 | sí |
