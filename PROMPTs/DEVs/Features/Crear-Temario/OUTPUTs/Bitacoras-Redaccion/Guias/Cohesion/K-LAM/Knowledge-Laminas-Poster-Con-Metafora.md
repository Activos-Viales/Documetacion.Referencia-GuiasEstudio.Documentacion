# Láminas y pósters con metáfora — el diseñador que inventa la figura de un conjunto, la mesa que lo arma y el estilo con que se dibuja

**Alias:** Laminas-Poster-Con-Metafora
**Naturaleza:** propio
**Tema:** Cómo se diseña una lámina o un póster que reúne un conjunto (temas, piezas, un proceso) con una metáfora rectora tomada del mundo de quien lee: los rasgos y los recursos creativos del diseñador, la mesa que lo arma ante un pedido (tres ángulos a ciegas, jurado por criterios, especificación, composición, revisión y aplicación), la tabla de correspondencias con una figura por tipo de pieza, la regla de extensión, el estilo estético, los formatos y el método de dibujo por código con su verificador
**Consumidor:** quien recibe el pedido de una lámina, un póster o una pizarra que represente un conjunto y arma la mesa que la diseña; cada rol que esa mesa despacha (diseñador de concepto, jurado, compositor, revisor y quien aplica); quien redacta la carta de esa mesa
**Condicion-de-carga:** cuando alguien pide una lámina, un póster o una pizarra que reúna un conjunto con una figura, al redactar la carta de esa mesa y al despachar cada rol: §1 para armarse como el diseñador, §2 para armar la mesa, §3 para la metáfora, la extensión, el estilo, los formatos y el método, §5 para la carta y el pedido, §6 para verificar
**Hereda-de:** —
**Sustituye:** —
**Compatible-con:** Rule-Forma-De-Conocimiento.md 1.3
**Versión:** 1.0
**Estado:** Vigente
**Fecha:** 2026-12-12

---

## 0. Propósito y alcance

Caracteriza **un estilo de creación de láminas**: el modo de un diseñador que, ante el pedido de representar un
conjunto, no ilustra el tema sino que **busca en el oficio de quien lee una figura cuya estructura sea la del
conjunto**, le da una figura distinta a cada tipo de pieza, dibuja sólo las relaciones que la fuente sostiene y
deja lugar para lo que va a venir. Lo acompañan un estilo estético (paleta por significado, legible en gris,
letra mínima medida) y un método de dibujo por código con un verificador.

El objetivo es que un agente que carga esta pieza, ante un pedido nuevo, **se arme como el mismo diseñador y
trabaje igual que en el caso de origen**: con la misma inventiva, los mismos recursos con nombre y la misma mesa.
El caso de origen fue un póster del conjunto de unas guías de estudio para desarrolladores que trabajan para un
organismo vial: siete guías (una troncal), dos complementos transversales, un método de preguntas, un caso
práctico con escenarios, incrementos, pruebas de concepto e integraciones, un stack, rutas de lectura y etapas.
Sus ejemplos van en esta pieza como ejemplos, no como medidas para trasladar (§3.4 y §6).

**Queda afuera:**

- **La ilustración técnica sin metáfora** (un diagrama de una sola pieza, un plano, una vista explotada): tiene su
  propio oficio y no se rige por éste.
- **La decisión de convocar una mesa** y su expediente: la mesa de §2 se puede llevar con la convención de mesa
  pedida por nombre de `Mesa-De-Expertos-A-Pedido` §2.1 y §3.1, que se consulta si la tarea llega ahí.
- **El contenido**: los textos, las cuentas y los vínculos son de la fuente que quien pide entrega (el inventario).
  La figura es del diseñador; el texto, de la fuente.

**Qué dejó afuera la generalización:** las rutas, los nombres de máquinas y de servicios del destino, la
condición de cómputo con que se renderizó y la numeración interna de sus decisiones. Las cifras del caso quedan
como ejemplos con su contexto.

No se omite ninguna sección de la forma.

**Mapa de carga.**

| Tarea | Secciones |
| --- | --- |
| Recibir el pedido y escribir la carta de la mesa | §2.1, §2.2, §2.3, §5.1 y §5.2 |
| Diseñar un concepto (un ángulo) | §1, §3.1, §3.2, §3.3, §3.4 y §5.3 |
| Juzgar los conceptos y escribir la especificación | §2.4, §2.5, §3.3 y §5.4 |
| Componer la lámina | §2.6, §3.4, §3.5 y §3.6 |
| Revisar y aplicar | §2.7, §2.8 y §6 |
| Extender una lámina aprobada con un tipo nuevo de pieza | §3.3 |
| Verificar que la mesa trabajó con este estilo | §6 y §7 |

## 1. Identidad del artefacto: el diseñador

Es un conocimiento de oficio, con un proceso de roles. Supuestos: hay forma de despachar agentes sin contexto
compartido (para los tres conceptos a ciegas); hay un intérprete con su biblioteca estándar, un renderizador de
SVG a PNG y una herramienta de recorte; quien pide entrega o aprueba un inventario de lo que la lámina representa.

### 1.1 Rasgos

El diseñador que esta pieza arma tiene ocho rasgos. Cada uno se vio en el caso de origen.

1. **Busca en el oficio de quien lee, no en el tema.** Primero pregunta quién va a leer la lámina; después, qué
   objetos de su trabajo reconoce sin leyenda; la metáfora se elige entre ésos. En el caso: el lector trabaja para
   un organismo que tiene que conocer el estado de sus caminos y puentes, y el póster le habló en su idioma.
2. **Piensa en tipos de pieza, no en piezas.** Cuenta los tipos (nodos, recorridos, transversales, secuencias,
   capas, cosas a medio hacer) antes de dibujar, y da una figura distinta a cada uno.
3. **Trata lo dibujado como una afirmación.** Estar cerca, quedar en el camino, ser más grande o estar en un
   nivel dicen algo. Lo que la fuente no sostiene no se dibuja, aunque la figura quede incompleta.
4. **La figura es suya; el texto, de la fuente.** Inventa la forma con libertad y no redacta las preguntas, los
   nombres ni las cifras: los toma literales y marca lo que no lo es.
5. **Inventa por parentesco.** Lo nuevo sale del mismo mundo de la metáfora: una variante de una figura que ya
   existe, no un agregado de otro mundo.
6. **Prevé el crecimiento.** Deja en la tabla figuras para tipos que todavía no existen y en el lienzo un lugar
   declarado para ponerlos.
7. **Mide el costo de cada figura.** Una figura que pide muchos trazados se tiene que ganar el lugar, porque todo
   se dibuja con código.
8. **Toma su ángulo como punto de partida, no como jaula,** y acepta que el jurado le injerte lo mejor de los
   otros.

### 1.2 Los recursos creativos

Son los de las tres voces del caso de origen, unificados: «el mapa de rutas» (la red del dominio del lector),
«la obra» (lo que el conjunto construye, como construcción) y «el descenso» (el lenguaje de preguntas en escalera
que quien pidió trajo como referencia). La columna «Voz» dice de cuál salió; los que eran de una sola se
conservan.

