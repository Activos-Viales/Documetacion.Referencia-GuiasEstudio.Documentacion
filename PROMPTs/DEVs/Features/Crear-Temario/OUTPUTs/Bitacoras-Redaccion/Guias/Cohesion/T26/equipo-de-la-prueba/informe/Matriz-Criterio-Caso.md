# Matriz criterio → caso

Generada por `src/EJ-N5.9.Informe` desde `criterios.psv` y `matriz.psv`: no se edita a mano. Se lee en las dos direcciones: de criterio a caso (¿qué quedó sin cubrir?) y de caso a criterio (¿qué se rompe si cambio esta regla?).

| Criterio | Casos | Niveles | Cobertura |
| --- | --- | --- | --- |
| HC-1.1 | TC-101 | integración: API y PostGIS, sistema: compose | cubierto |
| HC-1.2 | TC-102 | integración: API y PostGIS | cubierto |
| HC-2.1 | TC-201 | integración: API y PostGIS, unitaria: Application | cubierto |
| HC-2.2 | TC-202 | integración: API y PostGIS, unitaria: Application | cubierto |
| HC-2.3 | TC-203 | unitaria: Domain, integración: API y PostGIS | cubierto |
| HC-2.4 | TC-204, TC-205 | integración: API y PostGIS, unitaria: Domain | cubierto |
| HC-2.5 | TC-206, TC-207 | integración: API y PostGIS | cubierto |
| HC-2.6 | TC-208 | integración: API y PostGIS, unitaria: Application | cubierto |
| HC-3.1 | TC-301 | integración: API y PostGIS | cubierto |
| HC-3.2 | TC-302 | integración: API y PostGIS | cubierto |
| HC-3.3 | TC-303 | integración: API y PostGIS | cubierto |
| HC-4.1 | TC-401 | integración: API y PostGIS | cubierto |
| HC-4.2 | TC-402 | integración: API y PostGIS | cubierto |
| HC-5.1 | TC-501 | integración: API y PostGIS, unitaria: Application, unitaria: Domain | cubierto |
| HC-5.2 | TC-502 | integración: API y PostGIS, unitaria: Domain, unitaria: Application | cubierto |
| HC-5.3 | TC-503, TC-504 | integración: API y PostGIS, unitaria: Domain | cubierto |
| HC-5.4 | TC-505 | integración: API y PostGIS, unitaria: Application | cubierto |
| HC-6.1 | TC-601 | integración: API y PostGIS | cubierto |
| HC-6.2 | TC-602 | integración: API y PostGIS | cubierto |
| HC-6.3 | TC-603 | integración: API y PostGIS | cubierto |
| HC-7.1 | TC-701 | integración: API y PostGIS | cubierto |
| HC-7.2 | TC-702, TC-703 | integración: API y PostGIS | cubierto |
| HC-7.3 | — | — | **sin cobertura** |
| HC-7.4 | TC-704 | integración: API y PostGIS | cubierto |
| HC-8.1 | TC-801 | integración: API y PostGIS, integración: PostGIS | cubierto |
| HC-8.2 | TC-802 | integración: API y PostGIS | cubierto |
| HC-8.3 | TC-803 | integración: API y PostGIS | **parcial** |
| HC-8.4 | TC-804, TC-805 | integración: API y PostGIS | cubierto |
| HC-9.1 | TC-901 | sistema: compose | **parcial** |
| HC-9.2 | TC-902 | sistema: compose | cubierto |
| HC-9.3 | TC-903, TC-904 | integración: PostGIS, sistema: compose | cubierto |
| RNF-M.1 | TC-M01 | arquitectura | **parcial** |

## HC-1

