<a id="u-n1-8"></a>
## U-N1.8 Estilos que no hacen falta todavía

Marca PPS: opcional · Escenarios: sin escenario propio · Ejemplos: ninguno

**Qué es.** Mientras se construyen el alta del tramo (E1) y la del bacheo (E2), van a aparecer nombres de otros estilos de arquitectura: Vertical Slice, monolito modular, CQRS, microservicios, arquitectura dirigida por eventos y DDD estratégico. Esta unidad no enseña a construir ninguno. Es una tabla para reconocerlos: qué problema resuelve cada uno, con qué concepto de esta guía se confunde y qué señal tendría que aparecer en el caso de estudio para que hiciera falta.

**Para quién.** El practicante de cualquier perfil que ya leyó [U-N1.7](#u-n1-7) y quiere ubicar esos nombres cuando los oye en una charla, en una oferta de trabajo o en otro proyecto. Es de lectura opcional: el Plan de Trabajo de la PPS no la pide (el temario de las guías)<!-- etapa 6: ART §5.1.2 --> y ninguna unidad de la guía la tiene como prerrequisito<!-- etapa 6: TR-G1 §1, L37; DET, U-N1.8, «Nivel» -->.

**Qué deja.** Reconocer los seis estilos de la tabla y, para cada uno, decir qué señal del caso lo justificaría y qué parte de la solución actual sólo reenviaría si se adoptara hoy. No tiene evaluación en el compromiso de la PPS (el temario de las guías)<!-- etapa 6: ART §5.1.2 -->: el lector se comprueba solo con las dos primeras preguntas guía del final.

**Qué hay que saber antes.**
- [U-N1.7](#u-n1-7) (guía 1, «Escalera, ADR y dependencias»), sobre todo [T-N1.7.1](#t-n1-7-1): la escalera de opciones.
- [U-N1.2](#u-n1-2): la regla de dependencia.
- [T-N1.4.1](#t-n1-4-1): Entity y Value Object.
- [T-N1.5.1](#t-n1-5-1): los mensajes command y query.
- [T-N1.6.3](#t-n1-6-3): el panel como cliente de la API.

**Temas.** Ninguno: la unidad es una sola tabla de reconocimiento, sin secciones (el temario no le asigna temas)<!-- etapa 6: ART §5.1.2 -->.

**El criterio que ordena la tabla**

La escalera de [T-N1.7.1](#t-n1-7-1) dice cuándo agregar una pieza: «se sube cuando el escalón actual obliga a repetir una regla o a romper un contrato; es sobreingeniería cuando una capa solo reenvía» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §9.3)<!-- etapa 6: ARQ L2488 -->, y «se sube un escalón cuando aparece la señal, y no antes» (`ARQ` §9.2)<!-- etapa 6: ARQ L2482 -->. Criterio de esta guía: la misma regla vale para un estilo entero. Cada estilo de la tabla resuelve un problema real y tiene un costo; si el problema no está en el caso, sólo queda el costo.

Las palabras que usa la tabla, en una frase cada una:
- **Monolito:** un sistema que se construye y se pone en marcha como una sola pieza, aunque por dentro tenga capas o proyectos.
- **Desplegar:** poner en marcha una versión del sistema en el lugar donde corre. Un sistema de «un solo despliegue» se pone en marcha entero, de una vez.
- **Escalar:** darle a una parte del sistema más recursos (más máquinas, más memoria) para que atienda más pedidos.
- **Sincrónico:** quien hace un pedido espera la respuesta antes de seguir, como el panel cuando da de alta un tramo.
- **Asincrónico:** quien manda un mensaje sigue con lo suyo sin esperar la respuesta.
- **Consistencia eventual:** durante un rato, dos partes del sistema pueden ver datos distintos, y se ponen de acuerdo después.
- **Contexto delimitado** (*bounded context*): el borde dentro del cual un modelo del negocio y sus palabras significan una sola cosa.

Y tres siglas: **DDD** (*Domain-Driven Design*, diseño guiado por el dominio); **CQRS** (*Command Query Responsibility Segregation*, separar la responsabilidad de las órdenes que cambian datos de la de las consultas que los leen); **MVP** (*Minimum Viable Product*, producto mínimo viable: la primera versión que ya sirve para algo).

**La tabla de reconocimiento**

| Estilo | Qué resuelve | Qué no es (el vecino de esta guía) | Señal que lo justificaría | Por qué en el caso todavía no |
| --- | --- | --- | --- | --- |
| **Vertical Slice** (rebanada vertical) | Ordena el código por pedido y no por capa técnica: cada funcionalidad junta lo suyo, de la pantalla a la base. Su regla: poco acoplamiento entre rebanadas y mucho dentro de cada una («Minimize coupling between slices, and maximize coupling in a slice», Bogard, 2018) | No es «no tener capas»: cada rebanada decide por sí misma cómo resolver su pedido, con capas o sin ellas («can decide for itself how to best fulfill the request», Bogard, 2018). Tampoco es el caso de uso de [T-N1.5.1](#t-n1-5-1), que vive dentro de la capa `Application` | Criterio de esta guía: cambiar una funcionalidad obliga a tocar todas las capas, y en varias la clase sólo reenvía, como el handler que «solo llama al Repository y devuelve» (`ARQ` §9.3)<!-- etapa 6: ARQ L2496 --> | La señal no aparece hoy: el `AltaDeTramoHandler` de la cadena (EJ-N1.13, [U-N1.5](#u-n1-5)) no sólo reenvía, porque comprueba que la ruta exista y que el código no se repita, y confirma con `IUnidadDeTrabajo`. Las reglas del diccionario de E1 y E2 viven en el dominio ([U-N1.4](#u-n1-4)) y las comparten el panel y la API (Plan de Trabajo de la PPS<!-- etapa 6: PC:L230 -->). Criterio de esta guía, además: su objeto de estudio es la regla de dependencia comprobada al compilar, con un proyecto por capa ([U-N1.2](#u-n1-2), [U-N1.6](#u-n1-6)) |
| **Monolito modular** | Un solo despliegue, partido por dentro en módulos con límites entre ellos. La guía de microservicios de Lab-Documentos (en adelante, `LD`) lo pone como el punto medio de su tabla de backend, entre el monolito y los microservicios (§10.1, L521-L531). Su frase más clara está en la parte de frontend, donde cada módulo es una biblioteca de Razor: «Desde afuera parece un monolito, por dentro cada módulo es independiente» (§6.4, L373) | No son las capas de Clean. Criterio de esta guía: la capa parte el sistema por responsabilidad técnica (dominio, aplicación, infraestructura); el módulo lo parte por área del negocio, y cada módulo puede tener sus propias capas | Varias áreas del negocio con fronteras claras. Esa misma guía ubica el monolito modular entre 2 y 5 «dominios de negocio» (§10.1, L526): es un criterio suyo, no una medida | Hoy hay un área conducida, E1 → E2: el bacheo usa la fila que dejó el alta del tramo (marco de referencia, §1, «El hilo conducido»). El Plan de Trabajo de la PPS prevé que «las etapas se suman como módulos»<!-- etapa 6: PC:L230 -->: la señal que hay que vigilar es una etapa nueva con sus propias reglas y sus propios datos. La guía de `LD` no es pareja en esto: su matriz de madurez pone el «Monolito modular (un solo deploy, separación por carpetas)» ya en la etapa MVP, de 1 a 3 desarrolladores (§10.4, L563), mientras que §6.4 pide un proyecto por módulo |
| **CQRS** (*Command Query Responsibility Segregation*) | Usa un modelo para escribir y otro distinto para leer («a different model to update information than the model you use to read information», Fowler, 2011). Fowler advierte que agrega complejidad y que conviene sólo en partes de un sistema y no en todo («CQRS should only be used on specific portions of a system», Fowler, 2011; `ARQ` §4.8, L1359) | No son los mensajes command y query de [T-N1.5.1](#t-n1-5-1) sobre un mismo modelo: «Llamar CQRS a eso induce a creer que se adoptó un patrón que no se adoptó» (`ARQ` §4.8)<!-- etapa 6: ARQ L1359 -->. Tampoco es la consulta que devuelve un DTO armado en la misma consulta, como la de los tramos de una ruta en EJ-N3.16 ([T-N2.7.5](#t-n2-7-5)<!-- etapa 6 -->, [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->): lee de la misma base y del mismo esquema. Criterio de esta guía: hay CQRS cuando la lectura tiene un modelo propio que se diseña y se mantiene aparte del de escritura | Criterio de esta guía: la consulta necesita una forma de los datos que la entidad de escritura no puede dar sin deformarse | En E1, el alta y la consulta de sólo lectura trabajan sobre el mismo tramo ([marco de referencia, §2, E1](#mr-escenarios)) |
| **Microservicios** | Parte la aplicación en servicios chicos y autónomos («a collection of small, autonomous services»), cada uno con una sola capacidad del negocio dentro de un contexto delimitado («a single business capability within a bounded context»), que se despliegan por separado y guardan sus propios datos (Microsoft, *Microservices architecture style*) | No es tener un panel que llama a una API: el panel es un cliente ([T-N1.6.3](#t-n1-6-3)), y el dominio, las reglas y la base siguen siendo uno solo | Equipos que necesitan desplegar cada uno por su lado, o partes con necesidades de escala distintas (`LD`, §2.1)<!-- etapa 6: LD L116-L117 -->. Microsoft pide además evaluar si el equipo tiene la formación y la experiencia para llevarlo adelante («whether the team has the skills and experience to be successful») | La misma guía de `LD` desaconseja el estilo para un «Producto pequeño con un solo equipo de 1-3 personas», para un «MVP o prototipo» y para un «Dominio de negocio cohesivo sin fronteras claras» (§2.1, L122-L124), que es lo que muestra el caso. Microsoft advierte que tiene más piezas en movimiento que el monolito equivalente («more moving parts than the equivalent monolithic application»). El caso es el compromiso de una PPS ([marco de referencia, §3, C3](#mr-contextos)) |
| **Arquitectura dirigida por eventos** (*event-driven*) | Unos componentes publican eventos (los productores, «event producers») y otros los escuchan (los consumidores, «event consumers»); el que publica no sabe quién lo escucha («doesn't know which consumers are listening», Microsoft, *Event-driven architecture style*) | No es el evento de la interfaz, como el clic de un botón en el panel, ni la llamada a un caso de uso: el alta del tramo es un pedido que espera su respuesta. Tampoco son los eventos de dominio, que avisan dentro de un mismo sistema que algo pasó en el negocio («se dio de alta un tramo») y pueden vivir dentro de un monolito: oír «eventos» no quiere decir este estilo (criterio de esta guía) | Varios subsistemas tienen que procesar los mismos eventos («Multiple subsystems must process the same events», Microsoft, *Event-driven architecture style*, «When to use») | Microsoft la desaconseja cuando el trabajo tiene «simple request-response workflows» que las llamadas sincrónicas resuelven, y cuando el equipo no tiene experiencia operando sistemas distribuidos asincrónicos. E1 y E2 son altas de pedido y respuesta |
| **DDD estratégico** | Divide el negocio en contextos delimitados: divisiones naturales del negocio, cada una con un borde explícito dentro del cual vive un modelo del dominio («A bounded context is a natural division within a business and provides an explicit boundary within which a domain model exists», Microsoft, *Microservices architecture style*) | No es lo que usa [T-N1.4.1](#t-n1-4-1): Entity, Value Object e invariante son piezas tácticas, que modelan dentro de un contexto; el estratégico decide dónde termina cada modelo. Para diseñar microservicios, Microsoft lista tres pasos: el análisis del dominio, el «tactical DDD» y la identificación de los límites de cada servicio; «estratégico» es el nombre que esta guía le da al primero, la página no lo usa. Tampoco es el monolito modular: el contexto delimitado es un borde del modelo y de sus palabras, no del código ni del despliegue, y puede terminar en un módulo, en un servicio o en ninguno de los dos (criterio de esta guía) | Criterio de esta guía: una misma palabra empieza a significar cosas distintas para dos áreas del organismo, y un solo modelo no conforma a las dos | El caso usa un solo diccionario de datos v1 para todo (`Caso-De-Estudio.md`; marco de referencia, §1, «Los datos del caso») |

Dos estilos se tocan entre sí, y conviene saberlo para no contarlos dos veces: los microservicios suelen comunicarse con eventos, y Microsoft nombra a los microservicios entre las combinaciones típicas de la arquitectura dirigida por eventos (*Event-driven architecture style*, «Other considerations»). Bogard, por su lado, cuenta que pasar a rebanadas verticales le da CQRS «out of the gate» (Bogard, 2018): los dos estilos se pueden combinar.

**Preguntas guía**

- ¿Qué señal tendría que aparecer en el caso para subir a uno de estos estilos? Para cada fila, la respuesta es una situación que se puede observar, no una fecha ni un deseo.
  - *Pista:* la columna «Señal que lo justificaría» de [la tabla de reconocimiento](#u-n1-8), y la escalera de [T-N1.7.1](#t-n1-7-1).
- ¿Qué capa o qué pieza de ese estilo sólo reenviaría hoy? Si la respuesta es «casi todas», el estilo es sobreingeniería en este caso (`ARQ` §9.3)<!-- etapa 6: ARQ L2488 -->.
  - *Pista:* la columna «Por qué en el caso todavía no» de [la tabla](#u-n1-8), y la señal «Una capa sólo reenvía» de [T-N1.7.1, parte 4](#t-n1-7-1).
- ¿Cuándo no aplica esta tabla? Cuando hay que decidir. Reconocer un estilo no alcanza para adoptarlo: la decisión va en un ADR ([T-N1.7.2](#t-n1-7-2)), con la señal observada y la alternativa descartada.
  - *Pista:* la plantilla del ADR, en [T-N1.7.2, parte 7](#t-n1-7-2).

**Cómo se nota un estilo adoptado antes de tiempo**

| Malo | Bueno |
| --- | --- |
| «Usamos CQRS» porque hay clases que se llaman `…Command` y `…Query` (`ARQ` §4.8)<!-- etapa 6: ARQ L1364 --> | «Casos de uso con mensajes command y query» para describir lo que hace esta guía (`ARQ` §4.8)<!-- etapa 6: ARQ L1363 --> |
| Separar en dos bases de datos una aplicación simple para «hacer CQRS» (`ARQ` §4.8)<!-- etapa 6: ARQ L1365 --> | Un ADR que nombra la señal observada, el estilo elegido y la alternativa que se descartó ([T-N1.7.2](#t-n1-7-2)) |
| Partir el alta del tramo en servicios «porque escala mejor», sin decir qué parte necesita escalar distinto (ILUSTRATIVO) | Nombrar la parte que necesita escalar o desplegarse por su lado, y medirla antes de partir (criterio de esta guía) |

**Antipatrones.** Adoptar el estilo por el nombre y no por el problema; agregar un estilo y dejar la regla de negocio fuera del dominio (criterio de esta guía); elegir un estilo distribuido sin el equipo que lo opere (Microsoft, *Microservices architecture style*, «Skill set»).

**Puntos clave.**
- Cada estilo resuelve un problema; si el problema no está en el caso, sólo queda su costo.
- La señal se observa en el caso (una regla repetida, un contrato roto, una capa que sólo reenvía); no es una fecha ni una moda.
- Command y query sobre un mismo modelo no es CQRS; un panel que llama a una API no es microservicios; Entity y Value Object no son DDD estratégico.
- La decisión de subir va en un ADR, con su señal.

**Fuentes.**
- `ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §4.8 (L1355-L1365), §9.2 (L2482) y §9.3 (L2486-L2498). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09.
- `LD`, guía de microservicios de Lab-Documentos (público), revisión `19fa5b9`: §2.1 (L107-L124), §6.4 (L369-L383), §10.1 (L521-L531) y §10.4 (L557-L566). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Microservicios-Guide.md, consultada el 2026-12-09. Es una guía de criterio: sus cifras de equipo y de dominios son recomendaciones, no medidas.
- Bogard, J. (2018, 19 de abril). *Vertical Slice Architecture*. https://www.jimmybogard.com/vertical-slice-architecture/, consultada el 2026-12-09.
- Microsoft. *Microservices architecture style*. Azure Architecture Center, actualizada el 2026-08-06. https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices, consultada el 2026-12-09.
- Microsoft. *Event-driven architecture style*. Azure Architecture Center, actualizada el 2026-11-17. https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven, consultada el 2026-12-09.
- Fowler, M. (2011, 14 de julio). *CQRS*. https://martinfowler.com/bliki/CQRS.html, consultada el 2026-12-09 (también la cita `ARQ` §4.8).