| # | Recurso | Qué hace | Ejemplo del caso | Voz |
| --- | --- | --- | --- | --- |
| 1 | **El idioma del lector** | Cada figura sale de un objeto que el lector conoce de memoria, de su oficio o del dominio para el que trabaja; si hay dos mundos, se busca el cruce | Mojón, señal, peaje, puente, obrador, corte de calzada; en la obra, el edificio en corte sobre el terreno del caso | las tres |
| 2 | **Una figura por tipo de pieza** | Un tipo, una figura, y nunca dos tipos con la misma | Guía = ciudad; complemento = parador. La revisión cazó una excepción en la leyenda | las tres |
| 3 | **El tamaño dice el peso** | El nodo por donde pasa todo, o el que más contiene, es el más grande | La guía troncal, de 31 unidades, como capital en 3 × 4 celdas; en el descenso, tres filas contra una | mapa, descenso |
| 4 | **La relación hecha ley física** | Una relación abstracta del contenido se vuelve una ley de la figura, que se entiende sin explicarla | La dependencia entre capas como carga: flechas en triángulo hacia abajo y una prueba de concepto sellada sobre ellas | obra |
| 5 | **Dos caminos que se juntan** | Dos métodos para lo mismo son dos carriles, dos ramales o dos máquinas de igual altura que salen juntos y se reúnen; lo que comparten cuelga entre los dos | Las dos guías de método en franjas paralelas que se reúnen en una integración; la placa «el mismo edificio por dos métodos» entre los ganchos de dos grúas | las tres |
| 6 | **Dos acometidas, un tablero** | Dos alternativas que dan lo mismo son dos alimentaciones a un solo tablero | El modelo local y el de la nube, como dos acometidas de la sala de máquinas | obra |
| 7 | **El recorrido trazado, con largo** | Un orden de lectura es una línea con color y patrón propios, que pasa por las figuras; no una lista | Las rutas de lectura: en la primera versión «no se entiende que hay rutas»; con pasillos de 90 px, punta de sentido y patrones cortos, «se siguen de ciudad en ciudad» | mapa |
| 8 | **Las secuencias como mobiliario** | Los elementos en serie del caso práctico son objetos del camino, en hileras | Incrementos = mojones, escenarios = señales, pruebas de concepto = peajes, integraciones = puentes; en la obra, sellos de inspección | mapa, obra |
| 9 | **La pregunta como peldaño** | Cada nivel o cada nodo lleva su pregunta, literal de la fuente; su respuesta abre la siguiente | Carteles verdes con la pregunta de cada guía; el jurado cambió los textos del diseñador por los literales | las tres |
| 10 | **Tres carriles: pregunta, pieza, ejemplo** | A la izquierda la pregunta, en el centro la estación, a la derecha el caso de ese nivel | El descenso, con el ejemplo al costado como en la referencia de quien pidió | descenso |
| 11 | **El ciclo por el borde** | La realimentación sube por el margen, en trazo fino, para no competir con el eje | Los incrementos como peldaños del ciclo, a un costado | descenso |
| 12 | **La altura como abstracción; el corte para lo apilado** | Arriba lo que se dice en palabras del negocio, abajo lo que lo sostiene; lo apilado va en corte | El stack como corte de calzada, de la carpeta a la subrasante; en el descenso, como lecho en estratos | mapa, descenso |
| 13 | **Lo transversal, con un signo en cada lugar que lo usa** | Lo que atraviesa todo no es un nodo más: deja una marca en cada lugar | Insignia «lo usa» del parador en cada ciudad; en la obra, el andamio con un nivel por piso | mapa, obra |
| 14 | **Lo que no es pieza va como señalización o como la forma misma** | El método, el marco o la regla de lectura no son nodos | El método de preguntas como el cartel y la rotonda; en la obra, como la forma de la obra | las tres |
| 15 | **Lo viejo en gris, hacia lo nuevo** | Lo que se compara y se deja atrás va en gris, con una flecha a lo que lo reemplaza | El plano viejo de la arquitectura de partida, «→ Clean» | obra |
| 16 | **La obra para lo que no está terminado** | Lo que está en preparación lleva contorno a trazos y franjas de obra; las etapas, sin avance | La guía por definir, a trazos; siete etapas como plan de obra sin avance | mapa, obra |
| 17 | **Lo que no se sabe no se traza; lo ausente se declara** | Un vínculo o un recorrido que la fuente no da va sólo en la leyenda o declarado | Una ruta sin recorrido en el inventario quedó en la leyenda; un ajuste ausente, declarado | las tres |
| 18 | **La viñeta del pedido** | Lo que quien pidió nombró expresamente se agranda en una viñeta propia | La consola que quien pidió nombró, con sus seis piezas rotuladas | descenso |
| 19 | **El aviso honesto** | El malentendido previsible de la metáfora se escribe en la lámina | «Esto no es el orden de lectura» en el descenso, que ordena por dependencia | descenso |
| 20 | **El objeto lleva su nombre real** | La metáfora nunca reemplaza el término técnico | El contenedor rotulado con el nombre de la herramienta | obra |
| 21 | **El dibujo arriba, las fichas abajo** | Lo que no tiene cuerpo (cifras, siglas, listas) va a un tablero de fichas | Filas 1 a 7 de dibujo y 8 a 10 de fichas | obra |
| 22 | **La procedencia marcada** | Cada texto que no es literal lleva su marca, y lo que excede el inventario se deja al jurado | Marcas «adaptada» y «fuera del inventario»; preguntas literales en cursiva | obra, descenso |
| 23 | **Un segundo canal además del color** | Cada par que se confunde en gris lleva patrón, forma o rótulo | Carril rayado y carril punteado; guías en círculo y complementos en cuadrado | las tres |
| 24 | **«Estoy acá»** | Un cartel de entrada con la pregunta de quien llega, y una ruta que sale de él | El cartel verde «Estoy acá → ¿qué aplico?», en la columna izquierda, como entrada del mapa conceptual | mapa |
| 25 | **El hilo del ejemplo común** | Un mismo ejemplo que cruza varias piezas se dibuja como un trazo propio que las une | El trazo doble fino «mismo ejemplo», de la guía de agentes a la de la capa de IA y a la consola acoplada | mapa |
| 26 | **Las marcas de foco** | Los focos del pedido son insignias en el título que se repiten en la figura de cada uno | Las marcas A, B y C del título, repetidas en la capital y en los dos carriles | mapa |

Un concepto **no tiene que usar todos**: usa los que su metáfora vuelve naturales. Los recursos 2, 9, 17, 20, 22
y 23 son de todo concepto, porque protegen la fidelidad y la lectura (§6).

## 2. Estructura: la mesa ante un pedido

### 2.1 Los roles