**HC-1.1.** Dado el conjunto de ejemplo, cuando pido las rutas de la zona 1, entonces veo RN9999 y RN9998, y no veo RH0001.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-101 | las rutas de la zona 1, con la sesión de nivel 1: RN9998 y RN9999, y no RH0001 | integración: API y PostGIS | todo | `ID1-WebAPI` · `HC1_las_rutas_de_la_zona_1_son_RN9998_y_RN9999_y_no_RH0001` |
| TC-101 | lo mismo en el sistema recién levantado, por la API publicada | sistema: compose | todo | `ID1-PostGIS` · `HC9_las_rutas_de_la_zona_1_el_alta_la_modificacion_y_la_consulta_de_un_tramo_funcionan` |

**HC-1.2.** Dado cualquier usuario, de consulta o de carga, cuando intenta crear, cambiar o borrar una zona o una ruta, entonces el sistema lo rechaza porque esa operación no existe: en esta versión, zonas y rutas son de sólo lectura para todos y la API no publica su alta, su cambio ni su baja (matriz).

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-102 | crear, cambiar o borrar una zona o una ruta: 405 para el nivel 1 y el 2, y zonas y rutas quedan como estaban | integración: API y PostGIS | todo | `ID1-WebAPI` · `HC1_crear_cambiar_o_borrar_una_zona_o_una_ruta_no_existe_405_para_los_dos_niveles` |

## HC-2

**HC-2.1.** Dado que la ruta RN9999 existe y el código RN99990040 no está usado, cuando doy de alta ese tramo, pavimentado, de 20 a 31,5 km, entonces queda registrado y puedo consultarlo.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-201 | el alta válida responde 201 y la consulta de esa ubicación responde 200 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200` |
| TC-201 | el caso de uso guarda el tramo, confirma una vez y devuelve su id | unitaria: Application | parte: no consulta lo guardado | `ID1-Application` · `El_alta_valida_guarda_el_tramo_confirma_una_vez_y_devuelve_su_id` |

**HC-2.2.** Dado que RN99990040 ya existe, cuando intento darlo de alta otra vez, entonces el sistema lo rechaza y dice que el código ya existe.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-202 | el mismo código otra vez: 422 con «Ya existe un tramo con el código RN99990040.» y un solo tramo en la base | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_mismo_codigo_otra_vez_422_lo_rechaza_el_caso_de_uso` |
| TC-202 | el caso de uso rechaza el código repetido y no guarda | unitaria: Application | todo | `ID1-Application` · `El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada` |

**HC-2.3.** Dado un código que no respeta el formato, como RX12, cuando intento el alta, entonces el sistema lo rechaza y dice cuál es el formato esperado.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-203 | RX12: el dominio lo rechaza | unitaria: Domain | parte: no mira el mensaje | `ID1-Domain` · `Un_codigo_con_otro_formato_se_rechaza` ("RX12") |
| TC-203 | RX12: la API responde 422 | integración: API y PostGIS | parte: no mira el mensaje | `ID1-WebAPI` · `Un_codigo_con_otro_formato_422_lo_rechaza_el_dominio` |
| TC-203 | RX12: 422 y el mensaje dice el formato esperado (RN, RH o RI) | integración: API y PostGIS | todo | `ID1-WebAPI` · `TC203_Un_codigo_con_otro_formato_se_rechaza_diciendo_el_formato_esperado` |

**HC-2.4.** Dada una progresiva de destino igual o menor que la de origen, cuando intento el alta, entonces el sistema la rechaza.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-204 | destino menor que el origen: 422 y nada en la base | integración: API y PostGIS | parte: no prueba el destino igual al origen | `ID1-WebAPI` · `Destino_menor_que_el_origen_422_lo_rechaza_el_dominio` |
| TC-204 | destino menor que el origen (20 → 12,5): el dominio lo rechaza | unitaria: Domain | parte: no prueba el destino igual al origen | `ID1-Domain` · `Crear_con_el_destino_antes_del_origen_se_rechaza` (12.5) |
| TC-205 | destino igual al origen (10 → 10), el borde: el dominio lo rechaza | unitaria: Domain | todo | `ID1-Domain` · `Crear_con_el_destino_antes_del_origen_se_rechaza` (10.0) |

