<a id="u-n1-7"></a>
## U-N1.7 Escalera, ADR y dependencias

Marca PPS: esencial (el ADR, en la tarea 3 del Plan de Trabajo de la PPS<!-- etapa 6: PA:L386 -->; las versiones fijadas, en la tarea 5<!-- etapa 6: PC:L341 -->); T-N1.7.4, complementario; Central Package Management, opcional

**Qué es.** El esqueleto del caso de estudio ya tiene cinco proyectos y un panel aparte ([U-N1.6](#u-n1-6)). Alguien va a preguntar por qué tantos, y el Plan de Trabajo de la PPS pide la respuesta por escrito: en la tarea 3, «justificar la plataforma con fuentes oficiales y ADR»<!-- etapa 6: PC:L339 -->. Esta unidad enseña a decidir cuánta estructura necesita el problema, a dejar esa decisión en un documento que otro pueda revisar, y a decidir si un paquete de terceros puede entrar al proyecto.

**Para quién.** El practicante de cualquier perfil, en dos momentos. En E7 (del problema a las tareas, antes de escribir código), cuando el equipo escribe el ADR de la tarea 3; en E1, cuando el esqueleto del alta del tramo necesita un paquete. En la ruta de la PPS, [T-N1.7.1](#t-n1-7-1) y [T-N1.7.2](#t-n1-7-2) se leen en I0, después de [U-N1.2](#u-n1-2), y [T-N1.7.3](#t-n1-7-3) en I1, después de [U-N1.6](#u-n1-6); [T-N1.7.4](#t-n1-7-4), cuando se recibe un sistema hecho ([U-N7.8](#u-n7-8)) (el temario de las guías)<!-- etapa 6: ART §4.3.3, fila de U-N1.7; marco, sección 5 -->.

**Qué deja.** Un ADR de la estructura del caso, con su decisión, su contexto, sus alternativas y sus consecuencias, revisado por un compañero; y la ficha de un paquete con su versión, su licencia y sus vulnerabilidades conocidas. Se comprueba con el punto 4 de la definición de terminado, «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero» (Plan de Trabajo de la PPS)<!-- etapa 6: PA:L239 -->, en su parte de revisión: un compañero lee el ADR y lo acepta o lo devuelve. Para practicar antes, se reproducen los pasos 3 a 5 de la salida de EJ-N1.15, con los tres archivos que transcribe [T-N1.7.2](#t-n1-7-2), y se explica qué demuestra cada uno.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): hacia dónde apuntan las referencias. Alcanza para el ADR.
- [U-N1.6](#u-n1-6) (guía 1, «Estructura física»), sobre todo [T-N1.6.2](#t-n1-6-2): carpetas frente a proyectos. Lo usan EJ-N1.15 y la ficha de paquete.
- [T-N1.1.2](#t-n1-1-2) (guía 1): la diferencia entre una referencia de proyecto y un paquete NuGet.

**Temas.** [T-N1.7.1 Escalera de opciones](#t-n1-7-1) · [T-N1.7.2 ADR](#t-n1-7-2) · [T-N1.7.3 Evaluar un paquete NuGet](#t-n1-7-3) · [T-N1.7.4 Leer un ADR heredado y aceptarlo o reemplazarlo](#t-n1-7-4)

<a id="t-n1-7-1"></a>
### T-N1.7.1 Escalera de opciones

Marca PPS: esencial · Escenarios: E7, E1 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir cuántas piezas separadas necesita un problema leyendo señales que se pueden observar en el caso, y a reconocer una pieza que sobra.

**Qué se necesita.** [U-N1.2](#u-n1-2) y las historias del caso de estudio, HC-1 a HC-9 (`Caso-De-Estudio.md`, sección 3).

Una solución puede ser un solo proyecto, o cinco proyectos con una API y un contrato. Ninguna de las dos es «la correcta» en abstracto: depende de lo que el problema pide. La guía de arquitectura .NET de Lab-Documentos ordena las opciones en una escalera de cuatro escalones, y dice qué hecho concreto obliga a subir cada uno. Esta sección aplica esa escalera al caso de estudio, para que el esqueleto de [U-N1.6](#u-n1-6) tenga un porqué que se pueda escribir y revisar.

#### 2. Definición

**¿Cuánta estructura necesita este problema, y dónde queda la decisión?**

**Respuesta: la que pide la escalera de opciones, cuatro escalones de piezas separadas en los que se sube uno sólo cuando aparece una señal observable; la decisión queda escrita en un ADR ([T-N1.7.2](#t-n1-7-2)).**

Resuelve el «¿y por qué tantos proyectos?» con algo que se puede comprobar. La guía de referencia lo dice así: «Cada flecha es una señal observable, no una fecha. Se sube un escalón cuando aparece la señal, y no antes» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`)<!-- etapa 6: ARQ:L2482 -->. Los escalones «cuentan **piezas separadas**, no tecnología» (`ARQ`<!-- etapa 6: ARQ:L2484 -->): tener base de datos o no, o correr en el servidor o en el celular, son otras decisiones. **Qué no es:** sobreingeniería, que es subir sin señal: «es sobreingeniería cuando una capa solo reenvía» (`ARQ`<!-- etapa 6: ARQ:L2488 -->). Tampoco es «siempre cuatro proyectos»: un guion descartable se queda en el escalón 1.

```mermaid
flowchart LR
    S1["1. Un proyecto<br/>pantalla → servicio → almacenamiento"] -->|"una regla se repite<br/>o se necesita probarla"| S2["2. Término medio<br/>Entity + form model"]
    S2 -->|"reglas ricas"| S3["3. Domain + Application<br/>casos de uso"]
    S3 -->|"segundo cliente"| S4["4. + WebAPI + Contracts<br/>clientes remotos"]
```

*La escalera de `ARQ` §9.2 (`ARQ`<!-- etapa 6: ARQ:L2473-L2482 -->), con los rótulos en castellano. El «form model» es la clase que llena la pantalla, separada de la Entity que tiene la regla.*

**¿Qué hecho del caso obliga a agregar una pieza?**

**Respuesta: una señal, un hecho que se ve en el problema o en el código: una regla que se repite, una regla que se quiere probar sin levantar la base, o una segunda aplicación que necesita los mismos datos.**

Resuelve cuándo subir sin discutir gustos. La guía de referencia da la tabla: «La misma validación aparece en dos pantallas» pide una Entity con comportamiento; «Se quiere probar una regla y hace falta levantar la base» pide una Entity que se pruebe sola, y «si además hace falta que el compilador impida que la regla dependa de EF Core», separar `Domain`; «Otra aplicación necesita los mismos datos» pide «una API y un contrato (escalón 4)» (`ARQ`<!-- etapa 6: ARQ:L2492-L2494 -->). **Qué no es:** una fecha, una moda ni «tener buenas clases»: «tener un modelo con comportamiento no obliga a subir de escalón» (`ARQ`<!-- etapa 6: ARQ:L2484 -->). Y la señal también sirve para bajar: «Un handler solo llama al Repository y devuelve» quiere decir «Capa sin trabajo: sobra en ese Use Case» (`ARQ`<!-- etapa 6: ARQ:L2496 -->).

El artefacto que deja esta sección es una línea: «escalón N, por las señales S1, S2…», con el lugar del caso donde aparece cada señal. Esa línea es la que la pregunta siguiente tiene que guardar: ¿dónde queda escrita la decisión, para que otro la revise y sepa cuándo deja de valer? ([T-N1.7.2](#t-n1-7-2)).

#### 3. Aplicación por escenario

Los escenarios (E1 a E7) y los contextos (C1 a C5) de estas tablas son los del marco de referencia: [escenarios](#mr-escenarios) y [contextos](#mr-contextos).

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las señales del alta del tramo ubican el caso en el escalón 4 (parte 4). En I0 se decide en papel; en I1 se construye el esqueleto | C3: en el compromiso |
| E2 | El bacheo no sube de escalón: usa las mismas capas. La señal que hay que vigilar es una regla que se repita entre el tramo y el bacheo | Ninguno |
| E3 | QGIS escribe directo en la base (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L115 -->: es un segundo escritor que no pasa por el código. No sube un escalón; obliga a que algunas reglas vivan también en la base (`Caso-De-Estudio.md`, sección 8) y deja una pregunta abierta, el autor ([T-N1.7.2](#t-n1-7-2), parte 4) | C3: Bloque 1 (I6) |
| E5 | La carga desde el celular «necesitará otro cliente» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L231 -->: en el escalón 4, otro cliente es una fila más, no un escalón más | C2: cliente MAUI sin conexión |
| E7 | Es el momento de la decisión: antes de escribir código, en la tarea 3 del Plan | C1, abajo |
| E4, E6 | No aplica: levantar el sistema en otra computadora o agrupar observaciones en la oficina no cambian cuántas piezas hay | — |

En C1 la metodología es común (así la marca el temario en la tabla de temas del núcleo 1, fila de T-N1.7.1): con B o con C se sube por la misma señal. Cambia dónde queda escrita la decisión: con B, en el ADR que revisa un compañero; con C, el escalón elegido entra también en la constitución como restricción ([T-N8.2.1](#t-n8-2-1)<!-- etapa 6 -->). Criterio de esta guía.

#### 4. Ejemplos concretos

Ningún ejemplo con código es de este tema, porque la escalera se aplica en papel, antes del código. Su versión en código está en dos lugares: la alternativa B de EJ-N1.15, el escalón 1 descartado por el ADR ([T-N1.7.2](#t-n1-7-2)), y el recorrido de siete pasos de la guía de referencia, que lleva un alta de personas desde el escalón 1 hasta Domain y Application (`ARQ` §9.6, L2531, de lectura; no es un ejemplo de esta guía).

El ejercicio del tema es leer las señales del caso. La tabla siguiente es la lectura de esta guía (criterio de esta guía): cada fila pone una señal de `ARQ` §9.3 junto al lugar del caso donde aparece.

| Señal (`ARQ` §9.3) | Dónde aparece en el caso | Qué pide |
| --- | --- | --- |
| Se quiere probar una regla sin levantar la base | El Plan pide reglas «probadas sin base ni pantalla»<!-- etapa 6: PC:L230 -->; la regla del código del tramo, exactamente 10 caracteres, se valida en el dominio (`Caso-De-Estudio.md`, sección 4.3) | Escalón 2; escalón 3 si además el compilador tiene que impedir que la regla dependa de EF Core (`ARQ`<!-- etapa 6: ARQ:L2493 -->) |
| Otra aplicación necesita los mismos datos | Reglas «compartidas por panel y API» y «cada caso de uso se expone y se prueba antes de su pantalla» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L230, PC:L232 -->. En los ejemplos de esta guía, el panel es otra aplicación que consume la API (decisión del temario para sus ejemplos)<!-- etapa 6: ART §4.4, K-I.1 --> | Escalón 4: API y `Contracts` |
| Un segundo escritor fuera del código | QGIS, «con cuenta individual y conexión directa a la base» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L115 --> | Ningún escalón: reglas también en la base |
| Una capa sólo reenvía | Todavía no: se vigila al escribir cada caso de uso ([U-N1.5](#u-n1-5)) | Quitarla de ese caso de uso |

Resultado: escalón 4, por dos señales que el Plan ya escribe. Es la línea que el ADR 0001 de EJ-N1.15 usa para descartar el escalón 1.

#### 5. Preguntas guía

- ¿Qué señal del caso justifica cada proyecto del esqueleto de [U-N1.6](#u-n1-6)? Si un proyecto no tiene señal, ¿qué harías con él?
  - *Pista:* la tabla de señales de [T-N1.7.1, parte 4](#t-n1-7-1), y la tabla de referencias de [T-N1.6.1](#t-n1-6-1).
- Te muestran un caso de uso que sólo llama al repositorio y devuelve lo que recibe: ¿sobra esa capa en todo el sistema, o sólo en ese caso de uso?
  - *Pista:* [T-N1.7.1, parte 2](#t-n1-7-1), el final del bloque «¿Qué hecho del caso obliga a agregar una pieza?».
- El panel pasa a ser el único cliente y la API desaparece del pedido: ¿qué escalón queda, y qué parte del esqueleto sobra?
  - *Pista:* la fila «Otra aplicación necesita los mismos datos» de [T-N1.7.1, parte 4](#t-n1-7-1), y el segundo bloque de [T-N1.6.3, parte 2](#t-n1-6-3).
- ¿Cuándo no aplica? Cuando la estructura no es decisión del equipo: si el organismo la fija, se cumple y no se discute en la escalera (Plan de Trabajo de la PPS)<!-- etapa 6: PG:L65 -->. Tampoco hace falta en un guion descartable, que se queda en el escalón 1.
  - *Pista:* [T-N1.7.2, parte 2](#t-n1-7-2), la definición del Plan y su «Qué no es».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Usamos cuatro capas porque es Clean» | «Escalón 4: reglas probadas sin base<!-- etapa 6: PC:L230 --> y un segundo cliente, el panel, que consume la API» |
| «Por las dudas, agregamos un repositorio encima de EF Core» | «El repositorio está porque la regla se prueba sin base ([T-N1.5.3](#t-n1-5-3)); donde no hay regla, no hay repositorio» |
| «Cuando el sistema crezca, separamos» | «Separamos cuando aparezca la señal: una regla repetida en dos pantallas» |

**Antipatrones.** Subir por una fecha o por una moda; contar tecnología como escalón; dejar una capa que sólo reenvía «para que quede prolijo»; decidir el escalón sin escribir la señal.

**Puntos clave.**
- La escalera cuenta piezas separadas, no tecnología.
- Se sube cuando aparece una señal observable, y no antes; una capa que sólo reenvía sobra.
- El caso está en el escalón 4 por dos señales del Plan: reglas probadas sin base y un segundo cliente.
- La decisión, con sus señales, se escribe en un ADR.

#### 7. Anexo

La tabla de señales es el artefacto de este tema. No tiene archivo propio: va dentro del contexto del ADR ([T-N1.7.2](#t-n1-7-2)).

| Columna | Pregunta que la completa |
| --- | --- |
| Señal | ¿Qué hecho observable, de la tabla de `ARQ` §9.3, aparece? |
| Dónde aparece en el caso | ¿En qué historia, línea del Plan o regla del diccionario se ve, con su ancla? |
| Qué pide | ¿Qué escalón o qué pieza pide, y qué pieza sobra si la señal no está? |

**Lista de verificación.**
- [ ] Cada proyecto de la solución tiene al menos una señal con ancla.
- [ ] Ninguna señal es una fecha ni una tecnología.
- [ ] Se buscó la capa que sólo reenvía, y se dice qué se hizo con ella.
- [ ] La línea «escalón N, por las señales…» está en el contexto del ADR.

**Fuentes.**
- `ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §9.2 (L2473-L2484), §9.3 (L2486-L2498) y §9.6 (L2531). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09.
- `Caso-De-Estudio.md`, en `01-Marco-De-Referencia/`: secciones 4.3 y 8.

<a id="t-n1-7-2"></a>
### T-N1.7.2 ADR

Marca PPS: esencial · Escenarios: E7, E1 · Ejemplos: EJ-N1.15 (AC, con su salida) · EJ-N1.11 (AC, con su salida; ver [T-N1.2.1](#t-n1-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir un ADR con sus cuatro partes, a descartar una alternativa con una corrida y no con una opinión, y a dejar un ADR abierto cuando falta un dato para decidir.

**Qué se necesita.** [T-N1.7.1](#t-n1-7-1), [T-N1.6.2](#t-n1-6-2) y la salida de EJ-N1.11.

La tarea 3 del Plan de Trabajo de la PPS es «Arquitectura y ADR», y se presenta en el encuentro 2, a las 32 horas<!-- etapa 6: PA:L386 -->. ADR quiere decir *architecture decision record*, registro de una decisión de arquitectura. Esta sección muestra uno completo del caso, el ADR 0001 de EJ-N1.15, que decide que cada capa sea un proyecto y descarta la alternativa de las carpetas con una corrida. Muestra también uno abierto: quién firma un cambio hecho desde QGIS, que el caso todavía no puede decidir. Y deja planteado el que el practicante escribe en la tarea 3: si el panel usa `Application` en el mismo proceso o consume la API.

#### 2. Definición

**Pregunta: la de [T-N1.7.1](#t-n1-7-1)** (¿cuánta estructura necesita este problema, y dónde queda la decisión?). Allá se respondió la primera mitad; esta sección responde la segunda.

**Respuesta: en un ADR, que el Plan de Trabajo de la PPS define como un «Documento breve con una decisión de diseño propia, su contexto, alternativas y consecuencias; no abarca las decisiones fijadas por el organismo»<!-- etapa 6: PG:L65 -->.**

Resuelve dos problemas: que la decisión se pueda revisar antes de construir, y que quien llegue después sepa por qué se tomó y cuándo deja de valer. **Qué no es:** el registro de lo que fijó el organismo, porque eso no es una decisión propia: la plataforma .NET 10 la fija el Plan<!-- etapa 6: PC:L229 --> y no lleva ADR. Tampoco es el acta de una reunión ni el `README.md`: el acta cuenta lo que se habló, y el README cuenta cómo se usa; el ADR guarda una sola decisión con sus alternativas.

**¿Qué muestra que la opción que no se eligió se consideró de verdad?**

**Respuesta: la alternativa descartada, con su motivo y, cuando se puede, con la corrida que lo prueba.**

Resuelve el ADR de una sola opción, que no deja nada que revisar. **Qué no es:** una lista de opciones sin motivo, ni un motivo que sólo es gusto («es más prolijo»). En EJ-N1.15, la alternativa de las carpetas se descarta porque una falla provocada compila (parte 4), no porque «los proyectos son mejores».

Dos partes que no están en la definición del Plan, y que se suman (criterio de esta guía, tomado del ADR 0003 de Lab-E2E.WebBlazor, que las usa): **«Deja de valer si»**, la señal que obligaría a revisar la decisión, y **«Pruebas que la sostienen»**, las pruebas o salidas que fallarían si alguien la rompe. La primera es la escalera de [T-N1.7.1](#t-n1-7-1) leída al revés; la segunda conecta el documento con el código. Un ADR lleva además un **estado**: «abierta» mientras falta decidir y «aceptada» cuando se decidió. El ADR 0003 de Lab-E2E.WebBlazor usa «propuesta»; esta guía usa «abierta» para la que todavía no tiene decisión (criterio de esta guía).

El ADR aceptado deja una decisión con sus consecuencias. Una de ellas lleva a la pregunta siguiente: si la estructura ya está decidida, ¿qué hace falta para que un paquete de terceros entre en ella? ([T-N1.7.3](#t-n1-7-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | El ADR de la tarea 3, escrito en I0, antes del código, y revisado por un compañero | C3: en el compromiso |
| E1 | El ADR 0001 sostiene el esqueleto del alta del tramo: un proyecto por capa, que se construye en I1 | C3: en el compromiso |
| E2 | No aplica: el bacheo no trae una decisión de estructura nueva; usa la del ADR 0001 | — |
| E3 | El ADR abierto del autor desde QGIS (parte 4) | C3: hace falta antes del Bloque 1 (I6) |
| E5 | Un cliente sin conexión pediría su propio ADR: dónde guarda los datos y cómo los sube. Fuera del compromiso | C2: cliente MAUI |
| E4, E6 | No aplica: no traen una decisión de estructura | — |

En C1, el ADR es el mismo con B y con C. Con B, lo escribe el equipo y lo revisa un compañero (punto 4 de la definición de terminado del Plan<!-- etapa 6: PA:L239 -->); con C, la decisión aceptada se suma a la constitución, que la hace cumplir en cada especificación ([T-N8.2.1](#t-n8-2-1)<!-- etapa 6 -->). Criterio de esta guía.

#### 4. Ejemplos concretos

**EJ-N1.15 (AC).** Demuestra cómo se escribe un ADR del caso con sus cuatro partes y cómo una alternativa se descarta con una corrida. Precondiciones: el SDK que fija `global.json` (10.0.403), o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; red para el primer restore; la carpeta de EJ-N1.11 para el contraste, que no se modifica. Resultado esperado: con las capas como carpetas, el compilador no ve la regla y la prueba sólo ve lo que mira; con una capa por proyecto, una falla equivalente no compila. Dónde: `Ejemplos/01-Clean/EJ-N1.15-ADR-Capas/` (el ADR en `docs/adr/0001-capas-como-proyectos.md`; la corrida en `SALIDA.md`, SDK 10.0.403, 2026-12-09).

El ADR, tal como está en la carpeta:

~~~markdown
---
adr: 0001
titulo: Capas como proyectos
estado: aceptada para los ejemplos de las guías (el proyecto real la confirma o la cambia en su propio ADR)
fecha: 2026-12-09
---

# ADR 0001 · Cada capa del backend es un proyecto

Un ADR (registro de decisión de arquitectura) es, como lo define el glosario del Plan de Trabajo de la PPS, un «Documento breve con una decisión de diseño propia, su contexto, alternativas y consecuencias; no abarca las decisiones fijadas por el organismo». Éste tiene esas cuatro partes, y dos más que ayudan a mantenerlo vivo: cuándo deja de valer y qué pruebas lo sostienen.

## Contexto

- El caso de las guías es el registro de tramos de ruta y sus activos. El backend tiene cuatro capas: dominio, aplicación, infraestructura y la API. El panel es otra aplicación, que consume la API por HTTP y comparte con ella sólo los tipos del contrato (`Contracts`).
- El Plan de Trabajo de la PPS pide «Arquitectura limpia: reglas de negocio escritas una vez en el centro, probadas sin base ni pantalla, compartidas por panel y API», y en la tarea 3, las capas «(dominio, aplicación, infraestructura, API, panel)» y «justificar la plataforma con fuentes oficiales y ADR».
- La regla de dependencia dice que el dominio no nombra a las capas de afuera. La pregunta de este ADR es quién la hace cumplir: el compilador o una prueba.

## Decisión

Cada capa es un proyecto de la solución, con las referencias permitidas y nada más:

| Proyecto | Referencia a |
| --- | --- |
| `Tramos.Domain` | nada |
| `Tramos.Application` | `Domain` |
| `Tramos.Infrastructure` | `Application` (y `Domain`, por transitividad) |
| `Tramos.Contracts` | nada |
| `Tramos.WebAPI` | `Application`, `Infrastructure` (sólo para registrar servicios), `Contracts` |
| `Tramos.Panel` | `Contracts` |

Además, una prueba por capa vigila lo que el compilador no ve (ver «Consecuencias»).

## Alternativas

**A. Las capas como carpetas de un solo proyecto, vigiladas por una prueba.** Es la decisión del ADR 0003 de Lab-E2E.WebBlazor, «Capas como carpetas de un ensamblado, vigiladas por una prueba» ([`docs/adr/0003-capas.md`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/1f02f402054f8b256489e875e10879852dcfc16d/docs/adr/0003-capas.md), revisión `1f02f40`). Ese repositorio descartó los proyectos por capa con este motivo: «rompería la regla del repositorio (un proyecto por aplicación, tres aplicaciones independientes)». **Descartada:**
- esa regla es de aquel repositorio y no rige en este caso;
- con carpetas, el compilador no ve la regla: un tipo del dominio que nombra a `Infrastructure` compila (`SALIDA.md`, pasos 3 y 4);
- todo queda a cargo de la prueba, que ve sólo lo que mira: la de este ejemplo encuentra el tipo prohibido en una propiedad (paso 3) y no lo encuentra dentro de un método (paso 4).

**B. Un solo proyecto, sin separar las capas.** Es el primer escalón de la escalera de opciones de la guía de arquitectura .NET de Lab-Documentos (§9.2), y alcanza mientras no aparezca una señal para subir. **Descartada:** las señales ya están en el caso. Las flechas de esa escalera dicen «una regla se repite o se necesita probarla» y «segundo cliente»; el Plan pide reglas «probadas sin base ni pantalla», y el panel consume la API desde otra aplicación, como cliente remoto (la fila del cliente remoto en §8.3 de la misma guía).

## Consecuencias

- **A favor.** El compilador hace cumplir la regla: si el dominio nombra a `Infrastructure`, el build falla con `error CS0234` (`SALIDA.md`, paso 5, y `EJ-N1.11-Esqueleto/SALIDA.md`, paso 5). Agregar la referencia prohibida no lo arregla: forma un ciclo y el build falla con `error MSB4006` (EJ-N1.11, paso 6).
- **En contra.** Hay más proyectos que mantener, uno de pruebas por capa incluido.
- **Lo que el compilador no ve.** Una referencia prohibida que no forma ciclo, como `Domain → Contracts`, compila; la detecta la prueba de la capa (EJ-N1.11, paso 7). Por eso la decisión lleva igual una prueba por capa, pero la prueba ya no carga con toda la regla.

## Deja de valer si

- una regla del repositorio obliga a un proyecto por aplicación, que es el motivo de la alternativa A;
- o el organismo fija la estructura: un ADR no abarca las decisiones fijadas por el organismo.

## Pruebas que la sostienen

- `EJ-N1.11-Esqueleto/SALIDA.md`: pasos 5 (CS0234), 6 (MSB4006) y 7 (la prueba de la capa).
- `EJ-N1.15-ADR-Capas/SALIDA.md`: pasos 3 y 4 (con carpetas, la falla compila) y paso 5 (una falla equivalente, con proyectos, no compila).

## Fuentes

- Guía de arquitectura .NET de Lab-Documentos, §8.2: «Solo las referencias entre proyectos la hacen cumplir; las carpetas y las *solution folders* ordenan la vista» ([L2405](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9b4edd788e3c94485f5fa160e2df16af5d/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md#L2405)); §8.3, las referencias permitidas ([L2409](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9b4edd788e3c94485f5fa160e2df16af5d/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md#L2409)); §9.2, la escalera ([L2473](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9b4edd788e3c94485f5fa160e2df16af5d/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md#L2473)). Revisión `19fa5b9`, consultada el 2026-12-09.
- Lab-E2E.WebBlazor, ADR 0003, revisión `1f02f40` (enlace arriba), consultado el 2026-12-09.
- Plan de Trabajo de la PPS: el glosario (definición de ADR) y el cuerpo del plan (la estructura y la tarea 3), citados textualmente arriba.
~~~

**La corrida que descarta la alternativa A.** La teoría de carpetas frente a proyectos es de [T-N1.6.2](#t-n1-6-2); aquí se usa para probar un ADR. La alternativa está armada en `alternativa-carpetas/`: un solo proyecto, `EJ-N1.15.Tramos.Carpetas`, con las carpetas `Domain/`, `Application/` e `Infrastructure/`, y un proyecto de pruebas. La prueba de arquitectura es la que vigila la regla, y conviene leerla entera, porque el resultado depende de lo que mira:

```csharp
// alternativa-carpetas/tests/EJ-N1.15.Tramos.Carpetas.Tests/ArquitecturaTests.cs
using System.Reflection;
using Tramos.Carpetas.Domain;

namespace Tramos.Carpetas.Tests;

// Con las capas como carpetas, el compilador no hace cumplir la regla de dependencia:
// la vigila esta prueba. Mira la firma de cada tipo del dominio (campos, propiedades,
// parámetros y valores de retorno) y falla si alguna nombra un tipo de Application o
// de Infrastructure. Lo que no está en una firma, por ejemplo una variable dentro de
// un método, esta prueba no lo ve.
public class ArquitecturaTests
{
    private const BindingFlags Todos =
        BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance | BindingFlags.Static | BindingFlags.DeclaredOnly;

    [Test]
    public void El_dominio_no_nombra_Application_ni_Infrastructure()
    {
        var ensamblado = typeof(Tramo).Assembly;
        var delDominio = ensamblado.GetTypes()
            .Where(t => t.Namespace == "Tramos.Carpetas.Domain");

        var prohibidos = new List<string>();
        foreach (var tipo in delDominio)
        {
            foreach (var usado in TiposEnLaFirma(tipo))
            {
                var espacio = usado.Namespace ?? "";
                if (espacio.StartsWith("Tramos.Carpetas.Application") ||
                    espacio.StartsWith("Tramos.Carpetas.Infrastructure"))
                {
                    prohibidos.Add($"{tipo.Name} -> {usado.FullName}");
                }
            }
        }

        Assert.That(prohibidos, Is.Empty);
    }

    private static IEnumerable<Type> TiposEnLaFirma(Type tipo)
    {
        foreach (var campo in tipo.GetFields(Todos))
            yield return campo.FieldType;
        foreach (var propiedad in tipo.GetProperties(Todos))
            yield return propiedad.PropertyType;
        foreach (var metodo in tipo.GetMethods(Todos))
        {
            yield return metodo.ReturnType;
            foreach (var parametro in metodo.GetParameters())
                yield return parametro.ParameterType;
        }
        foreach (var constructor in tipo.GetConstructors(Todos))
            foreach (var parametro in constructor.GetParameters())
                yield return parametro.ParameterType;
    }
}
```

La **reflexión** es la manera de .NET de leer, mientras el programa corre, qué tipos, campos y métodos tiene un ensamblado compilado. Esta prueba lee las firmas, no el cuerpo de los métodos.

Las dos fallas provocadas escriben, cada una por turno, el archivo `src/EJ-N1.15.Tramos.Carpetas/Domain/TramoQueSeGuarda.cs`. La primera nombra a `Infrastructure` en una propiedad:

```csharp
namespace Tramos.Carpetas.Domain;

public class TramoQueSeGuarda
{
    public Infrastructure.RepositorioDeTramosEnMemoria? Repositorio { get; set; }
}
```

La segunda, dentro de un método:

```csharp
namespace Tramos.Carpetas.Domain;

public class TramoQueSeGuarda
{
    public void Guardar(Tramo tramo)
    {
        var repositorio = new Infrastructure.RepositorioDeTramosEnMemoria();
        repositorio.Guardar(tramo);
    }
}
```

El contraste del paso 5 no repite ese archivo: el repositorio en memoria es de la alternativa y no existe en EJ-N1.11. Es una falla equivalente, en el mismo lugar: el dominio nombra un tipo de `Tramos.Infrastructure` dentro de un método. Se escribe en una copia de EJ-N1.11 (la carpeta original no se toca), como `src/EJ-N1.11.Tramos.Domain/TramoQueSeGuarda.cs`, y usa la clase `Capa` que ya trae el proyecto de infraestructura del esqueleto:

```csharp
namespace Tramos.Domain;

public class TramoQueSeGuarda
{
    public string Guardar()
    {
        return Tramos.Infrastructure.Capa.Nombre;
    }
}
```

Las órdenes, copiadas de `SALIDA.md`. El contenedor se abre desde la raíz del repositorio de guías, ya en `alternativa-carpetas/` (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.15-ADR-Capas/alternativa-carpetas \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro, los pasos 3 y 4, cada uno con su `TramoQueSeGuarda.cs` escrito:

```bash
dotnet build EJ-N1.15-Alternativa-Carpetas.slnx
dotnet test EJ-N1.15-Alternativa-Carpetas.slnx --no-build
```

Para el paso 5 se borra ese archivo, se copia EJ-N1.11 en `/tmp` del contenedor y, con el archivo del contraste escrito en la copia, se compila su `Domain`:

```bash
rm src/EJ-N1.15.Tramos.Carpetas/Domain/TramoQueSeGuarda.cs
cp -r ../../EJ-N1.11-Esqueleto /tmp/EJ-N1.11-copia && rm -rf /tmp/EJ-N1.11-copia/src/*/bin /tmp/EJ-N1.11-copia/src/*/obj
dotnet build /tmp/EJ-N1.11-copia/src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj
```

La salida registrada da:

| Paso | Qué | Código de salida | Resultado |
| --- | --- | --- | --- |
| 1 y 2 | La alternativa sin fallas | 0 y 0 | 0 avisos, 0 errores; las 2 pruebas en verde |
| 3 | El tipo prohibido en una propiedad | build 0, prueba 1 | compila; la prueba falla con `But was: < "TramoQueSeGuarda -> Tramos.Carpetas.Infrastructure.RepositorioDeTramosEnMemoria", … >`, cuatro veces |
| 4 | El tipo prohibido dentro de un método | build 0, prueba 0 | compila y las 2 pruebas pasan: la regla está rota y nadie lo ve |
| 5 | Una falla equivalente (el dominio nombra `Tramos.Infrastructure.Capa` dentro de un método), en una copia de EJ-N1.11 | build 1 | `error CS0234: The type or namespace name 'Infrastructure' does not exist in the namespace 'Tramos'` |

Por qué el paso 3 muestra el mismo tipo cuatro veces: la propiedad automática deja el tipo en más de un lugar de la firma, y la prueba cuenta cada uno. Qué cuatro lugares son no se imprimió en la corrida: SIN VERIFICAR. Una prueba que leyera el código compilado de los métodos vería el paso 4; ésa no se construyó ni se corrió.

**Lo que demuestra para el ADR.** Con carpetas, la regla vale lo que vale la prueba; con proyectos, el compilador frena una falla equivalente, también dentro de un método, y la prueba de cada capa queda para lo que el compilador no ve: `Domain → Contracts` (EJ-N1.11, paso 7, ver [T-N1.6.2](#t-n1-6-2)). Es la consecuencia que registra el ADR 0001.

**El ADR que queda abierto: el autor desde QGIS.** Este caso todavía no se puede decidir, y por eso el ADR se deja abierto, con sus opciones y lo que falta. No es un ejemplo con id ni tiene corrida: es el texto del ADR, que se completa cuando se decida.

~~~markdown
---
adr: 0002
titulo: Quién pone el autor de un cambio hecho desde QGIS
estado: abierta
vence: antes del Bloque 1 (I6), cuando el caso suma la geometría
---

# ADR 0002 · El autor de un cambio hecho desde QGIS

## Contexto

- Los técnicos del organismo, «con cuenta individual y conexión directa a la base, crean y corrigen la geometría» (Plan de Trabajo de la PPS).
- El Plan pide «Fecha y autor en toda edición, de la aplicación o de QGIS, sin depender de que cada cliente los informe». En el compromiso alcanza la vía de la aplicación; la vía de QGIS entra en el Bloque 1.
- En el caso, el autor «Sale de la identidad, nunca del cuerpo del pedido» (Caso-De-Estudio.md, sección 4.5; historia HC-8). Pero QGIS no pasa por la API: escribe en la tabla.

## Pregunta

¿Quién pone el autor y la fecha de una fila que QGIS escribe directo en la base, sin que el técnico pueda firmar a nombre de otro?

## Opciones

**1. La base los pone** (criterio de esta guía en el detalle). La columna del autor toma por omisión el usuario de la conexión, lo que cubre sólo el alta. Para que al modificar una fila la base lo vuelva a poner hace falta un disparador (*trigger*): una función que la base ejecuta sola en cada alta o modificación de la tabla, antes de guardar la fila. Cómo se escribe y qué cuesta mantenerlo: SIN VERIFICAR hasta T-N2.5.1. En PostgreSQL, `current_user` «Returns the user name of the current execution context». Pide una cuenta de base por técnico, que el Plan ya prevé. Su costo: la aplicación entra a la base con una sola cuenta, así que la base tiene que distinguir esa cuenta, cuyo autor llega de la identidad, de las cuentas de los técnicos. Y `current_user` «can be changed with SET ROLE»: los permisos de cada cuenta tienen que impedirlo.

**2. Sólo la aplicación escribe.** QGIS lee la base y la geometría entra por la API, que pone el autor desde la identidad. Su costo: el Plan traduce el requisito con la «vía de edición de la geometría fijada por el organismo», y un ADR no abarca lo que fija el organismo. Cómo editaría QGIS a través de la API: SIN VERIFICAR.

## Lo que falta para decidir

1. Confirmar con el organismo si la conexión directa de QGIS es una decisión suya. Si lo es, la opción 2 sale de este ADR.
2. Una corrida con dos cuentas de base: la fila que edita un técnico queda firmada con su cuenta, y la que escribe la aplicación, con el usuario de la identidad.
3. Los permisos de las cuentas de los técnicos: que no puedan cambiar de rol ni escribir la columna del autor.

## Consecuencias de dejarla abierta

En el compromiso no frena nada: el autor sale de la identidad, por la vía de la aplicación.
~~~
<!-- etapa 6: ADR 0002, anclas del Plan sacadas del bloque: PC:L115 (técnicos con cuenta individual), PC:L217 (fecha y autor en toda edición), PC:L159 y PC:L188 (QGIS en el Bloque 1), PC:L120 (vía de edición fijada por el organismo) -->

Ninguna de las dos opciones se corrió en el caso, y su comportamiento queda SIN VERIFICAR hasta que lo mida [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->, dueña de la fecha y el autor en la guía 1. Desde QGIS se comprueba en el complemento de Mapas, donde se conecta QGIS y se comprueba el autor ([U-N9.3](#u-n9-3)<!-- etapa 6 -->); el diseño de las cuentas de base que pide el punto 3 es de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->.

En la tarea 3 este ADR se escribe abierto. Mientras tanto, [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 --> construye la fecha y el autor por la vía de la aplicación, la que pide el compromiso del Plan<!-- etapa 6: PC:L159 -->; el ADR tiene que cerrarse antes de I6, cuando QGIS entra al caso.

**El ADR que escribe el practicante en la tarea 3.** El caso que propone el temario para ese ADR es éste: ¿el panel usa `Application` en el mismo proceso o consume la API? El criterio está en la guía de referencia, en la nota de la tabla de referencias permitidas: un cliente referencia `Application` «Solo si el cliente corre en el mismo proceso que el backend (Blazor en el servidor) y es el único. La señal para dejar de hacerlo es la aparición de un cliente remoto» (`ARQ`<!-- etapa 6: ARQ:L2424 -->). Los ejemplos de esta guía eligieron que el panel consuma la API, y por eso en EJ-N1.11 el panel referencia sólo `Contracts`; es una decisión del temario para sus ejemplos, no del proyecto<!-- etapa 6: ART §4.4, K-I.1 -->. El ADR del proyecto la confirma o la cambia, con las dos variantes como alternativas. Su plantilla está en la parte 7.

#### 5. Preguntas guía

- ¿Qué decisión de esta solución no es nuestra y no va en un ADR?
  - *Pista:* [T-N1.7.2, parte 2](#t-n1-7-2), el «Qué no es» del primer bloque.
- ¿Qué corrida o qué prueba descartaría tu alternativa, en lugar de una opinión?
  - *Pista:* [T-N1.7.2, parte 4](#t-n1-7-2): «La corrida que descarta la alternativa A» y «Lo que demuestra para el ADR».
- Leés el ADR 0001: ¿qué tendría que pasar en el caso para que deje de valer?
  - *Pista:* la sección «Deja de valer si» del ADR 0001, en [T-N1.7.2, parte 4](#t-n1-7-2), y la escalera de [T-N1.7.1](#t-n1-7-1).
- Un compañero te devuelve tu ADR del panel con «falta la otra variante»: ¿qué agregás, y con qué ancla?
  - *Pista:* «El ADR que escribe el practicante en la tarea 3», en [T-N1.7.2, parte 4](#t-n1-7-2), y la plantilla de la parte 7.
- ¿Cuándo no aplica? Cuando la decisión la fija el organismo<!-- etapa 6: PG:L65 -->, y cuando no es de arquitectura: el nombre de una variable o el orden de dos líneas no llevan ADR.
  - *Pista:* [T-N1.7.2, parte 2](#t-n1-7-2), la respuesta del primer bloque.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Elegimos proyectos porque es la buena práctica» | «Proyectos: con carpetas, un dominio que nombra a `Infrastructure` compila (EJ-N1.15, pasos 3 y 4)» |
| «Alternativas: carpetas, un proyecto» | Cada alternativa con su motivo de descarte y su ancla |
| Un ADR que «decide» usar .NET 10 | .NET 10 lo fija el Plan<!-- etapa 6: PC:L229 -->: no lleva ADR |
| «Decidimos más adelante» | Estado «abierta», con las opciones, lo que falta y cuándo vence |

**Antipatrones.** Escribir el ADR después del código, para justificarlo; no decir cuándo deja de valer; copiar el motivo de otro repositorio sin ver si rige en éste (es lo que descarta la alternativa A); dar por cerrada una decisión a la que le falta un dato.

**Puntos clave.**
- Un ADR guarda una decisión propia con su contexto, sus alternativas y sus consecuencias; lo que fija el organismo no va.
- Una alternativa se descarta con un motivo comprobable, mejor si es una corrida.
- «Deja de valer si» y «Pruebas que la sostienen» lo mantienen vivo.
- Si falta un dato, el ADR queda abierto, con sus opciones y lo que falta.

#### 7. Anexo

Plantilla comentada del ADR. Se publica como [`Plantilla-ADR.md`](Plantilla-ADR.md), la plantilla de la guía 1<!-- etapa 6: PLAN §5.3 -->, para copiar y adaptar; su texto es éste. Para leer un ADR heredado, la misma plantilla y [T-N1.7.4](#t-n1-7-4). Cada comentario es la pregunta que completa el campo.

~~~markdown
---
adr: <número correlativo; no se reutiliza>
titulo: <la decisión, en pocas palabras>
estado: <abierta | aceptada | reemplazada por el ADR n>
fecha: <AAAA-MM-DD>
vence: <sólo si está abierta: ¿antes de qué incremento o de qué hecho hay que decidir?>
---

# ADR <n> · <la decisión, como frase>

## Contexto
<!-- ¿Qué problema obliga a decidir, con qué señales (T-N1.7.1), y qué dice el Plan, con su ancla? -->
<!-- ¿Es una decisión propia? Si la fijó el organismo, no va en un ADR. -->

<!-- Si el estado es «abierta», estas cuatro secciones reemplazan a Decisión y Alternativas
     (como el ADR 0002 de T-N1.7.2):
## Pregunta
     ¿Qué hay que decidir, dicho en una pregunta?
## Opciones
     ¿Qué opciones hay, y qué cuesta cada una?
## Lo que falta para decidir
     ¿Qué dato, qué corrida o qué respuesta falta, y quién la da?
## Consecuencias de dejarla abierta
     ¿Qué frena, y qué no, mientras no se decida?
-->

## Decisión
<!-- ¿Qué se decidió, dicho para que se pueda comprobar (una tabla, una regla)? -->

## Alternativas
<!-- ¿Qué otras opciones había, y por qué se descartó cada una? ¿Qué corrida o fuente lo muestra? -->
<!-- En el ADR del panel: variante 1, el panel usa Application en el mismo proceso; variante 2, el panel
     consume la API. Criterio: ¿el panel corre en el mismo proceso y es el único cliente? (ARQ L2424) -->

## Consecuencias
<!-- ¿Qué se gana, qué se paga y qué queda sin cubrir? -->

## Deja de valer si
<!-- ¿Qué señal obligaría a revisar esta decisión? -->

## Pruebas que la sostienen
<!-- ¿Qué prueba o qué salida fallaría si alguien rompe la decisión? -->

## Fuentes
<!-- ¿Qué fuentes oficiales y qué salidas se citan, con su revisión y su fecha? -->
~~~

**Lista de verificación.**
- [ ] La decisión es propia: no repite algo fijado por el organismo.
- [ ] El contexto nombra las señales, con ancla.
- [ ] Hay al menos una alternativa, con su motivo de descarte comprobable.
- [ ] Las consecuencias dicen también lo que la decisión no cubre.
- [ ] «Deja de valer si» y «Pruebas que la sostienen» están completos.
- [ ] Si falta un dato, el estado es «abierta» y dice qué falta y cuándo vence.
- [ ] Lo revisó un compañero.

**Fuentes.**
- EJ-N1.15, `Ejemplos/01-Clean/EJ-N1.15-ADR-Capas/` (`docs/adr/0001-capas-como-proyectos.md` y `SALIDA.md`, SDK 10.0.403, 2026-12-09); EJ-N1.11, `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md`, pasos 5 a 7.
- `ARQ`, revisión `19fa5b9`: §8.3 (L2409-L2424).
- Lab-E2E.WebBlazor (público), ADR 0003, revisión `1f02f40`. https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/1f02f40/docs/adr/0003-capas.md, consultado el 2026-12-09.
- PostgreSQL Global Development Group. *System Information Functions and Operators*, PostgreSQL 18, tabla 9.71 y su nota. https://www.postgresql.org/docs/18/functions-info.html, consultada el 2026-12-09.

<a id="t-n1-7-3"></a>
### T-N1.7.3 Evaluar un paquete NuGet

Marca PPS: esencial; Central Package Management, opcional · Escenarios: E1 · Ejemplos: EJ-N1.9 (E: captura L24, SDK 10.0.400, imagen `mcr.microsoft.com/dotnet/sdk:10.0@sha256:e1ffd2a92ae8…`, 2026-09-18)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir si un paquete de terceros puede entrar al proyecto con cinco preguntas, dos de ellas comprobables desde la terminal, y a fijar su versión en un solo lugar.

**Qué se necesita.** [T-N1.1.2](#t-n1-1-2) (qué es un paquete NuGet y en qué se diferencia de una referencia de proyecto), [U-N1.6](#u-n1-6), una terminal y red.

Un paquete NuGet trae código de afuera de la solución: alguien más lo escribió, lo mantiene y le pone una licencia. Sumarlo cuesta una línea en el `.csproj`, y sacarlo después puede costar mucho más. El Plan pide las «versiones fijadas» en la tarea 5<!-- etapa 6: PC:L341 -->. Esta sección enseña la ficha que se completa antes de la primera línea de código que dependa del paquete, con un caso real: AutoMapper, que cambió de licencia y tenía una vulnerabilidad conocida en su última versión de licencia MIT.

#### 2. Definición

**¿Puedo sumar este paquete al proyecto?**

**Respuesta: sí, si pasa cinco preguntas, «soporte, licencia, vulnerabilidades conocidas, alternativa nativa y costo de salida; las cinco antes de agregar la primera línea que dependa del paquete» (`ARQ`<!-- etapa 6: ARQ:L2502 -->).**

Resuelve el «lo agrego y vemos» que deja al proyecto atado a un paquete que no puede usar. **Qué no es:** elegir «el más descargado», ni comprobar que compila: un paquete popular puede tener una licencia que el organismo no puede aceptar, y uno que compila puede tener un aviso de seguridad. Tampoco es una referencia de proyecto: la referencia une dos proyectos propios ([T-N1.1.2](#t-n1-1-2)); el paquete trae código ajeno.

Cinco términos de apoyo, en una frase cada uno. La **licencia** es el permiso con que el autor deja usar su código, y sus condiciones. Una **licencia dual** ofrece dos licencias a elegir, por ejemplo una abierta con obligaciones y una comercial paga. Un **aviso de seguridad** es la publicación de una vulnerabilidad conocida: GitHub los numera `GHSA-…` y el registro común los numera `CVE-…`. La **alternativa nativa** es hacer lo mismo con la plataforma o con código propio, sin el paquete. El **costo de salida** es lo que hay que reescribir si el paquete se saca.

**¿Qué pide el Plan sobre las licencias, y hasta dónde llega?**

**Respuesta: código abierto «Sin excepciones: lenguaje, marco de trabajo y librería de mapa»<!-- etapa 6: PC:L221 -->, no para todo paquete; la licencia de cada paquete se evalúa igual en la ficha.**

Resuelve leer el Plan con su alcance. **Qué no es:** una regla que prohíba todo paquete con licencia comercial, ni un permiso para cualquier licencia en lo que no es lenguaje, marco ni mapa. El caso que enseña la guía de referencia: MediatR, «12.5.0 Apache-2.0; desde 13.0.0 RPL-1.5 o comercial», y AutoMapper, «14.0.0 es la última MIT» y «desde 15.0.0 RPL-1.5 o comercial» (`ARQ`<!-- etapa 6: ARQ:L2722-L2723 -->). La licencia comercial tiene una versión comunitaria gratuita, que la misma guía registra como «No disponible para agencias de gobierno ni cuasi gubernamentales» (`ARQ`<!-- etapa 6: ARQ:L2724 -->): ése es el motivo que pesa para el organismo. La otra opción, RPL-1.5, es una licencia abierta: la Open Source Initiative la lista como aprobada («Approved: September 1, 2009»), pero obliga a publicar el código de las extensiones también en el uso interno, salvo la investigación y el uso personal: su «Deploy» incluye «any and all internal use or distribution of Licensed Software within Your business or organization other than for Research and/or Personal Use», y «You must make available, under the terms of this License, the Source Code of any Extensions that You Deploy» (OSI). Si esa obligación es aceptable para el organismo es una pregunta legal: SIN VERIFICAR. Los datos de licencias de la guía de referencia son de 2026-09-18, y ella misma advierte: «Antes de usarlos en una decisión, volver a verificarlos en la fuente» (`ARQ`<!-- etapa 6: ARQ:L2713 -->); aquí sólo se volvió a verificar RPL-1.5.

**¿Dónde se fija una sola vez la versión de cada paquete, para que todos los proyectos usen la misma?**

**Respuesta: en Central Package Management (CPM), un archivo `Directory.Packages.props` en la raíz del repositorio con la propiedad `ManagePackageVersionsCentrally` en `true` (opcional).**

Resuelve que dos proyectos de la misma solución terminen con versiones distintas del mismo paquete. Microsoft lo explica así: «create a `Directory.Packages.props` file at the root of your repository and set the MSBuild property `ManagePackageVersionsCentrally` to `true`», y en cada proyecto se escribe el `<PackageReference />` «without the `Version` attribute» (Microsoft Learn, *Central Package Management*, actualizada el 2026-03-03). El repositorio de los ejemplos de esta guía lo usa: su `Directory.Packages.props` fija, por ejemplo, NUnit para todas las pruebas. **Qué no es:** `global.json`, que fija la versión del SDK y no la de los paquetes ([T-N1.1.1](#t-n1-1-1)).

La ficha completa deja una decisión, «entra con la versión X» o «no entra: alternativa nativa», y una línea en `Directory.Packages.props` si entra. Con eso termina la parte de N1 que se construye. Lo que queda, la pregunta «¿qué estilos voy a oír nombrar y por qué todavía no los necesito?», es de reconocimiento y la responde [U-N1.8](#u-n1-8).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Todo paquete del esqueleto del alta del tramo sale de `Directory.Packages.props`; uno nuevo pasa antes por la ficha. El mapeo, por ejemplo, tiene su alternativa nativa (constructores y métodos escritos a mano, `ARQ` §9.4). La ficha entra en I1, con las versiones fijadas de la tarea 5 | C3: en el compromiso |
| E2 | El bacheo usa los mismos paquetes; no agrega ficha si no agrega paquete | Ninguno |
| E4 | Con las versiones fijas, otra computadora restaura los mismos paquetes | Con el SDK de `global.json` ([T-N1.1.1](#t-n1-1-1)) |
| E5 | Los paquetes de un cliente MAUI pasan la misma ficha | C2; fuera del compromiso |
| E3, E6, E7 | No aplica: QGIS no es un paquete del proyecto, la revisión en oficina no suma código, y en E7 todavía no se suma ningún paquete | — |

En C1 no hay diferencia: la ficha es la misma con B y con C. Con C, si un asistente propone un paquete, la ficha se completa igual antes de aceptarlo (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N1.9 (E).** Demuestra las dos comprobaciones que se hacen desde la terminal: la vulnerabilidad conocida con `dotnet list package --vulnerable`, que consulta la base de avisos de nuget.org, y la licencia que declara cada versión en su archivo de metadatos, el `.nuspec` (`ARQ`<!-- etapa 6: ARQ:L2506 -->). Precondiciones: un proyecto descartable (en la captura, `EvaluarDependencia`; por ejemplo, una consola de `dotnet new console`), red y `curl`, el programa de terminal que descarga una URL. Dónde: `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L24-evaluar-dependencia.txt` de Lab-Documentos, último cambio en `203ebd7` (revisión del repositorio `19fa5b9`); SDK 10.0.400, imagen `mcr.microsoft.com/dotnet/sdk:10.0` con el digest `sha256:e1ffd2a92ae84c1291bc1b6887501f8af98e6331e7af6d4c8d37168c5e87a64c` (la etiqueta `10.0` se mueve; el digest fija la imagen que corrió), 2026-09-18. No se volvió a correr con el SDK 10.0.403.

La orden de la captura, partida en líneas para leerla:

```bash
dotnet add package AutoMapper --version 14.0.0 | tail -3
dotnet list package --vulnerable
for v in automapper/14.0.0 automapper/15.0.0 mediatr/12.5.0 mediatr/13.0.0; do
  echo "== $v"
  curl -s https://api.nuget.org/v3-flatcontainer/$v/$(basename $(dirname $v)).nuspec \
    | grep -o "<license[^>]*>[^<]*</license>"
done
```

Resultado esperado, tal como quedó registrado. La salida de `dotnet add` está cortada por `tail -3` y no trae avisos. El aviso aparece en la restauración que hace `dotnet list package --vulnerable` antes de listar:

```text
/tmp/work/EvaluarDependencia/EvaluarDependencia.csproj : warning NU1903: Package 'AutoMapper' 14.0.0 has a known high severity vulnerability, https://github.com/advisories/GHSA-rvv3-g6hj-g44x
```

y la lista de vulnerables y las licencias:

```text
Project `EvaluarDependencia` has the following vulnerable packages
   [net10.0]: 
   Top-level Package      Requested   Resolved   Severity   Advisory URL                                     
   > AutoMapper           14.0.0      14.0.0     High       https://github.com/advisories/GHSA-rvv3-g6hj-g44x

== automapper/14.0.0
<license type="expression">MIT</license>
== automapper/15.0.0
<license type="file">LICENSE.md</license>
== mediatr/12.5.0
<license type="expression">Apache-2.0</license>
== mediatr/13.0.0
<license type="file">LICENSE.md</license>
```

Cómo se lee. En 14.0.0 la licencia es una **expresión**, `MIT`, que se reconoce sin abrir nada; en 15.0.0 pasa a ser un **archivo**, `LICENSE.md`, que hay que abrir para saber qué dice. Según la guía de referencia, ese archivo es la licencia dual (`ARQ`<!-- etapa 6: ARQ:L2515 -->). El aviso GHSA-rvv3-g6hj-g44x (CVE-2026-32933, severidad alta) es una denegación de servicio, y está corregido en 15.1.1 y 16.1.1 (`ARQ`<!-- etapa 6: ARQ:L2515 -->): la versión sin la falla es una versión con licencia dual. La base de avisos cambia con el tiempo, así que una corrida de hoy puede listar otros avisos: SIN VERIFICAR.

La ficha que sale de la captura, con los datos de la guía de referencia a 2026-09 (`ARQ` §9.4):

| Pregunta | AutoMapper | Mapeo a mano |
| --- | --- | --- |
| ¿Tiene soporte? | Sí, en la rama con licencia dual | No aplica |
| ¿Qué licencia? | MIT hasta 14.0.0; RPL-1.5 o comercial desde 15.0.0 | Código propio |
| ¿Vulnerabilidades conocidas? | Alta (denegación de servicio) en toda versión menor que 15.1.1 y en 16.0.0 a 16.1.0 | Ninguna agregada |
| ¿Hay alternativa nativa? | Constructores y métodos `From` escritos a mano | — |
| ¿Cuánto cuesta salir? | Reescribir cada perfil de mapeo | — |

Decisión: no entra. La guía de referencia no adopta AutoMapper ni MediatR, porque «el caso no necesita lo que aportan» (`ARQ`<!-- etapa 6: ARQ:L2525 -->), y el caso de estudio tampoco: [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 --> recomienda el mapeo a mano o la proyección, y nombra AutoMapper sólo por su licencia (el temario de las guías)<!-- etapa 6: ART §5.1.4, fila de T-N3.1.5 -->.

**CPM en los ejemplos (opcional).** Cada proyecto de los ejemplos nombra el paquete sin versión, como el de pruebas de EJ-N1.15: `<PackageReference Include="NUnit" />`. La versión está una sola vez, en `Directory.Packages.props`, en la raíz del repositorio de las guías.

#### 5. Preguntas guía

- ¿Qué mirarías antes de agregar un paquete, y cuáles de esas cosas podés comprobar desde la terminal?
  - *Pista:* [T-N1.7.3, parte 2](#t-n1-7-3), el primer bloque, y EJ-N1.9 en la parte 4.
- Te proponen sumar MediatR «para ordenar los casos de uso»: ¿qué responde cada fila de la ficha, y cuál es la alternativa nativa ([T-N1.5.1](#t-n1-5-1))?
  - *Pista:* el bloque de las licencias en [T-N1.7.3, parte 2](#t-n1-7-3), que trae el caso de MediatR, y la ficha de la parte 7; la alternativa nativa, en [T-N1.5.1, parte 2](#t-n1-5-1).
- La única versión sin la vulnerabilidad tiene otra licencia: ¿qué decidís, y a quién se lo preguntás?
  - *Pista:* «Cómo se lee», en [T-N1.7.3, parte 4](#t-n1-7-3), y el bloque «¿Qué pide el Plan sobre las licencias, y hasta dónde llega?» de la parte 2.
- ¿Por qué una licencia `LICENSE.md` pide más trabajo que una expresión `MIT`?
  - *Pista:* «Cómo se lee», en [T-N1.7.3, parte 4](#t-n1-7-3).
- ¿Cuándo no aplica? A lo que el Plan ya fijó como plataforma: .NET 10 no se evalúa con la ficha<!-- etapa 6: PC:L229 -->; de eso sólo se fija la versión. Tampoco a un experimento descartable que nunca llega al repositorio (criterio de esta guía).
  - *Pista:* [T-N1.7.2, parte 2](#t-n1-7-2), el «Qué no es» del primer bloque.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Tiene millones de descargas, es confiable» | La ficha con las cinco filas y su fuente |
| «Licencia: ver nuget.org» | «14.0.0: expresión `MIT`; 15.0.0: archivo `LICENSE.md` con licencia dual (L24)» |
| La versión escrita en cada `.csproj` | Una sola vez, en `Directory.Packages.props` |
| «Actualizamos a la última» | «Actualizamos a 15.1.1 porque corrige GHSA-rvv3-g6hj-g44x; cambia la licencia: se revisa la ficha» |

**Antipatrones.** Agregar el paquete y evaluarlo después; confiar en un dato de licencia sin fecha; leer el Plan como si exigiera código abierto para todo paquete, o como si no exigiera nada; actualizar una versión sin volver a mirar su licencia.

**Puntos clave.**
- Cinco preguntas antes de la primera línea que dependa del paquete: soporte, licencia, vulnerabilidades, alternativa nativa y costo de salida.
- La vulnerabilidad y la licencia se comprueban desde la terminal; los datos de licencias son volátiles y llevan fecha.
- El Plan exige código abierto para el lenguaje, el marco y la librería de mapa; la licencia de todo paquete se evalúa igual.
- Las versiones se fijan una vez, en `Directory.Packages.props` (CPM, opcional).

#### 7. Anexo

La ficha de paquete no tiene archivo propio<!-- etapa 6: PLAN §5.3 no la nombra -->: se comenta aquí y se guarda junto al ADR o en la descripción del cambio que suma el paquete (criterio de esta guía).

| Campo | Pregunta que lo completa |
| --- | --- |
| Paquete y versión | ¿Qué paquete, en qué versión exacta, y para qué lo necesita el caso? |
| Soporte | ¿Quién lo mantiene, y la versión elegida sigue recibiendo correcciones? |
| Licencia | ¿Es una expresión o un archivo? ¿Qué dice el archivo? ¿Qué obliga, y lo puede aceptar el organismo? Con la fecha de la consulta |
| Vulnerabilidades conocidas | ¿Qué da `dotnet list package --vulnerable` hoy? ¿En qué versión se corrige cada aviso, y con qué licencia viene esa versión? |
| Alternativa nativa | ¿Lo resuelve la plataforma o un código propio corto? |
| Costo de salida | ¿Cuántos archivos habría que reescribir si se saca? |
| Decisión | ¿Entra, con qué versión fijada en `Directory.Packages.props`, o queda afuera y por qué? |

**Lista de verificación.**
- [ ] Las cinco preguntas respondidas, cada una con su fuente y su fecha.
- [ ] La licencia leída en el `.nuspec` de la versión elegida, no de otra.
- [ ] `dotnet list package --vulnerable` corrido con la versión elegida.
- [ ] Si la decisión es «entra», la versión está en `Directory.Packages.props` y el `.csproj` no la repite.
- [ ] Si la decisión cambia la estructura, se escribió o actualizó el ADR ([T-N1.7.2](#t-n1-7-2)).

**Fuentes.**
- `ARQ`, revisión `19fa5b9`: §9.4 (L2500-L2525) y anexo C (L2713-L2724).
- EJ-N1.9, captura L24 del laboratorio de `ARQ` (público), último cambio en `203ebd7`, SDK 10.0.400, 2026-09-18. https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L24-evaluar-dependencia.txt, consultada el 2026-12-09.
- Open Source Initiative. *Reciprocal Public License 1.5 (RPL-1.5)*. https://opensource.org/license/rpl-1-5, consultada el 2026-12-09.
- Microsoft Learn. *Central Package Management*, actualizada el 2026-03-03. https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management, consultada el 2026-12-09.
- `Directory.Packages.props`, en la raíz del repositorio de las guías.

<a id="t-n1-7-4"></a>
### T-N1.7.4 Leer un ADR heredado y aceptarlo o reemplazarlo

Marca PPS: complementario · Escenarios: E7, E1 · Ejemplos: EJ-N1.15 (AC, el ADR 0001 transcripto en [T-N1.7.2](#t-n1-7-2)) · EJ-N7.14 (el traspaso desde `id1-i5`, en [U-N7.8](#u-n7-8))

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer un ADR que escribió otro grupo, comprobar si su decisión todavía vale con lo que el mismo ADR dice («Deja de valer si» y «Pruebas que la sostienen»), y decidir entre seguirlo y reemplazarlo con un ADR nuevo, sin editar el viejo.

**Qué se necesita.** [T-N1.7.2](#t-n1-7-2) (las partes de un ADR y sus estados) y el sistema levantado desde la etiqueta que se recibió ([T-N7.8.2](#t-n7-8-2)).

Quien recibe un sistema hecho ([U-N7.8](#u-n7-8)) recibe también sus decisiones. Algunas le van a parecer raras, y la tentación es cambiarlas en la primera semana. Esta sección enseña a leerlas antes: un ADR heredado no es una opinión del grupo anterior, es la respuesta a un problema que ese grupo tenía, con las señales que lo obligarían a cambiar.

#### 2. Definición

**Pregunta: recibí un ADR que no escribí: ¿lo sigo o lo cambio?**

**Respuesta: lo sigo mientras ninguna de sus señales de «Deja de valer si» se haya cumplido y sus «Pruebas que la sostienen» pasen; si una señal se cumplió, o hay un hecho nuevo que el contexto no consideró, escribo un ADR nuevo que lo reemplaza, y el viejo queda marcado como reemplazado.**

Resuelve dos errores opuestos: obedecer una decisión que ya no vale, y deshacer una que sí vale porque no se entendió su porqué. La guía del Servicio Digital del gobierno del Reino Unido nombra el caso: «This is especially true as new people join the projects when those involved in the early stages are no longer around.», es decir, el porqué se pierde sobre todo cuando llega gente nueva y los que decidieron ya no están ([GDS Way, *Architecture decisions*](https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html)). **Qué no es:** editar el ADR viejo para que diga otra cosa. Martin Fowler: «Once an ADR is accepted, it should never be reopened or changed - instead it should be superseded.» ([Architecture Decision Record](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html)). La misma guía del Reino Unido pide que el viejo quede «clearly marked as “superseded”», marcado a la vista como reemplazado.

**¿En qué orden se lee un ADR heredado?**

**Respuesta: estado y fecha; contexto; «Deja de valer si»; «Pruebas que la sostienen», corridas sobre la etiqueta recibida; recién después, la decisión y las alternativas.**

Resuelve leer sólo la decisión y juzgarla por gusto. El estado dice si hay algo que seguir: uno «abierto» es trabajo heredado, con su vencimiento, y va a la lista de lo pendiente ([T-N7.8.3](#t-n7-8-3)); uno «reemplazado» remite al que rige. El contexto dice qué problema había. Las dos partes del final dicen si el problema sigue igual. **Qué no es:** una auditoría de todo el registro: se leen primero los ADR que tocan la pieza que se va a construir.

**¿Qué queda escrito después de leerlo?**

**Respuesta: una de tres cosas: «aceptado, sin cambios» (una línea en el traspaso recibido o en la descripción del primer cambio), un ADR nuevo con estado «aceptada» que dice en su contexto a cuál reemplaza, o una pregunta abierta, con su vencimiento, si falta un dato para decidir.**

Resuelve que la decisión de seguir también se pierda. El ADR nuevo se escribe con la misma plantilla, [`Plantilla-ADR.md`](Plantilla-ADR.md), y el viejo cambia sólo su estado a «reemplazado por el ADR n» (criterio de esta guía, sobre las dos fuentes de arriba).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Antes de planificar el incremento que se hereda, se leen los ADR que lo tocan | C3: lo pendiente del caso define cuáles se leen primero |
| E1 | La pieza nueva del alta del tramo respeta la estructura decidida en el ADR 0001, salvo que una de sus señales se haya cumplido | Ninguno |
| E2 a E6 | No agregan nada propio: se aplica cuando el cambio toca una decisión registrada | — |

En C1 no hay diferencia de fondo. Con C, si un asistente propone «simplificar» una estructura decidida, se le pide que lea el ADR y diga qué señal de «Deja de valer si» se cumplió (criterio de esta guía).

#### 4. Ejemplos concretos

**El ADR 0001, leído por quien llega.** Es el de EJ-N1.15 que transcribe [T-N1.7.2](#t-n1-7-2): cada capa del backend es un proyecto. Quien recibe el sistema en I5 lo lee en el orden de la parte 2. Estado: aceptada. «Deja de valer si»: se revisa la escalera de [T-N1.7.1](#t-n1-7-1) leída al revés; si ninguna señal se cumplió, la decisión sigue. «Pruebas que la sostienen»: se corren sobre la etiqueta recibida; si pasan, queda «aceptado, sin cambios», en una línea.

**El ADR 0002, abierto.** Quién firma un cambio hecho desde QGIS. Llega abierto, con lo que falta para decidir: no se sigue ni se reemplaza; pasa a la lista de trabajo heredada, con su vencimiento ([T-N7.8.3](#t-n7-8-3)).

**Un reemplazo.** Si el grupo que llega suma un segundo cliente de la API además del panel, se cumple la condición que el ADR del panel puso para consumir la API en vez de usar `Application` en el mismo proceso (la variante 2 del Anexo de [T-N1.7.2](#t-n1-7-2)). Se escribe un ADR nuevo con esa señal en su contexto, y el viejo pasa a «reemplazado por el ADR n».

#### 5. Preguntas guía

- Te parece que el ADR 0001 tiene demasiados proyectos: ¿qué parte del ADR mirás antes de proponer cambiarlo?
  - *Pista:* el segundo bloque de [T-N1.7.4, parte 2](#t-n1-7-4).
- ¿Por qué no se corrige el ADR viejo para que diga lo nuevo?
  - *Pista:* la cita de Fowler en [T-N1.7.4, parte 2](#t-n1-7-4).
- Recibiste un ADR «abierto» con el vencimiento pasado: ¿qué hacés con él?
  - *Pista:* [T-N7.8.3](#t-n7-8-3), lo pendiente como lista de trabajo.
- ¿Cuándo no aplica? Cuando el sistema lo hizo el mismo grupo y la decisión es de este incremento: ahí se revisa el ADR propio con [T-N1.7.2](#t-n1-7-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «No entendemos por qué son cinco proyectos, los juntamos» | «El ADR 0001 sigue: ninguna señal de "Deja de valer si" se cumplió y sus pruebas pasan en la etiqueta recibida» |
| Editar el ADR 0001 para que diga la decisión nueva | ADR nuevo que nombra al 0001 en su contexto; el 0001 queda «reemplazado por el ADR n» |
| El ADR abierto, olvidado | El ADR abierto en la lista de lo pendiente, con dueño y vencimiento |

**Antipatrones.** Cambiar una decisión heredada antes de levantar el sistema y correr sus pruebas; reemplazar por gusto, sin una señal; borrar el ADR viejo.

**Puntos clave.**
- Un ADR heredado se lee por estado, contexto, «Deja de valer si» y sus pruebas, antes que por su decisión.
- Se sigue mientras ninguna señal se cumplió y sus pruebas pasan.
- Se reemplaza con un ADR nuevo; el viejo no se edita, sólo cambia su estado.
- La decisión de seguirlo también queda escrita.

#### 7. Anexo

La plantilla es la misma de [T-N1.7.2](#t-n1-7-2): [`Plantilla-ADR.md`](Plantilla-ADR.md). Para leer uno heredado, esta lista.

**Lista de verificación.**
- [ ] El sistema está levantado desde la etiqueta recibida.
- [ ] Leí estado, contexto, «Deja de valer si» y «Pruebas que la sostienen» antes que la decisión.
- [ ] Corrí sus pruebas sobre la etiqueta.
- [ ] Quedó escrito «aceptado, sin cambios», un ADR nuevo que lo reemplaza o una pregunta abierta con vencimiento.
- [ ] Si lo reemplacé, el viejo sólo cambió su estado y remite al nuevo.

**Fuentes.**
- Martin Fowler. *Architecture Decision Record*. https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html, consultada el 2026-12-21.
- Government Digital Service. *The GDS Way: Architecture decisions*. https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html, consultada el 2026-12-21.
- EJ-N1.15, `Ejemplos/01-Clean/EJ-N1.15-ADR-Capas/` (`docs/adr/0001-capas-como-proyectos.md`).
