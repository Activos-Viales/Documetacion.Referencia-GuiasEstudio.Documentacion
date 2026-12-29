<a id="u-n5-6"></a>
## U-N5.6 Del criterio al caso; terminado

Marca PPS: esencial (T-N5.6.2, complementario)<!-- etapa 6: ART:L913, L932-L935 -->

**De qué va.** Las historias del caso llegan con sus criterios de aceptación escritos: el alta de un tramo (HC-2) trae seis y el alta de un bacheo (HC-5), cuatro ([Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->). Las pruebas de la guía 1 que ejercitan esas dos altas pasan todas. ¿Alcanza con eso para decir que las dos historias están hechas? Este capítulo responde que no, y lo muestra con una corrida: pone cada criterio al lado de las pruebas que lo verifican, encuentra cuatro criterios que esas pruebas miraban sólo a medias, escribe los casos que faltaban, arma el informe de aceptación desde los resultados y recorre los seis puntos de la definición de terminado del Plan de Trabajo de la PPS. Al final, las dos historias quedan aceptadas y todavía no terminadas, y el capítulo dice por qué.

**Para quién.** El practicante que tiene que cerrar el compromiso, de cualquiera de los tres perfiles del Plan (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->). El Plan reparte las pruebas entre «los tres, cada uno sobre su porción», con el perfil B «como referente de pruebas»<!-- etapa 6: FPT:L765 -->. Sirve en dos escenarios del marco ([Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->): E2, el alta de un bacheo sobre un tramo que ya existe, y E7, el paso del problema a las tareas del equipo, que pregunta «con qué criterio de terminado» se construye. De los contextos del marco ([§3](#mr-contextos)<!-- etapa 6 -->), lo cambia sobre todo C1, el método: con el tradicional los criterios salen de la historia, y con SDD, de la especificación. C3, el alcance (el compromiso frente a los Bloques), y C4, la superficie del tramo, aparecen en filas puntuales de las tablas. Le sirve también a quien lee la guía 3, cuyo capítulo de pruebas aplica este capítulo sin repetirlo.

**Qué deja.** La matriz criterio → caso de una historia, con lo que cada prueba cubre del criterio y lo que le falta; los casos que faltaban, vistos en rojo; la lista de terminado con su evidencia, punto por punto; y el informe de aceptación generado desde una corrida, con cada prueba vinculada a su historia. Se comprueba con la matriz criterio → caso del alta del bacheo, demostrada ante un compañero, y con la parte de aceptación del «informe de pruebas de aceptación y de usabilidad» que pide el Plan<!-- etapa 6: N5 §4, U-N5.6, «Evaluación»; FPT:L764 -->. Ejercita el punto 1 de la definición de terminado y la aceptación del compromiso.

**Qué hay que saber antes.**
- [U-N5.1](#u-n5-1) (esta guía, «Qué es una prueba y sus tipos»): la pregunta de una prueba y su nivel. Aquí cada prueba declara su nivel.
- Para leer el código de la parte 4 de [T-N5.6.1](#t-n5-6-1): [T-N5.3.1](#t-n5-3-1) (esta guía), donde se presenta entero `ApiConBase.cs`, la clase de la que heredan las pruebas de la API.
- Las historias HC-2, HC-5 y HC-8 se dan hechas en `Caso-De-Estudio.md` ([§3.2](#cde-historias)<!-- etapa 6 -->); se aprende a escribirlas, con sus criterios «dado, cuando, entonces», en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 --> ([T-N7.3.4](#t-n7-3-4)<!-- etapa 6 -->).
- El código que se prueba es EJ-N4.11, el alta de un bacheo de la guía 1, que se presenta en [T-N4.3.1](#t-n4-3-1)<!-- etapa 6 -->. No hace falta haberlo escrito: alcanza con saber que trae la API del alta del tramo y la del bacheo, con sus pruebas.

**Temas.** [T-N5.6.1 Criterio y caso](#t-n5-6-1) · [T-N5.6.2 Del requerimiento al caso](#t-n5-6-2) · [T-N5.6.3 Definición de terminado](#t-n5-6-3) · [T-N5.6.4 Aceptación del compromiso](#t-n5-6-4)

<a id="t-n5-6-1"></a>
### T-N5.6.1 Criterio y caso

Marca PPS: esencial · Escenarios: E2, E7 · Ejemplos: EJ-N5.6 (E: *Test Cases* y *Test Plan* de Lab-Documentos, en `82b2fe1`) · EJ-N5.9 (AC, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A poner cada criterio de aceptación de una historia al lado de las pruebas que lo verifican, y a distinguir la prueba que demuestra todo el criterio de la que demuestra sólo una parte.

**Qué se necesita.** Las historias HC-2 y HC-5 del caso de estudio, y una suite que ya pasa: la de EJ-N4.11, de la guía 1.

Una suite en verde dice que ninguna de sus pruebas falló. No dice qué criterios de qué historias quedaron demostrados: para eso hace falta una tabla que vaya de cada criterio a las pruebas que lo verifican, y que diga si cada una mira todo lo que el criterio promete. Esa tabla es la matriz criterio → caso. En el ejemplo de esta sección, las 97 pruebas que la guía 1 ya tenía para el alta del tramo y la del bacheo están en verde, y aun así cuatro de los diez criterios quedan cubiertos a medias: sus pruebas miraban el código de respuesta y no el resto del «entonces». La matriz es el artefacto de esta sección; con ella, [T-N5.6.3](#t-n5-6-3) decide el punto 1 de la definición de terminado y [T-N5.6.4](#t-n5-6-4) arma el informe de aceptación.

#### 2. Definición

**Pregunta: la de [T-N5.6.3](#t-n5-6-3) y la de [T-N5.6.4](#t-n5-6-4).** Este tema no tiene pregunta propia: da la herramienta con que se responden las dos que siguen, «¿cuándo puedo decir que una historia está hecha?» y «¿cómo muestro, al cerrar el compromiso, que cada historia cumple lo acordado?».

Dos términos de apoyo. Un **criterio de aceptación** es una condición verificable de una historia, con la forma «dado, cuando, entonces»: dado un estado, cuando alguien hace algo, entonces pasa algo que se puede observar. El glosario del Plan de Trabajo lo define así: «Condición verificable con la forma "dado, cuando, entonces"»<!-- etapa 6: PG:L69 -->. Un **requisito** es lo que el sistema tiene que cumplir; en este caso, cada historia con sus criterios.

**El caso frente al criterio.**

**Respuesta: un caso de prueba es la verificación instrumentada de un criterio: con qué datos, desde qué estado, con qué acción y qué resultado observable decide si pasó.**

Resuelve que el criterio, escrito en el lenguaje del negocio, se pueda comprobar sin discutir. *Test Cases*, la guía de casos de prueba de Lab-Documentos (en adelante `TCS`), lo separa así: «El criterio de aceptación pertenece al requisito y expresa la condición de negocio», y «El caso es la verificación instrumentada de esa condición: con qué sala, en qué horario, con qué usuario, esperando qué código de respuesta. Un criterio de aceptación genera típicamente varios casos» (`TCS` §2, L42). El caso se nombra con el prefijo `TC-` y un número que no cambia. **Qué no es:** el criterio. El criterio pertenece a la historia y no se toca para que una prueba pase; si el caso no lo puede demostrar, se cambia el caso o el código, nunca el criterio. Tampoco es el método de prueba: «El código automatizado es la implementación del caso, y puede haber más de uno para el mismo caso —en niveles distintos—» (`TCS` §2, L44). En [U-N5.1](#u-n5-1) se llamó «prueba» al método marcado con `[Test]` y se dejó «caso» para el `TC-`; aquí se ve por qué se separan: el caso TC-502 tiene cuatro pruebas, en tres niveles, y las cuatro implementan el mismo caso.

**La tabla que va del criterio a sus pruebas.**

**Respuesta: la matriz criterio → caso es una tabla con una fila por prueba que dice qué criterio instrumenta, con qué caso, en qué nivel, y si cubre todo el criterio o sólo una parte.**

Resuelve dos preguntas que, sin ella, sólo se contestan leyendo todo el código. `TCS` lo dice así: «La matriz se lee en dos direcciones y cada una responde una pregunta distinta. De requisito a caso: ¿qué quedó sin cubrir? De caso a requisito: ¿qué se rompe si cambio esta regla, y qué hay que reejecutar?» (`TCS` §4.2, L108). **Qué no es:** la cobertura de código, el porcentaje de líneas que las pruebas recorren. Una línea puede ejecutarse durante una prueba sin que nadie verifique su regla: «La fila sin cobertura es información accionable que ninguna métrica de cobertura de código habría revelado» (`TCS` §4.2, L119). Tampoco es la lista de las pruebas de la suite: una prueba que no instrumenta ningún criterio no entra a la matriz, y un criterio sin prueba sí entra, con su fila vacía.

**La prueba que cubre todo el criterio.**

**Respuesta: un criterio queda demostrado sólo si al menos una prueba verifica todo lo que dice su «entonces» y pasa; las que verifican una parte se anotan con lo que les falta y no alcanzan solas.**

Resuelve el autoengaño de marcar como cubierto lo que se verificó a medias (`TCS` §4.2, L119: «La fila parcial evita el autoengaño de marcar como cubierto lo que se verificó a medias»). El «entonces» de HC-2.5 dice «el sistema lo rechaza sin guardar nada»: una prueba que mira sólo el 400 verifica el rechazo y no mira la base, así que cubre una parte. La plantilla de `TCS` lo advierte en el campo del resultado esperado: «Incluir lo que NO debe pasar: un defecto que produce el efecto y además el error pasaría un caso que solo verifica el código de respuesta» (`TCS` §7, L492-L494). **Qué no es:** «la prueba pasa». Una prueba parcial pasa aunque el sistema guarde el tramo y además responda 400. La columna «cubre», con «todo» o «parte: …», es criterio de esta guía: `TCS` marca «Parcial» por requisito, y aquí se marca por prueba, para que se vea cuál prueba falta. El nivel no decide solo, y también es criterio de esta guía: una unitaria puede cubrir «todo» cuando el «entonces» no nombra nada que vea el cliente, como «el sistema la rechaza» de HC-2.4 y HC-5.3; si nombra un mensaje, un código de respuesta o lo que queda guardado, hace falta la prueba del nivel donde eso se ve ([T-N5.1.4](#t-n5-1-4)).

#### 3. Aplicación por escenario

E1 a E7 son los escenarios del marco y C1 a C5 sus contextos ([Marco de referencia, §2 y §3](#mr-escenarios)<!-- etapa 6 -->).

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La misma matriz, para HC-2, el alta del tramo: seis criterios, de los cuales tres (HC-2.1, HC-2.3 y HC-2.5) estaban cubiertos a medias | C4: la superficie fuera del catálogo es parte del criterio HC-2.5 |
| E2 | La matriz de HC-5, el alta del bacheo: cuatro criterios; HC-5.2, «dice entre qué progresivas tiene que estar», estaba cubierto a medias | Ninguno |
| E3, E5, E6 | No aplica: las historias de la edición desde QGIS son de los Bloques 1 y 2, y las de E5 y E6 son de la extensión opcional; el caso de estudio no las da en esta versión. Los casos de QGIS de los Bloques son de [T-N5.4.2](#t-n5-4-2) | — |
| E4 | La historia HC-9 trae sus criterios; uno de ellos pide que cada escritura se pruebe contra PostgreSQL con PostGIS real. Sus casos llegan con la integración del caso, en el cierre desde cero | — |
| E7 | Los criterios ya son la lista de casos antes de que exista el código: la matriz se puede empezar con la historia. `TCS` lo pide en desarrollo nuevo: los casos «se escriben antes de que exista el código» (§3, L61) | C1, abajo |

En C1 la matriz es la misma y cambia de dónde sale el criterio. Con el método tradicional, el criterio viene de la historia, que se escribe en la guía 3 ([U-N7.3](#u-n7-3)<!-- etapa 6 -->). Con SDD, viene de la especificación, y la matriz criterio → prueba de la spec se arma en la guía 5 ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N5.6 (E).** Demuestra la anatomía de un caso de prueba, la matriz de trazabilidad con sus filas «Sin cobertura» y «Parcial», y la plantilla comentada de un conjunto de casos. Precondiciones: ninguna: son dos documentos. Resultado esperado: no se corre; se lee `TCS` §4.1 (anatomía), §4.2 (matriz) y §7 (plantilla), y *Test Plan* (`TPL`) para el lugar de los casos dentro del plan. Dónde: repositorio público `hdcm-dev/Lab-Documentos`, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Cases.md` y `Test-Plan.md`, en `82b2fe1`. Sus ejemplos son de reservas de salas, no del caso vial: aquí se toma la forma, y el contenido sale de HC-2 y HC-5.

**EJ-N5.9 (AC).** Demuestra que un criterio de aceptación se demuestra con un caso que verifica todo su «entonces», no con una prueba que pasa. Arma la matriz de HC-2 y HC-5 sobre las pruebas que ya tenía EJ-N4.11, encuentra los criterios cubiertos a medias, escribe los cinco casos que faltaban, corre todo contra PostGIS y genera el informe de aceptación; después recorre los seis puntos de terminado. Precondiciones: Docker con Compose (la corrida usó Docker 29.10.1 y Docker Compose 5.8.1); las imágenes `mcr.microsoft.com/dotnet/sdk:10.0.403`, la del `global.json` del repositorio, y `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`); el repositorio de guías clonado entero, porque el ejemplo usa EJ-N4.11 por ruta relativa; y un `.env` con una clave propia para la base. Paquetes, del `Directory.Packages.props` del repositorio: NUnit 4.3.2, NUnit3TestAdapter 5.0.0, Microsoft.NET.Test.Sdk 17.14.0 y Microsoft.AspNetCore.Mvc.Testing 10.0.11. Resultado esperado: el build da 0 avisos y 0 errores; las cuatro suites pasan (52 de Domain, 17 de Application, 28 de la API con base y 5 de aceptación) y el informe dice «HC-2: aceptada (6 de 6 criterios)» y «HC-5: aceptada (4 de 4 criterios)»; tres fallas provocadas dejan una historia o las dos sin aceptar. Dónde: `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09); parte de `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/`, en `aa7a889`, sin cambios.

Esta sección usa los pasos 1 a 4 (los criterios, la matriz y los casos que faltaban) y la falla provocada B. La definición de terminado y la falla C son de [T-N5.6.3](#t-n5-6-3); la corrida, el informe y la falla A, de [T-N5.6.4](#t-n5-6-4). Para reproducir las fallas, primero va la corrida de [T-N5.6.4](#t-n5-6-4): A y B leen sus resultados, y C la repite con una regla rota.

**Paso 1. Los criterios, copiados de la historia.** `criterios.psv`, completo. Es un archivo de texto con una fila por criterio y las columnas separadas por `|` (por eso `.psv`, *pipe-separated values*); las líneas que empiezan con `#` son comentarios. El número del criterio es su lugar en la historia: HC-2.3 es el tercer «dado, cuando, entonces» de HC-2. El texto se copia de `Caso-De-Estudio.md` §3.2 sin cambiar una palabra.

```text
# Los criterios de aceptación de HC-2 y HC-5, tal como los da el caso de estudio (sección 3.2), en su orden.
# El número del criterio es su lugar en la historia: HC-2.3 es el tercer «dado, cuando, entonces» de HC-2.
# El criterio pertenece al requisito: este archivo no se toca para que una prueba pase.
#
# historia | criterio | dado, cuando, entonces
HC-2 | HC-2.1 | Dado que la ruta RN9999 existe y el código RN99990040 no está usado, cuando doy de alta ese tramo, pavimentado, de 20 a 31,5 km, entonces queda registrado y puedo consultarlo.
HC-2 | HC-2.2 | Dado que RN99990040 ya existe, cuando intento darlo de alta otra vez, entonces el sistema lo rechaza y dice que el código ya existe.
HC-2 | HC-2.3 | Dado un código que no respeta el formato, como RX12, cuando intento el alta, entonces el sistema lo rechaza y dice cuál es el formato esperado.
HC-2 | HC-2.4 | Dada una progresiva de destino igual o menor que la de origen, cuando intento el alta, entonces el sistema la rechaza.
HC-2 | HC-2.5 | Dado un pedido al que le falta un dato, o con una superficie que no está en el catálogo, cuando intento el alta, entonces el sistema lo rechaza sin guardar nada.
HC-2 | HC-2.6 | Dado un código cuya ruta no existe, como RN12340010, cuando intento el alta, entonces el sistema lo rechaza como una regla más del alta, igual que el código repetido.
HC-5 | HC-5.1 | Dado el tramo RN99990020, de 0 a 12,5 km, cuando doy de alta un bacheo en el km 3,25 con 1,80 m², entonces queda registrado como detectado y colgado de ese tramo.
HC-5 | HC-5.2 | Dada una progresiva fuera del tramo, como el km 13, cuando intento el alta, entonces el sistema la rechaza y dice entre qué progresivas tiene que estar.
HC-5 | HC-5.3 | Dada un área de cero o negativa, cuando intento el alta, entonces el sistema la rechaza.
HC-5 | HC-5.4 | Dado un tramo que no existe, cuando intento el alta, entonces el sistema la rechaza.
```

Los criterios van en un archivo propio, separados de la matriz, por una razón que muestra la falla provocada B: si un criterio se quedara sin ninguna fila en la matriz y no hubiera otra lista de criterios, nadie notaría que falta.

**Paso 2. La matriz, a mano.** `matriz.psv`, completo. Una fila por prueba automatizada. Para cada criterio, se buscan en las pruebas de EJ-N4.11 las que lo ejercitan, se lee qué afirman y se anota si eso es todo el «entonces» o qué le falta. Las columnas: el criterio; el caso (`TC-`), estable aunque la prueba se reescriba; qué verifica; el nivel; «todo» o «parte: …»; la suite, que es el nombre del archivo de resultados; el método; y, cuando un método corre con varios datos, un trozo de esos datos para elegir uno solo.

```text
# La matriz criterio → caso de HC-2 y HC-5. Cada fila es una prueba automatizada que implementa un caso (TC-).
# Un caso puede tener más de una prueba, en niveles distintos; un criterio puede tener más de un caso.
#
# criterio  el del archivo criterios.psv.
# caso      el identificador estable del caso: no cambia aunque la prueba se reescriba.
# cubre     «todo» si la prueba verifica todo el «entonces» del criterio; «parte: …» dice qué le falta.
#           Un criterio cumple sólo si al menos una prueba que cubre todo pasó y ninguna falló.
# suite     el nombre del .trx que deja correr-aceptacion.sh.
# prueba    el nombre del método; argumento, un trozo de los argumentos para elegir un solo TestCase.
#
# criterio | caso | qué verifica | nivel | cubre | suite | prueba | argumento
HC-2.1 | TC-201 | el alta válida responde 201 y la consulta de esa ubicación responde 200 | integración: API y PostGIS | parte: no mira lo consultado | N4.11-WebAPI | Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200 |
HC-2.1 | TC-201 | el caso de uso guarda el tramo, confirma una vez y devuelve su id | unitaria: Application | parte: no consulta lo guardado | N4.11-Application | El_alta_valida_guarda_el_tramo_confirma_una_vez_y_devuelve_su_id |
HC-2.1 | TC-201 | 201, y la consulta de esa ubicación devuelve el código, la superficie y las progresivas del alta | integración: API y PostGIS | todo | N5.9-Aceptacion | TC201_El_alta_valida_queda_registrada_y_la_consulta_devuelve_lo_dado_de_alta |
HC-2.2 | TC-202 | el mismo código otra vez: 422 con «Ya existe un tramo con el código RN99990040.» y un solo tramo en la base | integración: API y PostGIS | todo | N4.11-WebAPI | El_mismo_codigo_otra_vez_422_lo_rechaza_el_caso_de_uso |
HC-2.2 | TC-202 | el caso de uso rechaza el código repetido y no guarda | unitaria: Application | todo | N4.11-Application | El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada |
HC-2.3 | TC-203 | RX12: el dominio lo rechaza | unitaria: Domain | parte: no mira el mensaje | N4.11-Domain | Un_codigo_con_otro_formato_se_rechaza | "RX12"
HC-2.3 | TC-203 | RX12: la API responde 422 | integración: API y PostGIS | parte: no mira el mensaje | N4.11-WebAPI | Un_codigo_con_otro_formato_422_lo_rechaza_el_dominio |
HC-2.3 | TC-203 | RX12: 422 y el mensaje dice el formato esperado (RN, RH o RI) | integración: API y PostGIS | todo | N5.9-Aceptacion | TC203_Un_codigo_con_otro_formato_se_rechaza_diciendo_el_formato_esperado |
HC-2.4 | TC-204 | destino menor que el origen: 422 y nada en la base | integración: API y PostGIS | parte: no prueba el destino igual al origen | N4.11-WebAPI | Destino_menor_que_el_origen_422_lo_rechaza_el_dominio |
HC-2.4 | TC-204 | destino menor que el origen (20 → 12,5): el dominio lo rechaza | unitaria: Domain | parte: no prueba el destino igual al origen | N4.11-Domain | Crear_con_el_destino_antes_del_origen_se_rechaza | 12.5
HC-2.4 | TC-205 | destino igual al origen (10 → 10), el borde: el dominio lo rechaza | unitaria: Domain | todo | N4.11-Domain | Crear_con_el_destino_antes_del_origen_se_rechaza | 10.0
HC-2.5 | TC-206 | falta la progresiva de destino: 400 | integración: API y PostGIS | parte: no mira que no se guardó nada | N4.11-WebAPI | Falta_un_dato_400_sin_llegar_a_la_accion |
HC-2.5 | TC-206 | falta la progresiva de destino: 400 y ningún tramo RN99990040 en la base | integración: API y PostGIS | todo | N5.9-Aceptacion | Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada | TC-206
HC-2.5 | TC-207 | superficie fuera del catálogo (Ripio, pavimentada): 400 | integración: API y PostGIS | parte: no mira que no se guardó nada | N4.11-WebAPI | Una_superficie_fuera_del_catalogo_400 |
HC-2.5 | TC-207 | superficie Ripio: 400 y ningún tramo RN99990040 en la base | integración: API y PostGIS | todo | N5.9-Aceptacion | Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada | TC-207
HC-2.6 | TC-208 | RN12340010: 422 con «La ruta RN1234 no existe.» y nada en la base | integración: API y PostGIS | todo | N4.11-WebAPI | Una_ruta_que_no_existe_422_lo_rechaza_el_caso_de_uso_sin_escribir |
HC-2.6 | TC-208 | el caso de uso rechaza la ruta que no existe y no guarda | unitaria: Application | todo | N4.11-Application | El_alta_en_una_ruta_que_no_existe_se_rechaza_y_no_guarda_nada |
HC-5.1 | TC-501 | el alta válida responde 201 y la consulta lo muestra detectado en RN99990020 | integración: API y PostGIS | todo | N4.11-WebAPI | Alta_valida_201_y_la_consulta_lo_muestra_detectado_en_su_tramo |
HC-5.1 | TC-501 | el caso de uso guarda el bacheo detectado en su tramo y confirma una vez | unitaria: Application | todo | N4.11-Application | El_alta_valida_guarda_el_bacheo_detectado_en_su_tramo_y_confirma_una_vez |
HC-5.1 | TC-501 | el bacheo del conjunto de ejemplo nace detectado y colgado de su tramo | unitaria: Domain | parte: crea el bacheo, no lo registra | N4.11-Domain | El_bacheo_del_conjunto_de_ejemplo_nace_detectado_y_colgado_de_su_tramo |
HC-5.2 | TC-502 | km 13: 422 con el dato progresivaKm y un mensaje que empieza «… entre » | integración: API y PostGIS | parte: no mira entre qué progresivas | N4.11-WebAPI | Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir | "13"
HC-5.2 | TC-502 | km 13: el dominio lo rechaza | unitaria: Domain | parte: no mira el mensaje | N4.11-Domain | Un_bacheo_fuera_del_tramo_se_rechaza | 13
HC-5.2 | TC-502 | km 13: el caso de uso no guarda ni confirma | unitaria: Application | parte: no mira el mensaje | N4.11-Application | Una_regla_del_bacheo_rota_no_guarda_ni_confirma | "ProgresivaKm"
HC-5.2 | TC-502 | km 13: 422 y el mensaje dice las dos progresivas del tramo (0 y 12,5) | integración: API y PostGIS | todo | N5.9-Aceptacion | TC502_Una_progresiva_fuera_del_tramo_se_rechaza_diciendo_entre_que_progresivas |
HC-5.3 | TC-503 | área 0: 422 con el dato areaM2 y nada en la base | integración: API y PostGIS | parte: no prueba un área negativa | N4.11-WebAPI | Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir | "0","areaM2"
HC-5.3 | TC-504 | área 0 y área -1: el dominio las rechaza, al crear y al corregir | unitaria: Domain | todo | N4.11-Domain | Un_area_que_no_es_mayor_que_cero_se_rechaza_al_crear_y_al_corregir |
HC-5.4 | TC-505 | RN99990099: 422 con «No existe el tramo RN99990099.» y nada en la base | integración: API y PostGIS | todo | N4.11-WebAPI | Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir | "RN99990099"
HC-5.4 | TC-505 | el caso de uso rechaza el tramo que no existe, o mal escrito, nombrándolo, y no guarda | unitaria: Application | todo | N4.11-Application | Un_tramo_que_no_existe_o_mal_escrito_se_rechaza_nombrando_el_tramo_y_no_se_guarda |
```

Las cinco filas de la suite `N5.9-Aceptacion` son las del paso 4: se escribieron después de ver la matriz sin ellas. La columna «argumento» existe porque un método con `[TestCase]` corre una vez por cada juego de datos, y el archivo de resultados guarda cada corrida con sus datos en el nombre, por ejemplo `Crear_con_el_destino_antes_del_origen_se_rechaza(10.0d,10.0d)`; las cadenas van entre comillas (`SALIDA.md`, «Lo que sirve a quien escribe»). Por eso TC-204 y TC-205 usan el mismo método con datos distintos: 12,5 es un destino menor que el origen y 10 es el borde, el destino igual al origen.

La fila de TC-201 en la API dice «parte: no mira lo consultado», y vale la pena ver por qué. HC-2.1 promete «queda registrado y puedo consultarlo», y `Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200` comprueba el 201 y que la consulta de esa ubicación responde 200: imprime los campos que devuelve, pero no los compara con los del alta. Si «puedo consultarlo» se leyera como «la consulta lo encuentra», esa fila diría «todo». La matriz usa la lectura estricta: lo consultado tiene que ser lo que se dio de alta. Por eso HC-2.1 tiene un caso más, en el paso 4, que compara el código, la superficie y las progresivas de la consulta con las del pedido. Es el mismo juicio del paso 3, y la lectura elegida se escribe para que otro la pueda discutir.

**Paso 3. Lo que mostró la matriz sin los casos nuevos.** Con sólo las 23 filas de la cadena, la matriz dejaba cuatro criterios en «parte»:
- **HC-2.1** dice «queda registrado y puedo consultarlo». La prueba de la API verifica el 201 y que la consulta de esa ubicación responda 200; imprime los campos que devuelve, pero no los compara con los del alta. La de Application no consulta lo guardado.
- **HC-2.3** dice «y dice cuál es el formato esperado». Las dos pruebas de la cadena verifican el rechazo de `RX12` (el dominio lanza la excepción; la API responde 422), y ninguna lee el mensaje.
- **HC-2.5** dice «sin guardar nada». Las dos pruebas de la cadena verifican el 400 y no miran la base.
- **HC-5.2** dice «y dice entre qué progresivas tiene que estar». La prueba de la API verifica que el mensaje empiece con «El bacheo tiene que estar dentro del tramo: entre » y no qué progresivas nombra; las de Domain y Application no miran el mensaje.

En los cuatro, la prueba de la cadena responde una pregunta legítima de su nivel ([T-N5.1.4](#t-n5-1-4)): ¿se rechaza? Lo que falta es la pregunta del criterio entero. La salida de esa matriz y de su informe es la falla provocada A, en [T-N5.6.4](#t-n5-6-4).

**Paso 4. Los casos que faltaban.** Los cinco casos nuevos van en un proyecto de pruebas propio, que referencia la API de EJ-N4.11 por ruta relativa y no copia su código. Cada prueba lleva tres propiedades de NUnit: la historia, el criterio y el caso. `[Property("Nombre", "valor")]` es un atributo de NUnit que le pega a una prueba un dato con nombre; queda en los resultados y sirve para filtrar y trazar. `tests/EJ-N5.9.Aceptacion.Tests/EJ-N5.9.Aceptacion.Tests.csproj`, en la carpeta del ejemplo; aquí va el grupo que enlaza la cadena:

```xml
  <!--
    Los casos que faltaban se prueban contra la API de EJ-N4.11 (el alta del tramo y la del bacheo), por ruta
    relativa y sin copiar su código. La base de cada prueba la arma el mismo ApiConBase de EJ-N4.11: se enlaza el
    archivo, no se copia.
  -->
  <ItemGroup>
    <ProjectReference Include="..\..\..\..\01-Clean\EJ-N4.11-Alta-Bacheo\src\EJ-N4.11.Tramos.WebAPI\EJ-N4.11.Tramos.WebAPI.csproj" />
    <Compile Include="..\..\..\..\01-Clean\EJ-N4.11-Alta-Bacheo\tests\EJ-N4.11.Tramos.WebAPI.Tests\Api\ApiConBase.cs" Link="Cadena\ApiConBase.cs" />
  </ItemGroup>
```

`<Compile Include=… Link=…>` compila un archivo que vive en otra carpeta como si estuviera en ésta, sin copiarlo. El archivo enlazado, `ApiConBase.cs` de EJ-N4.11, es el mismo, sin cambios, que [T-N5.3.1](#t-n5-3-1) muestra entero para EJ-N3.16 (`diff` vacío entre los dos): levanta la API dentro del proceso de la prueba, borra, migra y siembra la base con el conjunto de ejemplo antes de cada prueba, e imprime cada pedido y su respuesta. Los casos nuevos usan dos de sus métodos: `PedirAsync`, que hace el pedido HTTP y devuelve el estado y el cuerpo, y `TramosConCodigoAsync`, que cuenta en la base, por fuera de la API, cuántos tramos hay con un código.

`tests/EJ-N5.9.Aceptacion.Tests/AltaDeTramoCriteriosTests.cs`, completo:

```csharp
using System.Net;
using System.Text.Json;
using Tramos.WebAPI.Tests.Api;

namespace Aceptacion.Tests;

/// <summary>
/// Los casos de HC-2 que la matriz encontró a medias: las pruebas de EJ-N4.11 veían el código de respuesta, pero no
/// todo el «entonces» del criterio. Cada caso lleva su historia, su criterio y su id como propiedades: con ellas se
/// filtra (dotnet test --filter "Historia=HC-2") y se traza. La base la arma ApiConBase: el conjunto de ejemplo,
/// borrado, migrado y sembrado antes de cada prueba.
/// </summary>
[Category("Base")]
[NonParallelizable]
[Property("Historia", "HC-2")]
public class AltaDeTramoCriteriosTests : ApiConBase
{
    // HC-2.1: «… entonces queda registrado y puedo consultarlo». La consulta tiene que devolver lo que se dio de alta,
    // no sólo responder 200.
    [Test]
    [Property("Criterio", "HC-2.1")]
    [Property("Caso", "TC-201")]
    public async Task TC201_El_alta_valida_queda_registrada_y_la_consulta_devuelve_lo_dado_de_alta()
    {
        var (estado, respuesta, _) = await PedirAsync(HttpMethod.Post, "/api/tramos",
            """{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}""");
        Assert.That(estado, Is.EqualTo(HttpStatusCode.Created));

        var (consulta, _, json) = await PedirAsync(HttpMethod.Get, respuesta.Headers.Location!.AbsolutePath);
        Assert.That(consulta, Is.EqualTo(HttpStatusCode.OK));
        using var documento = JsonDocument.Parse(json);
        var tramo = documento.RootElement;
        Assert.That(tramo.GetProperty("codigo").GetString(), Is.EqualTo("RN99990040"));
        Assert.That(tramo.GetProperty("superficie").GetString(), Is.EqualTo("Pavimentada"));
        Assert.That(tramo.GetProperty("progresivaOrigenKm").GetDecimal(), Is.EqualTo(20m));
        Assert.That(tramo.GetProperty("progresivaDestinoKm").GetDecimal(), Is.EqualTo(31.5m));
    }

    // HC-2.3: «… entonces el sistema lo rechaza y dice cuál es el formato esperado».
    [Test]
    [Property("Criterio", "HC-2.3")]
    [Property("Caso", "TC-203")]
    public async Task TC203_Un_codigo_con_otro_formato_se_rechaza_diciendo_el_formato_esperado()
    {
        var (estado, _, cuerpo) = await PedirAsync(HttpMethod.Post, "/api/tramos",
            """{"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}""");

        Assert.That(estado, Is.EqualTo(HttpStatusCode.UnprocessableEntity));
        var detalle = Detalle(cuerpo);
        Assert.That(detalle, Does.Contain("no tiene el formato esperado"));
        Assert.That(detalle, Does.Contain("RN, RH o RI"));
    }

    // HC-2.5: «… entonces el sistema lo rechaza sin guardar nada». El 400 solo no alcanza: hay que mirar la base.
    [TestCase("TC-206", """{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}""")]
    [TestCase("TC-207", """{"codigo":"RN99990040","superficie":"Ripio","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}""")]
    [Property("Criterio", "HC-2.5")]
    public async Task Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada(string caso, string pedido)
    {
        var (estado, _, _) = await PedirAsync(HttpMethod.Post, "/api/tramos", pedido);

        Assert.That(estado, Is.EqualTo(HttpStatusCode.BadRequest), caso);
        Assert.That(await TramosConCodigoAsync("RN99990040"), Is.Zero, $"{caso}: no se guardó nada");
    }

    private static string Detalle(string cuerpo)
    {
        using var documento = JsonDocument.Parse(cuerpo);
        return documento.RootElement.GetProperty("detail").GetString() ?? "";
    }
}
```

TC-201 da de alta el mismo tramo que la prueba de la cadena, sigue la ubicación que devuelve el 201 y compara lo que trae la consulta con lo que se mandó: el código, la superficie y las dos progresivas. `[Category("Base")]` marca las pruebas que necesitan la base, como en [U-N5.3](#u-n5-3); `[NonParallelizable]` impide que corran a la vez, porque todas borran y siembran la misma base. `detail` es el campo del cuerpo de error (formato *problem details*) donde la API pone el mensaje. TC-206 y TC-207 son dos casos de un mismo criterio con un solo método: el primer dato del `[TestCase]` es el id del caso, para que el resultado diga cuál falló.

`tests/EJ-N5.9.Aceptacion.Tests/AltaDeBacheoCriteriosTests.cs`, completo:

```csharp
using System.Net;
using System.Text.Json;
using Tramos.WebAPI.Tests.Api;

namespace Aceptacion.Tests;

/// <summary>
/// El caso de HC-5 que la matriz encontró a medias: la prueba de EJ-N4.11 mira que el mensaje empiece con
/// «… entre », pero no que diga entre qué progresivas. El tramo RN99990020 del conjunto de ejemplo va de 0 a 12,5 km.
/// </summary>
[Category("Base")]
[NonParallelizable]
[Property("Historia", "HC-5")]
public class AltaDeBacheoCriteriosTests : ApiConBase
{
    // HC-5.2: «… entonces el sistema la rechaza y dice entre qué progresivas tiene que estar».
    [Test]
    [Property("Criterio", "HC-5.2")]
    [Property("Caso", "TC-502")]
    public async Task TC502_Una_progresiva_fuera_del_tramo_se_rechaza_diciendo_entre_que_progresivas()
    {
        var (estado, _, cuerpo) = await PedirAsync(HttpMethod.Post, "/api/bacheos",
            """{"tramo":"RN99990020","progresivaKm":13,"areaM2":1.80}""");

        Assert.That(estado, Is.EqualTo(HttpStatusCode.UnprocessableEntity));
        using var documento = JsonDocument.Parse(cuerpo);
        Assert.That(documento.RootElement.GetProperty("dato").GetString(), Is.EqualTo("progresivaKm"));
        var detalle = documento.RootElement.GetProperty("detail").GetString();
        Assert.That(detalle, Does.Contain("entre 0"), "la progresiva de origen del tramo");
        Assert.That(detalle, Does.Contain("12.5"), "la progresiva de destino del tramo");
    }
}
```

La corrida está en [T-N5.6.4](#t-n5-6-4). El tramo de la salida que muestra TC-201 y los dos casos de mensaje, tal como lo imprime `PedirAsync` (`SALIDA.md`, paso 1). La salida de cada prueba aparece cuando el registro la vuelca, así que el pedido de TC-203 se ve antes del resultado de TC-201:

```text
> {"tramo":"RN99990020","progresivaKm":13,"areaM2":1.80}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El bacheo no cumple una regla del alta.","status":422,"detail":"El bacheo tiene que estar dentro del tramo: entre 0.000 y 12.500 km.","traceId":"00-4fe7e3991119bd70aae08d864dd5c88a-e37991df0b05c2f8-00","dato":"progresivaKm"}


  Passed TC502_Una_progresiva_fuera_del_tramo_se_rechaza_diciendo_entre_que_progresivas [2 s]
 


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 201 Created
< Location: http://localhost/api/tramos/8724c926-8e6b-411c-b1ea-27492d01f0da

> GET /api/tramos/8724c926-8e6b-411c-b1ea-27492d01f0da
< 200 OK
< Content-Type: application/json; charset=utf-8
< {"id":"8724c926-8e6b-411c-b1ea-27492d01f0da","codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500}


> POST /api/tramos
> {"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).","traceId":"00-7a73c0f64e9a66940587a89072159f3d-119fa0c9787b0cda-00"}


  Passed TC201_El_alta_valida_queda_registrada_y_la_consulta_devuelve_lo_dado_de_alta [332 ms]


  Passed TC203_Un_codigo_con_otro_formato_se_rechaza_diciendo_el_formato_esperado [973 ms]
```

El mensaje del bacheo dice «entre 0.000 y 12.500 km»: los tres decimales salen de la base. Por eso TC-502 busca «entre 0» y «12.5», que aparecen en ese texto, y no la frase entera. La consulta de TC-201 también trae las progresivas con tres decimales (`20.000` y `31.500`), y el caso las compara como números (`GetDecimal()` contra `20m` y `31.5m`), no como texto. En los dos 400 de TC-206 y TC-207, el cuerpo sólo dice qué campo falló (`"The ProgresivaDestinoKm field is required."` y `"The Superficie field does not equal any of the values specified in AllowedValuesAttribute."`); lo que los hace cubrir todo el criterio es la segunda aserción, que cuenta cero tramos `RN99990040` en la base.

**La falla provocada B: un criterio sin caso.** Desde la carpeta del ejemplo, con los resultados de la corrida en `resultados/`, se borran de la matriz las filas de HC-5.4 y se vuelve a generar el informe (`SALIDA.md`, «Las órdenes de las fallas»):

```bash
grep -v '^HC-5.4 ' matriz.psv > /tmp/matriz-sin-hc54.psv
mkdir -p /tmp/B
dotnet run --project src/EJ-N5.9.Informe -- --criterios criterios.psv --matriz /tmp/matriz-sin-hc54.psv --resultados resultados --salida /tmp/B
```

```text
################ 4. Falla provocada B: un criterio sin caso (la matriz sin las filas de HC-5.4)  [2026-12-09T14:28:32Z]
Matriz: /trabajo/out/B/Matriz-Criterio-Caso.md
Informe: /trabajo/out/B/Informe-De-Aceptacion.md
HC-2: aceptada (6 de 6 criterios)
HC-5: NO aceptada: HC-5.4 sin caso
rc=1
```

Un criterio sin caso no falla: falta. El informe lo dice «sin caso» y la matriz, «sin cobertura». La salida es la del paso 4 de `SALIDA.md`, corrido antes de sumar el caso nuevo de TC-201; las filas de HC-5 no cambiaron. Las órdenes de esta falla usan `dotnet` y los resultados de la corrida, no la base: corren en el contenedor del SDK, después de la corrida de [T-N5.6.4](#t-n5-6-4). El `mkdir -p` va porque la herramienta del informe no crea la carpeta de `--salida`: sin él, termina con `DirectoryNotFoundException` (`SALIDA.md`, paso 2). Las rutas `/trabajo/out/B/` de la salida son las de la corrida capturada, que trabajó sobre una copia del ejemplo montada en el contenedor (`SALIDA.md`, «Dónde»); con las órdenes de arriba, los dos archivos quedan en `/tmp/B`.

#### 5. Preguntas guía

- HC-2.5 dice «sin guardar nada», y la prueba de la cadena espera un 400. ¿Por qué esa prueba sola no demuestra el criterio, y qué tiene que mirar además?
  *Pista:* las filas de TC-206 en `matriz.psv` y la segunda aserción de `Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada`, en el paso 4.
- Si alguien borra las filas de un criterio en la matriz, ¿qué te avisa? ¿Por qué hace falta que los criterios estén en un archivo aparte?
  *Pista:* la falla provocada B, al final de la parte 4, y el comentario de cabecera de `criterios.psv`.
- TC-502 tiene cuatro pruebas en tres niveles. ¿Es una duplicación que conviene quitar?
  *Pista:* qué pregunta responde cada nivel en [T-N5.1.4](#t-n5-1-4), y el tercer antipatrón de la parte 6.
- ¿Qué parte de HC-2.4 queda sin demostrar si borrás TC-205?
  *Pista:* la columna «cubre» de las filas de HC-2.4 en `matriz.psv`.
- Te piden cambiar el texto de HC-5.2 para que la prueba de la cadena alcance. ¿Qué respondés?
  *Pista:* el «qué no es» del primer bloque de la parte 2.
- ¿Cuándo no aplica? Cuando no hay criterio escrito: no se inventa uno para tener qué trazar, se vuelve a quien hizo el pedido ([T-N5.6.2](#t-n5-6-2)).
  *Pista:* el primer bloque de la parte 2 («el criterio pertenece al requisito»).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «HC-2.3: cubierto por `Un_codigo_con_otro_formato_422_lo_rechaza_el_dominio`», que mira sólo el 422 | «HC-2.3: TC-203; la prueba de la API cubre parte (no mira el mensaje); TC-203 en aceptación cubre todo» |
| La matriz es la lista de las pruebas que existen | La matriz parte de la lista de criterios: un criterio sin prueba aparece con su fila «sin cobertura» |
| El caso se llama como el método, y cambia si el método se renombra | El caso tiene un id `TC-` estable, y el método es una de sus implementaciones |
| Para que la prueba pase, el criterio se reescribe: «entonces responde 422» | El criterio queda como lo da la historia, y se agrega el caso que mira el mensaje |

**Antipatrones.**
- **El verde como aceptación.** Las 97 pruebas de la cadena en verde no demostraban cuatro criterios ([T-N5.6.4](#t-n5-6-4), falla A).
- **La fila «parcial» borrada.** Marcar como cubierto lo que se verificó a medias esconde justo el hueco que la matriz tenía que mostrar.
- **La duplicación entre niveles.** `TCS` la señala: «La misma regla verificada en unitario, integración y E2E. Triplica el costo de mantenimiento» (§6, L425). No es duplicación si cada nivel responde una pregunta distinta, como en TC-502: el dominio responde si la regla existe; el caso de uso, si no guarda ni confirma; la API con base, qué ve el cliente. Lo es si las tres miran lo mismo (criterio de esta guía).
- **La matriz en una hoja aparte.** `TCS` advierte que, mantenida a mano en una hoja de cálculo, «se desincroniza en dos sprints» (§4.2, L121). Aquí la matriz está en el repositorio, junto al código, y el documento se genera.

**Puntos clave.**
- El criterio pertenece a la historia; el caso es su verificación; la prueba es una implementación del caso.
- Un criterio se demuestra sólo con una prueba que mira todo su «entonces».
- La matriz va del criterio a la prueba, no al revés: así se ve lo que falta.

#### 7. Anexo

La plantilla del caso de prueba de la guía es `Plantilla-Caso-De-Prueba.md`, en la carpeta de la guía 2. Toma los campos de `TCS` (§4.1 y §7) y suma cuatro de esta guía: la capa, la cuenta con que escribe, la falla vista y el origen. Así se completa con TC-502:

| Campo | Pregunta que lo completa | TC-502 |
| --- | --- | --- |
| `TC-` | ¿Qué id estable lo nombra, aunque la prueba se reescriba? | TC-502 |
| Título | ¿Qué verifica, dicho de modo que se entienda sin abrirlo? | Una progresiva fuera del tramo se rechaza diciendo entre qué progresivas |
| Traza | ¿Qué criterio, de qué historia, demuestra? | HC-5.2 |
| Nivel | ¿Cuánto de lo real participa? ([T-N5.1.2](#t-n5-1-2)) | integración: API y PostGIS |
| Capa | ¿Cuál es la capa más adentro donde se puede responder? ([T-N5.1.4](#t-n5-1-4)) | Domain para el rechazo; la API para el mensaje que ve el cliente |
| Prioridad | ¿Qué tan grave es que falle? | alta (ILUSTRATIVO: no hay prioridades fijadas en el caso) |
| Tipo | ¿Positivo, negativo o borde? | negativo |
| Automatizado | ¿Dónde está la prueba, o por qué es manual? | `tests/EJ-N5.9.Aceptacion.Tests/AltaDeBacheoCriteriosTests.cs` |
| Cuenta con que escribe | ¿Con qué cuenta de la base escribe la API en esta prueba? ([U-N5.4](#u-n5-4)) | ninguna: el pedido se rechaza antes de escribir; la base de las pruebas entra con la cuenta `postgres` |
| Precondiciones | ¿Qué estado exacto hace falta antes? | el conjunto de ejemplo sembrado: el tramo RN99990020 va de 0 a 12,5 km |
| Datos | ¿Qué valores se usan? Siempre inventados | tramo RN99990020, progresiva 13, área 1,80 |
| Pasos | ¿Qué acciones, una por paso? | 1. `POST /api/bacheos` con esos datos |
| Resultado esperado | ¿Qué se observa, y qué no tiene que pasar? | 422, `dato` = `progresivaKm`, el mensaje nombra 0 y 12,5; ningún bacheo nuevo |
| Poscondiciones | ¿En qué estado queda, y quién lo restaura? | la base se vuelve a sembrar antes de la prueba siguiente (`ApiConBase`) |
| Vista en rojo | ¿Cómo se vio fallar? ([U-N5.2](#u-n5-2)) | sin la regla del rango, la API responde 201 ([T-N5.6.3](#t-n5-6-3), falla C) |
| Origen | ¿Quién la escribió: a mano, generada con IA o desde la spec? ([T-N5.8.2](#t-n5-8-2)) | a mano |

El resultado esperado de esa tabla dice «ningún bacheo nuevo», y la prueba de TC-502 no lo cuenta: lo cubre, para el criterio, la fila de la cadena que dice «sin escribir». Es un ejemplo de cómo un caso se reparte entre pruebas.

Los campos van dentro de la sección 5 de la plantilla. Las demás secciones, y el campo «Notas», con la pregunta que completa cada una y de dónde salen:

| Sección o campo | Pregunta que la completa | De dónde sale |
| --- | --- | --- |
| 1. Alcance | ¿Qué historias cubre, dónde vive el código de las pruebas y qué numeración usan los casos? | `TCS` §7, «Alcance y convenciones» |
| 2. Criterios | ¿Qué criterios tiene cada historia, copiados sin cambiar una palabra? | Criterio de esta guía: es `criterios.psv`, y va aparte para que la falla B se vea |
| 3. Matriz criterio → caso | ¿Qué prueba instrumenta cada criterio, y cubre todo o una parte? | `TCS` §7, «Matriz de trazabilidad», con la columna «cubre» por prueba de esta guía |
| 4. Datos de prueba comunes | ¿Qué entidades y usuarios comparten los casos, con sus valores exactos? | `TCS` §7; en el caso, el conjunto de ejemplo |
| 5. Casos | Los campos de la tabla de arriba | `TCS` §4.1 y §7, más los tres de esta guía |
| Notas, en cada caso | ¿Qué ambigüedad del criterio resolvió este caso, con quién y cuándo? | `TCS` §7 (L500-L502); esta guía le suma que lo que la historia no dice vuelve a quien la escribió ([T-N5.6.2](#t-n5-6-2)) |
| 6. Lista de verificación | ¿Está todo lo de arriba? | Criterio de esta guía |

`TCS` §7 trae además una sección de casos manuales pendientes de automatizar, que la plantilla de esta guía no lleva: un caso manual se anota en su propio campo «Automatizado», con el motivo, como pide `TCS` en ese campo.

**Lista de verificación.**
- [ ] Cada criterio de la historia está en la lista de criterios, copiado sin cambios.
- [ ] Cada criterio tiene al menos una prueba que cubre todo su «entonces», o queda «parte» o «sin cobertura» a la vista.
- [ ] Cada caso tiene un id `TC-` estable y su nivel.
- [ ] Cada prueba que cubre todo se vio fallar alguna vez.
- [ ] Ningún criterio se cambió para que una prueba pasara.

**Fuentes.**
- `TCS`: *Test Cases*, repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Cases.md`, §2, §3, §4.1, §4.2, §6 y §7, en `82b2fe1`; `TPL`: *Test Plan*, en la misma carpeta y revisión. Consultadas el 2026-12-09.
- NuGet: [NUnit 4.3.2](https://www.nuget.org/packages/NUnit/4.3.2) (publicada el 2024-12-28), [NUnit3TestAdapter 5.0.0](https://www.nuget.org/packages/NUnit3TestAdapter/5.0.0) (2025-02-07), [Microsoft.NET.Test.Sdk 17.14.0](https://www.nuget.org/packages/Microsoft.NET.Test.Sdk/17.14.0) (2025-05-20) y [Microsoft.AspNetCore.Mvc.Testing 10.0.11](https://www.nuget.org/packages/Microsoft.AspNetCore.Mvc.Testing/10.0.11) (2026-08-11). Consultadas el 2026-12-09.
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/` (`README.md` y `SALIDA.md`) y `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/`, en `aa7a889`; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2.

<a id="t-n5-6-2"></a>
### T-N5.6.2 Del requerimiento al caso

Marca PPS: complementario (lectura complementaria) · Escenarios: E2, E7 · Ejemplos: ninguno; la parte 4 recorre el método sobre HC-5, en papel

#### 1. Resumen ejecutivo

**Qué se aprende.** De dónde salen los criterios, y después los casos, cuando el pedido llega contado en desorden y sin historia escrita: cinco preguntas que deducen qué actos tiene que completar alguien, quién los hace, qué necesitan listo antes y qué puede faltar, fallar o tardar.

**Qué se necesita.** [T-N5.6.1](#t-n5-6-1): saber que el caso instrumenta un criterio y que el criterio pertenece al requisito.

En este proyecto las historias llegan dadas, con sus criterios. Fuera de él, lo común es que alguien cuente su problema «entero y desordenado, mezclando lo que le pasa con lo que ya decidió y con lo que se imagina que habría que hacer» (*Del requerimiento al caso*, de Lab-Documentos, en adelante `E2E-04`, L20-L21). Esta sección presenta el método que propone `E2E-04` para ordenar ese pedido antes de que exista una pantalla, y lo recorre sobre el alta del bacheo para ver de dónde habrían salido los cuatro criterios de HC-5. Es una lectura complementaria: el resto del capítulo no depende de ella. Lo que deja es una lista de actos, roles, precondiciones y estados, que se convierte en criterios con la guía 3 y en casos con [T-N5.6.1](#t-n5-6-1).

#### 2. Definición

**Pregunta: no tiene una propia.** Sirve a la de [T-N5.6.3](#t-n5-6-3), «¿cuándo puedo decir que una historia está hecha?», en el momento en que la historia todavía no trae sus criterios: sin criterios no hay nada contra qué decir que está hecha.

Un término de apoyo. Un **acto**, en `E2E-04`, es «una unidad de trabajo que alguien necesita terminar, no una funcionalidad del sistema» (L248): «dar de alta un bacheo» es un acto; «gestionar bacheos» no.

**Las cinco preguntas de ida.**

**Respuesta: cinco preguntas, en orden de dependencia, que bajan de un pedido desordenado a los actos, sus roles, sus precondiciones y sus estados, antes de dibujar una pantalla.**

Son estas (`E2E-04` §4, L246-L296): P1, ¿qué actos necesita completar alguien?; P2, ¿quién hace cada uno?; P3, si abandono en el medio, ¿queda algo hecho?; P4, ¿qué necesita tener listo antes de empezar?; P5, ¿qué puede faltar, fallar o tardar? Resuelven que los criterios salgan del acto y no de la pantalla que alguien ya se imaginó. De P4 dice el documento que es «la que más rinde, porque descubre actos que nadie nombró» (L280), y de P5, que de ahí salen los estados, con un criterio para separarlos: «Dos estados son distintos cuando la salida que se le ofrece a la persona es distinta» (L292). **Qué no es:** una práctica probada. `E2E-04` lo dice de sí mismo: «Este documento propone un método; no describe una práctica ya asentada en los laboratorios», y pide leer sus marcas [C] como «criterio discutible, no hallazgo» (L68-L72); las cinco preguntas llevan esa marca (L244). Tampoco es escribir la historia: el formato «como…, quiero…, para…» y los criterios «dado, cuando, entonces» se aprenden en la guía 3 ([U-N7.3](#u-n7-3)<!-- etapa 6 -->).

**La promesa que no depende de la pantalla.**

**Respuesta: la promesa del acto es la que sigue valiendo aunque cambie la forma de la pantalla; las promesas del recurso aparecen y desaparecen con la forma elegida.**

Resuelve qué tiene que decir un criterio para que su caso no se rompa con un rediseño. `E2E-04` separa «la promesa del acto», que sale del acto mismo («cargo mis datos y queda registrada») y sobrevive al cambio de recurso, de «las promesas del recurso», que salen de haber elegido un diálogo o un asistente y «cambian o desaparecen con él» (§6.1, L397-L398); y concluye: «Si cambia el recurso, el caso de la promesa central queda intacto y los del recurso se reemplazan en bloque» (L400). **Qué no es:** un detalle de la pantalla escrito como criterio. Los criterios de HC-5 no nombran botones ni campos: dicen qué queda registrado y qué se rechaza. Por eso los casos de [T-N5.6.1](#t-n5-6-1) entran por la API y siguen valiendo si el panel cambia.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El mismo recorrido sobre el alta del tramo; P4 descubre que hace falta una ruta que ya exista, que es el criterio HC-2.6 | C4: la superficie es un dato que el acto necesita listo (el catálogo) |
| E2 | El recorrido de la parte 4: de dónde salen los cuatro criterios de HC-5 | Ninguno |
| E3, E5, E6 | No aplica en el compromiso: sus historias no están en el caso de estudio de esta versión | — |
| E4 | P2 separa el acto del tutor, «ver el sistema funcionando en una computadora que nunca lo tuvo» (HC-9), del acto de la persona de carga | — |
| E7 | Es su lugar natural: antes de escribir código, el pedido se baja a actos y estados, y de ahí a historias con criterios | C1, abajo |

En C1, con el método tradicional la lista que dejan las cinco preguntas alimenta la historia y sus criterios (guía 3); con SDD, alimenta la especificación (guía 5).

#### 4. Ejemplos concretos

No hay un ejemplo con código: el método se aplica en papel, antes del código. Esta es la aplicación de las cinco preguntas al alta del bacheo, con los datos del caso de estudio; es una lectura de esta guía, no una corrida, y sirve para ver de dónde salen los criterios que HC-5 ya trae.

| Pregunta | Para el alta del bacheo | Qué criterio de HC-5 sale |
| --- | --- | --- |
| P1 · ¿Qué actos? | «Dar de alta un bacheo sobre un tramo», con un sujeto: la persona de carga | HC-5.1: queda registrado, detectado y colgado del tramo |
| P2 · ¿Quién? | La persona de carga (nivel 2) da de alta; la de consulta (nivel 1) sólo ve. Dos roles sobre el mismo dato: «casi siempre son dos superficies» (`E2E-04`, L261) | Ninguno de HC-5: la promesa de la consulta, «responde que no tiene permiso», es de otra historia, HC-7 |
| P3 · ¿Queda algo si abandono? | No: si la persona deja el alta a medias, no queda ningún bacheo. Es un solo acto | Ninguno: no hay un estado «borrador» que probar |
| P4 · ¿Qué necesita listo? | Un tramo que ya exista (lo deja HC-2) y el catálogo de estados (el bacheo nace «detectado») | HC-5.4: un tramo que no existe se rechaza |
| P5 · ¿Qué puede faltar, fallar o tardar? | La progresiva puede caer fuera del tramo; el área, ser cero o negativa; el tramo, no existir | HC-5.2 y HC-5.3; HC-5.4 otra vez |

La última fila deja algo afuera. P5 también pregunta qué puede tardar: el servidor puede demorar la respuesta o no darla. Ningún criterio de HC-5 lo dice. Lo que corresponde no es escribir un caso por las dudas, sino volver con la pregunta a quien escribió la historia: `TCS` lo describe en desarrollo nuevo, donde la derivación «expone los huecos del requisito» y «esa pregunta vuelve» a quien lo escribió «mientras responderla todavía es barato» (`TCS` §3, L61). En el panel de la guía 1, la respuesta que demora la trata el acuse, que muestra el resultado y no la intención ([T-N4.3.5](#t-n4-3-5)<!-- etapa 6 -->).

#### 5. Preguntas guía

- Al preguntar qué necesita tener listo el alta de un bacheo, ¿qué precondición aparece, y de qué historia sale?
  *Pista:* la fila de P4 en la parte 4, y la cita de P4 en la parte 2.
- Si el panel cambiara el formulario del bacheo por un asistente de dos pasos, ¿qué criterio de HC-5 cambiaría?
  *Pista:* el segundo bloque de la parte 2, la promesa del acto frente a la del recurso.
- P5 encuentra una situación que ningún criterio nombra. ¿La convertís en un caso?
  *Pista:* el párrafo debajo de la tabla de la parte 4, y el primer bloque de la parte 2 de [T-N5.6.1](#t-n5-6-1).
- ¿Por qué la consulta sin permiso no es un criterio de HC-5?
  *Pista:* la fila de P2 en la parte 4.
- ¿Cuándo no aplica? Cuando la historia ya llega con criterios acordados, como las del caso de estudio: las cinco preguntas sirven entonces para revisarlos, no para reescribirlos.
  *Pista:* el resumen de la parte 1 y la última fila de la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| P1 responde «gestionar bacheos» | P1 responde «dar de alta un bacheo», con un sujeto humano adelante |
| El criterio dice «el botón Guardar se pone gris si el área es 0» | El criterio dice «dada un área de cero o negativa, cuando intento el alta, entonces el sistema la rechaza» (HC-5.3) |
| P5 encuentra la demora del servidor y se escribe un caso que nadie pidió | P5 encuentra la demora y la pregunta vuelve a la historia |

**Antipatrones.**
- **Los cajones en lugar de actos.** «ABM de bacheos» no tiene sujeto; no deja saber quién necesita terminar qué.
- **El criterio que describe la pantalla.** Se rompe con el primer rediseño aunque el acto siga cumpliéndose.
- **Tomar el método como regla.** El propio documento lo marca como criterio discutible; sirve para ordenar, no para dar por demostrado.

**Puntos clave.**
- Los criterios salen del acto, no de la pantalla.
- P4 descubre lo que nadie nombró; P5, los estados y los rechazos.
- Lo que el método encuentra y la historia no dice vuelve a la historia; no se convierte en caso por su cuenta.

#### 7. Anexo

El método no tiene una plantilla propia en esta guía. La lista de las cinco preguntas, con lo que deja cada una, sirve de hoja de trabajo:

| Pregunta | Qué deja | Lo que se controla |
| --- | --- | --- |
| P1 · ¿Qué actos necesita completar alguien? | La lista de actos, cada uno con un verbo y un sujeto | ¿Cada acto tiene un sujeto humano adelante? |
| P2 · ¿Quién hace cada uno? | El rol de cada acto | ¿Dos roles sobre el mismo dato quedaron separados? |
| P3 · Si abandono en el medio, ¿queda algo hecho? | Cuántas superficies tiene el acto | ¿Los tramos de un acto divisible quedaron como estados? |
| P4 · ¿Qué necesita tener listo antes de empezar? | Las precondiciones y los actos que nadie nombró | ¿Cada precondición tiene quién la cumpla? |
| P5 · ¿Qué puede faltar, fallar o tardar? | Los estados y los rechazos | ¿Lo que no está en la historia volvió a quien la escribió? |

**Lista de verificación.**
- [ ] Cada criterio que se propone sale de una fila de esta hoja.
- [ ] Ningún criterio nombra un elemento de la pantalla.
- [ ] Lo que la historia no dice está anotado como pregunta para quien la escribió.

**Fuentes.**
- `E2E-04`: *Del requerimiento al caso*, repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/Del-Requerimiento-Al-Caso.md`, «Qué clase de documento es esto», §4 y §6.1, en `82b2fe1`.
- `TCS` §3 (ver [T-N5.6.1](#t-n5-6-1)).
- En este repositorio: `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2 (HC-2, HC-5, HC-7 y HC-9).

<a id="t-n5-6-3"></a>
### T-N5.6.3 Definición de terminado

Marca PPS: esencial · Escenarios: E2, E7 · Ejemplos: EJ-N5.9 (AC, ver [T-N5.6.1](#t-n5-6-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A recorrer los seis puntos de la definición de terminado del Plan contra la evidencia de una historia, y a decir cuáles se pueden mostrar hoy y cuáles no.

**Qué se necesita.** La matriz de [T-N5.6.1](#t-n5-6-1) y una corrida que diga qué criterios cumplen.

Que las pruebas de una historia pasen y que sus criterios estén demostrados es mucho, pero no es todo lo que el equipo prometió al decir «terminada». El Plan de Trabajo de la PPS fija seis puntos, y sólo el primero habla de los criterios de aceptación. En el ejemplo, las dos historias quedan aceptadas y no terminadas: faltan la demostración ante un compañero, la revisión con la integración y el arranque desde cero, y la fecha y el autor de cada escritura. Esta sección enseña a escribir esa lista con su evidencia, punto por punto. La guía 3 usa esta misma definición en [T-N7.5.3](#t-n7-5-3)<!-- etapa 6 -->.

#### 2. Definición

**¿Cuándo puedo decir que una historia está hecha?**

**Respuesta: cuando cumple todos los puntos de la definición de terminado que el equipo acordó; en este proyecto, los seis del Plan de Trabajo de la PPS.**

Resuelve que «terminada» signifique lo mismo para quien la entrega y para quien la recibe, y que se pueda comprobar. El Plan la escribe así<!-- etapa 6: FPT:L1555-L1567; PA:L239 -->:

> Una historia de usuario se considera terminada cuando:
> 1. Cumple sus criterios de aceptación, lo que se demuestra ante un compañero.
> 2. Su regla de negocio está implementada en la capa de aplicación, con pruebas unitarias.
> 3. Está expuesta en la interfaz de programación y, si es una escritura, tiene una prueba de integración contra PostgreSQL + PostGIS que pasa; recién entonces se construye su pantalla.
> 4. Fue revisada por un compañero —por los dos, cuando corresponde (Anexo D.3)— e integrada a la rama principal, y el sistema completo levanta con contenedores desde cero.
> 5. Toda escritura que produce queda con fecha y autor.
> 6. Su documentación y el registro de avance están actualizados.

La idea viene de Scrum. *The Scrum Guide* (versión de noviembre de 2020) la define como una descripción formal del estado del incremento cuando cumple las medidas de calidad que el producto requiere («a formal description of the state of the Increment when it meets the quality measures required for the product»), y no trae una lista fija de puntos: si la organización no tiene una definición estándar, el equipo tiene que crear la que sea apropiada para el producto («If it is not an organizational standard, the Scrum Team must create a Definition of Done appropriate for the product»). Las traducciones son de esta guía. Los seis puntos son, entonces, los de este proyecto, no los de Scrum. **Qué no es:** «compila y pasa». Una suite en verde muestra parte del punto 2 y parte del 3; no muestra la demostración ante un compañero, ni la revisión, ni el arranque desde cero, ni la fecha y el autor. Tampoco es la aceptación: la aceptación es el punto 1, y una historia aceptada puede no estar terminada.

Un término de apoyo. La **evidencia de un punto** es lo que se puede mostrar desde el repositorio para sostener que se cumple: una salida capturada, un archivo, una revisión. «No se puede mostrar desde el repositorio» no quiere decir que no se haya hecho: quiere decir que esta lista no lo demuestra.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Los mismos seis puntos para HC-2, el alta del tramo | — |
| E2 | La lista de HC-5 de la parte 4 | — |
| E3 | En los Bloques 1 y 2, el punto 5 vale también para la corrección hecha desde QGIS, con la cuenta del técnico | C3: el compromiso frente a los Bloques |
| E4 | El punto 4 pide que «el sistema completo levanta con contenedores desde cero»: es el escenario E4 entero, la historia HC-9 | — |
| E5, E6 | No aplica: son de la extensión opcional, fuera del compromiso | — |
| E7 | La definición se fija antes de escribir código: E7 pregunta «con qué criterio de terminado» se construye | C1, abajo |

En C1, la definición de terminado es la misma con los dos métodos. Con SDD se suma la verificación contra la especificación, que se arma en la guía 5 ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N5.9 (AC, ver [T-N5.6.1](#t-n5-6-1)).** Esta sección usa su lista de terminado y la falla provocada C.

**La lista de terminado.** `Definicion-De-Terminado.md`, completo. Se escribe a mano, después de la corrida: cada fila dice qué evidencia hay hoy en el repositorio y si alcanza.

```markdown
# Definición de terminado: HC-2 y HC-5

Los seis puntos son los de la definición de terminado del Plan de Trabajo de la PPS, con su texto tal cual: «Una historia de usuario se considera terminada cuando» cumple los seis. *The Scrum Guide* es la referencia de la idea: la definición de terminado describe el estado que tiene que alcanzar cada incremento.

Cada fila dice qué evidencia hay hoy en el repositorio, y si alcanza. «No se puede mostrar desde el repo» no quiere decir que no se haya hecho, sino que este ejemplo no lo demuestra.

| # | El punto | HC-2 · alta del tramo | HC-5 · alta del bacheo |
| --- | --- | --- | --- |
| 1 | Cumple sus criterios de aceptación, lo que se demuestra ante un compañero. | Los 6 criterios cumplen (`Informe-De-Aceptacion.md`). La demostración ante un compañero no se puede mostrar desde el repo: la hace una persona, con el informe en la mano. **Pendiente** | Los 4 criterios cumplen (ídem). La demostración: **pendiente** |
| 2 | Su regla de negocio está implementada en la capa de aplicación, con pruebas unitarias. | `AltaDeTramoHandler` en Application y las reglas del tramo en Domain; 17 unitarias de Application y 52 de Domain en verde (`SALIDA.md`, paso 1). «La capa de aplicación» se lee como el centro de la arquitectura, Domain y Application juntos: con la lectura literal, sólo las reglas del caso de uso (que la ruta exista, que el código no se repita) estarían en ella. **Cumple** | `AltaDeBacheoHandler` (el tramo tiene que existir) y las reglas del bacheo en Domain, en las mismas suites. **Cumple** |
| 3 | Está expuesta en la interfaz de programación y, si es una escritura, tiene una prueba de integración contra PostgreSQL + PostGIS que pasa; recién entonces se construye su pantalla. | `POST /api/tramos`; 28 pruebas de la API contra `postgis/postgis:18-3.7` en verde, más las 4 de TC-201, TC-203, TC-206 y TC-207 (paso 1). La API y su prueba con base nacen en EJ-N3.3, y la pantalla del alta, después, en EJ-N4.10. **Cumple** | `POST /api/bacheos`, en las mismas 28, más TC-502. La API y el formulario nacen juntos, en EJ-N4.11: el orden no se ve en un solo paso, lo muestra el historial de la rama de quien lo hizo. **Cumple la prueba; el orden, sin evidencia aquí** |
| 4 | Fue revisada por un compañero —por los dos, cuando corresponde (Anexo D.3)— e integrada a la rama principal, y el sistema completo levanta con contenedores desde cero. | La revisión y la integración son del equipo. Levantar desde cero es HC-9, y lo cierra la integración del caso. **No se puede mostrar desde el repo** | Ídem. **No se puede mostrar desde el repo** |
| 5 | Toda escritura que produce queda con fecha y autor. | EJ-N4.11 no guarda fecha ni autor. Los suma EJ-N3.15 para el tramo, y la integración los junta con el alta en su incremento de identidad (HC-8). **No cumple en este paso** | El bacheo tampoco los guarda, y HC-8 los pide también para el bacheo. **No cumple en este paso** |
| 6 | Su documentación y el registro de avance están actualizados. | `README.md` y `SALIDA.md` de cada paso, este informe y esta lista. El registro de avance es del equipo. **Parcial** | Ídem. **Parcial** |

**Lo que dice la tabla.** Las dos historias quedan **aceptadas** y **no terminadas**. La aceptación es el punto 1 sin la demostración. Faltan la demostración ante un compañero (1), la revisión, la integración y el arranque desde cero (4), y la fecha y el autor (5). El 6 queda a medias.

**Las dos preguntas que esta lista responde:**
- ¿Qué caso falla si el criterio no se cumple? Ver la falla provocada C de `SALIDA.md`: sin la regla del rango del bacheo fallan los casos de TC-502, y HC-5 deja de estar aceptada.
- ¿Qué punto de terminado no puedo mostrar hoy? El 1 (sin la demostración), el 4 y el 5.
```

Dos cosas de la lista que hay que leer con cuidado. La columna «El punto» copia el texto del Plan tal cual, el de la parte 2, como pide la lista de verificación del anexo: un resumen con palabras propias cambiaría lo que se acordó. Y la fila 2 da «Cumple» leyendo «la capa de aplicación» como el centro de la arquitectura de la guía 1, Domain y Application juntos: las reglas de la entidad (el formato del código, el rango del bacheo) viven en Domain, y las que piden que la ruta o el tramo existan, en el caso de uso, en Application. Con la lectura literal del Plan, sólo las segundas estarían en la capa de aplicación. Es la misma lectura de [U-N5.2](#u-n5-2), que ejercita el punto 2 con una regla de cada capa.

El punto 5 es el que más enseña: la fecha y el autor sin suplantación son una historia propia, HC-8, que se resuelve en la guía 1 ([T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->, con EJ-N3.15). El paso de la cadena que este capítulo prueba, EJ-N4.11, todavía no los tiene, y la lista lo dice en lugar de esconderlo; la integración del caso los junta en su incremento de identidad.

**La falla provocada C: una regla rota.** Responde la primera pregunta de la lista: ¿qué caso falla si el criterio no se cumple? En una copia de EJ-N4.11, la regla «el bacheo tiene que estar dentro del tramo» se apaga reemplazando su condición por `if (false)`, y se corre todo otra vez (`SALIDA.md`, «Las órdenes de las fallas»). La orden edita el código de EJ-N4.11: hacela sobre una copia del repositorio, o deshacé el cambio al terminar. El `sed` se hace desde la carpeta del ejemplo; `bash correr-aceptacion.sh` necesita el SDK y la base, así que corre dentro del contenedor `pruebas`, con la base levantada, como la corrida de [T-N5.6.4](#t-n5-6-4).

```bash
sed -i 's/if (progresivaKm < tramo.ProgresivaOrigenKm || progresivaKm > tramo.ProgresivaDestinoKm)/if (false)/' \
  ../../01-Clean/EJ-N4.11-Alta-Bacheo/src/EJ-N4.11.Tramos.Domain/Bacheo.cs
bash correr-aceptacion.sh
```

El cambio, tal como lo muestra la salida:

```diff
-        if (progresivaKm < tramo.ProgresivaOrigenKm || progresivaKm > tramo.ProgresivaDestinoKm)
+        if (false)
             throw new DomainException(
                 $"El bacheo tiene que estar dentro del tramo: entre {tramo.ProgresivaOrigenKm} y {tramo.ProgresivaDestinoKm} km.",
                 nameof(ProgresivaKm));
```

Un tramo de la salida (`SALIDA.md`, paso 5, corrido antes de sumar el caso nuevo de TC-201); lo omitido son las otras pruebas que fallan, las pilas de llamadas y la compilación:

```text
== N4.11-Domain
  Failed Un_bacheo_fuera_del_tramo_se_rechaza(13.0d) [< 1 ms]
  Error Message:
     Assert.That(caughtException, expression)
  Expected: <Tramos.Domain.DomainException>
  But was:  null
Failed!  - Failed:     3, Passed:    49, Skipped:     0, Total:    52, Duration: 100 ms - Tramos.Domain.Tests.dll (net10.0)
== N4.11-Application
Failed!  - Failed:     1, Passed:    16, Skipped:     0, Total:    17, Duration: 111 ms - Tramos.Application.Tests.dll (net10.0)
== N4.11-WebAPI
Failed!  - Failed:     1, Passed:    27, Skipped:     0, Total:    28, Duration: 19 s - Tramos.WebAPI.Tests.dll (net10.0)
== N5.9-Aceptacion
> POST /api/bacheos
> {"tramo":"RN99990020","progresivaKm":13,"areaM2":1.80}
< 201 Created
< Location: http://localhost/api/bacheos/c96d68bf-3dbd-42b1-815d-23819119a371

  Failed TC502_Una_progresiva_fuera_del_tramo_se_rechaza_diciendo_entre_que_progresivas [4 s]
  Error Message:
     Assert.That(estado, Is.EqualTo(HttpStatusCode.UnprocessableEntity))
  Expected: UnprocessableEntity
  But was:  Created
== informe
HC-2: aceptada (6 de 6 criterios)
HC-5: NO aceptada: HC-5.2 falla
rc=1
```

Sin la regla, la API acepta un bacheo en el km 13 de un tramo que termina en el 12,5 y responde 201. Fallan las cuatro pruebas de TC-502, en tres niveles, y HC-5 deja de estar aceptada; HC-2 no se entera, porque ninguno de sus criterios depende de esa regla. Fallan además dos pruebas de Domain que la matriz no nombra (`Un_bacheo_fuera_del_tramo_se_rechaza(-0.001d)` y `Una_progresiva_que_no_cumple_se_rechaza_y_nombra_la_progresiva(13.0d, …)`): la matriz va del criterio al caso y no tiene por qué listar todas las pruebas de la suite.

#### 5. Preguntas guía

- ¿Qué punto de terminado no podés mostrar hoy para HC-5, y qué tendría que pasar para poder mostrarlo?
  *Pista:* las filas 1, 4 y 5 de `Definicion-De-Terminado.md`, en la parte 4.
- Si alguien rompiera la regla más importante del bacheo, ¿qué prueba fallaría, y qué diría el informe?
  *Pista:* la falla provocada C, en la parte 4.
- HC-5 está aceptada. ¿Por qué no está terminada?
  *Pista:* «Lo que dice la tabla», en la parte 4, y el «qué no es» de la parte 2.
- El punto 3 dice «recién entonces se construye su pantalla». ¿Por qué el repositorio no alcanza para mostrarlo en HC-5?
  *Pista:* la fila 3 de la tabla, columna de HC-5.
- ¿Por qué falla HC-5 y no HC-2 cuando se rompe la regla del rango?
  *Pista:* el último párrafo de la parte 4 y los criterios de HC-2 en `criterios.psv` ([T-N5.6.1](#t-n5-6-1)).
- ¿Cuándo no aplica? A una tarea que no es una historia (subir la versión de un paquete, por ejemplo): no tiene criterios de aceptación, y el punto 1 no se puede recorrer; los demás siguen sirviendo como lista de control (criterio de esta guía).
  *Pista:* el texto del punto 1 en la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «HC-5: terminada; 102 pruebas en verde» | Una fila por punto, con la evidencia y el veredicto de cada uno |
| «Punto 4: cumple», sin decir dónde se ve | «Punto 4: no se puede mostrar desde el repo; lo hace el equipo» |
| El punto 5 se omite porque el paso de la cadena no lo hace | «Punto 5: no cumple en este paso; lo suma EJ-N3.15 y lo junta la integración» |

**Antipatrones.**
- **Terminado = compila y pasa.** Deja afuera cuatro de los seis puntos.
- **Terminado = aceptado.** La aceptación es el punto 1; las dos historias del ejemplo están aceptadas y no terminadas.
- **Ajustar la definición para cerrar la historia.** La definición la acordó el equipo antes de construir; si un punto no se puede cumplir, se dice, y se decide con quien la acordó.
- **Marcar «cumple» lo que hace una persona sin dejar rastro.** La demostración ante un compañero y la revisión dejan evidencia sólo si alguien la registra: la firma del informe de [T-N5.6.4](#t-n5-6-4) o la revisión de la integración.

**Puntos clave.**
- Terminada es cumplir los seis puntos acordados, no pasar las pruebas.
- Cada punto lleva su evidencia; lo que no se puede mostrar se dice.
- Romper una regla a propósito muestra qué caso protege cada criterio.

#### 7. Anexo

`Definicion-De-Terminado.md` de EJ-N5.9 sirve de plantilla para cualquier historia. Sus columnas, con la pregunta que completa cada una:

| Columna | Pregunta que la completa |
| --- | --- |
| # y el punto | ¿Qué dice el punto, con las palabras de la definición acordada? |
| Una columna por historia | ¿Qué evidencia hay hoy para esta historia, y dónde se ve? |
| El veredicto, en negrita, al final de cada celda | ¿Cumple, no cumple, parcial, pendiente o no se puede mostrar desde el repositorio? |
| «Lo que dice la tabla» | ¿Qué historias quedan aceptadas, cuáles terminadas, y qué falta para cada una? |
| «Las dos preguntas» | ¿Qué caso falla si un criterio no se cumple, y qué punto no se puede mostrar hoy? |

**Lista de verificación.**
- [ ] Están los seis puntos, con el texto de la definición acordada.
- [ ] Cada celda dice su evidencia y su veredicto.
- [ ] Lo que hace una persona y no deja rastro en el repositorio dice «no se puede mostrar desde el repo».
- [ ] La tabla distingue «aceptada» de «terminada».

**Fuentes.**
- *The Scrum Guide*, Ken Schwaber y Jeff Sutherland, noviembre de 2020: <https://scrumguides.org/scrum-guide.html>, «Commitment: Definition of Done». Consultada el 2026-12-09.
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/Definicion-De-Terminado.md` y su `SALIDA.md` (paso 5); `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/src/EJ-N4.11.Tramos.Domain/Bacheo.cs`, en `aa7a889`.

<a id="t-n5-6-4"></a>
### T-N5.6.4 Aceptación del compromiso

Marca PPS: esencial · Escenarios: E2, E7 · Ejemplos: EJ-N5.9 (AC, ver [T-N5.6.1](#t-n5-6-1)) · EJ-N5.10 (AC: el apartado de usabilidad del informe; se presenta en [T-N5.7.2](#t-n5-7-2))

#### 1. Resumen ejecutivo

**Qué se aprende.** A ejecutar la prueba de aceptación de las historias del compromiso, con cada prueba vinculada a su historia y a su criterio, y a dejar el resultado en un informe que dice, historia por historia, si queda aceptada.

**Qué se necesita.** La matriz y los casos de [T-N5.6.1](#t-n5-6-1), y la base de las pruebas en un contenedor, como en [U-N5.3](#u-n5-3).

La tarea 8 del Plan de Trabajo pide «Ejecutar las pruebas de aceptación del criterio de cierre del compromiso, con cada prueba vinculada a su historia», y su entregable incluye un «informe de pruebas de aceptación y de usabilidad»<!-- etapa 6: FPT:L757, L764 -->. El Plan dice además que «El criterio de cierre del compromiso es la prueba de aceptación del plan»<!-- etapa 6: FPT:L1566-L1567 -->: esta prueba es la que dice si el compromiso se cumplió. Esta sección corre la aceptación de HC-2 y HC-5 con un guion, genera el informe desde los resultados y muestra por qué «todo en verde» no alcanza para firmarlo. El Plan no pide automatizarla: el ejemplo la automatiza porque así el informe no se puede desincronizar de la corrida, y la misma tabla se puede llenar a mano. `TCS` da el criterio para decidirlo caso por caso, en «Manual o automatizado»: se automatiza lo que «Se ejecuta en cada versión (regresión)» y lo que «se juzga por comparación mecánica»; queda manual lo que se ejecuta una vez, o cuando «El juicio es perceptual: estética, tono, comodidad» (`TCS` §4.4, L170-L171). La parte de usabilidad del informe es de [U-N5.7](#u-n5-7).

#### 2. Definición

**¿Cómo muestro, al cerrar el compromiso, que cada historia cumple lo acordado?**

**Respuesta: ejecutando de una vez los casos de todos los criterios de todas las historias del compromiso, cada prueba vinculada a su historia y a su criterio, y dejando el resultado en un informe que da un veredicto por historia y lo firma quien lo validó.**

Resuelve que el cierre del compromiso se decida con un documento y no con una impresión. En el ejemplo, cada criterio recibe uno de cinco veredictos, que la herramienta decide en este orden: **sin caso**, si ninguna fila de la matriz lo instrumenta; **falla**, si alguna de sus pruebas falló; **cumple**, si al menos una prueba que cubre todo su «entonces» pasó; **no corrió**, si no cumple y alguna de sus pruebas no se ejecutó o no aparece en los resultados; y **parcial**, si todas sus pruebas pasaron pero ninguna cubre todo. Una historia queda **aceptada** si todos sus criterios cumplen (`README.md` de EJ-N5.9, «Cómo se juzga»). **Qué no es:** la demostración de una historia ante un compañero, que es el punto 1 de la definición de terminado ([T-N5.6.3](#t-n5-6-3)) y se hace cada vez que una historia se termina; la aceptación del compromiso se ejecuta al cierre, sobre todas juntas. Tampoco es el plan de pruebas: «El plan se escribe antes; el informe de ejecución dice qué pasó» (`TPL` §2, L48). Y no es la suite en verde: la falla provocada A de la parte 4 tiene todo en verde y ninguna historia aceptada.

**¿Dónde queda escrito a qué historia responde cada prueba?**

**Respuesta: en un vínculo que viaja con la prueba, como una propiedad en el código, o en una fila de la matriz que nombra la prueba; el informe lee ese vínculo, no el nombre del método.**

Resuelve la exigencia del Plan de «cada prueba vinculada a su historia». `TCS` recomienda que el vínculo viva en el código: «La matriz se mantiene barata si el enlace vive en el propio caso y en el código de la prueba —un atributo `[Trait("RF", "RF-014")]` en xUnit— y la tabla se genera» (`TCS` §4.2, L121). En NUnit, el atributo equivalente es `[Property]`. EJ-N5.9 usa los dos caminos: las cinco pruebas nuevas llevan `[Property("Historia", …)]`, `[Property("Criterio", …)]` y `[Property("Caso", …)]`, y las de EJ-N4.11, que son un paso cerrado de la cadena y no se editan, se vinculan por su fila en `matriz.psv`. En la corrida, el informe encontró todas las pruebas por la matriz, no por las propiedades. Las propiedades sirven para filtrar: `dotnet test tests/EJ-N5.9.Aceptacion.Tests --no-build --filter "Historia=HC-2"` corrió 4 de las 5 pruebas de la suite, las de TC-201, TC-203, TC-206 y TC-207, y dejó afuera la de TC-502, que es de HC-5 (`SALIDA.md`, corrida del 2026-12-10). **Qué no es:** el nombre del método. Un nombre que dice «HC-2» se rompe al renombrar la prueba, y nadie lo nota hasta el cierre.

Un término de apoyo. Un **archivo `.trx`** es el archivo de resultados que deja `dotnet test` con `--logger trx`: un XML con una línea por prueba, su nombre y su resultado (`Passed`, `Failed`, `NotExecuted`).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | HC-2 en el informe: seis criterios con su veredicto | — |
| E2 | HC-5 en el informe: cuatro criterios con su veredicto | — |
| E3 | En los Bloques: quien sigue por encima del mínimo ejecuta, «en la aceptación que sigue al Bloque 2», las del criterio de cierre de la etapa base completa<!-- etapa 6: FPT:L759-L760 --> | C3: compromiso o Bloques |
| E4 | La aceptación del compromiso se corre en el cierre desde cero: el ejemplo levanta la base vacía y la borra al terminar (`down -v`) | — |
| E5, E6 | No aplica: son de la extensión opcional, fuera del compromiso | — |
| E7 | El informe cierra el recorrido que E7 abre: del problema a las tareas y de las tareas a la aceptación | C1, abajo |

En C1, con el método tradicional el informe va por historia, como aquí. Con SDD, las mismas pruebas se vinculan además al criterio de la especificación, y la verificación contra la spec se arma en la guía 5 ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N5.9 (AC, ver [T-N5.6.1](#t-n5-6-1)).** Esta sección usa la corrida de aceptación, el informe que deja y la falla provocada A. Los archivos que la arman son de apoyo: van enteros para que la corrida se pueda repetir.

**La clave de la base, fuera del repositorio.** `.env.example`, completo. Las claves van en un `.env` que no se versiona: se copia a `.env` y se pone una clave propia; los valores de ejemplo son ILUSTRATIVOS; en `VERSION_DEL_CODIGO` va la revisión del código, que sale en el informe:

```bash
# Copiar a .env (que no se sube) y poner una clave propia. La usan la base y la cadena de conexión de las pruebas.
POSTGRES_PASSWORD=cambiar-esta-clave
# Usuario y grupo con que corre el SDK, para que bin/ y obj/ queden a tu nombre: el resultado de `id -u`:`id -g`.
UID_GID=1000:1000
# La revisión del código sobre la que corre la aceptación; el informe la muestra. El resultado de `git rev-parse --short HEAD`.
VERSION_DEL_CODIGO=
```

**La base y el SDK, juntos.** `compose.yaml`, completo. El servicio `db` es la base de las pruebas, con su volumen en `/var/lib/postgresql`; `pruebas` es el SDK, que espera a que la base responda, monta el repositorio entero (el ejemplo usa EJ-N4.11 por ruta relativa) y corre el guion:

```yaml
# La base de las pruebas y el SDK, juntos. Desde esta carpeta, con un .env al lado (copia de .env.example):
#   docker compose up -d db
#   docker compose run --rm pruebas        # corre correr-aceptacion.sh
#   docker compose down -v                 # apaga y borra la base
# El repo entero se monta en /repo: la prueba de aceptación usa EJ-N4.11 por ruta relativa.
services:
  db:
    image: postgis/postgis:18-3.7
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?falta POSTGRES_PASSWORD en .env}
    volumes:
      - base:/var/lib/postgresql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 2s
      retries: 30

  pruebas:
    image: mcr.microsoft.com/dotnet/sdk:10.0.403
    depends_on:
      db:
        condition: service_healthy
    user: "${UID_GID:-1000:1000}"
    working_dir: /repo/Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion
    volumes:
      - ../../..:/repo
    environment:
      HOME: /tmp
      DOTNET_NOLOGO: "1"
      DOTNET_CLI_TELEMETRY_OPTOUT: "1"
      ConnectionStrings__TramosPruebas: "Host=db;Port=5432;Database=tramos_pruebas;Username=postgres;Password=${POSTGRES_PASSWORD}"
      IMAGEN_DE_LA_BASE: postgis/postgis:18-3.7
      # La revisión del código, para el informe. Sale del .env o de la terminal; sin ella, el informe dice «sin dato».
      VERSION_DEL_CODIGO: ${VERSION_DEL_CODIGO:-sin dato}
    command: ["bash", "correr-aceptacion.sh"]

volumes:
  base:
```

**La corrida.** `correr-aceptacion.sh`, completo. Corre las cuatro suites, cada una con su `.trx`, y después la herramienta del informe. No corta si una suite falla: el informe tiene que ver también lo que falló.

```bash
#!/usr/bin/env bash
# La corrida de aceptación: las suites que nombra matriz.psv, un .trx por suite, y después la matriz y el informe.
# Se corre dentro del SDK, con la base de las pruebas a mano (ver compose.yaml). Sale con lo que diga el informe:
# 0 si todas las historias quedan aceptadas, 1 si no.
set -uo pipefail

AQUI=$(cd "$(dirname "$0")" && pwd)
CADENA="$AQUI/../../01-Clean/EJ-N4.11-Alta-Bacheo"
RESULTADOS="${RESULTADOS:-$AQUI/resultados}"
: "${ConnectionStrings__TramosPruebas:?falta la variable ConnectionStrings__TramosPruebas: la base de las pruebas}"

rm -rf "$RESULTADOS" && mkdir -p "$RESULTADOS"

suite() {   # suite <nombre> <proyecto> [argumentos de dotnet test]
  local nombre=$1 proyecto=$2; shift 2
  echo "== $nombre"
  dotnet test "$proyecto" --logger "trx;LogFileName=$nombre.trx" --results-directory "$RESULTADOS" "$@"
  echo "== $nombre: rc=$?"
}

suite N4.11-Domain      "$CADENA/tests/EJ-N4.11.Tramos.Domain.Tests"
suite N4.11-Application "$CADENA/tests/EJ-N4.11.Tramos.Application.Tests"
suite N4.11-WebAPI      "$CADENA/tests/EJ-N4.11.Tramos.WebAPI.Tests" --filter "Category=Base"
suite N5.9-Aceptacion   "$AQUI/tests/EJ-N5.9.Aceptacion.Tests" --logger "console;verbosity=detailed"

echo "== informe"
dotnet run --project "$AQUI/src/EJ-N5.9.Informe" -- \
  --criterios "$AQUI/criterios.psv" --matriz "${MATRIZ:-$AQUI/matriz.psv}" \
  --resultados "$RESULTADOS" --salida "${SALIDA:-$AQUI}" \
  --compromiso "HC-2 y HC-5 del caso de estudio (ILUSTRATIVO)" \
  --version "${VERSION_DEL_CODIGO:-sin dato}" --entorno "SDK $(dotnet --version); base: ${IMAGEN_DE_LA_BASE:-sin dato}"
```

La suite `N4.11-WebAPI` corre con `--filter "Category=Base"`, las pruebas de la API que necesitan la base. La suite de aceptación imprime cada pedido con su respuesta (`--logger "console;verbosity=detailed"`).

**La herramienta del informe.** `src/EJ-N5.9.Informe/Program.cs`, en la carpeta del ejemplo. Lee `criterios.psv`, `matriz.psv` y los `.trx`, y escribe `Matriz-Criterio-Caso.md` e `Informe-De-Aceptacion.md`. La regla de los veredictos está en `Juzgar`; la que decide qué prueba del `.trx` corresponde a qué fila de la matriz, en `Corresponde`. Un criterio de la matriz que no está en `criterios.psv` corta la herramienta con código 2: es un error de quien escribió la matriz, no un resultado. Aquí van las dos reglas; el resto del archivo arma los documentos.

```csharp
// src/EJ-N5.9.Informe/Program.cs (fragmento)
static bool Corresponde(Fila fila, Prueba prueba)
{
    if (prueba.Suite != fila.Suite) return false;
    var n = prueba.Nombre;
    var i = n.IndexOf(fila.Prueba, StringComparison.Ordinal);
    if (i < 0 || (i > 0 && n[i - 1] != '.')) return false;
    var fin = i + fila.Prueba.Length;
    if (fin < n.Length && n[fin] != '(') return false;
    return fila.Argumento == "" || n[fin..].Contains(fila.Argumento, StringComparison.Ordinal);
}

static Veredicto Juzgar(Criterio criterio, List<Fila> filas, List<Prueba> pruebas)
{
    var suyas = filas.Where(f => f.Criterio == criterio.Id)
        .Select(f => (Fila: f, Pruebas: pruebas.Where(p => Corresponde(f, p)).ToList()))
        .ToList();
    if (suyas.Count == 0) return new("sin caso", suyas);
    if (suyas.Any(s => s.Pruebas.Any(p => p.Resultado != "Passed" && p.Resultado != "NotExecuted")))
        return new("falla", suyas);
    if (suyas.Any(s => s.Fila.CubreTodo && s.Pruebas.Count > 0 && s.Pruebas.All(p => p.Resultado == "Passed")))
        return new("cumple", suyas);
    if (suyas.Any(s => s.Pruebas.Count == 0 || s.Pruebas.Any(p => p.Resultado != "Passed")))
        return new("no corrió", suyas);
    return new("parcial", suyas);
}
```

Su `.csproj` es el de una consola de `dotnet new` para `net10.0`, sin paquetes; los dos proyectos del ejemplo están en `EJ-N5.9-Matriz-Y-Aceptacion.slnx`.

**Las órdenes.** Desde la carpeta del ejemplo, con Docker y Compose (`README.md` y `SALIDA.md`, «Qué se corrió»):

```bash
cp .env.example .env          # y poner una clave propia en POSTGRES_PASSWORD; UID_GID con `id -u`:`id -g`; VERSION_DEL_CODIGO con `git rev-parse --short HEAD`
docker compose up -d db
docker compose run --rm pruebas
docker compose down -v
```

`docker compose run --rm pruebas` corre `correr-aceptacion.sh` dentro del SDK y deja los `.trx` en `resultados/` y los dos documentos en la carpeta del ejemplo. `down -v` apaga la base y borra su volumen. Las órdenes de las fallas A y B usan `dotnet` y los `.trx` de la corrida en `resultados/`, no la base, así que corren en el mismo contenedor del SDK: se abre una terminal con `docker compose run --rm pruebas bash`, antes del `down -v`, y queda en la carpeta del ejemplo, con los cuatro `.trx` en `resultados/` (`SALIDA.md`, paso 2). La falla C repite la corrida entera, con la base.

**Resultado.** El final de la corrida (`SALIDA.md`, paso 1):

```text


Results File: /repo/Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/resultados/N5.9-Aceptacion.trx

Test Run Successful.
Total tests: 5
     Passed: 5
 Total time: 6.2836 Seconds
== N5.9-Aceptacion: rc=0
== informe
Matriz: /repo/Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/Matriz-Criterio-Caso.md
Informe: /repo/Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/Informe-De-Aceptacion.md
HC-2: aceptada (6 de 6 criterios)
HC-5: aceptada (4 de 4 criterios)
rc=0
```

Las rutas `/repo/…` son las del contenedor, que monta el repositorio entero: los `.trx` quedan en `resultados/` y los dos documentos, en la carpeta del ejemplo. Las tres suites de EJ-N4.11 terminaron antes con `Passed: 52`, `17` y `28`. El informe, en sus secciones 1, 2 y 5, es el de la misma orden corrida otra vez el 2026-12-10, con la revisión del repositorio en el `.env` y los mismos resultados (`Informe-De-Aceptacion.md`, completo en la carpeta del ejemplo; la sección 3 trae cada criterio con sus pruebas, como la matriz de [T-N5.6.1](#t-n5-6-1), y la 4 dice lo que el informe no dice):

```markdown
# Informe de pruebas de aceptación

Generado por `src/EJ-N5.9.Informe` desde la matriz y los resultados de la corrida: no se edita a mano.

## 1. Datos de la corrida

- **Compromiso:** HC-2 y HC-5 del caso de estudio (ILUSTRATIVO).
- **Versión del código:** d8f1763.
- **Entorno:** SDK 10.0.403; base: postgis/postgis:18-3.7.
- **Fecha:** 2026-12-10 04:16 UTC.
- **Suites leídas:** N4.11-WebAPI, N4.11-Domain, N5.9-Aceptacion, N4.11-Application; 102 resultados.

## 2. Resultado por historia

| Historia | Criterios | Cumplen | Veredicto | Lo que falta |
| --- | --- | --- | --- | --- |
| HC-2 | 6 | 6 | aceptada | — |
| HC-5 | 4 | 4 | aceptada | — |

## 5. Conformidad

| Quién | Papel | Fecha | Firma |
| --- | --- | --- | --- |
| | Ejecutó las pruebas | | |
| | Validó el criterio de cierre | | |
```

«Versión del código» dice sobre qué revisión del repositorio corrió la aceptación: el informe sin ella no se puede repetir. El guion la toma de la variable `VERSION_DEL_CODIGO`, y el `compose.yaml` de arriba se la pasa al contenedor desde el `.env`; si falta, el renglón sale «sin dato», que es justo el antipatrón «el informe sin versión» de la parte 6. En la corrida capturada, el `.env` decía la revisión que da `git rev-parse --short HEAD`, y el informe la repite tal cual. La sección 5 queda en blanco a propósito: la herramienta no puede firmar. La firma de quien validó el criterio de cierre es lo que convierte el informe en la prueba de aceptación del compromiso.

**La falla provocada A: todo en verde, nada aceptado.** Con los mismos `.trx`, se genera el informe con la matriz sin las cinco filas de la suite de aceptación, la que había antes del paso 4 de [T-N5.6.1](#t-n5-6-1) (`SALIDA.md`, «Las órdenes de las fallas»):

```bash
grep -v '| N5.9-Aceptacion |' matriz.psv > /tmp/matriz-cadena.psv
mkdir -p /tmp/A
dotnet run --project src/EJ-N5.9.Informe -- --criterios criterios.psv --matriz /tmp/matriz-cadena.psv --resultados resultados --salida /tmp/A
```

```text
################ 3. Falla provocada A: la matriz sólo con las pruebas que ya tenía la cadena (sin las de EJ-N5.9)  [2026-12-10T04:17:19Z]
filas: 28 → 23
$ dotnet run --project src/EJ-N5.9.Informe -- --criterios criterios.psv --matriz /tmp/matriz-cadena.psv --resultados resultados --salida /tmp/A
An issue was encountered verifying workloads. For more information, run "dotnet workload update".
Matriz: /tmp/A/Matriz-Criterio-Caso.md
Informe: /tmp/A/Informe-De-Aceptacion.md
HC-2: NO aceptada: HC-2.1 parcial; HC-2.3 parcial; HC-2.5 parcial
HC-5: NO aceptada: HC-5.2 parcial
rc=1
```

Todas las pruebas que la matriz nombra pasaron, y ninguna historia queda aceptada: los criterios del paso 3 de [T-N5.6.1](#t-n5-6-1) quedan «parcial», y también HC-2.1, que sin la suite de aceptación sólo tiene filas «parte» (la fila de TC-201 en la API cubre «parte»). Es la corrida del 2026-12-10, con la matriz de hoy; la primera corrida de las fallas, con la fila de TC-201 en «todo», nombraba tres criterios (`SALIDA.md`). La herramienta sale con 1, así que un pipeline que la corra se pone en rojo aunque `dotnet test` haya dado verde.

**El apartado de usabilidad.** El informe del Plan es «de pruebas de aceptación y de usabilidad». El de usabilidad sale de la prueba guiada con un usuario de carga, que es EJ-N5.10 y se presenta en [T-N5.7.2](#t-n5-7-2); este ejemplo no lo usa y su informe lo dice en la sección 4.

#### 5. Preguntas guía

- ¿Qué historia del compromiso no tiene su prueba de aceptación vinculada, y cómo lo ves en el informe?
  *Pista:* la columna «Lo que falta» de la sección 2 del informe, y la falla provocada B de [T-N5.6.1](#t-n5-6-1).
- Todo lo que corrió pasó y el informe sale con 1. ¿Cómo puede ser?
  *Pista:* la falla provocada A, en la parte 4.
- ¿Dónde está escrito que `TC502_Una_progresiva_fuera_del_tramo_se_rechaza_diciendo_entre_que_progresivas` responde a HC-5, y qué pasa con el informe si renombrás el método?
  *Pista:* el segundo bloque de la parte 2 y la función `Corresponde` de `Program.cs`.
- ¿Quién firma el informe, y qué valida cada firma?
  *Pista:* la sección 5 del informe y el párrafo que la sigue, en la parte 4.
- ¿Cuándo no conviene automatizar la aceptación?
  *Pista:* `TCS` §4.4, «Manual o automatizado», y el resumen de la parte 1.
- ¿Cuándo no aplica? Antes del cierre, para una sola historia: eso es la demostración del punto 1 de terminado ([T-N5.6.3](#t-n5-6-3)).
  *Pista:* el «qué no es» del primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Aceptación: 102 pruebas en verde» | Un veredicto por historia, con el criterio que falta y por qué |
| Un informe escrito a mano después de mirar la consola | Un informe generado desde los resultados de la corrida, con su revisión del código y su entorno |
| Un informe sin firma | La conformidad con quién ejecutó, quién validó el criterio de cierre y la fecha |
| El vínculo con la historia está en el nombre del método | El vínculo está en una propiedad de la prueba o en una fila de la matriz |

**Antipatrones.**
- **El verde como cierre.** La falla A tiene todo en verde y nada aceptado.
- **El criterio que no corrió, contado como cumplido.** Una prueba que no se ejecutó no demuestra nada; el informe tiene un veredicto propio para eso, «no corrió».
- **Mezclar el plan con el informe.** `TPL` lo advierte: «Un plan que se llena de resultados deja de servir para planificar la versión siguiente» (§2, L48).
- **El informe sin versión.** Sin la revisión del código, nadie puede repetir la corrida que se firmó.

**Puntos clave.**
- La aceptación del compromiso se ejecuta al cierre, sobre todas las historias, con cada prueba vinculada a su historia.
- El informe da un veredicto por historia y lo firma una persona.
- Automatizarla es opcional; vincular cada prueba a su historia, no.

#### 7. Anexo

El formato del informe de aceptación es el que genera EJ-N5.9; no hay una plantilla aparte. Sus secciones, con la pregunta que completa cada una:

| Sección | Pregunta que la completa |
| --- | --- |
| 1. Datos de la corrida | ¿Qué compromiso, sobre qué revisión del código, en qué entorno y cuándo? ¿Qué suites se leyeron, y cuántos resultados? |
| 2. Resultado por historia | ¿Cuántos criterios cumplen, qué veredicto tiene cada historia y qué le falta? |
| 3. Criterio por criterio | ¿Qué pruebas instrumentan cada criterio, qué cubre cada una y qué resultado dio? |
| 4. Lo que este informe no dice | ¿Qué no se puede concluir de él: terminado, criterios fuera de la matriz, usabilidad? |
| 5. Conformidad | ¿Quién ejecutó, quién validó el criterio de cierre, y cuándo? |

El apartado de usabilidad, que el Plan pide en el mismo informe, se comenta en [T-N5.7.2](#t-n5-7-2). El plan de pruebas de [T-N5.7.1](#t-n5-7-1) usa este informe como criterio de salida.

**Lista de verificación.**
- [ ] Cada historia del compromiso tiene su fila en la sección 2.
- [ ] Ningún criterio queda «sin caso» o «no corrió» sin explicación.
- [ ] La revisión del código y el entorno están en la sección 1.
- [ ] La sección 5 está firmada.

**Fuentes.**
- `TPL` §2 y `TCS` §4.2 y §4.4 (ver [T-N5.6.1](#t-n5-6-1)).
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/` (`README.md`, `SALIDA.md`, `Informe-De-Aceptacion.md`, `compose.yaml`, `correr-aceptacion.sh` y `src/EJ-N5.9.Informe/`).