**HC-2.5.** Dado un pedido al que le falta un dato, o con una superficie que no está en el catálogo, cuando intento el alta, entonces el sistema lo rechaza sin guardar nada.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-206 | falta la progresiva de destino: 400 | integración: API y PostGIS | parte: no mira que no se guardó nada | `ID1-WebAPI` · `Falta_un_dato_400_sin_llegar_a_la_accion` |
| TC-206 | falta la progresiva de destino: 400 y ningún tramo RN99990040 en la base | integración: API y PostGIS | todo | `ID1-WebAPI` · `Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada` (TC-206) |
| TC-207 | superficie fuera del catálogo (Ripio, pavimentada): 400 | integración: API y PostGIS | parte: no mira que no se guardó nada | `ID1-WebAPI` · `Una_superficie_fuera_del_catalogo_400` |
| TC-207 | superficie Ripio: 400 y ningún tramo RN99990040 en la base | integración: API y PostGIS | todo | `ID1-WebAPI` · `Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada` (TC-207) |

**HC-2.6.** Dado un código cuya ruta no existe, como RN12340010, cuando intento el alta, entonces el sistema lo rechaza como una regla más del alta, igual que el código repetido.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-208 | RN12340010: 422 con «La ruta RN1234 no existe.» y nada en la base | integración: API y PostGIS | todo | `ID1-WebAPI` · `Una_ruta_que_no_existe_422_lo_rechaza_el_caso_de_uso_sin_escribir` |
| TC-208 | el caso de uso rechaza la ruta que no existe y no guarda | unitaria: Application | todo | `ID1-Application` · `El_alta_en_una_ruta_que_no_existe_se_rechaza_y_no_guarda_nada` |

## HC-3

**HC-3.1.** Dado el tramo RN99990020, cuando lo pido, entonces veo su identificador, su código, su superficie como palabra del catálogo y sus dos progresivas, y nada más.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-301 | la consulta por id publica sólo los campos decididos, con su tipo y la superficie como palabra | integración: API y PostGIS | todo | `ID1-WebAPI` · `La_consulta_por_id_publica_solo_los_campos_decididos_con_su_tipo` |

**HC-3.2.** Dado un identificador que no existe, cuando lo pido, entonces el sistema responde que no lo encontró.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-302 | un id que no existe: 404 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Un_id_que_no_existe_404` |

**HC-3.3.** Dada la ruta RN9999, cuando pido sus tramos, entonces veo RN99990020 y RN99990030.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-303 | los tramos de RN9999 son RN99990020 y RN99990030, con los campos decididos | integración: API y PostGIS | todo | `ID1-WebAPI` · `Los_tramos_de_una_ruta_publican_solo_los_campos_decididos_con_su_tipo` |

## HC-4

**HC-4.1.** Dado el tramo RN99990030, cuando cambio su superficie a pavimentada, entonces la consulta muestra la superficie nueva.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-401 | modificar la superficie: 204 y la consulta muestra la nueva | integración: API y PostGIS | todo | `ID1-WebAPI` · `Modificar_la_superficie_204_y_la_consulta_muestra_la_nueva` |

**HC-4.2.** Dado un cambio que rompe una regla del diccionario, como un destino menor que el origen, cuando lo guardo, entonces el sistema lo rechaza y el tramo queda como estaba.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-402 | destino menor que el origen al modificar: 422 con el dato y el tramo queda como estaba | integración: API y PostGIS | todo | `ID1-WebAPI` · `Modificar_con_destino_menor_que_origen_422_con_el_dato_y_el_tramo_queda_como_estaba` |

## HC-5

**HC-5.1.** Dado el tramo RN99990020, de 0 a 12,5 km, cuando doy de alta un bacheo en el km 3,25 con 1,80 m², entonces queda registrado como detectado y colgado de ese tramo.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-501 | el alta válida responde 201 y la consulta lo muestra detectado en RN99990020 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Alta_valida_201_y_la_consulta_lo_muestra_detectado_en_su_tramo` |
| TC-501 | el caso de uso guarda el bacheo detectado en su tramo y confirma una vez | unitaria: Application | todo | `ID1-Application` · `El_alta_valida_guarda_el_bacheo_detectado_en_su_tramo_y_confirma_una_vez` |
| TC-501 | el bacheo del conjunto de ejemplo nace detectado y colgado de su tramo | unitaria: Domain | parte: crea el bacheo, no lo registra | `ID1-Domain` · `El_bacheo_del_conjunto_de_ejemplo_nace_detectado_y_colgado_de_su_tramo` |