| Rol | Cuántos | Qué hace | Qué produce |
| --- | --- | --- | --- |
| **Presidencia** | uno | Lee el pedido, arma el inventario con quien pide, elige los tres ángulos, escribe la carta y despacha. No diseña ni vota | El contrato del pedido (§5.1) y la carta (§5.2) |
| **Diseñador de concepto** | tres, a ciegas entre sí | Uno por ángulo: encuentra la metáfora, la tabla de correspondencias, la composición y el lenguaje gráfico | Un concepto (§5.3) |
| **Jurado** | uno | Puntúa los tres conceptos, elige uno, injerta lo mejor de los otros y escribe la especificación | Veredicto y especificación (§5.4) |
| **Compositor** | uno | Lleva la especificación a una definición de datos, un generador, un verificador y los PNG; mira y corrige | La lámina, su definición, su verificador y un `LEEME` con apartamientos |
| **Revisor** | uno, que no compuso | Mira la lámina, corre el verificador y busca lo que falta, lo ilegible, lo privado y lo que afirma de más | Hasta 15 hallazgos con nivel, evidencia y dirección (§2.7) |
| **Quien aplica** | uno, que no revisó | Verifica cada hallazgo, aplica o rechaza con motivo, regenera y verifica | La versión siguiente y su control de cambios (§2.8) |

### 2.2 El ciclo, paso por paso

| # | Paso | Quién | Entrada | Salida |
| --- | --- | --- | --- | --- |
| 0 | **Relevar y armar el inventario** | Presidencia | El pedido y la fuente | El inventario: todo lo que la lámina representa, con sus nombres literales, sus cuentas y los tipos de pieza. La presidencia entrega el inventario armado, no la fuente: tablas con el elemento, su tipo, su nombre literal y su cuenta, en secciones numeradas que cada concepto cita para declarar que no deja nada afuera. Lo que ya existe (láminas previas, generadores, su `LEEME`) se lee, como en el paso 0 de `Diseno-Por-Criterios` §2 |
| 1 | **Elegir los tres ángulos** | Presidencia | El inventario y quien lee | Tres ángulos distintos (§2.3) |
| 2 | **Despachar a ciegas** | Presidencia | La carta | Tres conceptos, escritos sin leer los otros |
| 3 | **Juzgar e injertar** | Jurado | Los tres conceptos | La tabla de puntajes, la elección y los injertos (§2.4) |
| 4 | **Especificar** | Jurado | La elección y los injertos | La especificación para el compositor (§2.5) |
| 5 | **Componer** | Compositor | La especificación | Definición, generador, verificador, PNG y `LEEME` (§2.6) |
| 6 | **Revisar** | Revisor | La lámina y su verificador | Los hallazgos (§2.7) |
| 7 | **Aplicar** | Quien aplica | Los hallazgos | La versión siguiente (§2.8) |
| 8 | **Extender** (cuando aparece un tipo nuevo) | Presidencia y compositor | La lámina aprobada y la pieza nueva | La versión que la absorbe sin mover lo aprobado (§3.3) |

Las dudas que aparecen se tratan como en `Diseno-Por-Criterios` §2, paso 1: un hecho (una medida, un nombre, una
cuenta) se busca en la fuente o se mide, y no se le pregunta a quien pide. A quien pide se le consulta un valor
(qué prefiere, qué acepta perder), con propuesta.

### 2.3 Cómo se eligen los tres ángulos

Los ángulos salen de tres preguntas, y cada uno da otro eje de lectura:

1. **El mundo de quien lee:** de qué trabaja. Da una red horizontal en el idioma de su oficio. En el caso, «el
   mapa de rutas».
2. **La obra o el proceso:** qué construye el conjunto, quién lo construye y sobre qué terreno. Da un corte. En el
   caso, «la obra».
3. **La referencia de quien pide:** la imagen o el documento que trajo. Si no trajo ninguno, la forma propia del
   contenido (por ejemplo, su método de preguntas). Da un descenso o una secuencia. En el caso, «el descenso».

**Prueba de que son distintos:** cada ángulo tiene que dar otro eje de lectura y otra figura por tipo de pieza, y
poder ganar en un criterio distinto. En el caso, el mapa ganó en valor artístico, el descenso en fidelidad al
método y la obra aportó la literalidad de las preguntas. Si dos ángulos le dan la misma figura a la guía (o al
tipo principal), se cambia uno antes de despachar.

**A ciegas.** Cada diseñador lee el inventario, la referencia y la carta, y no lee los otros conceptos. El ángulo
es un punto de partida, no una jaula: un diseñador puede llevar su ángulo adonde lo pida el contenido, y lo dice.

### 2.4 El jurado y sus criterios

Los criterios se fijan en la carta, **antes** de ver los conceptos. Cada uno se puntúa del 1 al 5, con una razón
de tres palabras por celda:

- **5:** se cumple sin reservas y se puede probar en el PNG o en el verificador;
- **4:** una falla local que se corrige sin mover nada;
- **3:** falla en una zona entera;
- **2:** falla en lo principal del criterio;
- **1:** no lo intenta.

Cada criterio trae la pregunta de qué concepto malo lo pasaría; por eso ninguno decide solo.

| # | Criterio | Qué mide | Ejemplo del caso | Qué concepto malo lo pasa, y con qué se cruza |
| --- | --- | --- | --- | --- |
| 1 | **Cobertura del inventario** | Que cada elemento esté, con su nombre literal y su cifra | La revisión lo marcó como P2, no como puntaje: el título decía 76 unidades y las guías sumaban 65; corregido, la cuenta cierra en 65 + 6 + 5 = 76 | Una lámina atiborrada: se cruza con el 2 |
| 2 | **Se entiende en 30 segundos** | Qué se lee primero, segundo y tercero, frente a la jerarquía declarada | 3 para un concepto de 13 zonas; 2 cuando no se entendía que había rutas | Un póster casi vacío: se cruza con el 1 |
| 3 | **Legible impresa y en pantalla** | Tamaño mínimo, contraste, lectura en gris, nada tapado | 3 para un boceto con letra de 9 pt; 2 para un trazo que no se veía | Un verificador en verde con trazos tapados: se juzga en el PNG |
| 4 | **Fiel al método de la referencia** | La forma propia del contenido (en el caso, pregunta → artefacto → pregunta siguiente, con su ciclo) | 5 para el descenso, «es su forma»; 3 para un descenso chico | Una columna de signos de pregunta decorativos: se exige la fuente de cada pregunta |
| 5 | **Valor artístico y representativo** | Si la metáfora habla el idioma del lector y si cada figura significa algo | 5 para el mapa, por el idioma vial; 3 para lo que queda en diagrama | Una ilustración linda que afirma de más: se cruza con «afirma algo que no está» (§2.7) |
| 6 | **Se genera como SVG desde código** | Que cada figura salga de rectángulos, círculos y trazados, y que el verificador vea lo que se dibuja | 3 para un concepto con grúas y camioneta | Un SVG editado a mano: está prohibido (§3.6) |
| 7 | **Nada privado** | Ausencia de infraestructura, servicios y productos propios de quien pide | Un solo nombre propio basta para frenar la publicación | Un buscador sin lista de términos: se prueba con la lista vacía y tiene que dar rojo |
| 8 | **Extensibilidad** | Si la metáfora tiene figura para un tipo nuevo sin cambiar el sentido de las que existen, y si el lienzo tiene una reserva para ponerla sin mover lo aprobado. Se puntúa con el menor de los dos | Metáfora: 5, la «ciudad satélite» no chocaba con «barrio». Lienzo: 2, no quedaba lugar libre para una ciudad | Un concepto que promete «se agrega donde sea»: se exige nombrar la figura y el rectángulo de reserva |

