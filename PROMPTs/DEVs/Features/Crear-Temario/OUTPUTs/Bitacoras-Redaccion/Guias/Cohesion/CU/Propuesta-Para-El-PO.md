# Casos de uso en la guía 3: redactarlos y llevarlos al código

20/12/2026. Pediste integrar los casos de uso en la guía 3 y agregaste que se relacionan con la historia y con Application, Domain e Infrastructure, con dos aristas: **redactar** la especificación y **leerla y aplicar el código**. Hoy la guía 1 enseña la clase (T-N1.5.1); nadie enseña a escribir el texto ni a llevar uno ajeno al código.

**Índice.** 1 Dos unidades · 2 El criterio · 3 Redactar · 4 Dos ejemplos, ida y vuelta · 5 Lo que se mantiene · 6 El enfoque en las demás guías · 7 Lo que decidís vos

**Palabras.** *Caso de uso*: «A UseCase specifies a set of actions performed by its subjects, which yields an observable result that is of value for one or more Actors» (UML 2.5.1). *Actor*: quien lo inicia, persona u otro sistema. *Extensión*: el recorrido que se aparta del flujo principal cuando algo falla. *Garantía*: lo que queda cierto al terminar, bien o mal. *Include*: un caso usa siempre a otro (UML). *Regla de negocio*: condición del organismo que el sistema hace cumplir. *Especificación*: el caso escrito con su historia y sus reglas. *Application, Domain, Infrastructure*: capas de la guía 1 (casos de uso; entidades y reglas; base y servicios).

## 1. Dos unidades con el mismo peso
Entre U-N7.3 y U-N7.4 (U-N7.8 está reservada):

| Tema | Marca PPS | Pregunta de entrada |
|---|---|---|
| **U-N7.9 Redactar un caso de uso** | | |
| T-N7.9.1 Leer un pedido | esencial | ¿Qué saco de lo que me piden? |
| T-N7.9.2 Actor, especificación y diagrama | esencial | ¿Cómo escribo un caso de uso? |
| T-N7.9.3 Caso de uso e historia | complementario | ¿Historia o caso de uso? |
| **U-N7.10 Leer una especificación y llevarla al código** | | |
| T-N7.10.1 El criterio de reparto | esencial | ¿En qué capa va cada parte? |
| T-N7.10.2 Del texto al handler | esencial | ¿Qué clase escribo y en qué orden? |
| T-N7.10.3 Extensiones y garantías como pruebas | complementario | ¿Cómo pruebo que cumple? |

La práctica registra los casos (tarea 1 del Plan, T-N7.3.2) y después los implementa: por eso las dos llevan dos esenciales, que se suman a la ruta de la PPS (RL-4).

## 2. El criterio: de cada parte a su lugar
La pregunta que decide la capa de una regla es **«¿quién tiene los datos para decidirla?»** (Mis-Notas §4). Si el objeto los tiene, va en Domain y vale «llegue por donde llegue el dato» (Dot-NET-Arquitectura-Guide §3.2); si hay que consultar otros, la decide el Handler en Application; si no sobrevive en papel (pantalla, base), va en Infrastructure o en la API (misma §3.2; T-N1.4.3).

| Parte | Dónde termina | Cómo se reconoce | Ejemplo |
|---|---|---|---|
| Historia de origen | no es código: se cita; sus criterios son pruebas (T-N5.6.1) | «como… quiero… para…» | HC-2 |
| Actor | no es clase: llega por la API o el panel | quien inicia | carga → alta por la API |
| Nombre | `Command` y `Handler` en Application: «la firma y el cuerpo de un método» (§4.2) | verbo + objeto | `AltaDeTramoHandler` |
| Datos del primer paso | propiedades del `Command` | lo que el actor da | código, superficie, progresivas |
| Flujo principal | cuerpo de `Handle`, en el mismo orden | pasos numerados | crear código → ruta → repetido → crear → guardar |
| «Busca», «existe», «guarda» | interfaz del objeto guardado, en Domain; consulta a otro catálogo y confirmación, puerto de Application; implementación, Infrastructure | verbo de consulta o guardado | `ITramoRepository` → `TramoRepository`; `IConsultaDeRutas` → `ConsultaDeRutas` |
| Regla con datos propios | Value Object o Entity, lanza `DomainException` | el objeto la decide solo | `CodigoDeTramo.Crear`; `Bacheo.Crear(tramo, …)` |
| Regla sin dueño | el `Handler`, consultando | necesita a otros (Dot-NET-Arquiectura-Interactive-Guide §2.4) | ruta inexistente; código repetido |
| Precondición | del objeto: método de la acción en la Entity; del actor: la API | «antes de…» | «El bacheo ya está reparado»; rol de carga |
| Extensión | la excepción que lanza la regla que nombra | «2a…», «3b…» | 3b → `ExistsByCodigoAsync` |
| Garantía | si falla, la excepción sale antes de confirmar; si sale bien, confirma una vez y devuelve el id | «si sale bien», «si falla» | `IUnidadDeTrabajo.ConfirmarAsync` |

Apuntes: `Lab-Documentos/Guides/Dot-NET-Arquitectura-Guide/` (Mis-Notas, en `Interactive-Activities/Mis-Apuntes-Borradores/`). No dicen dónde termina el actor: esa fila es criterio propio. Completa T-N1.9.3, que parte del código clásico.

**Orden de escritura** (T-N7.10.2, propuesto): Domain y sus pruebas; después `Command`, puertos y `Handler`, con dobles; Infrastructure al final.