**HC-5.2.** Dada una progresiva fuera del tramo, como el km 13, cuando intento el alta, entonces el sistema la rechaza y dice entre qué progresivas tiene que estar.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-502 | km 13: 422 con el dato progresivaKm y un mensaje que empieza «… entre » | integración: API y PostGIS | parte: no mira entre qué progresivas | `ID1-WebAPI` · `Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir` ("13") |
| TC-502 | km 13: el dominio lo rechaza | unitaria: Domain | parte: no mira el mensaje | `ID1-Domain` · `Un_bacheo_fuera_del_tramo_se_rechaza` (13) |
| TC-502 | km 13: el caso de uso no guarda ni confirma | unitaria: Application | parte: no mira el mensaje | `ID1-Application` · `Una_regla_del_bacheo_rota_no_guarda_ni_confirma` ("ProgresivaKm") |
| TC-502 | km 13: 422 y el mensaje dice las dos progresivas del tramo (0 y 12,5) | integración: API y PostGIS | todo | `ID1-WebAPI` · `TC502_Una_progresiva_fuera_del_tramo_se_rechaza_diciendo_entre_que_progresivas` |

**HC-5.3.** Dada un área de cero o negativa, cuando intento el alta, entonces el sistema la rechaza.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-503 | área 0: 422 con el dato areaM2 y nada en la base | integración: API y PostGIS | parte: no prueba un área negativa | `ID1-WebAPI` · `Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir` ("0","areaM2") |
| TC-504 | área 0 y área -1: el dominio las rechaza, al crear y al corregir | unitaria: Domain | todo | `ID1-Domain` · `Un_area_que_no_es_mayor_que_cero_se_rechaza_al_crear_y_al_corregir` |

**HC-5.4.** Dado un tramo que no existe, cuando intento el alta, entonces el sistema la rechaza.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-505 | RN99990099: 422 con «No existe el tramo RN99990099.» y nada en la base | integración: API y PostGIS | todo | `ID1-WebAPI` · `Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir` ("RN99990099") |
| TC-505 | el caso de uso rechaza el tramo que no existe, o mal escrito, nombrándolo, y no guarda | unitaria: Application | todo | `ID1-Application` · `Un_tramo_que_no_existe_o_mal_escrito_se_rechaza_nombrando_el_tramo_y_no_se_guarda` |

## HC-6

**HC-6.1.** Dado el bacheo del conjunto de ejemplo, cuando corrijo su área a 2,10 m², entonces la consulta muestra el área nueva.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-601 | corregir el área a 2,10: 204 y la consulta muestra el área nueva | integración: API y PostGIS | todo | `ID1-WebAPI` · `Corregir_el_area_a_2_10_204_y_la_consulta_muestra_el_area_nueva` |

**HC-6.2.** Dado un bacheo detectado, cuando lo marco reparado, entonces su estado pasa a reparado.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-602 | marcar reparado: 204 y el bacheo queda «Reparado» | integración: API y PostGIS | todo | `ID1-WebAPI` · `Marcar_reparado_204_y_otra_vez_422_con_el_dato_estado` |

**HC-6.3.** Dado un bacheo ya reparado, cuando intento marcarlo reparado otra vez, entonces el sistema lo rechaza.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-603 | marcarlo reparado otra vez: 422 con el dato estado, «El bacheo ya está reparado.», y sigue igual | integración: API y PostGIS | todo | `ID1-WebAPI` · `Marcar_reparado_204_y_otra_vez_422_con_el_dato_estado` |