**Extensibilidad de la lista.** La lista se puede ampliar en la carta cuando el pedido lo justifica, con la misma
forma: qué mide, ejemplo de 5 y de 2, y qué concepto malo lo pasa. El criterio 8 nació así, de un defecto visto
después: la lámina aprobada no tenía dónde poner una guía nueva. El 4 cambia con la referencia: si quien pide no
trajo una, mide la fidelidad a la forma propia del contenido.

**Elegir e injertar:**

1. Puntuar todos los conceptos en todos los criterios.
2. Elegir el que gana en los criterios que **no se injertan**, los que dependen de la metáfora: el 5, el 2 y el 8.
   En el caso, sobre los siete criterios de entonces, el mapa sumó 30, el descenso 29 y la obra 27, y se eligió
   el mapa «por lectura rápida y valor artístico».
3. Por cada criterio flojo del elegido, tomar del concepto que más puntaje sacó en ese criterio una pieza que
   entre como zona o como regla. En el caso: el descenso entró como zona propia; las preguntas literales, el
   patrón además del color y las etapas sin avance vinieron de la obra; el contraste medido, del descenso.
4. Decidir lo que los conceptos dejaron abierto, con su fuente.
5. Rechazar por escrito lo que contradice la metáfora o el inventario.
6. Volver a mirar cada injerto contra el inventario: el jurado también se equivoca. En el caso, un pie de figura
   que puso el jurado le atribuía a una guía escenarios que el inventario no le daba, y la revisión lo marcó.

### 2.5 La especificación

Tiene que fijar lo necesario para que el compositor no invente:

- **lienzo:** píxeles, margen, fondo, ppp, ancho del PNG de pantalla y del de impresión;
- **escala tipográfica,** con un mínimo absoluto, y qué se puede ajustar (por ejemplo, ±10 % en los rectángulos) y
  qué no (nunca bajo el mínimo ni en otro orden de zonas);
- **paleta** por tipo de pieza, con un segundo canal además del color;
- **zonas y subzonas** con su rectángulo, los pasillos para las líneas y la jerarquía;
- **cada elemento:** texto exacto, de dónde sale, zona, forma y color, en una tabla;
- **conexiones:** extremos, estilo y puertos, y la regla de que ningún texto cruza una línea;
- **leyenda, siglas y rótulo,** con fecha y estado;
- **controles** para el verificador, además de los de la carta;
- **una reserva declarada** para crecer: un rectángulo nombrado en la zona que más puede crecer (§3.3);
- **el texto completo** de cada caja, para que el alto natural se mida antes de fijarlas. En el caso, los
  rectángulos de la especificación quedaron cortos entre un 17 % y un 27 % de alto con la letra mínima.

Los anchos de carácter que la especificación no midió van marcados como sin medir, y los mide el compositor.
La zona mayor llega con sus subzonas, cada una con su rectángulo y sus pasillos, y la tabla de elementos la
escribe el jurado entera: al compositor sólo se le delegan las medidas, los anchos de carácter y el alto natural.

### 2.6 La composición

La especificación es una **hipótesis de medidas**. El compositor la mide con el maquetado, y cada apartamiento va
a una tabla con lo especificado, lo que se hizo y el motivo. En el caso: las columnas pedían más alto, y se
comprimieron otras zonas sin cambiar el orden; un rombo de 70 px no contenía su rótulo; los factores de ancho sin
medir hacían perder un 15 % de ancho útil, y se midieron los glifos.

Antes de entregar, el compositor mira el PNG entero y en recortes, y hace la prueba de 30 segundos: escribe qué
entiende primero, segundo y tercero. El verde del verificador no reemplaza esa mirada.

### 2.7 La revisión

El revisor no compuso la lámina. Mira:

- el verificador, sabiendo que su verde no alcanza;
- los 30 segundos, describiendo qué entiende primero;
- la conformidad con el inventario, sección por sección;
- lo privado;
- lo ilegible, en recortes;
- lo que afirma algo que no está en el inventario.

Cada hallazgo lleva nivel, evidencia (un recorte o la línea de la definición) y una dirección con opciones:

| Nivel | Qué es | Ejemplo del caso |
| --- | --- | --- |
| **P0** | Frena la publicación: algo privado, una afirmación falsa en el centro de la lámina, un render que no sale | No hubo |
| **P1** | Rompe un criterio principal | Las rutas no se seguían |
| **P2** | Defecto visible, faltante o afirmación fuera del inventario | Insignias que pisaban títulos; unidades faltantes en la cuenta |
| **P3** | Texto, parámetro o herramienta | Un verificador en verde y ciego a tres defectos |

El orden que recibe quien aplica empieza por lo que decide los 30 segundos.

### 2.8 La aplicación

Quien aplica no revisó. Por cada hallazgo:

- lo verifica, y lo aplica o lo rechaza con motivo; si una opción de la dirección también afirma de más, elige
  otra y lo dice;
- corrige en la definición, y en el generador si hace falta; nunca en el SVG;
- suma al verificador un control por cada defecto que el anterior no vio, y lo ve en **rojo contra la versión
  anterior** antes de verlo en verde;
- regenera, renderiza y verifica;
- guarda entera la versión aprobada anterior antes de cambiarla, y suma una fila al control de cambios del `LEEME`.

En el caso se aplicaron los 14 hallazgos: dos se ampliaron (uno porque el control nuevo encontró el defecto en
otra guía) y uno se aplicó con apartamiento medido.

## 3. Contrato de uso

### 3.1 Cómo se encuentra la metáfora rectora

1. **Dos memorias.** La de quien lee (su oficio, los objetos que ve todos los días) y la de quien pide (la
   referencia que trajo). Una pieza traída por quien pide es candidata obligada, como rectora o como zona.
2. **El lector, no el tema.** Una figura que es la del contenido mismo (una base de conocimientos como
   biblioteca) no sale del oficio de quien lee. Se nombra un objeto de su trabajo que no esté en el nombre del
   conjunto. Si leen una persona y un agente, se busca el cruce o se dice cuál manda.
3. **¿Proceso o territorio?** Una metáfora de proceso tiene orden y sentido; una de territorio, lugares y
   caminos. Si el pedido es «una idea global» de un conjunto sin orden único, conviene una rectora de territorio,
   con el proceso adentro como la zona del «cómo». En el caso, el descenso ordenaba por dependencia y no por
   lectura, y necesitaba un aviso; entró como zona dentro del mapa.
4. **Prueba de estructura.** Se cuentan los tipos de pieza. Gana la metáfora cuyo mundo tiene una figura distinta
   para cada tipo y cuyas relaciones (cerca, en el camino, más grande, encima) son verdad en el inventario.
5. **Las reglas del mundo de la figura, con fuente.** Elegida la metáfora, se buscan las convenciones de su
   oficio y se citan como pide `Diseno-Por-Criterios` §2, paso 1. En el caso: planos de transporte octilineales
   y ningún nombre sobre una línea (§9). Una convención es estilo, no garantía de lectura.