## 3. Redactar
**Leer el pedido** (Mis-Notas, «Cómo leer el párrafo»):
1. Tres pasadas: términos, actos, reglas; las reglas, últimas.
2. De cada frase, ocho cosas; el calificador temporal separa invariante de precondición; los silencios marcan huecos.
3. Una regla es una afirmación verdadera o falsa; si hay «un intento que el sistema rechaza», es restricción y será una extensión.
4. Cuatro preguntas por regla; la cuarta, «¿quién tiene los datos?», deja escrito lo que la otra arista necesita.
5. Tres columnas: lo que dice (entre comillas), lo que quiso decir, lo que proponés.
6. «No decidas dónde vive en el código»: eso es la U-N7.10.

**Plantilla** (`Plantilla-Caso-De-Uso.md`, junto a la de historia): nombre, actor, nivel, historia de origen, precondiciones, garantías, flujo principal (3 a 9 pasos, Cockburn), extensiones con la regla entre paréntesis, que es el puente al código (Dot-NET-Arquitectura-Guide §4.10), y reglas.

## 4. Dos ejemplos, ida y vuelta
```mermaid
flowchart LR
  C[Carga] --> A([Dar de alta un tramo])
  C --> B([Dar de alta un bacheo])
  B -. include .-> T([Buscar el tramo])
```
**EJ-N7.12 Alta de tramo** (HC-2).
- *Ida.* Actor: carga. Pre: rol de carga. Garantías: queda registrado; si falla, nada se guarda. Flujo: 1 da código, superficie y progresivas; 2 el sistema verifica el código; 3 verifica la ruta y que el código no se repita; 4 crea el tramo; 5 guarda y devuelve el id. Extensiones: 2a código sin formato (código); 3a ruta inexistente (catálogo de rutas); 3b código repetido (tramos guardados); 4a sin superficie o destino ≤ origen (tramo).
- *Vuelta* (EJ-N1.13): 2a → `CodigoDeTramo.Crear`; 4a → `Tramo.Crear`: Domain, el objeto tiene los datos. 3a → `IConsultaDeRutas` y 3b → `ITramoRepository`, en el `Handler`: ningún tramo conoce a los demás. 5 → `AddAsync` y `ConfirmarAsync`; la base, segunda defensa (T-N1.4.3).

**EJ-N7.13 Alta de bacheo** (HC-5).
- *Ida.* Flujo: 1 da tramo, progresiva y área; 2 busca el tramo; 3 crea el bacheo; 4 guarda. Extensiones: 2a código sin formato (código); 2b tramo inexistente (tramos guardados); 3a progresiva fuera, dice el rango (bacheo); 3b área ≤ 0 (bacheo).
- *Vuelta* (EJ-N4.11): 2a → `CodigoDeTramo.Crear`; 2b → `GetByCodigoAsync` en el `Handler`. 3a → `Bacheo.Crear(tramo, …)`: Domain, recibe el tramo y tiene los datos. 3b → `Bacheo`. El caso de estudio (§3.2) aún lo da «A CONSTRUIR»: corregirlo.

## 5. Lo que se mantiene
- **Tabla de complementos** y sus cuatro correcciones: la épica agrupa historias, no casos; las reglas se reparten (formato en Domain, ruta y repetido en el caso, la base como segunda defensa); los «Casos de uso» del issue de entrada son escenarios de un caso (T-N14.3.2); `spec.md` de Spec Kit no tiene casos de uso, su formulario sí. La fila de CDD entra al publicarse.
- **Fuentes verificadas**: UML 2.5.1 (https://www.omg.org/spec/UML/2.5.1), Cockburn 2000 (https://www.informit.com/store/writing-effective-use-cases-9780201702255), Jacobson, Spence y Kerr 2016 (https://doi.org/10.1145/2890778), Jacobson 1987 (https://doi.org/10.1145/38765.38824).
- **Consulta suelta**: CON-13 «¿Cómo escribo un caso de uso?» → T-N7.9.2; nueva CON-14 «¿En qué capa va esta regla?» → T-N7.10.1. Cada una da definición, ejemplo para adaptar y su código.
- **Alrededor**: LG-03, glosario, temario, marco y `Historia-Clase-Capa-Pregunta.md`.

## 6. El enfoque en las demás guías
Sin cambios escritos. Huecos: 1. **reglas de negocio**: se codifican (U-N1.4), no se enseña a enunciarlas; el diccionario sigue «A CONSTRUIR». 2. **Contratos de API y del puente**: la API se publica desde el código (U-N3.2) y el puente se declara (U-N13.4); nadie implementa el contrato de otro. 3. **ADR y prompt estructurado**: se escriben (T-N1.7.2, T-N11.3.4), nadie los lleva al código.
Con las dos: historia, pruebas, `spec.md`, issue, diseño conversacional.

## 7. Lo que decidís vos
| Decisión | Recomendada |
|---|---|
| Unidades | dos: U-N7.9 redactar y U-N7.10 leer y aplicar |
| Lugar | entre U-N7.3 y U-N7.4 |
| Marcas | dos esenciales y un complementario en cada una |
| Orden caso/historia | después de la historia (la cadena SDD de Lab-Documentos lo pone antes) |
| *Slices* de Use-Case 2.0 | fuera, salvo verificarlas antes |
| Ejemplos | alta de tramo y de bacheo, ida y vuelta |
| Diagrama | Mermaid, como el resto del repositorio |
| Corregir «A CONSTRUIR» del alta de bacheo en el caso | sí |
| Fila del actor | sí, marcada como propia |
| Huecos de §6 | otra propuesta |