## HC-7

**HC-7.1.** Dado un usuario de nivel 1, cuando consulta un tramo, entonces lo ve.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-701 | la fila «Consultar un tramo» de la matriz: nivel 1 → 200 (y nivel 2 → 200, sin sesión → 401) | integración: API y PostGIS | todo | `ID1-WebAPI` · `Consultar un tramo` |

**HC-7.2.** Dado un usuario de nivel 1, cuando intenta dar de alta un tramo o un bacheo por la API, entonces el sistema responde que no tiene permiso.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-702 | la fila «Dar de alta un tramo»: nivel 1 → 403 (nivel 2 → 201, sin sesión → 401), sin filas nuevas | integración: API y PostGIS | todo | `ID1-WebAPI` · `Dar de alta un tramo` |
| TC-703 | la fila «Dar de alta un bacheo»: nivel 1 → 403 (nivel 2 → 201, sin sesión → 401) | integración: API y PostGIS | todo | `ID1-WebAPI` · `Dar de alta un bacheo` |

**HC-7.3.** Dado un usuario de nivel 1 en el panel, cuando intenta la misma operación, entonces recibe la misma negativa, porque el panel pasa por la API.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |

**HC-7.4.** Dado alguien que no se identificó, cuando intenta cualquier operación, entonces el sistema le pide que se identifique.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-704 | sin sesión, cada operación que la API publica (sus endpoints, con su verbo) responde 401; sólo el ingreso queda abierto | integración: API y PostGIS | todo | `ID1-WebAPI` · `HC7_sin_sesion_toda_operacion_que_publica_la_API_responde_401` |

## HC-8

**HC-8.1.** Dado un usuario de carga identificado, cuando da de alta un tramo, entonces el tramo guarda su nombre de cuenta como autor del alta y la fecha del servidor.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-801 | el alta del tramo por la API con sesión: en la base y por la API, el autor es la cuenta de la sesión y la fecha la del servidor | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_del_tramo_queda_a_nombre_de_la_sesion_y_no_del_cuerpo` |
| TC-801 | el alta con la cuenta de la aplicación (tramos_app): autor y fecha de la base | integración: PostGIS | parte: escribe con el contexto, sin pedido ni sesión | `ID1-PostGIS` · `El_alta_y_la_modificacion_del_tramo_guardan_el_autor_de_cada_una_y_la_fecha_de_la_base` |

**HC-8.2.** Dado un pedido de alta que trae en el cuerpo otro autor, cuando se guarda, entonces el autor que queda es el de la identidad, no el del cuerpo.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-802 | un alta con «autor» y «autorDelAlta» falsos en el cuerpo queda a nombre de la sesión | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_del_tramo_queda_a_nombre_de_la_sesion_y_no_del_cuerpo` |
| TC-802 | lo mismo, en la prueba de EJ-N3.15 | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo` |

**HC-8.3.** Dado un tramo modificado, cuando lo consulto con sesión, entonces veo la fecha y el autor de la última modificación; los valores anteriores no se guardan.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-803 | la modificación del tramo: la trazabilidad por la API con sesión da el autor de la modificación y no reescribe el alta | integración: API y PostGIS | parte: la fecha se mira en la base, no en la respuesta de la API; que no se guarden los valores anteriores no se prueba | `ID1-WebAPI` · `La_modificacion_del_tramo_queda_a_nombre_de_la_sesion_y_no_reescribe_el_alta` |

**HC-8.4.** Dado un usuario de carga identificado, cuando da de alta o modifica un bacheo, entonces el bacheo guarda su nombre de cuenta y la fecha del servidor, como el tramo, y un autor que venga en el cuerpo no cuenta.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-804 | el alta del bacheo por la API con sesión: autor de la sesión, no el del cuerpo, y fecha del servidor | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_del_bacheo_queda_a_nombre_de_la_sesion_y_no_del_cuerpo` |
| TC-805 | la modificación del bacheo por la API con sesión: lo mismo, sin reescribir el alta | integración: API y PostGIS | todo | `ID1-WebAPI` · `La_modificacion_del_bacheo_queda_a_nombre_de_la_sesion_y_no_reescribe_el_alta` |