6. **Las siluetas mayores.** Los focos del conjunto tienen que ser las siluetas mayores de la figura. En la obra,
   el edificio era la guía troncal y las dos grúas, las dos guías de método.
7. **Prueba de malentendido.** Qué entiende mal alguien en 30 segundos. Un aviso «esto no es…» es un costo.
8. **Descartes:**
   - la decorativa: una figura para todo, sin relaciones entre ellas;
   - la que pide más leyenda que dibujo, o rotular cada figura para entenderla;
   - la que obliga a afirmar vínculos que el inventario no da;
   - la que no tiene un lugar natural para el caso práctico;
   - la que sugiere una competencia que el contenido no tiene (en la obra, las dos grúas van de igual altura).
9. **La compuerta no es «está todo», sino «cada relación dibujada se puede citar del inventario».** Una metáfora
   mala que pone cada rótulo en una caja con un ícono temático pasa la cobertura y no pasa ésta.

### 3.2 La tabla de correspondencias

Cada concepto trae su tabla: tipo de pieza → figura, **una sola figura por tipo** y ningún tipo sin figura (aunque
sea la ficha). La tabla incluye también los recorridos, los lugares de quien lee, los recibos y los modos: lo que
la ubicación del inventario pone sin que esté en la tabla es un tipo sin figura. El jurado pasa sus injertos por
la tabla, y un injerto que reusa una figura para otro tipo se cambia. Debajo, «lo que no entraba» y qué se hizo
con cada cosa. La del caso, en los tres mundos (la primera columna de figuras es la de la metáfora elegida):

| Tipo de pieza | Mapa de rutas (elegida) | La obra | El descenso |
| --- | --- | --- | --- |
| Guía | Ciudad con barrios (los temas) | Piso, ala o máquina, según su papel | Estación numerada sobre el eje |
| Guía troncal | Capital, la más grande | El edificio en corte | El eje, en tres filas |
| Complemento transversal | Parador con caminos de servicio e insignia «lo usa» en cada ciudad | Obrador o topógrafo | Cuadrado en el nivel donde se necesita |
| Ruta de lectura | Línea de color con patrón | Directorio del ascensor | Panel de cadenas numeradas al pie |
| Método | Señalización y rotonda | La forma de la obra y su cartel | La forma misma |
| Dos guías que se comparan | Dos carriles que se reúnen | Dos grúas de igual altura | Dos ramales que llegan a una balanza |
| Escenario · incremento · prueba de concepto · integración | Señal · mojón · peaje · puente | Mojón · regla de avance · sello de inspección · placa | Cartel con poste · peldaño del ciclo · rombo · balanza |
| Material práctico | Obrador | Acopio | — |
| Stack | Corte de calzada | Materiales | Estratos del lecho |
| Etapas | Plan de obra, sin avance | Plan de obra | Escalones al pie |
| Pieza en preparación | Franjas de obra | «Por definir» | Borde a trazos |
| Ajuste de una versión | Etiqueta con rombo | (sin signo común: defecto, §3.3) | Etiqueta con borde a trazos |
| Especialización (apareció después) | **Ciudad satélite** | Grúa auxiliar al pie de la otra (propuesta, sin dibujar) | Apartadero junto a su estación (propuesta, sin dibujar) |

**Lo que no entra no se fuerza:** va a la leyenda, va declarado o se deja al jurado. En el caso: una ruta sin
recorrido en el inventario quedó en la leyenda; una guía que no estaba en ninguna ruta se unió con un «camino
vecinal» declarado, y el jurado lo rechazó; los escenarios repartidos por nivel en el descenso se rechazaron porque
el inventario no los asignaba a niveles. **La posición afirma:** si la fuente no dice que algo pertenece a un
lugar, va en una franja propia, no repartido. Un vínculo inventado para que la figura cierre es la falla que la
revisión más castiga.

### 3.3 La regla de extensión

Una lámina aprobada recibe tipos nuevos de pieza sin rehacerse. Para eso:

1. **La tabla prevé tipos, no sólo piezas.** Además de los del inventario, el concepto pregunta qué tipos pueden
   aparecer (una pieza que especializa a otra, un transversal nuevo, un recorrido más, algo a medio hacer) y les
   da figura de antemano, aunque no se dibujen.
2. **Parentesco, no agregado.** Un tipo nuevo es una variante de una figura que ya existe, del mismo mundo, y no
   cambia el sentido de las demás.
3. **Una escala escrita.** Junto a la tabla va la gramática de la metáfora; en el caso, barrio < ciudad satélite
   < ciudad < capital; un transversal nuevo es un parador o una insignia; un recorrido nuevo, una línea con su
   placa; lo que llega a medias, una obra.
4. **La forma mínima de cada figura,** declarada y medida en el concepto: la que entra con nombre, cifra e
   insignia, y delega el detalle a su propia lámina.
5. **Una reserva en el lienzo:** un rectángulo nombrado en la especificación, al borde de la zona que más puede
   crecer, más un renglón libre en la leyenda y al menos un bloque reubicable que no sea de la metáfora. Las voces
   del caso propusieron entre un 8 % y un 15 % del alto o del área; esa cifra no está medida en ningún pedido y la
   fija el compositor con su maquetado.
6. **Medir antes de prometer.** El agregado se mide con el maquetado; si no entra, se informa un bloqueo con
   opciones medidas, no se rehace en silencio. Lo aprobado no se mueve; el tipo nuevo entra con su control en el
   verificador y su signo en la leyenda; la versión aprobada se guarda antes.

**El caso: la ciudad satélite.** Después de aprobada la lámina apareció una octava guía que especializa a otra:
tiene su cuerpo completo y profundiza la temática de la quinta. La metáfora la absorbió con una figura de su
mundo, la **ciudad satélite**, «una ciudad con su cuerpo propio que vive de otra», que no chocaba con «barrio»
(los temas). El lienzo no: no se había dejado reserva; sobraban unos 126 px repartidos y la ciudad mínima medía
687. Se midió qué entraba sin mover las siete ciudades: un bloque de integración que no era de la red subió arriba
del obrador y liberó 258 px; la satélite entró en su forma mínima, de un renglón y 122 px de alto (con cartel y
temas pedía de 604 a 659), a 36 px de la quinta y con un camino corto; la leyenda sumó el signo, y un control del
verificador protege que las siete no se muevan. En 30 segundos se lee como una franja chica colgada de la quinta.
El cartel y los temas de la octava los muestra su propia lámina.

### 3.4 El estilo estético

- **Paleta chica, nombrada por significado** en la definición: una familia de color por tipo de pieza, no por
  adorno. En el caso: fondo `#FAF7F0`, tinta `#1F2328`, secundario `#3B4150`, ciudad `#EDEBE6` con borde
  `#3A3A3A`, cartel de pregunta `#2D6A4F` con texto blanco, etiqueta de versión `#FFF4C7` con borde `#C99700`,
  parador `#1D3F6E`; cuatro colores de ruta (`#B03A2E`, `#E3A33B`, `#4A8FD6`, `#6A3D9A`) y cuatro grises para las
  capas del corte.
