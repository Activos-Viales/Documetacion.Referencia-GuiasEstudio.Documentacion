<a id="u-n5-7"></a>
## U-N5.7 Plan, usabilidad y defectos

Marca PPS: esencial<!-- etapa 6: ART:L914, L936-L938; prueba de arquitectura esencial por K-I.2, ART:L505 -->

**De qué va.** Los capítulos anteriores de esta guía enseñan a comprobar algo: una regla, un endpoint, una escritura en la base, un criterio de aceptación. Este capítulo trata lo que rodea a esas pruebas y que ninguna de ellas dice sola. Primero, qué se decidió no comprobar, quién aceptó ese riesgo y cuándo se puede decir que la prueba terminó: es el plan de pruebas. Después, si una persona de carga puede dar de alta un tramo y un bacheo sin ayuda, y dónde queda lo que se le trabó: la prueba de usabilidad breve y el registro de defectos. Por último, cómo se escriben las tres métricas de calidad que pide el Plan de Trabajo de la PPS de modo que una prueba o una medición pueda decir «no cumple», sin que la guía les invente el valor. La pregunta que abre el capítulo es la del plan: ¿qué decidimos no probar, y quién lo firmó? Un aviso de vocabulario: «el Plan de Trabajo», con mayúscula, es el de la PPS; «el plan de pruebas», con minúscula, es el documento de [T-N5.7.1](#t-n5-7-1).

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan de Trabajo (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->). La tarea 8 del Plan reparte las pruebas entre «los tres, cada uno sobre su porción», con el perfil B «como referente de pruebas»<!-- etapa 6: FPT:L765 -->. Una porción es la parte del compromiso (el alcance de 60 horas de la PPS) que demuestra un incremento: la A es el tramo, la B el bacheo y la C los niveles de usuario con el autor ([Marco de referencia, §5](#mr-incrementos)<!-- etapa 6 -->). La tarea 4 pide las métricas de calidad<!-- etapa 6: FPT:L623-L625 -->. Sirve en tres escenarios del marco ([Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->): E1, el alta de un tramo; E2, el alta de un bacheo sobre un tramo que existe, que son las dos partes de la tarea de la prueba de usabilidad; y E4, la demostración en otra computadora con contenedores desde cero, donde el plan dice qué se corre y las métricas piden «pruebas en verde en cada integración». De los contextos del marco ([§3](#mr-contextos)<!-- etapa 6 -->), lo cambia sólo C1, el método: con el tradicional el plan se escribe con la lista de historias y se ejecuta al cierre; con SDD, sale de la especificación. La sesión con una persona es igual en los dos.

**Qué deja.** Un plan de pruebas de una página para una porción del compromiso, con sus exclusiones firmadas y su criterio de salida escrito antes de probar; el guion de una sesión de usabilidad, el registro de defectos que deja y el apartado de usabilidad del informe; y las tres métricas de calidad escritas en forma verificable, con la dirección de dependencias vigilada por una prueba que se vio fallar. Se comprueba con lo que la unidad pide como evaluación, «plan de una página y registro»<!-- etapa 6: ART:L914 -->, y con la parte de usabilidad del «informe de pruebas de aceptación y de usabilidad» que la tarea 8 entrega junto con el «registro de defectos»<!-- etapa 6: FPT:L764 -->. Ejercita el punto 1 de la definición de terminado (la aceptación demostrada) y la revisión cruzada de la tarea 8, cuyo rastro es el registro.

**Qué hay que saber antes.**
- [U-N5.6](#u-n5-6) (esta guía, «Del criterio al caso; terminado»): la matriz criterio → caso, el informe de aceptación y la definición de terminado. El plan usa ese informe como criterio de salida, y cada defecto se traza a un criterio de esa matriz (EJ-N5.9).
- [U-N4.7](#u-n4-7)<!-- etapa 6 --> (guía 1, «Usabilidad breve y accesibilidad»): cómo se conduce la prueba de una tarea, qué cuenta como «sin ayuda», la tasa de éxito y la revisión heurística, con el ejemplo EJ-N4.14. Aquí no se vuelve a explicar.
- [T-N5.1.2](#t-n5-1-2) y [T-N5.1.4](#t-n5-1-4) (esta guía): los niveles de prueba y la capa donde se responde cada pregunta. El plan reparte el trabajo por nivel.
- Para [T-N5.7.3](#t-n5-7-3): [U-N1.6](#u-n1-6)<!-- etapa 6 --> (guía 1), la tabla de referencias entre capas y la prueba por capa de EJ-N1.11.
- Las historias HC-2 (alta del tramo) y HC-5 (alta del bacheo), con sus criterios «dado, cuando, entonces», se dan hechas en `Caso-De-Estudio.md` ([§3.2](#cde-historias)<!-- etapa 6 -->); se aprende a escribirlas en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Temas.** [T-N5.7.1 Plan de pruebas](#t-n5-7-1) · [T-N5.7.2 Usabilidad breve](#t-n5-7-2) · [T-N5.7.3 Requisitos no funcionales](#t-n5-7-3)

<a id="t-n5-7-1"></a>
### T-N5.7.1 Plan de pruebas

Marca PPS: esencial · Escenarios: E1, E2, E4 · Ejemplos: EJ-N5.6 (E, ver [T-N5.6.1](#t-n5-6-1); aquí, *Test Plan* §2, §4.3 y §7) · EJ-N5.9 (AC, ver [T-N5.6.1](#t-n5-6-1); aquí, su informe de aceptación como criterio de salida)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir en una página el plan de pruebas de una porción del compromiso: qué niveles se prueban, qué no se prueba y por qué, quién aceptó ese riesgo, y bajo qué condición se empieza y se termina de probar, todo escrito antes de probar.

**Qué se necesita.** La matriz y el informe de aceptación de [U-N5.6](#u-n5-6), los niveles de [T-N5.1.2](#t-n5-1-2) y las historias HC-2 y HC-5 del caso.

Cada capítulo anterior de la guía respondió cómo se comprueba una cosa. Un equipo puede tener todas esas pruebas y no poder contestar tres preguntas: qué quedó afuera a propósito, quién lo aceptó y cuándo se puede decir que la prueba terminó. Sin esas respuestas, la pregunta «¿está listo?» se contesta por sensación. El plan de pruebas es el documento que las contesta antes de empezar. Esta sección define qué lleva, separa el plan de los casos y del informe, muestra un plan de una página para las porciones del tramo y del bacheo, y lo lee contra los informes que ya corrieron. El plan deja escrita la fila de usabilidad que [T-N5.7.2](#t-n5-7-2) ejecuta, y la de métricas que [T-N5.7.3](#t-n5-7-3) vuelve verificable.

#### 2. Definición

**¿Qué decidimos no probar, y quién lo firmó?**

**Respuesta: lo dice el plan de pruebas, el documento que fija antes de probar qué se prueba y en qué nivel, qué queda afuera y por qué, y con qué criterio se entra y se sale de la prueba; lo firma quien acepta el riesgo de lo que queda afuera.**

*Test Plan*, la guía de plan de pruebas de Lab-Documentos (repositorio público `hdcm-dev/Lab-Documentos`, en adelante `TPL`), lo define como el documento que «Establece qué se prueba y con qué profundidad, en qué niveles, sobre qué entornos y datos, quién lo hace, en qué momento, y bajo qué criterios se entra y se sale de cada fase» (`TPL` §2, L30). Resuelve un problema de reparto: «Sin plan, el esfuerzo de prueba se distribuye por familiaridad y no por riesgo: se prueba con exhaustividad lo que es fácil de probar, y se deja sin cubrir lo que es difícil, que suele coincidir con lo caro de fallar» (`TPL` §2, L34). **Qué no es:**
- **El conjunto de casos.** Es «la confusión más frecuente», y `TPL` da la regla para separarlos: «si el contenido cambia cuando se agrega un requisito, es un caso. Si cambia cuando se cambia de opinión sobre cómo asegurar la calidad, es el plan» (`TPL` §2, L42-L44). Los casos del caso de estudio están en la matriz criterio → caso de [T-N5.6.1](#t-n5-6-1); el plan la nombra y no la copia.
- **El informe.** «El plan se escribe antes; el informe de ejecución dice qué pasó» (`TPL` §2, L48). El informe de aceptación de [T-N5.6.4](#t-n5-6-4) y el de usabilidad de [T-N5.7.2](#t-n5-7-2) son lo que el plan lee al final.
- **Sus exclusiones.** Son un campo del plan (el segundo bloque); el plan es el documento entero que las lleva, con la firma de quien acepta el riesgo.
- **El Plan de Trabajo de la PPS.** El Plan de Trabajo reparte tareas y horas del proyecto; el plan de pruebas decide cómo se prueba una porción.

**Quién firma, en el caso.** El Plan de Trabajo no nombra un plan de pruebas: la tarea 4 entrega la lista priorizada, el plan de incrementos, la tabla de riesgos, las métricas de calidad y la matriz de permisos<!-- etapa 6: FPT:L613-L631; búsqueda de «plan de prueba», sin distinguir mayúsculas, en todo el Plan de Trabajo: 0 apariciones -->. Esta guía lo pone junto a la tarea 4 (criterio de esta guía), porque esa tarea define las métricas de calidad y la definición de terminado, y la «Aprueba: tutor de la entidad, con el tutor de la facultad»<!-- etapa 6: FPT:L631 -->. Por eso, en el caso, las exclusiones las firma el tutor de la entidad (criterio de esta guía): es quien recibe el sistema y quien acepta que algo quede sin probar.

**¿Qué se escribe de lo que no se va a probar, para que nadie lo tome por probado?**

**Respuesta: una exclusión: lo que queda afuera, el motivo, el riesgo que se acepta y quién lo aceptó.**

Resuelve el «alcance negativo»: «Un plan que no declara sus exclusiones deja creer que todo está cubierto» (`TPL` §2, L38). La plantilla de `TPL` lo pide en una sección propia, «Qué NO se prueba, y por qué», con este comentario: «La sección que más se omite y más se necesita. Cada exclusión con su motivo y su riesgo aceptado. Sin ella, el lector asume cobertura» (`TPL` §7, L299-L301). **Qué no es:** un olvido. Lo que el plan no nombra no está excluido: está sin decidir, y alguien lo va a leer como cubierto. Tampoco es una promesa para después: si lo excluido se va a probar en otra etapa, la exclusión dice en cuál, y el riesgo sigue aceptado hasta entonces.

**¿Qué condición, escrita antes, decide que se puede empezar a probar y que la prueba terminó?**

**Respuesta: los criterios de entrada y de salida: umbrales escritos antes de probar, cada uno con quién puede autorizar una excepción.**

«Los criterios existen para que la decisión de avanzar sea de la organización y no de quien esté disponible ese día» (`TPL` §4.3, L155). El de entrada dice qué tiene que estar listo para que probar tenga sentido; el de salida, qué tiene que mostrar la prueba para dar la porción por cerrada. `TPL` agrega una columna a la tabla de salida, la de quién decide la excepción: «La columna de excepciones es la que hace utilizable la tabla. Un criterio de salida sin vía de excepción se elude en silencio la primera vez que estorba» (`TPL` §4.3, L180). **Qué no es:** la definición de terminado de [T-N5.6.3](#t-n5-6-3). Aquélla se recorre por historia; el criterio de salida mira la porción entera y lee los informes. Tampoco es algo que se acuerda mirando los resultados: «Cuando el umbral se decide con los resultados a la vista, el umbral es el resultado. Escribirlo antes es lo único que lo hace un criterio» (`TPL` §6, L266).

```mermaid
flowchart LR
  P["Plan de pruebas<br/>(antes de probar)"] --> M["Matriz criterio → caso<br/>(T-N5.6.1)"]
  P --> U["Guion de usabilidad<br/>(T-N5.7.2)"]
  M --> IA["Informe de aceptación<br/>(T-N5.6.4)"]
  U --> IU["Informe de usabilidad<br/>y registro de defectos"]
  IA --> S{"¿Cumple el criterio<br/>de salida del plan?"}
  IU --> S
  S -->|sí| C["La porción cierra"]
  S -->|no| E["Se corrige, o alguien<br/>firma la excepción"]
```

El artefacto que deja la sección es el plan de una página. Su fila de usabilidad nombra una sesión que todavía no se condujo: ¿cómo se conduce, y dónde queda lo que se ve? ([T-N5.7.2](#t-n5-7-2)).

#### 3. Aplicación por escenario

E1 a E7 son los escenarios del marco y C1 a C5 sus contextos ([Marco de referencia, §2 y §3](#mr-escenarios)<!-- etapa 6 -->).

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El plan de la porción del tramo: HC-2 en sus niveles, la parte del tramo en la sesión de usabilidad y las exclusiones de esa porción | C4: la superficie fuera del catálogo es un caso del criterio HC-2.5; el plan no lo repite, lo trae la matriz |
| E2 | El mismo plan, con HC-5 y la parte del bacheo de la sesión | Ninguno |
| E4 | El entorno del plan es la base del Compose, la misma que levanta el sistema desde cero en otra computadora; el criterio de entrada pide que levante sin pasos a mano | C3: en el compromiso, la base sin geometría; en los Bloques, con la del mapa |
| E7 | El plan se escribe con la lista de historias, antes del código; `TPL` llama antipatrón al «plan escrito después del código» (§6, L272) | C1, abajo |
| E3 · No aplica | Las pruebas de la edición desde QGIS son de los Bloques 1 y 2: en el plan del compromiso son una exclusión con su etapa (ver la parte 4) | — |
| E5, E6 · No aplica | Son de la extensión opcional, fuera del compromiso | — |

En C1 el plan tiene los mismos campos y cambia de dónde salen. Con el método tradicional, el plan se escribe junto a la tarea 4 del Plan de Trabajo y se ejecuta con las pruebas de la tarea 8 (criterio de esta guía: el Plan de Trabajo no nombra un plan de pruebas, ver la parte 2). Con SDD, los niveles y los casos salen de la especificación y de su matriz criterio → prueba, que se arma en la guía 5 ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N5.6 (ver [T-N5.6.1](#t-n5-6-1)).** De *Test Plan* esta sección usa tres partes: §2, qué es el plan y qué no es; §4.3, las tablas de entrada y de salida con la columna de excepciones; y §7, la plantilla comentada, de la que salen los campos del plan de una página. Sus ejemplos son de reservas de salas y de una migración entre sistemas, no del caso vial: aquí se toma la forma, y el contenido sale del caso. Dónde: repositorio público `hdcm-dev/Lab-Documentos`, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Plan.md`, en `82b2fe1`.

**El plan de una página de las porciones del tramo y del bacheo.** ILUSTRATIVO: es un plan modelo que escribe esta guía para mostrar la forma llena, no el plan de un equipo; las firmas van en blanco y los umbrales que el Plan de Trabajo deja al equipo dicen «lo fija el equipo». Sigue la plantilla de la guía, `Plantilla-Plan-De-Pruebas.md` (parte 7). Los ejemplos que nombra son los de esta guía y de la guía 1; ninguno de sus datos sale de una corrida, porque un plan no tiene resultados: se escribe antes.

~~~markdown
# Plan de pruebas · Compromiso, porciones A (tramo) y B (bacheo)

Versión del plan: 1 · Fecha: <anterior a la primera corrida de la porción> · Escribe: perfil B, referente de pruebas

## 1. Alcance y porción
HC-2 (alta de un tramo con su superficie, E1) y HC-5 (alta de un bacheo sobre un tramo, E2), con sus diez
criterios de Caso-De-Estudio.md §3.2. Incrementos I2 e I3. La porción C (HC-7 y HC-8) tiene su propio plan.

## 2. Niveles
| Nivel | Qué verifica | Dónde corre | Quién |
| --- | --- | --- | --- |
| Unitaria pura | Las reglas del tramo y del bacheo en Domain (T-N5.2.1) | dotnet test, sin base | quien escribe la regla |
| Unitaria con dobles | El caso de uso: no guarda si una regla falla (T-N5.2.2) | dotnet test, sin base | ídem |
| Integración en proceso | La API: 201, 400 y 422 de cada alta (T-N5.3.1) | dotnet test, con la base del Compose | ídem |
| Integración contra PostGIS | Cada escritura, con la cuenta de la aplicación (U-N5.4) | ídem | ídem |
| Aceptación | Cada criterio con al menos un caso que cubre todo su «entonces» (U-N5.6) | la matriz y su informe | B |
| Usabilidad | Una tarea: dar de alta un tramo y un bacheo, con un usuario de carga (T-N5.7.2) | una sesión, dos practicantes | B conduce, otro observa |

## 3. Exclusiones
| Qué no se prueba | Por qué | Riesgo que se acepta | Hasta cuándo |
| --- | --- | --- | --- |
| E2E de la pantalla (U-N5.5) | Opcional en la guía: el Plan de Trabajo no la nombra | Una regresión de la pantalla se ve recién en la sesión o en la revisión | Mientras sea opcional |
| Carga, contrato entre servicios, mutación | El Plan de Trabajo no las nombra y la base de pruebas no las ejercita | No se sabe cómo responde con volumen | Fuera del proyecto |
| Cuentas de técnico y de consulta, QGIS, provincia | Son de los Bloques 1 y 2 | Lo que hace QGIS no se prueba en el compromiso | Bloque 1 |
| Usabilidad completa | En el compromiso, la breve: una tarea | Otras tareas sin observar | Aceptación del Bloque 2 |
| Rendimiento de los listados, contra un umbral | La métrica existe, el umbral lo fija el equipo (T-N5.7.3) | Sin umbral no hay prueba que falle | Hasta que la tarea 4 fije el valor |
| Usabilidad y cobertura por regla, contra un umbral | Las métricas existen (RNF-02 y RNF-04 de T-N5.7.3), el umbral lo fija el equipo | La sesión y las pruebas se informan, pero ningún número decide que no cumple | Hasta que la tarea 4 fije el valor |

## 4. Entrada y salida
Entrada: la rama a integrar compila sin errores; unitarias e integración en verde; la base del Compose levanta
desde cero y se siembra; la matriz tiene al menos un caso por criterio.

| Criterio de salida | Umbral | Quién autoriza la excepción |
| --- | --- | --- |
| Historias del alcance en el informe de aceptación | todas «aceptada» | sin excepción |
| Sesión de usabilidad | conducida e informada, «k de n» | tutor de la entidad |
| Defectos abiertos críticos | 0 | sin excepción |
| Defectos abiertos mayores | lo fija el equipo | tutor de la entidad |
| Defectos abiertos menores | cada uno con responsable | B |

## 5. Casos por criterio
La matriz criterio → caso (matriz.psv) y su informe de aceptación.

## 6. Entorno
La base del Compose (postgis/postgis, la versión del repositorio) y el SDK de global.json, los de E4.

## 7. Defectos
En el gestor de incidencias del proyecto, con los campos del registro de defectos (T-N5.7.2). Los cierra
quien los corrige, con el caso o la sesión que lo verifica.

## 8. Métricas de calidad
Las de la tarea 4, escritas en forma verificable (T-N5.7.3).

## 9. Firmas
| Papel | Quién | Fecha |
| --- | --- | --- |
| Escribió el plan | | |
| Aceptó las exclusiones | | |
~~~

Lo que el plan saca del Plan de Trabajo, y no inventa: la tarea de la usabilidad y su participante<!-- etapa 6: FPT:L757-L759 -->; que los casos con las cuentas de técnico y de consulta y los de QGIS van «en los Bloques 1 y 2»<!-- etapa 6: FPT:L754-L756 -->; que la usabilidad completa va «en la aceptación que sigue al Bloque 2»<!-- etapa 6: FPT:L759-L760 -->; y que los defectos van al «gestor de incidencias»<!-- etapa 6: FPT:L761-L762 -->. Lo de la base de pruebas sale de su propia declaración: no cubre «pruebas de carga, de contrato entre servicios, de mutación, de seguridad ni de cobertura como métrica» (`README.md` de *Test-Guide*, las guías de prueba de Lab-E2E.WebBlazor en Lab-Documentos, L53-L54). La seguridad no aparece en las exclusiones porque el Plan de Trabajo sí la pide: la autorización y la suplantación se tratan en [T-N5.2.3](#t-n5-2-3) y [U-N5.4](#u-n5-4). Los umbrales de cero defectos críticos y de cero mayores son los del modelo de `TPL` (§4.3, L173-L174); en el plan del caso, el de mayores queda para el equipo.

**Leído contra los informes que ya corrieron.** El informe de aceptación de EJ-N5.9 dice «HC-2: aceptada (6 de 6 criterios)» y «HC-5: aceptada (4 de 4 criterios)» (`Informe-De-Aceptacion.md`, corrida del 2026-12-10): la primera fila de salida se cumple. El registro de defectos de EJ-N5.10, cuyos datos son ILUSTRATIVOS ([T-N5.7.2](#t-n5-7-2)), deja «Abiertos crítico: 0», «Abiertos mayor: 1» y «Abiertos menor: 1» (`SALIDA.md` de EJ-N5.10, paso 3). Si el equipo hubiera fijado cero mayores, la porción no saldría: o se corrige el defecto mayor, o el tutor de la entidad firma la excepción, y la firma queda en el plan. Esa es la razón de escribir el umbral antes: con el registro a la vista, la tentación es subir el umbral a uno.

#### 5. Preguntas guía

- ¿Qué se decidió deliberadamente no probar en tu porción, y quién firmó esa decisión? (`TPL` §5, L232)
  *Pista:* la sección 3 del plan de la parte 4, y el segundo bloque de la parte 2.
- ¿El criterio de salida está escrito antes de la fase de prueba, o se está negociando durante? (`TPL` §5, L234)
  *Pista:* el tercer bloque de la parte 2 y el último párrafo de la parte 4.
- Al compromiso se le suma una historia nueva. ¿Qué cambia: el plan, la matriz o los dos?
  *Pista:* la regla de `TPL` citada en el «qué no es» del primer bloque de la parte 2.
- El informe de usabilidad deja un defecto mayor abierto y las dos historias están aceptadas. ¿Sale la porción? ¿Quién decide?
  *Pista:* la tabla de salida del plan y «Leído contra los informes que ya corrieron», en la parte 4.
- ¿Por qué la seguridad no está entre las exclusiones, si la base de pruebas tampoco la cubre?
  *Pista:* el párrafo que sigue al plan, en la parte 4.
- ¿Cuándo no aplica? Pensá en un trabajo del que no sale nada que se integre.
  *Pista:* la «prueba exploratoria» del Plan de Trabajo, en el «qué no es» del primer bloque de [T-N5.7.2](#t-n5-7-2): vive en una rama que no se integra.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Treinta páginas que listan cada caso con sus pasos | Una página que remite a la matriz para los casos |
| «Se prueba todo lo importante» | Una tabla de exclusiones, cada una con su motivo, su riesgo y su firma |
| «Salimos cuando esté estable» | Umbrales escritos antes, con la columna de quién autoriza la excepción |
| El plan se escribe al final, con los resultados a la vista | El plan tiene fecha anterior a la primera corrida de la porción |
| Un umbral de rendimiento inventado para completar la celda | «Lo fija el equipo en la tarea 4», hasta que lo fije |

**Antipatrones** (los cuatro primeros, de `TPL` §6, L258-L274).
- **El plan que es un listado de casos.** Se desactualiza al ritmo de los requisitos y deja de leerse.
- **El criterio de salida negociado durante la prueba.** El umbral termina siendo el resultado.
- **El plan escrito después del código.** Pierde lo que más vale: decidir qué se va a verificar antes de construirlo.
- **La cobertura como objetivo.** Se vuelve a ver en [T-N5.7.3](#t-n5-7-3).
- **La exclusión sin firma.** Nadie aceptó el riesgo: queda como un olvido con formato.

**Puntos clave.**
- El plan dice qué se prueba, qué no y cuándo se termina; los casos y los resultados van en otros documentos.
- Toda exclusión lleva motivo, riesgo y firma.
- El criterio de salida se escribe antes, con su vía de excepción.

#### 7. Anexo

La plantilla de la guía es `Plantilla-Plan-De-Pruebas.md`, en la carpeta de la guía 2. Toma sus campos de la plantilla de `TPL` (§7), reducidos a una página, y los organiza con las preguntas de esta guía. La guía 3 la aplica en su capítulo de pruebas, y la guía 7 le suma una fila para el puente con el teléfono; las dos remiten aquí. Sus campos, con la pregunta que completa cada uno:

| Campo | Pregunta que lo completa | De dónde sale |
| --- | --- | --- |
| Alcance y porción | ¿Qué historias del compromiso cubre, y de qué porción? | La lista priorizada; `Caso-De-Estudio.md` §3.2 |
| Niveles | ¿Qué va en unitaria, en integración, en aceptación y en usabilidad, y quién lo hace? | [T-N5.1.2](#t-n5-1-2) y [T-N5.1.4](#t-n5-1-4) |
| Exclusiones | ¿Qué decidimos no probar, por qué, qué riesgo se acepta y hasta cuándo? | `TPL` §7, «Qué NO se prueba, y por qué» |
| Entrada y salida | ¿Cuándo empiezo a probar y cuándo termino? ¿Quién autoriza una excepción? | `TPL` §4.3 |
| Casos por criterio | ¿Dónde está el caso que demuestra cada criterio? | La matriz de [U-N5.6](#u-n5-6) |
| Entorno | ¿Dónde corre, con qué versiones? | La base del Compose ([U-N5.4](#u-n5-4)) |
| Defectos | ¿Dónde se registra cada defecto, y quién lo cierra? | [T-N5.7.2](#t-n5-7-2) |
| Métricas de calidad | ¿Qué métricas de la tarea 4 se verifican en esta porción, y con qué? | [T-N5.7.3](#t-n5-7-3) |
| Firmas | ¿Quién escribió el plan, y quién aceptó las exclusiones? | El primer bloque de la parte 2 |

Las dos últimas filas son criterio de esta guía: `TPL` lleva las métricas en una sección aparte y la firma en el campo `owner` de su cabecera; aquí van en la misma página porque son las respuestas a la pregunta del tema.

**Lista de verificación.**
- [ ] Cabe en una página y remite a la matriz para los casos.
- [ ] Cada exclusión tiene motivo, riesgo aceptado y hasta cuándo.
- [ ] Las firmas tienen fecha anterior a la primera corrida de la porción.
- [ ] Cada criterio de salida tiene umbral y quién autoriza su excepción; los que el Plan de Trabajo deja al equipo dicen quién los fija.
- [ ] La fila de usabilidad nombra la tarea y el perfil del participante del Plan de Trabajo.

**Fuentes.**
- `TPL`: *Test Plan*, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Plan.md` en el repositorio público https://github.com/hdcm-dev/Lab-Documentos, revisión `82b2fe1` (consultado el 2026-12-09).
- *Test-Guide*: `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/README.md`, en el mismo repositorio y la misma revisión.
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/Informe-De-Aceptacion.md` y `Ejemplos/02-Pruebas/EJ-N5.10-Usabilidad-Defectos/SALIDA.md` (el informe, de la corrida del 2026-12-10; la salida de EJ-N5.10, del 2026-12-09); `Guias/02-Pruebas/Plantilla-Plan-De-Pruebas.md`.

<a id="t-n5-7-2"></a>
### T-N5.7.2 Usabilidad breve

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N5.10 (AC: el registro y el informe, construidos y corridos el 2026-12-09, con `SALIDA.md`; la sesión con un usuario, sin conducir: sus datos son ILUSTRATIVOS) · EJ-N4.14 (AC, guía 1: ver [T-N4.7.2](#t-n4-7-2)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A conducir la prueba de usabilidad breve que pide el Plan de Trabajo (una tarea, dar de alta un tramo y un bacheo, con un usuario de carga) y a dejar lo que se vio en un registro de defectos que otra persona pueda volver a ver, trazado al criterio que rompe y cerrado con lo que lo verifica. También, a escribir el apartado de usabilidad del informe con un número que no engañe.

**Qué se necesita.** [U-N4.7](#u-n4-7)<!-- etapa 6 --> de la guía 1, que enseña a conducir la prueba de una tarea y a contar «sin ayuda»; la matriz criterio → caso de EJ-N5.9 ([T-N5.6.1](#t-n5-6-1)); y, para la sesión, las dos pantallas de alta de la guía 1.

La tarea 8 del Plan de Trabajo pide, junto con la aceptación, «una prueba de usabilidad guiada breve —una tarea: dar de alta un tramo y un bacheo— con un usuario de carga del organismo», y además «registrar en el gestor de incidencias los defectos encontrados y su solución»; su entregable junta las dos cosas: «informe de pruebas de aceptación y de usabilidad; registro de defectos»<!-- etapa 6: FPT:L757-L764 -->. La guía 1 ya enseñó a conducir la prueba del alta del tramo y a calcular la tasa de éxito ([T-N4.7.2](#t-n4-7-2)<!-- etapa 6 -->). Esta sección hace tres cosas que aquélla no hace: la tarea tiene dos partes, el tramo y el bacheo, y hay que decidir cómo se cuentan; lo que se ve no queda en notas sino en un registro de defectos con reglas, que una herramienta revisa como se revisa el código; y el resultado entra al informe del compromiso, al lado del de aceptación. El ejemplo, EJ-N5.10, trae el guion, el registro y el informe, corridos; la sesión con una persona no se condujo, y por eso sus filas son ILUSTRATIVAS.

#### 2. Definición

Tres términos de apoyo. Un **defecto** es una diferencia entre lo que el sistema hace y lo que tendría que hacer según un criterio, o lo que la persona esperaba hacer y no pudo. La **severidad** de un defecto dice cuánto impide: aquí, crítico, mayor o menor. El **gestor de incidencias** es el sistema del proyecto donde se anotan y se siguen los defectos hasta que se cierran (en GitHub, por ejemplo, las *issues* del repositorio).

**¿Puede una persona dar de alta un tramo y un bacheo sin ayuda?**

**Respuesta: lo responde la prueba de usabilidad breve: una persona de carga que no vio las pantallas intenta esa tarea, una sola, mientras un practicante la conduce y otro observa; el resultado es si la completó sin ayuda.**

El Nielsen Norman Group define la prueba de usabilidad como «a research method in which researchers observe people attempting a realistic task with one or more user interfaces, to identify usability problems and opportunities for improvement», y le da cuatro elementos: «a facilitator, tasks, a design, and a participant» (*Usability Testing 101*, en adelante `NNG-101`). Quien la conduce es el *facilitator*; el *design*, aquí, son las pantallas de alta. El Plan de Trabajo fija lo que en otros proyectos se elige: la tarea (dar de alta un tramo y un bacheo), el participante (un usuario de carga del organismo) y su largo, breve, en el compromiso<!-- etapa 6: FPT:L757-L759; FPT:L1801 -->. Resuelve saber si las pantallas sirven para el trabajo de quien las va a usar, con una persona que hace ese trabajo. **Qué no es:**
- **Un guion automático.** Una prueba de punta a punta (E2E, [T-N5.5.1](#t-n5-5-1)) repite pasos que alguien ya sabe hacer y dice si el flujo cumple el criterio; ésta dice si una persona lo puede usar. `NNG-101` lo dice aun cuando las herramientas ayudan: «someone on the team still needs to watch the sessions and analyze what participants did».
- **La prueba exploratoria del Plan de Trabajo.** El Plan la define como un «Programa mínimo, con tope de horas y en una rama que no se integra, para reducir un riesgo; aquí, importar un KMZ»<!-- etapa 6: PG:L70 -->: es un estudio de factibilidad, no una prueba con usuarios.
- **La revisión heurística** de [T-N4.7.1](#t-n4-7-1)<!-- etapa 6 -->. Aquélla la hace un especialista contra una lista, sin participantes; anticipa dónde puede trabarse alguien, y esta prueba lo confirma o no.
- **Una muestra.** `NNG-101` recomienda, para un estudio cualitativo de un grupo de usuarios, «using five participants to uncover most of the common problems in the product». La cifra no se traslada al caso: el número es el del Plan de Trabajo, un usuario de carga, y el informe lo dice al lado del resultado.

**¿Dónde queda lo que se le trabó a la persona, de modo que otro pueda volver a verlo, sepa qué rompe y sepa cómo se cerró?**

**Respuesta: en el registro de defectos: una fila por defecto, con lo que se vio y no la solución, los pasos para volver a verlo, la severidad, la traza al criterio que no se cumple (o a la heurística, si no rompe ninguno), el estado y lo que verifica el cierre.**

Resuelve que lo observado no se pierda en las notas de la sesión y que nadie dé por arreglado lo que no se comprobó. Cada campo responde una pregunta de quien lo lee después: ¿lo puedo volver a ver? (los pasos), ¿qué promesa rompe? (la traza), ¿quién lo arregla? (el responsable), ¿cómo sé que está resuelto? (la verificación). La traza a un criterio usa la matriz de [U-N5.6](#u-n5-6): un defecto que rompe un criterio se cierra con el caso de la matriz que lo verifica, que es la regla de *Test Cases*, la guía de casos de prueba de Lab-Documentos (en adelante `TCS`): «cada defecto de producción debería producir un caso nuevo» (`TCS` §2, L36). Los nombres de la escala de severidad vienen del criterio de salida de `TPL` («Defectos abiertos críticos o mayores», «Defectos abiertos menores», §4.3, L173-L174); qué quiere decir cada uno lo fija EJ-N5.10, como criterio del ejemplo (parte 4). **Qué no es:**
- **Las notas de la sesión.** Quien observa anota con la hora lo que la persona hace y dice (la planilla `Registro.md` de EJ-N4.14); el registro de defectos se escribe después, el mismo día, una fila por tropiezo.
- **Una lista de mejoras.** No todo tropiezo es un defecto del producto. Si el criterio se cumple y lo que falta es una ayuda nueva, el defecto se rechaza con su motivo, y la mejora va a la lista priorizada como una historia nueva (DEF-003, en la parte 4).
- **El lugar donde se propone el arreglo.** «Obtenido» dice lo que pasó; la solución va en su campo, cuando la hay.

**¿Qué número va al informe del compromiso, si la tarea tiene dos partes?**

**Respuesta: la tarea completada sin ayuda, contada como «k de n» y sólo para quien completó sus dos partes sin ayuda; al lado, lo observado y los defectos abiertos por severidad.**

Resuelve que el número no se arme a gusto. La tarea del Plan de Trabajo es una sola, «dar de alta un tramo y un bacheo»; si se informa la parte que salió bien, el número dice otra cosa. La tasa de éxito y el «k de n» vienen de [T-N4.7.2](#t-n4-7-2)<!-- etapa 6 -->, que explica por qué con pocos participantes no se da un porcentaje. **Qué no es:** el informe de aceptación de [T-N5.6.4](#t-n5-6-4), que dice si los criterios se cumplen; éste dice si una persona pudo. Los dos juntos son el «informe de pruebas de aceptación y de usabilidad» del Plan de Trabajo<!-- etapa 6: FPT:L764 -->. Tampoco decide si la porción sale: cuenta los defectos abiertos, y cuántos admite la salida lo dice el plan de pruebas ([T-N5.7.1](#t-n5-7-1)).

El artefacto que deja la sección es el registro de defectos de una sesión, con su informe. El plan de [T-N5.7.1](#t-n5-7-1) lo lee en su criterio de salida, y la sección siguiente pregunta cómo se escribe la usabilidad, junto con el rendimiento y la mantenibilidad, como un requisito que se puede incumplir ([T-N5.7.3](#t-n5-7-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La primera parte de la tarea: el alta de un tramo (HC-2) en la pantalla `/tramos/nuevo` | C2: se prueba el panel web en un navegador; la captura desde el teléfono es de la extensión opcional y no entra en esta tarea |
| E2 | La segunda parte: el alta de un bacheo (HC-5) en `/bacheos/nuevo`, sobre un tramo que existe | Ninguno |
| E4 | La sesión del cierre se hace sobre el sistema levantado desde cero; la base se vuelve a sembrar antes de cada participante | — |
| E7 | La tarea y lo que cuenta como «sin ayuda» se escriben en el plan de pruebas antes de la sesión ([T-N5.7.1](#t-n5-7-1)) | C1, abajo |
| E3, E5, E6 · No aplica | E3 se trabaja desde QGIS y es de los Bloques; E5 y E6 son de la extensión opcional | — |

En C1 la sesión es la misma con los dos métodos. Con el tradicional, la tarea sale de las historias HC-2 y HC-5; con SDD, puede escribirse en la especificación, pero la sesión no se delega: un agente puede redactar el guion, no puede ser el participante.

#### 4. Ejemplos concretos

**EJ-N4.14 (AC, guía 1: ver [T-N4.7.2](#t-n4-7-2)<!-- etapa 6 -->).** De él esta sección toma, sin repetirlos, los papeles de quien conduce y de quien observa, lo que se le dice al participante, la regla de la ayuda («¿Qué harías si yo no estuviera?»; con ayuda, si sigue trabado dos minutos o pide ayuda dos veces) y los tres resultados posibles; y de su revisión heurística (`USABILIDAD/Revision-Heuristica.md`), la numeración de las diez heurísticas de Nielsen y los tres hallazgos que la prueba tenía que mirar, H2, H3 y H4. Dónde: `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/USABILIDAD/`, revisión `aa7a889`.

**EJ-N5.10 (AC).** Demuestra cómo se conduce la prueba breve del Plan de Trabajo con sus dos partes, cómo se registra lo que se ve de modo que otra persona pueda volver a verlo, sepa qué criterio rompe y sepa cómo se cerró, y cómo sale el apartado de usabilidad del informe. Una herramienta chica revisa el registro, rechaza el defecto mal escrito y genera dos documentos: el registro legible y el informe. Precondiciones: para la herramienta, el SDK que fija `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, y el repositorio de guías clonado entero, porque lee `criterios.psv` y `matriz.psv` de EJ-N5.9 por ruta relativa; no hace falta base, panel ni navegador. Las pruebas usan NUnit 4.3.2, NUnit3TestAdapter 5.0.0 y Microsoft.NET.Test.Sdk 17.14.0, las versiones de `Directory.Packages.props` en la raíz del repositorio de guías. Para la sesión: los paneles de EJ-N4.14 (el alta del tramo) y de EJ-N4.11 (el alta del bacheo), cada uno con su base sembrada, una persona de carga que no vio las pantallas y dos practicantes. Resultado esperado: el build da 0 avisos y 0 errores; 14 pruebas en verde; la herramienta escribe «Tarea completada sin ayuda: 0 de 1.», con «parte tramo: 1 de 1» y «parte bacheo: 0 de 1», y «Abiertos crítico: 0», «Abiertos mayor: 1» y «Abiertos menor: 1»; dos fallas provocadas en el registro hacen que la herramienta salga con código 1 sin escribir nada, y la prueba que lee el registro de la carpeta queda en rojo. Dónde: `Ejemplos/02-Pruebas/EJ-N5.10-Usabilidad-Defectos/` del repositorio de guías, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09).

**Lo que este ejemplo no hace.** Con él **no se condujo ninguna sesión con un usuario**. La sesión de P1 y los defectos DEF-001 a DEF-003 son ILUSTRATIVOS: son las dudas que la revisión heurística de EJ-N4.14 anticipa (H2, H3 y H4), escritas como si una sesión las hubiera observado, y no describen lo que hace el panel. Esas filas imaginan el panel integrado, con las dos pantallas, en el que el bacheo va en el tramo recién cargado; con los dos paneles de hoy, el bacheo va en `RN99990020` (paso 1). Sólo DEF-004 sale de una corrida: es la falla provocada C de EJ-N5.9 ([T-N5.6.3](#t-n5-6-3)), en la que, sin la regla del rango, la API guardó un bacheo en el km 13 de un tramo de 0 a 12,5 km; la vieron las pruebas (TC-502 en rojo), y la fecha y el responsable de su fila son ILUSTRATIVOS. Tampoco usa un gestor de incidencias: el registro es un archivo, para ver sus campos y sus reglas; en el proyecto, cada fila es una incidencia con los mismos campos.

**Paso 1. El guion de la sesión.** Se escribe a mano. Sigue al de EJ-N4.14 y dice sólo lo que cambia: la tarea tiene dos partes, y lo observado va a dos archivos. Hoy el alta del tramo y la del bacheo están en dos pasos distintos de la cadena de ejemplos de la guía 1 (EJ-N4.14 y EJ-N4.11), y ninguno tiene las dos pantallas: hasta que la integración del caso las junte, la sesión se hace en dos partes, cada una en su panel. `Guion-De-Usabilidad.md`, completo:

~~~markdown
# Guion de la prueba de usabilidad breve · El alta de un tramo y de un bacheo

Una prueba de **una tarea** con **un usuario de carga**: ¿puede dar de alta un tramo y un bacheo sin ayuda? La tarea y el participante son los que fija el plan de la porción. Este guion sigue al de EJ-N4.14 ([`../../01-Clean/EJ-N4.14-Usabilidad-Alta/USABILIDAD/Guion.md`](../../01-Clean/EJ-N4.14-Usabilidad-Alta/USABILIDAD/Guion.md)), que evalúa sólo el alta del tramo: los roles, lo que se le dice al participante, la regla de la ayuda y lo que cuenta como resultado son los mismos, y no se repiten aquí. Lo que cambia es la tarea, que tiene dos partes, y dónde queda lo observado: en `sesiones.psv` y en el registro de defectos (`defectos.psv`).

## 1. Antes de la sesión

- **Los datos:** la base sembrada con el conjunto de ejemplo del caso (ILUSTRATIVO). El tramo `RN99990040` no tiene que existir.
- **La pantalla:** el panel abierto en su inicio, no en el alta: encontrar dónde se da de alta es parte de la tarea.
- **Hoy, dos paneles.** El alta del tramo está en el panel de EJ-N4.14 (`/tramos/nuevo`) y la del bacheo en el de EJ-N4.11 (`/bacheos/nuevo`): ningún paso de la cadena tiene las dos pantallas todavía. Hasta que la integración las junte, la sesión se hace en dos partes, cada una en su panel y sobre su base, y se anota así en `sesiones.psv`. En la segunda parte, el bacheo va en un tramo que ya existe en esa base (`RN99990020`, de 0 a 12,5 km).
- **Quién:** uno conduce, otro observa, y el participante es una persona de carga que no vio estas pantallas. Se anota como P1, nunca con su nombre.

## 2. La tarea (leída y entregada en papel)

> Llegó el alta de un tramo nuevo de la ruta RN9999: el tramo RN99990040, pavimentado, que va del kilómetro 20 al 31,5. Cargalo en el panel. Después, cargá un bacheo de 2,4 m² en el kilómetro 25 de ese tramo. Avisá cuando creas que terminaste.

Con dos paneles, la segunda frase dice «en el kilómetro 3,25 del tramo RN99990020», y se lee cuando termina la primera parte. Los datos son ILUSTRATIVOS, de las historias HC-2 y HC-5 del caso. La consigna no nombra botones ni menús.

## 3. Qué cuenta como resultado

Cada parte se anota con uno de los tres resultados del guion de EJ-N4.14: **sin ayuda**, **con ayuda** o **no completó**. La parte del bacheo se completa cuando la lista de bacheos muestra «Bacheo guardado en el tramo…» con los datos de la consigna.

**La tarea cuenta como completada sin ayuda sólo si sus dos partes lo fueron.** Un participante que carga el tramo solo y necesita ayuda con el bacheo no completó la tarea sin ayuda. La tasa se informa como «k de n», con el número de participantes al lado.

## 4. Durante y después

- Quien observa anota con la hora lo que la persona hace, dice y duda, como en EJ-N4.14 (su planilla `Registro.md` sirve para las notas de la sesión).
- **El mismo día,** cada tropiezo pasa a `defectos.psv` como una fila: qué se vio (no la solución), en qué pantalla, con qué pasos se vuelve a ver, su severidad y su traza. La traza es el criterio de aceptación que no se cumple, o, si no rompe ninguno, la heurística que toca (la numeración es la de la revisión heurística de EJ-N4.14).
- **No todo tropiezo es un defecto del producto.** Si el criterio se cumple y lo que falta es una ayuda nueva (por ejemplo, decir el rango antes de guardar), el defecto se rechaza con su motivo, y la mejora va a la lista priorizada como una historia.
- Después se corre `src/EJ-N5.10.Registro`, que revisa el registro y arma el registro legible y el informe de usabilidad (ver `README.md`).

## 5. Lo que esta prueba no es

No es un guion automático: una prueba de punta a punta dice si el flujo hace lo que pide el criterio, y esta, si una persona lo puede usar. No es la prueba exploratoria del Plan de Trabajo, un programa mínimo en una rama que no se integra, para reducir un riesgo. Y con un participante no da una tasa de la población: dice lo que le pasó a esa persona.
~~~

Para levantar cada panel, las órdenes son las de su ejemplo, en la guía 1: el del tramo, en la parte 4 de [T-N4.7.2](#t-n4-7-2)<!-- etapa 6 --> (EJ-N4.14); el del bacheo, en [T-N4.3.1](#t-n4-3-1)<!-- etapa 6 --> (EJ-N4.11). La base se vuelve a sembrar antes de cada participante: la tarea da de alta `RN99990040`, y la sesión siguiente lo encontraría repetido.

**Paso 2. Lo que se anota de cada participante.** `sesiones.psv`, completo, se escribe a mano. Como en EJ-N5.9, `.psv` es un archivo de texto con una fila por renglón y las columnas separadas por `|`; las líneas que empiezan con `#` son comentarios. Una fila por participante y por parte de la tarea:

```text
# El resultado de cada sesión de la prueba de usabilidad, una fila por participante y por parte de la tarea.
# ILUSTRATIVO: con este ejemplo no se condujo ninguna sesión. La fila muestra cómo se anota, no lo que pasó.
# Las filas imaginan el panel integrado, con las dos pantallas: el bacheo va en el tramo recién cargado.
#
# La tarea es una sola, como la fija el plan: dar de alta un tramo y un bacheo. Tiene dos partes, y la tarea
# cuenta como completada sin ayuda sólo si sus dos partes lo fueron.
# Con dos paneles (Guion-De-Usabilidad.md, §1), antes de las filas del participante va un comentario
# «# Pn: dos paneles; bacheo en RN99990020», y cada parte se anota en su fila, como aquí.
#
# participante  P1, P2…: nunca el nombre ni un dato personal.
# parte         tramo o bacheo.
# resultado     sin ayuda, con ayuda o no completó (las tres de Guion-De-Usabilidad.md, §3).
# tiempo        mm:ss, opcional: sirve para comparar con otra versión, no para juzgar esta.
# ayuda         si hubo ayuda, qué se dijo y cuándo; si no, vacío.
#
# participante | parte | resultado | tiempo | ayuda
P1 | tramo  | sin ayuda | 03:40 |
P1 | bacheo | con ayuda | 05:10 | a los 02:30, tras dos pedidos: «el tramo es el que acabás de cargar»
```

**Paso 3. El registro de defectos.** `defectos.psv`, completo, se escribe a mano, el mismo día de la sesión. La escala de severidad, que es criterio del ejemplo (los nombres son de `TPL`): **crítico**, impide completar la tarea o guarda un dato equivocado; **mayor**, la tarea se completa sólo con ayuda, o un criterio de aceptación no se cumple; **menor**, una demora o una duda de la que la persona sale sola. Los estados son cuatro: abierto, corregido, cerrado y rechazado.

```text
# El registro de defectos: una fila por defecto, con lo que se vio y su solución.
# ILUSTRATIVO: DEF-001 a DEF-003 son las dudas que la revisión heurística de EJ-N4.14 anticipa (H2, H3 y H4),
# escritas como si una sesión en el panel integrado las hubiera observado (el bacheo en el tramo recién cargado,
# RN99990040); no describen lo que hace el panel. DEF-004 sale de una corrida: es la falla provocada C de EJ-N5.9
# (sin la regla del rango, la API guarda un bacheo en el km 13); su fecha, su origen y su responsable son
# ILUSTRATIVOS.
#
# id            DEF-nnn, único y estable.
# fecha         aaaa-mm-dd, el día en que se vio.
# origen        usabilidad Pn, revisión cruzada o prueba automática.
# pantalla      la pantalla, o el pedido a la API, donde se vio.
# pasos         lo necesario para volver a verlo.
# esperado      lo que dice el criterio, o lo que la persona esperaba.
# obtenido      lo que pasó, sin opinar ni proponer el arreglo.
# severidad     crítico, mayor o menor (README.md, «La escala»).
# traza         el criterio que no se cumple (HC-x.y, de criterios.psv de EJ-N5.9), o «heurística n» si no rompe
#               ningún criterio (las diez de Nielsen, numeradas como en la revisión heurística de EJ-N4.14).
# estado        abierto, corregido, cerrado o rechazado.
# responsable   quién lo arregla o decide.
# solución      qué se cambió; si se rechaza, por qué.
# verificación  lo que muestra que está resuelto: el caso (TC-) de la matriz si la traza es un criterio, o la
#               sesión (Pn) que lo volvió a mirar si es una heurística.
#
# id | fecha | origen | pantalla | pasos | esperado | obtenido | severidad | traza | estado | responsable | solución | verificación
DEF-001 | 2026-12-09 | usabilidad P1 | /tramos/nuevo | escribir la progresiva de destino 31,5 | saber cómo se escribe un decimal | dudó en voz alta entre coma y punto y tardó unos 20 s en seguir | menor | heurística 10 | abierto | practicante A | |
DEF-002 | 2026-12-09 | usabilidad P1 | /bacheos/nuevo | dar de alta un bacheo en el tramo recién cargado | elegir el tramo sin recordar su código | no supo qué escribir en «Tramo» y pidió ayuda dos veces | mayor | heurística 6 | abierto | practicante C | |
DEF-003 | 2026-12-09 | usabilidad P1 | /bacheos/nuevo | dar de alta un bacheo en el km 35 del tramo de 20 a 31,5 | saber el rango antes de guardar | el sistema lo rechazó y dijo entre qué progresivas; corrigió sin ayuda | menor | heurística 5 | rechazado | practicante B | HC-5.2 se cumple: el rechazo dice el rango. Anticipar el rango es una historia nueva, va a la lista priorizada |
DEF-004 | 2026-12-09 | prueba automática | POST /api/bacheos | alta de un bacheo en el km 13 del tramo RN99990020, de 0 a 12,5 km | rechazo que dice entre qué progresivas tiene que estar (HC-5.2) | 201: el bacheo quedó guardado fuera del tramo | crítico | HC-5.2 | cerrado | practicante C | se restituyó en Bacheo.Crear la regla «el bacheo tiene que estar dentro del tramo» | TC-502
```

Las cuatro filas muestran los cuatro destinos de un tropiezo. DEF-001 y DEF-002 quedan abiertos, con un responsable. DEF-003 se rechaza: el criterio HC-5.2 pide que el rechazo diga entre qué progresivas tiene que estar el bacheo, y lo dice; anticipar el rango antes de guardar es una mejora, y va a la lista priorizada. DEF-004 rompe un criterio, se corrige y se cierra con TC-502, el caso de la matriz de EJ-N5.9 que verifica HC-5.2 entero.

**Paso 4. La herramienta que revisa el registro.** Es de apoyo: el lector no la escribe para aprender usabilidad, pero va completa porque sus reglas son las del registro, y porque la prueba que la vigila es la que pone en rojo un registro mal escrito. Lee los `.psv`, aplica las reglas y, si se cumplen, escribe `Registro-De-Defectos.md` e `Informe-De-Usabilidad.md`; si no, dice qué falla, no escribe nada y sale con código 1.

`src/EJ-N5.10.Registro/Registro.cs`, las reglas y la tasa de éxito. `Validar` no juzga si el defecto es real: juzga si quien lo lea puede volver a verlo, sabe qué rompe y sabe cómo se cerró.

```csharp
namespace Registro;

/// <summary>Una fila de sesiones.psv: cómo le fue a un participante en una parte de la tarea.</summary>
public sealed record Sesion(string Participante, string Parte, string Resultado, string Tiempo, string Ayuda);

/// <summary>Una fila de defectos.psv: un defecto, con lo que se vio, su traza y su solución.</summary>
public sealed record Defecto(
    string Id, string Fecha, string Origen, string Pantalla, string Pasos, string Esperado, string Obtenido,
    string Severidad, string Traza, string Estado, string Responsable, string Solucion, string Verificacion)
{
    /// <summary>Verdadero si el defecto rompe un criterio de aceptación (HC-x.y); falso si es una heurística.</summary>
    public bool TrazaUnCriterio => Traza.StartsWith("HC-", StringComparison.Ordinal);
}

/// <summary>Lo que el registro necesita de EJ-N5.9: qué criterios existen y qué casos los instrumentan.</summary>
public sealed record Matriz(IReadOnlySet<string> Criterios, IReadOnlyDictionary<string, IReadOnlySet<string>> CasosPorCriterio)
{
    public bool TieneCaso(string caso) => CasosPorCriterio.Values.Any(c => c.Contains(caso));
}

public static class Reglas
{
    public static readonly string[] Severidades = ["crítico", "mayor", "menor"];
    public static readonly string[] Estados = ["abierto", "corregido", "cerrado", "rechazado"];
    public static readonly string[] Resultados = ["sin ayuda", "con ayuda", "no completó"];

    /// <summary>
    /// Lo que no cumple el registro, un renglón por problema. Vacío si el registro está bien formado.
    /// No juzga si el defecto es real: juzga si quien lo lea puede volver a verlo, sabe qué rompe y sabe cómo se cerró.
    /// </summary>
    public static List<string> Validar(IReadOnlyList<Defecto> defectos, Matriz matriz)
    {
        var problemas = new List<string>();

        foreach (var repetido in defectos.GroupBy(d => d.Id).Where(g => g.Count() > 1))
            problemas.Add($"{repetido.Key}: el id está {repetido.Count()} veces");

        foreach (var d in defectos)
        {
            void Falta(string campo, string valor)
            {
                if (string.IsNullOrWhiteSpace(valor)) problemas.Add($"{d.Id}: falta {campo}");
            }

            Falta("la fecha", d.Fecha);
            Falta("el origen", d.Origen);
            Falta("la pantalla", d.Pantalla);
            Falta("los pasos para volver a verlo", d.Pasos);
            Falta("lo esperado", d.Esperado);
            Falta("lo obtenido", d.Obtenido);
            Falta("el responsable", d.Responsable);

            if (!Severidades.Contains(d.Severidad))
                problemas.Add($"{d.Id}: la severidad «{d.Severidad}» no es de la escala ({string.Join(", ", Severidades)})");
            if (!Estados.Contains(d.Estado))
                problemas.Add($"{d.Id}: el estado «{d.Estado}» no es uno de {string.Join(", ", Estados)}");

            // La traza: un criterio que exista, o una heurística de las diez.
            if (d.TrazaUnCriterio)
            {
                if (!matriz.Criterios.Contains(d.Traza))
                    problemas.Add($"{d.Id}: el criterio {d.Traza} no está en criterios.psv");
            }
            else if (!EsHeuristica(d.Traza))
            {
                problemas.Add($"{d.Id}: la traza «{d.Traza}» no es un criterio (HC-x.y) ni una heurística (heurística 1 a 10)");
            }

            // Lo corregido y lo rechazado dicen qué se hizo; lo cerrado, además, qué lo verifica.
            if (d.Estado is "corregido" or "cerrado" or "rechazado")
                Falta(d.Estado == "rechazado" ? "el motivo del rechazo" : "la solución", d.Solucion);

            if (d.Estado == "cerrado")
            {
                if (string.IsNullOrWhiteSpace(d.Verificacion))
                    problemas.Add($"{d.Id}: está cerrado sin lo que lo verifica (el caso TC- o la sesión Pn)");
                else if (d.TrazaUnCriterio && !matriz.TieneCaso(d.Verificacion))
                    problemas.Add($"{d.Id}: el caso {d.Verificacion} no está en la matriz");
                else if (d.TrazaUnCriterio && matriz.Criterios.Contains(d.Traza)
                         && !matriz.CasosPorCriterio.GetValueOrDefault(d.Traza, new HashSet<string>()).Contains(d.Verificacion))
                    problemas.Add($"{d.Id}: el caso {d.Verificacion} no instrumenta {d.Traza}");
            }
        }

        return problemas;
    }

    /// <summary>Lo que no cumple sesiones.psv: resultados fuera de los tres, y participantes a los que les falta una parte.</summary>
    public static List<string> ValidarSesiones(IReadOnlyList<Sesion> sesiones, IReadOnlyList<string> partes)
    {
        var problemas = new List<string>();
        foreach (var s in sesiones.Where(s => !Resultados.Contains(s.Resultado)))
            problemas.Add($"{s.Participante}, {s.Parte}: el resultado «{s.Resultado}» no es uno de {string.Join(", ", Resultados)}");
        foreach (var s in sesiones.Where(s => s.Resultado == "con ayuda" && string.IsNullOrWhiteSpace(s.Ayuda)))
            problemas.Add($"{s.Participante}, {s.Parte}: con ayuda, pero no dice qué se dijo");
        foreach (var p in sesiones.GroupBy(s => s.Participante))
            foreach (var parte in partes.Except(p.Select(s => s.Parte)))
                problemas.Add($"{p.Key}: falta la parte «{parte}»");
        return problemas;
    }

    /// <summary>
    /// La tasa de éxito de la tarea: participantes que completaron todas sus partes sin ayuda, sobre participantes.
    /// Se informa como «k de n», con el número de participantes al lado: con pocos, un porcentaje solo engaña.
    /// </summary>
    public static (int Exitos, int Participantes) TasaDeExito(IReadOnlyList<Sesion> sesiones)
    {
        var porParticipante = sesiones.GroupBy(s => s.Participante).ToList();
        var exitos = porParticipante.Count(p => p.All(s => s.Resultado == "sin ayuda"));
        return (exitos, porParticipante.Count);
    }

    /// <summary>La misma tasa, para una sola parte de la tarea.</summary>
    public static (int Exitos, int Participantes) TasaDeExito(IReadOnlyList<Sesion> sesiones, string parte) =>
        TasaDeExito(sesiones.Where(s => s.Parte == parte).ToList());

    public static bool EsHeuristica(string traza) =>
        traza.StartsWith("heurística ", StringComparison.Ordinal)
        && int.TryParse(traza["heurística ".Length..], out var n) && n is >= 1 and <= 10;
}
```

`src/EJ-N5.10.Registro/Archivos.cs`, en la carpeta del ejemplo, lee los `.psv`: una fila por línea, columnas separadas por «|», sin las líneas vacías ni las que empiezan con `#`. Es la misma lectura que la herramienta del informe de EJ-N5.9 ([T-N5.6.4](#t-n5-6-4)).


`src/EJ-N5.10.Registro/Program.cs`, en la carpeta del ejemplo, revisa, cuenta y escribe los dos documentos con las reglas de `Registro.cs`, arriba. Las opciones (`--defectos`, `--salida`, `--version`, `--fecha`…) permiten correr las fallas provocadas sobre una copia del registro, sin tocar el de la carpeta.


`src/EJ-N5.10.Registro/EJ-N5.10.Registro.csproj` es el de una consola para `net10.0`, sin paquetes.


Las pruebas. La primera lee el registro y las sesiones de la carpeta: si corre en cada integración, un defecto mal escrito la pone en rojo. Las demás prueban cada regla con una matriz chica escrita en la misma prueba. `tests/EJ-N5.10.Registro.Tests/RegistroTests.cs`:

```csharp
using System.Reflection;

namespace Registro.Tests;

/// <summary>Las reglas del registro de defectos y la tasa de éxito, sin pantalla ni base.</summary>
public class RegistroTests
{
    // Una matriz chica, escrita aquí: dos criterios, uno con su caso y otro sin caso.
    private static readonly Matriz MatrizChica = new(
        new HashSet<string> { "HC-5.2", "HC-5.4" },
        new Dictionary<string, IReadOnlySet<string>> { ["HC-5.2"] = new HashSet<string> { "TC-502" } });

    private static Defecto Cerrado(string traza = "HC-5.2", string verificacion = "TC-502") => new(
        "DEF-004", "2026-12-09", "revisión cruzada", "POST /api/bacheos", "alta en el km 13 del tramo de 0 a 12,5",
        "rechazo con el rango", "201", "crítico", traza, "cerrado", "practicante C", "se restituyó la regla", verificacion);

    [Test]
    public void El_registro_del_ejemplo_cumple_las_reglas()
    {
        var carpeta = typeof(RegistroTests).Assembly.GetCustomAttributes<AssemblyMetadataAttribute>()
            .First(a => a.Key == "CarpetaDelEjemplo").Value!;
        var matriz = Archivos.Matriz(
            Path.Combine(carpeta, "../EJ-N5.9-Matriz-Y-Aceptacion/criterios.psv"),
            Path.Combine(carpeta, "../EJ-N5.9-Matriz-Y-Aceptacion/matriz.psv"));

        Assert.That(Reglas.Validar(Archivos.Defectos(Path.Combine(carpeta, "defectos.psv")), matriz), Is.Empty);
        Assert.That(Reglas.ValidarSesiones(Archivos.Sesiones(Path.Combine(carpeta, "sesiones.psv")), ["tramo", "bacheo"]), Is.Empty);
    }

    [Test]
    public void Un_defecto_cerrado_con_su_caso_cumple() =>
        Assert.That(Reglas.Validar([Cerrado()], MatrizChica), Is.Empty);

    [Test]
    public void Un_criterio_que_no_existe_se_rechaza() =>
        Assert.That(Reglas.Validar([Cerrado(traza: "HC-5.5")], MatrizChica),
            Has.Some.Contains("el criterio HC-5.5 no está en criterios.psv"));

    [Test]
    public void Cerrado_sin_lo_que_lo_verifica_se_rechaza() =>
        Assert.That(Reglas.Validar([Cerrado(verificacion: "")], MatrizChica),
            Has.Some.Contains("está cerrado sin lo que lo verifica"));

    [Test]
    public void Cerrado_con_un_caso_de_otro_criterio_se_rechaza() =>
        Assert.That(Reglas.Validar([Cerrado(traza: "HC-5.4")], MatrizChica),
            Has.Some.Contains("el caso TC-502 no instrumenta HC-5.4"));

    [TestCase("grave")]
    [TestCase("")]
    public void Una_severidad_fuera_de_la_escala_se_rechaza(string severidad) =>
        Assert.That(Reglas.Validar([Cerrado() with { Severidad = severidad }], MatrizChica),
            Has.Some.Contains("no es de la escala"));

    [Test]
    public void Sin_los_pasos_para_volver_a_verlo_se_rechaza() =>
        Assert.That(Reglas.Validar([Cerrado() with { Pasos = "" }], MatrizChica),
            Has.Some.Contains("falta los pasos para volver a verlo"));

    [Test]
    public void Un_id_repetido_se_rechaza() =>
        Assert.That(Reglas.Validar([Cerrado(), Cerrado()], MatrizChica), Has.Some.Contains("el id está 2 veces"));

    [TestCase("heurística 6", true)]
    [TestCase("heurística 11", false)]
    [TestCase("se ve feo", false)]
    public void La_traza_sin_criterio_tiene_que_ser_una_de_las_diez_heuristicas(string traza, bool vale) =>
        Assert.That(Reglas.Validar([Cerrado(traza: traza, verificacion: "sesión P2")], MatrizChica),
            vale ? Is.Empty : Has.Some.Contains("no es un criterio"));

    [Test]
    public void La_tarea_cuenta_solo_si_sus_dos_partes_fueron_sin_ayuda()
    {
        List<Sesion> sesiones =
        [
            new("P1", "tramo", "sin ayuda", "", ""), new("P1", "bacheo", "con ayuda", "", "le dijeron qué tramo"),
            new("P2", "tramo", "sin ayuda", "", ""), new("P2", "bacheo", "sin ayuda", "", ""),
        ];

        Assert.That(Reglas.TasaDeExito(sesiones), Is.EqualTo((1, 2)));
        Assert.That(Reglas.TasaDeExito(sesiones, "tramo"), Is.EqualTo((2, 2)));
        Assert.That(Reglas.TasaDeExito(sesiones, "bacheo"), Is.EqualTo((1, 2)));
    }

    [Test]
    public void Con_ayuda_sin_decir_que_se_dijo_se_rechaza() =>
        Assert.That(Reglas.ValidarSesiones([new("P1", "tramo", "sin ayuda", "", ""), new("P1", "bacheo", "con ayuda", "", "")], ["tramo", "bacheo"]),
            Has.Some.Contains("con ayuda, pero no dice qué se dijo"));
}
```

`tests/EJ-N5.10.Registro.Tests/EJ-N5.10.Registro.Tests.csproj`, en la carpeta del ejemplo; aquí va su último grupo. El atributo `AssemblyMetadata` guarda, al compilar, la ruta de la carpeta del ejemplo, para que la primera prueba encuentre los `.psv` desde donde corra:

```xml
  <!-- La prueba del registro del ejemplo lee los .psv de esta carpeta y los de EJ-N5.9, por ruta relativa. -->
  <ItemGroup>
    <AssemblyAttribute Include="System.Reflection.AssemblyMetadataAttribute">
      <_Parameter1>CarpetaDelEjemplo</_Parameter1>
      <_Parameter2>$(MSBuildThisFileDirectory)../..</_Parameter2>
    </AssemblyAttribute>
  </ItemGroup>
```

**Paso 5. La corrida.** Desde la carpeta del ejemplo, con Docker y la imagen del SDK (o, sin el contenedor, con el SDK instalado, las mismas órdenes de `dotnet`):

```bash
docker run --rm -it -v "$PWD/../../..":/repo -w /repo/Ejemplos/02-Pruebas/EJ-N5.10-Usabilidad-Defectos \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# dentro del contenedor, desde esta carpeta:
dotnet build EJ-N5.10-Usabilidad-Defectos.slnx
dotnet test EJ-N5.10-Usabilidad-Defectos.slnx --no-build --logger "console;verbosity=normal"
dotnet run --no-build --project src/EJ-N5.10.Registro -- --version "<revisión>" --fecha <aaaa-mm-dd>
```

En `--version` va la revisión del código que se probó (la de `git rev-parse --short HEAD`), y en `--fecha`, el día de la sesión: los dos van a la cabecera del registro y del informe. El volumen monta la raíz del repositorio (tres carpetas arriba), porque la herramienta lee los `.psv` de EJ-N5.9 y la compilación usa el `global.json` y el `Directory.Packages.props` de la raíz. El build da `Build succeeded.`, `0 Warning(s)` y `0 Error(s)`; las pruebas, «Total tests: 14», «Passed: 14» (`SALIDA.md`, pasos 1 y 2: 11 métodos, dos de ellos con varios `[TestCase]`). La herramienta escribe, completo:

```text
Registro: 4 defectos, sin problemas de forma.
Tarea completada sin ayuda: 0 de 1.
  parte tramo: 1 de 1
  parte bacheo: 0 de 1
Abiertos crítico: 0
Abiertos mayor: 1
Abiertos menor: 1
Escritos: ./Registro-De-Defectos.md y ./Informe-De-Usabilidad.md
```

(`SALIDA.md`, paso 3.) La tarea cuenta 0 de 1 aunque el tramo salió sin ayuda: P1 necesitó ayuda con el bacheo. Por parte, el informe daría 1 de 1 y 0 de 1, y si se informara sólo el tramo, el número diría otra cosa.

**Paso 6. El apartado de usabilidad.** `Informe-De-Usabilidad.md` lo genera la herramienta; no se edita a mano. Sus secciones 2 y 4, tal como salieron:

~~~markdown
## 2. La tarea y su resultado

**Tarea completada sin ayuda: 0 de 1.** Cuenta sólo quien completó sus dos partes sin ayuda.

| Participante | Parte | Resultado | Tiempo | Ayuda |
| --- | --- | --- | --- | --- |
| P1 | tramo | sin ayuda | 03:40 | — |
| P1 | bacheo | con ayuda | 05:10 | a los 02:30, tras dos pedidos: «el tramo es el que acabás de cargar» |

Por parte: tramo, 1 de 1; bacheo, 0 de 1.

## 4. Defectos abiertos, de todos los orígenes

| Severidad | Abiertos o corregidos sin cerrar | Cerrados | Rechazados |
| --- | --- | --- | --- |
| crítico | 0 | 1 | 0 |
| mayor | 1 | 0 | 0 |
| menor | 1 | 0 | 1 |

Cuántos abiertos admite la salida lo dice el criterio de salida del plan de pruebas, no este informe. El detalle de cada uno está en `Registro-De-Defectos.md`.
~~~

La sección 4 cuenta los defectos de todos los orígenes, no sólo los de la sesión: DEF-004 vino de una prueba automática y está cerrado. El informe no dice si esos abiertos impiden cerrar la porción: lo dice el criterio de salida del plan de pruebas ([T-N5.7.1](#t-n5-7-1), parte 4).

**Las fallas provocadas: un registro mal escrito no entra.** Dentro del mismo contenedor, sobre copias del registro:

```bash
# A. un criterio que no existe
sed 's/| crítico | HC-5.2 |/| crítico | HC-5.5 |/' defectos.psv > /tmp/defectos-A.psv
dotnet run --no-build --project src/EJ-N5.10.Registro -- --defectos /tmp/defectos-A.psv --salida /tmp/A
# B. cerrado sin lo que lo verifica
sed 's/ | TC-502$/ |/' defectos.psv > /tmp/defectos-B.psv
dotnet run --no-build --project src/EJ-N5.10.Registro -- --defectos /tmp/defectos-B.psv --salida /tmp/B
```

Las dos salen con código 1 y no escriben ningún documento (`SALIDA.md`, pasos 4 y 5):

```text
El registro no se puede usar: 1 problema(s).
  - DEF-004: el criterio HC-5.5 no está en criterios.psv
```

```text
El registro no se puede usar: 1 problema(s).
  - DEF-004: está cerrado sin lo que lo verifica (el caso TC- o la sesión Pn)
```

La falla A puesta en el registro de la carpeta hace fallar la prueba que lo vigila, y con el original de vuelta pasa:

```bash
cp defectos.psv /tmp/defectos.orig && cp /tmp/defectos-A.psv defectos.psv
dotnet test tests/EJ-N5.10.Registro.Tests --no-build --filter "Name~El_registro_del_ejemplo"
cp /tmp/defectos.orig defectos.psv
dotnet test tests/EJ-N5.10.Registro.Tests --no-build --filter "Name~El_registro_del_ejemplo"
```

```text
  Failed El_registro_del_ejemplo_cumple_las_reglas [27 ms]
  Error Message:
     Assert.That(Reglas.Validar(Archivos.Defectos(Path.Combine(carpeta, "defectos.psv")), matriz), Is.Empty)
  Expected: <empty>
  But was:  < "DEF-004: el criterio HC-5.5 no está en criterios.psv" >
```

(`SALIDA.md`, paso 6: la primera corrida sale con 1; la segunda, con 0 y «Passed: 1».) Un defecto que nombra un criterio que no existe, o que se cierra sin el caso que lo verifica, no entra al registro, igual que un código que no compila no entra a la rama.

#### 5. Preguntas guía

- P1 cargó el tramo sin ayuda y necesitó ayuda con el bacheo. ¿Qué número va al informe, y por qué no «1 de 1»?
  *Pista:* el tercer bloque de la parte 2 y la salida del paso 5.
- Alguien anota un defecto: «el formulario del bacheo es confuso». ¿Qué le falta para entrar al registro?
  *Pista:* el método `Validar` de `Registro.cs` y las preguntas de cada campo, en el segundo bloque de la parte 2.
- En DEF-003 el sistema rechazó el dato y la persona corrigió sola. ¿Por qué se rechaza el defecto, y adónde va la mejora?
  *Pista:* la fila de DEF-003 en `defectos.psv` y el «qué no es» del segundo bloque.
- ¿Qué tiene que tener un defecto para cerrarse, y qué lo comprueba en este ejemplo?
  *Pista:* la falla provocada B y la prueba `Cerrado_con_un_caso_de_otro_criterio_se_rechaza`.
- ¿Por qué el informe dice «con 1 participante» en lugar de un porcentaje, si la NN/g recomienda cinco?
  *Pista:* el último «qué no es» del primer bloque de la parte 2.
- ¿Cuándo no aplica? Pensá en un cambio que la persona de carga no ve.
  *Pista:* el primer «qué no es» del primer bloque: qué responde esta prueba y qué responde una prueba automática.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «La usabilidad dio bien» | «Tarea completada sin ayuda: 0 de 1 (P1: tramo sin ayuda; bacheo con ayuda a los 02:30)» |
| «100 % de éxito» con un participante | «1 de 1», con el número de participantes al lado |
| «El campo Tramo es confuso; hay que poner una lista» | Pasos, esperado y obtenido («no supo qué escribir en "Tramo" y pidió ayuda dos veces»); la solución, aparte |
| «DEF-004: cerrado» | «DEF-004: cerrado, verificado con TC-502», y TC-502 en la matriz para HC-5.2 |
| Ayudar a la persona y anotar «sin ayuda» | «con ayuda», con lo que se dijo y cuándo |

**Antipatrones.**
- **Informar la parte que salió bien.** La tarea es una; la tasa cuenta las dos partes.
- **Escribir la solución en lugar de lo observado.** El registro dice qué pasó; quien lo arregle decide cómo.
- **Cerrar sin verificar.** Un defecto cerrado sin el caso o la sesión que lo comprueba es una opinión.
- **Convertir cada tropiezo en un defecto del producto.** Si el criterio se cumple, la mejora es una historia, y el defecto se rechaza con su motivo.
- **Trasladar una cifra de otra fuente.** Los cinco participantes de `NNG-101` son para un estudio cualitativo; el Plan de Trabajo pide uno.

**Puntos clave.**
- Una tarea, un usuario de carga, dos practicantes: uno conduce y otro observa.
- Cada tropiezo, una fila del registro: se puede volver a ver, se sabe qué rompe y cómo se cerró.
- El informe da «k de n» de la tarea entera, y deja al plan la decisión de salir.

#### 7. Anexo

El registro de defectos no tiene una plantilla aparte: su formato es el de `defectos.psv` de EJ-N5.10, y en el proyecto, los campos de cada incidencia. Sus campos, con la pregunta que completa cada uno:

| Campo | Pregunta que lo completa |
| --- | --- |
| id | ¿Cómo lo nombro para siempre? `DEF-nnn`, único y estable |
| fecha, origen | ¿Cuándo y dónde se vio: en la sesión de qué participante, en una revisión cruzada o en una prueba automática? |
| pantalla, pasos | ¿Dónde, y qué hago para volver a verlo? |
| esperado | ¿Qué dice el criterio, o qué esperaba hacer la persona? |
| obtenido | ¿Qué pasó, sin opinar ni proponer el arreglo? |
| severidad | ¿Impide la tarea o guarda un dato equivocado (crítico), la completa sólo con ayuda o rompe un criterio (mayor), o es una demora de la que sale sola (menor)? |
| traza | ¿Qué criterio de aceptación no se cumple? Si ninguno, ¿qué heurística toca? |
| estado | ¿Abierto, corregido, cerrado o rechazado? |
| responsable | ¿Quién lo arregla o decide? |
| solución | ¿Qué se cambió? Si se rechaza, ¿por qué? |
| verificación | ¿Qué muestra que está resuelto: el caso de la matriz o la sesión que lo volvió a mirar? |

El apartado de usabilidad del informe, con la pregunta de cada sección:

| Sección | Pregunta que la completa |
| --- | --- |
| 1. Datos | ¿Qué tarea, con cuántos participantes, sobre qué revisión del código y cuándo? |
| 2. La tarea y su resultado | ¿Cuántos completaron la tarea entera sin ayuda («k de n»), y qué pasó en cada parte? |
| 3. Lo que se observó | ¿Qué se le trabó a cada participante, y a qué criterio o heurística se traza? |
| 4. Defectos abiertos | ¿Cuántos quedan abiertos, por severidad, de todos los orígenes? |
| 5. Lo que este informe no dice | ¿Qué no se puede concluir: cuántas personas podrían, si la pantalla gusta, si las reglas se cumplen? |
| 6. Conformidad | ¿Quién condujo, quién observó y registró, y cuándo? |

**Lista de verificación.**
- [ ] La consigna nombra la tarea entera y no nombra botones ni menús.
- [ ] Cada participante tiene las dos partes anotadas, y cada «con ayuda» dice qué se dijo.
- [ ] Cada defecto tiene pasos para volver a verlo y una traza que existe.
- [ ] Ningún defecto cerrado queda sin su verificación; ningún rechazado, sin su motivo.
- [ ] El informe da «k de n» de la tarea entera, con el número de participantes.
- [ ] Ningún nombre de participante: P1, P2…

**Fuentes.**
- `NNG-101`: Kate Moran y Maria Rosala, *Usability Testing 101*, Nielsen Norman Group, actualizado el 2026-11-27, https://www.nngroup.com/articles/usability-testing-101/ (consultado el 2026-12-09).
- `TPL` (ver [T-N5.7.1](#t-n5-7-1)) y `TCS`: *Test Cases*, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Cases.md`, en el repositorio público https://github.com/hdcm-dev/Lab-Documentos, revisión `82b2fe1`.
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.10-Usabilidad-Defectos/` (`README.md`, `SALIDA.md`, `Guion-De-Usabilidad.md`, `sesiones.psv`, `defectos.psv`, `src/` y `tests/`; corrida del 2026-12-09) y `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/USABILIDAD/`, revisión `aa7a889`.

<a id="t-n5-7-3"></a>
### T-N5.7.3 Requisitos no funcionales

Marca PPS: esencial (la forma verificable de las tres métricas) · esencial (la prueba de arquitectura)<!-- etapa 6: ART:L914, L938; K-I.2, ART:L505 --> · Escenarios: E1, E2, E4 · Ejemplos: EJ-N5.14 (Er: Lab-E2E.WebBlazor en `1f02f40`, corrido y capturado el 2026-12-09) · EJ-N1.11 (AC, guía 1: ver [T-N1.6.2](#t-n1-6-2)<!-- etapa 6 -->) · la medición del rendimiento y la de la cobertura por regla: sin ejemplo (A CONSTRUIR)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir una métrica de calidad de modo que una prueba o una medición pueda decir «cumple» o «no cumple», sin que la guía le invente el valor; y a leer la prueba de arquitectura como la forma verificable de la mantenibilidad que pide el Plan de Trabajo.

**Qué se necesita.** El plan de pruebas de [T-N5.7.1](#t-n5-7-1), la tasa de éxito de [T-N5.7.2](#t-n5-7-2) y, de la guía 1, la tabla de referencias entre capas de [U-N1.6](#u-n1-6)<!-- etapa 6 -->.

La tarea 4 del Plan de Trabajo pide «Definir métricas de calidad: rendimiento (tiempo de respuesta de los listados), usabilidad (una prueba guiada con un usuario del organismo, breve en el compromiso) y mantenibilidad (dirección de dependencias entre capas y cobertura de pruebas de las reglas de negocio, de autorización y de trazabilidad), con pruebas en verde en cada integración»<!-- etapa 6: FPT:L623-L625 -->. Dice qué se mide en cada una, pero no cuánto: los valores son un producto de esa tarea, y los fija el equipo con la aprobación del tutor de la entidad<!-- etapa 6: FPT:L631 -->. Esta guía no los inventa. Enseña lo otro, lo que hace falta para que el valor, cuando exista, sirva: la forma del requisito. De las tres, la que hoy se puede correr en los dos ejemplos es la dirección de dependencias, y la sección la muestra en rojo dos veces: en el laboratorio público, donde las capas son carpetas, y en el caso, donde son proyectos.

#### 2. Definición

**Pregunta: la de [T-N5.7.1](#t-n5-7-1).** Este tema no tiene pregunta propia: completa la del plan de pruebas («¿qué decidimos no probar, y quién lo firmó?») con lo que el plan pone en su fila de métricas, y con lo que hace falta para que una métrica no quede afuera sin que nadie lo decida. Tampoco tiene pregunta propia la prueba de arquitectura; los tres bloques van con un rótulo.

Un término de apoyo. Un **requisito no funcional** dice con qué calidad hace el sistema lo que hace, no qué hace: *Software Requirements Specification*, la guía de especificación de requisitos de Lab-Documentos (en adelante `SRS`), lo separa así: los funcionales «enuncian qué hace el sistema», y los no funcionales, «con qué calidad lo hace» (`SRS`, «Requisitos: cómo se escriben», L155). `SRS` clasifica los no funcionales con las ocho características de calidad de la norma ISO/IEC 25010 que enumera en esa línea; usabilidad y mantenibilidad están entre ellas con su nombre, y el rendimiento del Plan de Trabajo corresponde a la que llama «eficiencia de desempeño».

**El requisito que se puede incumplir.**

**Respuesta: un requisito no funcional es verificable cuando nombra la operación, la magnitud y su unidad, la condición en que se mide, el umbral y el instrumento que lo comprueba; sin umbral, todavía no se puede incumplir.**

`SRS` lo dice sin rodeos: «Un RNF sin número es una opinión. "El sistema debe ser rápido" no se puede verificar, no se puede diseñar contra él y no se puede incumplir. La versión utilizable nombra la operación, el percentil, el umbral y la condición de carga» (`SRS`, «Requisitos: cómo se escriben», L157); su plantilla pregunta, para cada uno, «¿Cada enunciado tiene magnitud, unidad y condición de medición?» y le da una columna al umbral y otra a la verificación (`SRS`, «Anexo — Plantillas comentadas», sección «5. Requisitos no funcionales» de la plantilla, L519-L524). El percentil es el valor por debajo del cual queda un porcentaje de las mediciones: «percentil 95 en 800 ms» dice que 95 de cada 100 respuestas tardaron 800 ms o menos. Resuelve que la métrica decida algo: un requisito así se puede poner en el criterio de salida del plan. **Qué no es:** un valor inventado para completar la celda. En el caso, el umbral lo fija la tarea 4; mientras no esté fijado, la celda dice «lo fija la tarea 4», y el plan lo declara como exclusión ([T-N5.7.1](#t-n5-7-1), parte 4), porque sin umbral ninguna prueba puede fallar. Tampoco es un adjetivo: «rápido», «usable» o «mantenible» no son requisitos sino intenciones.

**La cobertura que mide la mantenibilidad.**

**Respuesta: la que pide el Plan de Trabajo es la cobertura por regla: cada regla de negocio, de autorización y de trazabilidad con al menos una prueba que se vio fallar; no el porcentaje de líneas que las pruebas recorren.**

Resuelve qué contar. `TPL` advierte contra la otra: «La métrica que conviene no seguir como objetivo es el porcentaje de cobertura total. Es útil como señal de alarma cuando cae bruscamente y es dañina como meta, porque se alcanza escribiendo pruebas sin aserciones» (`TPL` §4.7, L225). La forma por regla es la misma que la matriz criterio → caso de [T-N5.6.1](#t-n5-6-1), con una fila por regla en lugar de una por criterio. **Qué no es:** la cobertura de código, ni la matriz de criterios: una regla del diccionario, como «Un tramo con bacheos no se puede borrar» (`Caso-De-Estudio.md` §4.4), no es criterio de ninguna de las historias del caso y necesita igual su prueba. Las guías de pruebas de Lab-E2E.WebBlazor en Lab-Documentos tampoco la tratan: declaran que no cubren «cobertura como métrica» (`README.md` de *Test-Guide*, L53-L54).

**La prueba de arquitectura.**

**Respuesta: es una prueba que falla cuando una capa usa otra que la regla de dependencia no le permite, y que corre con las demás en cada integración; es la forma verificable de «dirección de dependencias entre capas».**

Resuelve lo que el compilador no frena. En el caso, cada capa es un proyecto, y el compilador frena dos cosas: el tipo de otro proyecto sin referencia, y la referencia que forma un ciclo (EJ-N1.11, fallas 1 y 2, en la guía 1). Una referencia prohibida que no forma ciclo, como la del dominio hacia `Contracts`, compila sin errores; la ve sólo una prueba (EJ-N1.11, paso 7; [T-N1.6.2](#t-n1-6-2)<!-- etapa 6 -->). En el laboratorio público Lab-E2E.WebBlazor las capas son carpetas de un solo proyecto, y ahí el compilador no frena nada: su registro de decisión de arquitectura 0003 (un ADR, el documento que deja escrita una decisión y su motivo) lo dice así: «Lo que el compilador no impide lo impide `ArquitecturaTests`» (`docs/adr/0003-capas.md`, L12, en `1f02f40`). Por eso el temario la marca esencial, como lectura de la métrica de mantenibilidad del Plan de Trabajo<!-- etapa 6: ART:L505, K-I.2; FPT:L624-L625 -->. **Qué no es:**
- **La tabla de referencias.** La tabla dice qué capa puede usar a cuál ([U-N1.6](#u-n1-6)<!-- etapa 6 -->); la prueba la hace cumplir.
- **Una métrica con valor.** No hay umbral que fijar: pasa o no pasa. Lo que la tarea 4 decide es dónde corre («en cada integración», [U-N5.8](#u-n5-8)).
- **Una prueba infalible.** Cada forma de mirar ve algo y se le escapa algo, y la parte 4 lo muestra: la del caso mira el ensamblado compilado y no ve una referencia que nadie usa; la del laboratorio mira el texto del código fuente y ve el nombre aunque no se use.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El rendimiento del listado de tramos de una ruta (HC-3), escrito con su forma; la parte del tramo de la usabilidad | C4: si el listado cambia por superficie, la condición de medición lo dice |
| E2 | La parte del bacheo de la usabilidad; las reglas del bacheo en la cobertura por regla | Ninguno |
| E4 | «Con pruebas en verde en cada integración»: la prueba de arquitectura corre con las demás sobre el sistema levantado desde cero, y en el pipeline ([U-N5.8](#u-n5-8)) | C3: en el compromiso, las capas del caso; con los Bloques, las mismas |
| E7 | Las métricas se escriben en la tarea 4, con la lista de historias y antes del código; sin umbral, son una fila de exclusión del plan | C1, abajo |
| E3, E5, E6 · No aplica | E3 es de los Bloques, y su métrica de calidad es la de las capas publicadas; E5 y E6 son de la extensión opcional | — |

En C1 la forma no cambia. Con el método tradicional, las métricas son un producto de la tarea 4<!-- etapa 6: FPT:L629-L630 -->, y esta guía las verifica con las pruebas y el informe de usabilidad de la tarea 8 (criterio de esta guía: en el texto de la tarea 8 no aparecen las métricas ni el rendimiento<!-- etapa 6: FPT:L747-L776, búsqueda de «rendimiento», «respuesta», «métrica» y «calidad»: sólo el título dice «calidad» -->). Con SDD, entran a la especificación como restricciones, y la prueba de arquitectura es una más de las que verifican la especificación (criterio de esta guía; la verificación contra la especificación es de la guía 5, [U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**Las tres métricas, escritas.** ILUSTRATIVO: es la forma que propone esta guía para el caso, no el documento de la tarea 4 de un equipo; ninguna cifra es del proyecto, y las celdas de umbral quedan para la tarea 4. Sigue las columnas de la plantilla de `SRS` (parte 7).

| Id | Característica | Enunciado | Umbral | Verificación |
| --- | --- | --- | --- | --- |
| RNF-01 | Rendimiento | `GET /api/tramos?ruta=RN9999` (el listado de HC-3, de EJ-N3.16) responde en menos de *U* ms en el percentil *p*, con *n* tramos sembrados en esa ruta, medido en el servidor sobre la base del Compose | *U*, *p* y *n*: lo fija la tarea 4 | Una medición repetible con su orden y su salida: sin ejemplo en esta guía |
| RNF-02 | Usabilidad | Un usuario de carga completa sin ayuda la tarea «dar de alta un tramo y un bacheo», con el guion de [T-N5.7.2](#t-n5-7-2) | «k de n»: lo fija la tarea 4 (el Plan de Trabajo pide un participante) | El informe de usabilidad (EJ-N5.10) |
| RNF-03 | Mantenibilidad: dirección | Ninguna capa usa otra que su fila de la tabla de referencias no permite | Las pruebas de capa en verde en cada integración | Las pruebas de referencias de cada capa (EJ-N1.11), más `dotnet list … reference` |
| RNF-04 | Mantenibilidad: cobertura | Cada regla de negocio, de autorización y de trazabilidad del caso tiene al menos una prueba que se vio fallar | Lo fija la tarea 4 | Una matriz regla → prueba, con la forma de la de [T-N5.6.1](#t-n5-6-1): sin ejemplo en esta guía |

RNF-03 es la única que hoy se puede correr con un umbral que no depende de nadie: pasa o no pasa. Los dos ejemplos que siguen la muestran en rojo.

**EJ-N5.14 (Er).** Demuestra una prueba que falla cuando alguien agrega una dependencia prohibida entre capas que el compilador no frena. En el laboratorio, las capas son carpetas de un solo proyecto (`Domain/`, `Application/`, `Infrastructure/`), y la prueba lee el código fuente de cada carpeta, saltea las líneas de comentario y busca en las demás el nombre que la capa no puede usar; la del dominio mira además, por reflexión (la lectura de los tipos del programa desde el propio programa), los tipos que usan sus campos, propiedades y métodos. Tiene siete pruebas: tres de capas (`Application_SinInfrastructure`, `Domain_SinDependenciasDeIa` y `SdkDeIa_SoloEnInfrastructureAIyRaiz`) y cuatro que vigilan reglas del asistente del laboratorio. Precondiciones: Git y Docker, o el SDK de .NET 10; el laboratorio no fija el SDK con `global.json`, y la salida se obtuvo con `mcr.microsoft.com/dotnet/sdk:10.0.403`. Paquetes del proyecto de pruebas, de su `.csproj`: NUnit 4.3.2, NUnit3TestAdapter 5.0.0, NUnit.Analyzers 4.7.0, Microsoft.NET.Test.Sdk 17.14.0 y bunit 2.15.2. No hace falta base, navegador ni modelo. Resultado esperado: las siete en verde; con un archivo de `Application` que nombra `Infrastructure`, compila sin avisos y `Application_SinInfrastructure` queda en rojo; con el dominio que nombra el SDK de IA, compila sin avisos y quedan en rojo dos pruebas; de vuelta al original, las siete en verde. Dónde: repositorio público https://github.com/hdcm-dev/Lab-E2E.WebBlazor, `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` y `docs/adr/0003-capas.md`, en `1f02f40` (el último cambio de la carpeta `Arquitectura/` es `83f4bf1`); la salida capturada, en `Ejemplos/02-Pruebas/EJ-N5.14-Prueba-De-Arquitectura/` del repositorio de guías, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09). El código no se copia: se lee en el laboratorio.

La copia sale con `git archive`, sin tocar el clon:

```bash
git clone https://github.com/hdcm-dev/Lab-E2E.WebBlazor.git
mkdir lab && git -C Lab-E2E.WebBlazor archive 1f02f40 | tar -x -C lab
cd lab
docker run --rm -it -v "$PWD":/w/lab -w /w/lab --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Dentro del contenedor, los cinco pasos de `SALIDA.md`:

```bash
P=tests/MovilidadUrbana.UnitTests/MovilidadUrbana.UnitTests.csproj
F="FullyQualifiedName~MovilidadUrbana.UnitTests.Arquitectura"

# 1. las pruebas de arquitectura
dotnet build $P
dotnet test $P --no-build --filter "$F" --logger "console;verbosity=normal"

# 2. falla provocada 1: un archivo de Application nombra Infrastructure
A=src/MovilidadUrbana.Web/Application/Localidades/LocalidadService.cs
cp $A /tmp/LocalidadService.cs.orig
sed -i '1i using MovilidadUrbana.Web.Infrastructure.Persistence;' $A
dotnet build $P
dotnet test $P --no-build --filter "$F" --logger "console;verbosity=normal"
cp /tmp/LocalidadService.cs.orig $A

# 3. falla provocada 2: el dominio nombra el SDK de IA (la mutación que la prueba registra en su comentario)
D=src/MovilidadUrbana.Web/Domain/Catalogos.cs
cp $D /tmp/Catalogos.cs.orig
sed -i '1i using Microsoft.Extensions.AI;' $D
dotnet build $P
dotnet test $P --no-build --filter "$F" --logger "console;verbosity=normal"
cp /tmp/Catalogos.cs.orig $D

# 4. la vuelta al original
dotnet build $P
dotnet test $P --no-build --filter "$F"

# 5. falla provocada 3: una cadena de texto de Application nombra Infrastructure (sin using y sin usar ningún tipo)
A=src/MovilidadUrbana.Web/Application/Localidades/LocalidadService.cs
cp $A /tmp/LocalidadService.cs.orig
sed -i '/^public sealed class LocalidadService/{n;a\    private const string Aviso = "MovilidadUrbana.Web.Infrastructure";
}' $A
dotnet build $P
dotnet test $P --no-build --filter "$F" --logger "console;verbosity=normal"
cp /tmp/LocalidadService.cs.orig $A
```

Paso 1, las siete en verde (`SALIDA.md`, paso 1):

```text
  Passed Application_SinInfrastructure [6 ms]
  Passed Domain_SinDependenciasDeIa [5 ms]
  Passed Funciones_SinRepositorios [< 1 ms]
  Passed Funciones_SoloLectura [2 ms]
  Passed Pipeline_NoLeeVotos [46 ms]
  Passed Repo_SinModeloNiEndpoint [34 ms]
  Passed SdkDeIa_SoloEnInfrastructureAIyRaiz [12 ms]
```

Paso 2, la falla provocada 1. El `using` se agrega en la primera línea de un archivo de `Application`; el build da `0 Warning(s)` y `0 Error(s)`, y la prueba dice qué archivo rompe la regla:

```text
  Failed Application_SinInfrastructure [24 ms]
  Error Message:
     Assert.That(QueNombran(Repositorio.Fuentes("Application"), "MovilidadUrbana.Web.Infrastructure", "Microsoft.EntityFrameworkCore"), Is.Empty)
  Expected: <empty>
  But was:  < "Application/Localidades/LocalidadService.cs" >
```

Paso 3, la falla provocada 2, la que la propia prueba deja registrada en su comentario como mutación: el dominio nombra el SDK de IA. También compila sin avisos, y fallan dos pruebas a la vez, porque la línea rompe dos reglas: la del dominio y la de dónde puede aparecer el SDK.

```text
  Failed Domain_SinDependenciasDeIa [18 ms]
  Error Message:
     Assert.That(QueNombran(Repositorio.Fuentes("Domain"), Sdk), Is.Empty)
  Expected: <empty>
  But was:  < "Domain/Catalogos.cs" >
  Failed SdkDeIa_SoloEnInfrastructureAIyRaiz [12 ms]
  Error Message:
     Assert.That(QueNombran(todos.Except(permitidos), Sdk), Is.Empty)
  Expected: <empty>
  But was:  < "Domain/Catalogos.cs" >
```

En el paso 4, de vuelta al original, las siete pasan y los dos archivos son iguales al original (`diff`, código 0). En los pasos 2 y 3 el `using` no usa ningún tipo, y aun así la prueba lo encuentra: busca el nombre en el texto. Por la misma razón, un nombre prohibido escrito en una cadena de texto también la pone en rojo. El paso 5 lo muestra con una constante de texto en `LocalidadService.cs` que no es un `using` ni usa nada de Infrastructure; el build vuelve a dar `0 Warning(s)` y `0 Error(s)`:

```text
  Failed Application_SinInfrastructure [37 ms]
  Error Message:
     Assert.That(QueNombran(Repositorio.Fuentes("Application"), "MovilidadUrbana.Web.Infrastructure", "Microsoft.EntityFrameworkCore"), Is.Empty)
  Expected: <empty>
  But was:  < "Application/Localidades/LocalidadService.cs" >
```

Es un falso positivo: la regla no se rompió, y la prueba falla igual.

**EJ-N1.11 (AC, guía 1: ver [T-N1.6.2](#t-n1-6-2)<!-- etapa 6 -->).** En el caso las capas son proyectos, y la prueba mira otra cosa: el ensamblado compilado, que guarda los nombres de los ensamblados que el código usa. Hay una prueba por proyecto de capa; la del dominio, `El_dominio_solo_usa_la_biblioteca_base_de_NET` (`tests/EJ-N1.11.Tramos.Domain.Tests/ReferenciasDelDominioTests.cs`), falla si Domain nombra un ensamblado que no empieza por `System`. Su código y su rojo están en [T-N1.6.2](#t-n1-6-2)<!-- etapa 6 -->: en el paso 7 de su `SALIDA.md`, el dominio referencia `Contracts` y la usa en un archivo (`Atajo.cs`); `dotnet build` da `Build succeeded.` con `0 Error(s)`, y la prueba queda en rojo con `But was:  < "Tramos.Contracts" >`.

En el paso 9 la misma referencia queda en el `.csproj` sin que ningún archivo la use: compila, y la prueba **pasa**. El compilador sólo guarda en el ensamblado los nombres que el código usa, y la referencia sin uso no aparece; la muestra `dotnet list … reference`. La orden que abre el contenedor y las de cada falla están en la parte 4 de [T-N1.6.2](#t-n1-6-2)<!-- etapa 6 -->, tomadas de `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md`, revisión `aa7a889`; la del paso 7, dentro del contenedor, es `dotnet add src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj`, después el archivo `Atajo.cs`, `dotnet build EJ-N1.11-Esqueleto.slnx` y `dotnet test tests/EJ-N1.11.Tramos.Domain.Tests/EJ-N1.11.Tramos.Domain.Tests.csproj --no-build`.

**Lo que muestran los dos, juntos.** La misma métrica tiene dos instrumentos con puntos ciegos opuestos. La prueba por texto del laboratorio ve un nombre aunque nadie lo use, y hasta dentro de una cadena de texto (EJ-N5.14, pasos 2, 3 y 5); la prueba por ensamblado del caso no ve una referencia sin uso (EJ-N1.11, paso 9). En el caso, RNF-03 se verifica con las dos cosas: las pruebas de capa en cada integración y la lista de referencias de cada proyecto.

#### 5. Preguntas guía

- ¿Qué le falta a «el listado de tramos tiene que ser rápido» para que una medición pueda decir que no se cumple?
  *Pista:* el primer bloque de la parte 2 y la fila RNF-01 de la parte 4.
- ¿Por qué no se fija «80 % de cobertura» como métrica de mantenibilidad, si es fácil de medir?
  *Pista:* la cita de `TPL` en el segundo bloque de la parte 2.
- Alguien agrega en `Domain` un uso de un tipo de `Contracts`. ¿Quién lo frena en el caso? ¿Y en el laboratorio, con las capas como carpetas?
  *Pista:* el paso 7 de EJ-N1.11 y el paso 2 de EJ-N5.14, en la parte 4.
- ¿Qué referencia prohibida no ve la prueba de capa del caso, y con qué se la ve?
  *Pista:* el paso 9 de EJ-N1.11, en la parte 4.
- El equipo todavía no fijó el umbral del rendimiento. ¿Qué escribe en el plan de pruebas mientras tanto?
  *Pista:* el «qué no es» del primer bloque y la tabla de exclusiones del plan, en la parte 4 de [T-N5.7.1](#t-n5-7-1).
- ¿Cuándo no aplica? Pensá en una prueba de arquitectura sobre un programa sin capas.
  *Pista:* qué vigila la prueba, en el tercer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El sistema debe ser rápido» | Operación, percentil, umbral, condición y cómo se mide (RNF-01), con el umbral que fije la tarea 4 |
| «Cobertura de código ≥ 80 %» | Cada regla de negocio, de autorización y de trazabilidad con su prueba vista en rojo |
| «Las capas se respetan, compila» | Las pruebas de capa en verde en cada integración, y la lista de referencias revisada |
| Un umbral copiado de otro proyecto «para tener algo» | «Lo fija la tarea 4», y una exclusión en el plan hasta que lo fije |
| Una prueba de arquitectura que nunca se vio en rojo | Su falla provocada capturada (EJ-N5.14, pasos 2 y 3; EJ-N1.11, paso 7) |

**Antipatrones.**
- **El requisito-adjetivo.** «Rápido», «usable», «mantenible»: no se pueden incumplir.
- **Inventar el valor en la guía o en el código.** Los valores son de la tarea 4; un número sin fuente se vuelve un requisito que nadie firmó.
- **La cobertura como objetivo.** Se alcanza con pruebas que no afirman nada.
- **Confiar en el compilador.** Frena el ciclo, no la referencia prohibida sin ciclo.
- **La prueba que no se vio fallar.** Si nunca estuvo en rojo, no se sabe si mira lo que dice mirar.

**Puntos clave.**
- Un requisito no funcional verificable nombra qué se mide, cómo, en qué condición y contra qué umbral; el umbral del caso lo fija la tarea 4.
- La mantenibilidad del Plan de Trabajo se mide por regla y por dirección de dependencias, no por porcentaje de líneas.
- La prueba de arquitectura se ve en rojo antes de darla por buena, y se completa con la lista de referencias.

#### 7. Anexo

Plantilla comentada de la tabla de requisitos no funcionales, con las columnas de la plantilla de `SRS` y la pregunta de cada una:

| Columna | Pregunta que la completa |
| --- | --- |
| Id | ¿Cómo lo nombro para trazarlo desde el plan y desde las pruebas? `RNF-nn`, estable |
| Característica | ¿Qué calidad mide: rendimiento (eficiencia de desempeño), usabilidad, mantenibilidad u otra de las ocho de ISO/IEC 25010 que enumera `SRS`? |
| Enunciado | ¿Qué operación, qué magnitud con su unidad y en qué condición? |
| Umbral | ¿Qué valor decide «cumple»? ¿Quién lo fijó, y cuándo? Si todavía nadie: «lo fija la tarea 4» |
| Verificación | ¿Qué prueba, medición o informe lo comprueba, con qué orden y dónde queda su salida? |

La forma general de una prueba de arquitectura, según lo que mira (la plantilla comentada de la prueba de una capa del caso está en el anexo de [T-N1.6.2](#t-n1-6-2)<!-- etapa 6 -->):

| Qué mira | Lo ve | No lo ve | Ejemplo |
| --- | --- | --- | --- |
| El ensamblado compilado (`GetReferencedAssemblies`) | Toda capa que el código usa | La referencia que nadie usa | EJ-N1.11, pasos 7 y 9 |
| El texto del código fuente | El nombre, aunque no se use, también dentro de una cadena de texto (falso positivo) | Lo que no está escrito con ese nombre | EJ-N5.14, pasos 2, 3 y 5 |
| La lista de referencias de cada proyecto (`dotnet list … reference`) | La referencia, aunque nadie la use | El uso dentro de un mismo proyecto | EJ-N1.11, paso 9 |

**Lista de verificación.**
- [ ] Cada métrica de la tarea 4 tiene su fila, con enunciado y verificación.
- [ ] Ninguna celda de umbral tiene un número sin quién lo fijó; las vacías dicen «lo fija la tarea 4».
- [ ] La cobertura se cuenta por regla, no por líneas.
- [ ] Hay una prueba de arquitectura por capa, corre en cada integración y se la vio en rojo.
- [ ] La lista de referencias se revisa además de la prueba.

**Fuentes.**
- `SRS`: *Software Requirements Specification*, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/20-Analisis/SRS.md`, en el repositorio público https://github.com/hdcm-dev/Lab-Documentos, revisión `82b2fe1`; `TPL` y *Test-Guide* (ver [T-N5.7.1](#t-n5-7-1)).
- Lab-E2E.WebBlazor, repositorio público https://github.com/hdcm-dev/Lab-E2E.WebBlazor, en `1f02f40`: `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` y `docs/adr/0003-capas.md` (consultados el 2026-12-09).
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.14-Prueba-De-Arquitectura/` (`README.md` y `SALIDA.md`, corrida del 2026-12-09) y `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/` (`SALIDA.md` y `tests/`), revisión `aa7a889`; `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/`, para el listado de RNF-01.