## HC-9

**HC-9.1.** Dado un clon limpio del repositorio y una computadora con contenedores y sin datos previos, cuando sigo los pasos del README, entonces la base se crea, se migra y se siembra con el conjunto de ejemplo, sin pasos a mano.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-901 | en la base recién creada están aplicadas todas las migraciones del código, en orden, y ninguna queda pendiente | sistema: compose | parte: no mira que el clon sea limpio ni que el equipo no tenga datos (eso es de PdC-1) | `ID1-PostGIS` · `HC9_la_base_nacio_con_todas_las_migraciones_aplicadas_y_ninguna_pendiente` |
| TC-901 | la semilla del catálogo v1 está en la base | sistema: compose | parte: lo mismo | `ID1-PostGIS` · `HC9_la_semilla_del_catalogo_v1_esta_en_la_base` |
| TC-901 | el conjunto de ejemplo (zonas, rutas, los dos tramos y el bacheo) está en la base | sistema: compose | parte: lo mismo | `ID1-PostGIS` · `HC9_el_conjunto_de_ejemplo_esta_en_la_base_sin_pasos_a_mano` |

**HC-9.2.** Dado el sistema recién levantado, cuando consulto las rutas de la zona 1, doy de alta un tramo con su superficie, lo modifico y lo consulto, entonces todo funciona como en HC-1 a HC-4.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-902 | por la API del sistema, con la cuenta de carga: las rutas de la zona 1, el alta de RN99989000, su modificación y su consulta | sistema: compose | todo | `ID1-PostGIS` · `HC9_las_rutas_de_la_zona_1_el_alta_la_modificacion_y_la_consulta_de_un_tramo_funcionan` |

**HC-9.3.** Dado el sistema recién levantado, cuando corro las pruebas de integración, entonces cada escritura (alta y modificación de un tramo y de un bacheo) se prueba contra PostgreSQL con PostGIS real, no contra una base simulada.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-903 | el alta y la modificación de un tramo contra el PostGIS del sistema, con la cuenta de la aplicación | integración: PostGIS | todo | `ID1-PostGIS` · `El_alta_y_la_modificacion_del_tramo_guardan_el_autor_de_cada_una_y_la_fecha_de_la_base` |
| TC-903 | el alta y la modificación de un bacheo, lo mismo | integración: PostGIS | todo | `ID1-PostGIS` · `El_alta_y_la_modificacion_del_bacheo_guardan_el_autor_de_cada_una_y_la_fecha_de_la_base` |
| TC-904 | la base es PostgreSQL 18 con PostGIS 3.7 y hace geometría: no es una base simulada | sistema: compose | todo | `ID1-PostGIS` · `HC9_la_base_es_PostgreSQL_con_PostGIS_y_no_una_simulada` |

## RNF-M

**RNF-M.1.** Dada la solución, cuando alguien agrega una referencia prohibida entre capas (el dominio a otra capa, Application a Infrastructure, el panel a algo que no sea Contracts), entonces una prueba falla: la dirección de las dependencias se comprueba con pruebas en verde en cada integración.

| Caso | Qué verifica | Nivel | Cubre | Prueba |
| --- | --- | --- | --- | --- |
| TC-M01 | Domain sólo usa la biblioteca base de .NET | arquitectura | parte: una capa | `ID1-Domain` · `El_dominio_solo_usa_la_biblioteca_base_de_NET` |
| TC-M01 | Application sólo depende de Domain | arquitectura | parte: una capa | `ID1-Application` · `Application_solo_depende_de_Domain` |
| TC-M01 | Infrastructure sólo depende de Application y Domain | arquitectura | parte: una capa | `ID1-Infrastructure` · `Infrastructure_solo_depende_de_Application_y_Domain` |