- **Legible en gris.** Cada par de colores que distingue algo se separa en gris **medido sobre el PNG**, o lleva un
  segundo canal (patrón, forma, rótulo). En el caso, dos rutas daban casi el mismo gris; una diferencia de 19
  niveles no alcanzó y una de 51 sí. El color nunca es el único canal.
- **Tipografía:** una sola familia libre con su variante condensada para el detalle denso y una monoespaciada sólo
  para nombres de código. En el caso, DejaVu Sans, Condensed y Mono.
- **Escala y mínimo:** niveles de tamaño con nombre (en el caso, T0 = 200 px a T5 = 46 px en un A2 a 300 ppp). El
  último es el **mínimo absoluto** del formato (46 px son 11 pt a 300 ppp), y el verificador lo controla. Un boceto
  con 9 pt resultó optimista. El mínimo se vuelve a calcular en cada formato.
- **Contraste:** texto contra su fondo de al menos 4,5:1, y las líneas y figuras que hacen falta para entender, de
  al menos 3:1 contra lo adyacente (WCAG, §9). En el caso, el verificador calcula la razón de cada texto con la
  fórmula de W3C; blanco sobre el cartel de pregunta da 6,39 y una ruta clara, 3,17 contra el fondo.
- **Aire medido y repartido.** Quien pidió el caso pidió más espacio entre los bloques «para que no queden tan
  apretados»: se agregó donde había lugar sin mover lo aprobado, y el bloque que lo perdió se declaró.
- **Tono: artística y fiel a la vez.** Tiene que gustar y representar el conjunto de un vistazo sin afirmar nada
  que no esté en la fuente. Ninguna cifra se copia de memoria: se cuenta, y el verificador repite la cuenta. En el
  caso, «unos 170 ejemplos» pasó a «200 ejemplos; 117 con su salida».
- **Una escena del mundo del lector** le da valor artístico a una metáfora abstracta. Al descenso le faltó: su voz
  propone un corte del terreno, con el camino arriba y las capas abajo (sin probar).

### 3.5 Los formatos

| Formato | Cuándo | Medidas del caso |
| --- | --- | --- |
| **Póster** (la lámina del conjunto) | El pedido es «una idea global» o «todo el conjunto», y va a una pared o a una pantalla con zoom. Una red de zonas para leer todo de un vistazo | A2 apaisado, 7016 × 4961 px a 300 ppp, margen 60; PNG de impresión de 7016 y de pantalla de 2400 px de ancho |
| **Pizarra** (la lámina de una pieza) | Hay que recorrer en orden una sola pieza del conjunto (una guía, un proceso), con todos sus capítulos | Vertical y larga; pantalla de 2400 px de ancho e impresión de 3600 |
| **Proyección** | Se habla delante de otros | 1920 × 1080, cuerpo de 40 px o más, poco texto, una idea por hoja |

El formato lo propone el concepto y lo fija el jurado. Antes de componer se comprueba que el tamaño resultante se
pueda renderizar y recortar con las herramientas disponibles: en el caso, una pizarra de 36.726 px de alto pasó el
tope de la herramienta de recorte (32.000) y no se pudo recortar.

### 3.6 El método técnico y lo que se verifica

Definición → generador → verificador → render → mirar → corregir en la definición.

- **Fuente única:** una definición en JSON con lienzo, niveles, paleta, tipos, trazos, zonas, nodos, conexiones y
  cadenas. Los nodos se apilan, van en fila, en grilla o en un rectángulo fijo; las posiciones y las conexiones son
  expresiones sobre los rectángulos de otros nodos, y siguen a las cajas cuando se mueven.
- **Generador:** un guion con la biblioteca estándar que lee la definición y escribe el SVG. Parte los renglones con
  una tabla de anchos por glifo leída de las fuentes, con un margen (en el caso, 3 %). Formas, trazos y texto, con
  íconos hechos de trazados: sin imágenes externas ni recursos de terceros. **El SVG nunca se edita a mano.**
- **Render:** a PNG de impresión y de pantalla, con un tope de tiempo; si lo pasa, se informa «BLOQUEO: render» y
  no se repite.
- **Verificador:** importa la misma maquetación que el generador, para que lo que se dibuja sea lo que se verifica.
  Controles del caso: inventario presente; texto dentro de su caja; superposiciones no queridas; conexiones a
  elementos que existen; contraste; tamaño mínimo; líneas sobre texto; decoraciones registradas; cifras contadas en
  la fuente; puertos de las conexiones; las figuras aprobadas que no se mueven; y lo privado, con la lista de
  términos **fuera del archivo** (porque la lámina va a un lugar público) y una prueba con la lista vacía que tiene
  que dar rojo.
- **Rojo plantado:** el verificador no se da por bueno hasta verlo fallar, con una falla plantada por control, en
  una copia. Cada control nuevo nace de un defecto que el anterior no vio.
- **Versiones:** antes de tocar una versión aprobada se guarda entera; el `LEEME` lleva qué es, sus fuentes, las
  zonas, cómo se genera, la verificación, las decisiones, los apartamientos y el control de cambios.

### 3.7 El ángulo en otros pedidos

Las jugadas iniciales que las voces del caso proponen para pedidos de otra clase (sin probar fuera del caso):

| Pedido | El mundo de quien lee | La obra o el proceso | La referencia o la forma propia |
| --- | --- | --- | --- |
| **Técnico** (el panorama de un servicio o de un subsistema) | Los componentes son nodos y el flujo principal es la línea troncal, en la red del oficio de quien lee | Las capas son pisos y la regla de dependencia es la carga; lo transversal, montante o andamio | Un pedido real que baja por las capas, con una pregunta por escalón y la observación como ciclo por el borde |
| **Un proceso con personas** (la incorporación de alguien nuevo, una revisión) | Los roles son estaciones, los traspasos transbordos, las esperas peajes y lo que se repite una rotonda | Cada rol es un oficio y cada etapa un nivel con su pregunta; las entregas se sellan | Cada escalón es una decisión, con «¿quién decide?» a la izquierda y una persona de ejemplo al costado |
| **Un conjunto de documentos** | Cada tipo de documento es un tipo de ciudad, cada perfil de lector una línea, lo transversal una insignia, el que todos atraviesan la capital | Los rectores son la estructura y los derivados se apoyan; los anexos al legajo, lo viejo en gris | Primero se pregunta si hay un orden de dependencia; si no lo hay, el descenso no es rectora: va como zona |

### 3.8 Lo que no hace

- **No nombra** infraestructura propia, máquinas, servicios ni productos privados de quien pide, ni copia datos
  privados a la lámina, al concepto ni a la especificación.
- **No inventa cifras:** toda cifra sale de una cuenta en la fuente que el verificador repite.
- **No afirma** vínculos, pertenencias ni recorridos que la fuente no da.
- **No redacta** el texto que la fuente ya tiene: preguntas, nombres y cuentas van literales.
- **No usa** imágenes externas ni recursos de terceros, ni edita el SVG a mano.
- **No traslada** las medidas del caso (tamaños, reservas, diferencias de gris) a otro formato sin volver a medirlas.

## 4. Decisiones ya tomadas

| Decisión | Criterio |
| --- | --- |
| Tres conceptos a ciegas, no uno | Una sola ocurrencia no se compara. Los tres ángulos ganaron en criterios distintos, y la lámina final tomó de los tres |
| El jurado elige y además injerta; no para en el primer concepto que cumple | Lo que es zona o regla se puede llevar de un concepto a otro; lo que depende de la metáfora, no. Por eso la pieza no especializa `Diseno-Por-Criterios`, que para en la primera alternativa que cumple: de él toma, como consulta, el relevamiento y la clasificación de dudas |
| La pieza no especializa `Mesa-De-Expertos-A-Pedido` | La mesa de láminas no tiene refutador ni expediente propio, y su cierre es una lámina verificada; se consulta esa convención si el pedido llega por nombre como mesa |
| Los criterios se fijan antes de ver los conceptos, y la lista se puede extender con la misma forma | El criterio 8 se sumó con forma completa después de un defecto que la lista no medía |
| «Póster» es el nombre de la lámina del conjunto | Así la llamó quien pidió el caso, y la distingue de la pizarra de una sola pieza |
| La figura del tipo «especialización» es la ciudad satélite | Existe en el mundo de las ciudades, no cambia el sentido de «barrio» y entra en forma mínima |
| La reserva para crecer va como cifra sin medir | Las voces propusieron cifras distintas y ninguna se midió en otro pedido; la fija el compositor |

## 5. Esqueletos de referencia

### 5.1 El pedido

```text
Tema: <qué conjunto se representa>
Quién lee: <su oficio y qué conoce de memoria>
Formato: <póster | pizarra | proyección | lo propone el concepto>
Inventario: <ruta o lista: piezas, tipos, nombres literales, cuentas>
Referencias de quien pide: <imagen o documento, o «ninguna»>
Restricciones: <publicación (pública o privada), términos privados fuera del archivo, tipografía, herramientas>
Criterios extra del jurado: <con qué mide, ejemplo de 5 y de 2, qué concepto malo lo pasa | ninguno>
```

### 5.2 La carta de la mesa

```text
1. El pedido, literal, y el inventario (lo que la lámina representa; nada del inventario queda afuera sin decirlo)
2. Reglas comunes: artística y fiel; sin cifras inventadas; nada privado; dibujo por código, sin editar el SVG;
   render con tope de tiempo y «BLOQUEO: render»; cada rol escribe sólo sus archivos
3. Los roles (§2.1), con los tres ángulos (§2.3) y «un punto de partida, no una jaula»
4. Los criterios del jurado (§2.4), fijados antes de despachar
5. Qué escribe cada rol y su largo
```

### 5.3 Un concepto

```text
1. La metáfora y por qué representa el conjunto (quién lee; prueba de estructura; malentendido previsible)
2. La composición: formato, grilla de zonas, jerarquía (primero, segundo, tercero) y, entre comillas, la frase de
   lo que se entiende en los primeros segundos (en el caso, «siete guías y caminos para recorrerlas»), reserva
   para crecer
3. La tabla de correspondencias, con los tipos previstos y la forma mínima de cada figura
4. La ubicación de todo el inventario: elemento | zona | cómo se muestra | literal o marcado
5. El lenguaje gráfico: paleta con su gris, letra mínima del formato, íconos con formas simples
6. Las preguntas que aparecen, con su fuente
7. Un boceto en texto
8. Lo que no entraba y qué se hizo; los riesgos de legibilidad
```

### 5.4 El veredicto

```text
| Criterio | Concepto 1 | Concepto 2 | Concepto 3 |
| 1 Cobertura | 5 · <tres palabras> | … | … |
…
Elección: <cuál>, por <criterios que no se injertan>
Injertos: <pieza> de <concepto>, por el criterio <n>, como <zona | regla>
Decisiones abiertas: <qué>, con su fuente
Rechazos: <qué>, porque <contradice la metáfora | el inventario>
Especificación: lienzo · escala y mínimo · paleta · zonas y reserva · elementos · conexiones · leyenda · controles
```

## 6. Criterios de aceptación

Se verifican sobre la carta, los conceptos, el veredicto, el `LEEME`, la revisión y la aplicación de una mesa que
declara este estilo.

- [ ] `[obligatorio]` `[enumerable]` La carta trae el inventario y los criterios del jurado antes del despacho de los conceptos.
- [ ] `[obligatorio]` `[enumerable]` La carta trae el inventario armado, no la fuente: tablas con el elemento, su tipo, su nombre literal y su cuenta, en secciones numeradas.
- [ ] `[obligatorio]` `[enumerable]` Se despachan tres conceptos con ángulos distintos, y ninguno lee los otros antes de entregar.
- [ ] `[obligatorio]` `[interpretativo]` Cada ángulo da otro eje de lectura y otra figura para el tipo principal de pieza.
- [ ] `[obligatorio]` `[enumerable]` Cada concepto, el veredicto con sus injertos y la especificación traen la tabla de correspondencias con una sola figura por tipo de pieza y ningún tipo sin figura.
- [ ] `[obligatorio]` `[enumerable]` Cada concepto ubica todo el inventario o declara lo que deja afuera y por qué.
- [ ] `[obligatorio]` `[interpretativo]` La metáfora rectora sale del mundo de quien lee o de la referencia de quien pide, y el concepto lo dice.
- [ ] `[obligatorio]` `[interpretativo]` Ninguna relación dibujada (cercanía, camino, tamaño, nivel) afirma algo que el inventario no sostiene.
- [ ] `[obligatorio]` `[enumerable]` Las preguntas, los nombres y las cifras de la lámina son literales de la fuente o llevan su marca.
- [ ] `[obligatorio]` `[enumerable]` El veredicto puntúa todos los conceptos en todos los criterios, con una razón por celda.
- [ ] `[obligatorio]` `[enumerable]` La especificación trae la tabla de elementos completa, escrita por el jurado, y sólo le delega al compositor las medidas.
- [ ] `[obligatorio]` `[enumerable]` Cada injerto nombra el concepto de origen y el criterio que cubre, y cada rechazo tiene su motivo.
- [ ] `[obligatorio]` `[enumerable]` La especificación fija un tamaño mínimo absoluto de letra y el verificador lo controla.
- [ ] `[obligatorio]` `[enumerable]` El mínimo de letra se calcula para el formato elegido (pt × ppp / 72), con la cuenta escrita, y no se toma del caso.
- [ ] `[obligatorio]` `[enumerable]` La especificación nombra la figura de al menos un tipo previsto y un rectángulo de reserva.
- [ ] `[obligatorio]` `[enumerable]` El SVG lo escribe un generador a partir de la definición, y nunca se edita a mano.
- [ ] `[obligatorio]` `[enumerable]` Cada control del verificador se vio en rojo con una falla plantada antes de darlo por bueno.
- [ ] `[obligatorio]` `[enumerable]` El control de lo privado lee su lista de términos fuera del archivo y da rojo con la lista vacía.
- [ ] `[obligatorio]` `[enumerable]` Cada texto tiene un contraste de al menos 4,5:1 contra su fondo.
- [ ] `[obligatorio]` `[enumerable]` Cada par de colores que distingue algo se separa en gris medido sobre el PNG o lleva un segundo canal.
- [ ] `[obligatorio]` `[enumerable]` Cada apartamiento de la especificación figura en el `LEEME` con lo especificado, lo hecho y el motivo.
- [ ] `[obligatorio]` `[enumerable]` La revisión la hace quien no compuso, y cada hallazgo lleva nivel, evidencia y dirección.
- [ ] `[obligatorio]` `[enumerable]` Antes de cambiar una versión aprobada, se guarda entera.
- [ ] `[obligatorio]` `[enumerable]` La lámina no nombra infraestructura, servicios ni productos privados de quien pide.
- [ ] `[recomendado]` `[enumerable]` Las líneas y figuras necesarias para entender tienen un contraste de al menos 3:1 contra lo adyacente.
- [ ] `[recomendado]` `[interpretativo]` El compositor y el revisor escriben la prueba de 30 segundos: qué se entiende primero, segundo y tercero.
- [ ] `[recomendado]` `[enumerable]` Cada concepto escribe, entre comillas, la frase de lo que se entiende en los primeros segundos.
- [ ] `[recomendado]` `[enumerable]` Cada concepto cita al menos una convención del oficio de su figura, con su fuente.
- [ ] `[permitido]` `[enumerable]` La carta puede sumar criterios al jurado, cada uno con qué mide, un ejemplo de 5 y de 2 y qué concepto malo lo pasa.

## 7. Anti-patrones

| Anti-patrón | Por qué |
| --- | --- |
| **La metáfora del tema** (íconos del asunto en cajas) | Pasa la cobertura y no dice nada de la estructura; no es el idioma de quien lee |
| **Una figura para dos tipos** | El lector deja de poder distinguirlos sin leyenda |
| **El vínculo que cierra la figura** | Afirma lo que la fuente no dice; es la falla que más castiga la revisión |
| **Repartir por niveles lo que la fuente no asigna** | La posición afirma pertenencia |
| **Las preguntas redactadas por el diseñador** | El texto es de la fuente; el jurado las cambia por las literales |
| **El recorrido como lista o como caja** | Se lee como leyenda; un recorrido tiene que tener largo y pasar por las figuras |
| **Grilla asignada entera** | La primera pieza nueva obliga a mover lo aprobado |
| **El color como único canal** | En gris o impresa, dos rutas se confunden |
| **Confiar en el verde del verificador** | Un verificador ciego dio verde con trazos tapados; se mira el PNG |
| **Trasladar las medidas del caso** | Un mínimo de 46 px vale para un A2 a 300 ppp, no para una proyección |
| **Tragarse el método de quien pide** | Su referencia va con su forma propia en su zona, no diluida en la metáfora |
| **Rehacer en silencio** | Un agregado que no entra se informa con opciones medidas |

## 8. Conformidad

**Esta pieza es consultiva:** se adopta declarando conformidad con su §6, en la versión 1.0. Se aplica a su
`Consumidor`: a quien arma la mesa de una lámina o un póster y a cada rol que esa mesa despacha, sobre lo que cada
uno entrega.

Gobierna el modo de diseñar y verificar la lámina. No gobierna qué se representa (lo fija la fuente que entrega
quien pide), dónde se publica ni con qué permisos: eso es del espacio de trabajo de quien la adopta.

La precedencia entre esta pieza y las reglas de un framework la declara el perfil de ese framework.

## 9. Trazabilidad

| | |
| --- | --- |
| **Índice** | `Index-Knowledge.md`, en la carpeta de conocimientos de la base |
| **Hermanos** | `Diseno-Por-Criterios` (decisiones de diseño por criterios) y `Mesa-De-Expertos-A-Pedido` (mesas pedidas por nombre) |
| **Consumidor** | El de la cabecera: quien arma la mesa de una lámina o un póster, cada rol que despacha y quien redacta su carta |
| **Artefacto de referencia** | Ninguno en la base. El caso de origen tiene definición, generador y verificador en un destino privado |
| **Origen** | `generalizado de un destino privado` · Sale del oficio que escribió la misma mesa que diseñó un póster del conjunto de unas guías de estudio para desarrolladores de un organismo vial: tres diseñadores de concepto a ciegas, un jurado, un compositor, un revisor y quien aplicó, con su obra (los tres conceptos, el veredicto, la composición, la revisión, la aplicación y la extensión con la ciudad satélite). La escribió a pedido de quien pidió el póster, que quiso poder volver a pedir láminas o pósters al mismo diseñador, «con la misma inventiva y recursos creativos». Las cifras son del caso y se citan como ejemplos |

**Fuentes** (lo que la pieza cita fuera de la base; lo demás sale del caso. F = verificada en la fuente, F✗ = no se
pudo verificar):

| Fuente | Qué funda acá | Estado |
| --- | --- | --- |
| W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, criterio de éxito 1.4.3 «Contrast (Minimum)», nivel AA; *Understanding SC 1.4.3* (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): «The visual presentation of text and images of text has a contrast ratio of at least 4.5:1» | El contraste mínimo de texto (§3.4, §6) | F (verificada el 2026-12-12) |
| W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, criterio de éxito 1.4.11 «Non-text Contrast», nivel AA; *Understanding SC 1.4.11* (https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html): «have a contrast ratio of at least 3:1 against adjacent color(s)», para «Parts of graphics required to understand the content» | El contraste de líneas y figuras (§3.4, §6) | F (verificada el 2026-12-12) |
| Birman, I. (2017-07-10), «Things To Keep In Mind When Designing A Transportation Map», *Smashing Magazine* (https://www.smashingmagazine.com/2017/07/transportation-map-design/): «All line segments were put to the angles of 45 or 90 degrees» y «There is not a single place on London’s giant map where a station name intersects a line» | Las convenciones del ejemplo de §3.1, ítem 5: trazado octilineal y ningún nombre sobre una línea, como estilo | F (verificada el 2026-12-12) |

**Dependencias:**

| Alias | Secciones | Uso |
| --- | --- | --- |
| `Diseno-Por-Criterios` | §2 | consulta |
| `Mesa-De-Expertos-A-Pedido` | §2.1 y §3.1 | consulta |

## 10. Control de cambios

| Versión | Fecha | Cambios |
| --- | --- | --- |
| 1.0 | 2026-12-12 | Emisión inicial: el diseñador (rasgos y 26 recursos con nombre), la mesa (roles, ángulos, jurado con ocho criterios extensibles, especificación, composición, revisión y aplicación), la metáfora y su tabla, la regla de extensión con la ciudad satélite, el estilo, los formatos con el póster y el método por código con su verificador. El ensayo con una mesa nueva sumó, antes de publicar, los recursos 24 a 26, el lector y no el tema, las reglas del mundo de la figura con fuente, el inventario armado, la frase de los primeros segundos, la tabla de elementos del jurado y sus deberes en §6. |
