# Informe de pruebas de aceptación

Generado por `src/EJ-N5.9.Informe` desde la matriz y los resultados de la corrida: no se edita a mano.

## 1. Datos de la corrida

- **Compromiso:** HC-1 a HC-9 del caso de estudio y RNF-M, sobre ID-1 (ILUSTRATIVO).
- **Versión del código:** sin dato.
- **Entorno:** SDK 10.0.403; base: postgis/postgis:18-3.7.
- **Fecha:** 2026-12-22 16:09 UTC.
- **Suites leídas:** ID1-WebAPI, ID1-Panel, ID1-Application, ID1-Infrastructure, ID1-Domain, ID1-PostGIS; 310 resultados.

## 2. Resultado por historia

| Historia | Criterios | Cumplen | Veredicto | Lo que falta |
| --- | --- | --- | --- | --- |
| HC-1 | 2 | 2 | aceptada | — |
| HC-2 | 6 | 6 | aceptada | — |
| HC-3 | 3 | 3 | aceptada | — |
| HC-4 | 2 | 2 | aceptada | — |
| HC-5 | 4 | 4 | aceptada | — |
| HC-6 | 3 | 3 | aceptada | — |
| HC-7 | 4 | 3 | **no aceptada** | HC-7.3: sin caso |
| HC-8 | 4 | 3 | **no aceptada** | HC-8.3: parcial |
| HC-9 | 3 | 2 | **no aceptada** | HC-9.1: parcial |
| RNF-M | 1 | 0 | **no aceptada** | RNF-M.1: parcial |

## 3. Criterio por criterio

**HC-1.1 · cumple.** Dado el conjunto de ejemplo, cuando pido las rutas de la zona 1, entonces veo RN9999 y RN9998, y no veo RH0001.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-101 | integración: API y PostGIS | todo | `ID1-WebAPI` · `HC1_las_rutas_de_la_zona_1_son_RN9998_y_RN9999_y_no_RH0001` | 1 pasó |
| TC-101 | sistema: compose | todo | `ID1-PostGIS` · `HC9_las_rutas_de_la_zona_1_el_alta_la_modificacion_y_la_consulta_de_un_tramo_funcionan` | 1 pasó |

**HC-1.2 · cumple.** Dado cualquier usuario, de consulta o de carga, cuando intenta crear, cambiar o borrar una zona o una ruta, entonces el sistema lo rechaza porque esa operación no existe: en esta versión, zonas y rutas son de sólo lectura para todos y la API no publica su alta, su cambio ni su baja (matriz).

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-102 | integración: API y PostGIS | todo | `ID1-WebAPI` · `HC1_crear_cambiar_o_borrar_una_zona_o_una_ruta_no_existe_405_para_los_dos_niveles` | 6 pasó |

**HC-2.1 · cumple.** Dado que la ruta RN9999 existe y el código RN99990040 no está usado, cuando doy de alta ese tramo, pavimentado, de 20 a 31,5 km, entonces queda registrado y puedo consultarlo.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-201 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200` | 1 pasó |
| TC-201 | unitaria: Application | parte: no consulta lo guardado | `ID1-Application` · `El_alta_valida_guarda_el_tramo_confirma_una_vez_y_devuelve_su_id` | 1 pasó |

**HC-2.2 · cumple.** Dado que RN99990040 ya existe, cuando intento darlo de alta otra vez, entonces el sistema lo rechaza y dice que el código ya existe.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-202 | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_mismo_codigo_otra_vez_422_lo_rechaza_el_caso_de_uso` | 1 pasó |
| TC-202 | unitaria: Application | todo | `ID1-Application` · `El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada` | 1 pasó |

**HC-2.3 · cumple.** Dado un código que no respeta el formato, como RX12, cuando intento el alta, entonces el sistema lo rechaza y dice cuál es el formato esperado.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-203 | unitaria: Domain | parte: no mira el mensaje | `ID1-Domain` · `Un_codigo_con_otro_formato_se_rechaza` ("RX12") | 1 pasó |
| TC-203 | integración: API y PostGIS | parte: no mira el mensaje | `ID1-WebAPI` · `Un_codigo_con_otro_formato_422_lo_rechaza_el_dominio` | 1 pasó |
| TC-203 | integración: API y PostGIS | todo | `ID1-WebAPI` · `TC203_Un_codigo_con_otro_formato_se_rechaza_diciendo_el_formato_esperado` | 1 pasó |

**HC-2.4 · cumple.** Dada una progresiva de destino igual o menor que la de origen, cuando intento el alta, entonces el sistema la rechaza.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-204 | integración: API y PostGIS | parte: no prueba el destino igual al origen | `ID1-WebAPI` · `Destino_menor_que_el_origen_422_lo_rechaza_el_dominio` | 1 pasó |
| TC-204 | unitaria: Domain | parte: no prueba el destino igual al origen | `ID1-Domain` · `Crear_con_el_destino_antes_del_origen_se_rechaza` (12.5) | 1 pasó |
| TC-205 | unitaria: Domain | todo | `ID1-Domain` · `Crear_con_el_destino_antes_del_origen_se_rechaza` (10.0) | 1 pasó |

**HC-2.5 · cumple.** Dado un pedido al que le falta un dato, o con una superficie que no está en el catálogo, cuando intento el alta, entonces el sistema lo rechaza sin guardar nada.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-206 | integración: API y PostGIS | parte: no mira que no se guardó nada | `ID1-WebAPI` · `Falta_un_dato_400_sin_llegar_a_la_accion` | 1 pasó |
| TC-206 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada` (TC-206) | 1 pasó |
| TC-207 | integración: API y PostGIS | parte: no mira que no se guardó nada | `ID1-WebAPI` · `Una_superficie_fuera_del_catalogo_400` | 2 pasó |
| TC-207 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Un_pedido_incompleto_o_fuera_del_catalogo_se_rechaza_sin_guardar_nada` (TC-207) | 1 pasó |

**HC-2.6 · cumple.** Dado un código cuya ruta no existe, como RN12340010, cuando intento el alta, entonces el sistema lo rechaza como una regla más del alta, igual que el código repetido.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-208 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Una_ruta_que_no_existe_422_lo_rechaza_el_caso_de_uso_sin_escribir` | 1 pasó |
| TC-208 | unitaria: Application | todo | `ID1-Application` · `El_alta_en_una_ruta_que_no_existe_se_rechaza_y_no_guarda_nada` | 1 pasó |

**HC-3.1 · cumple.** Dado el tramo RN99990020, cuando lo pido, entonces veo su identificador, su código, su superficie como palabra del catálogo y sus dos progresivas, y nada más.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-301 | integración: API y PostGIS | todo | `ID1-WebAPI` · `La_consulta_por_id_publica_solo_los_campos_decididos_con_su_tipo` | 1 pasó |

**HC-3.2 · cumple.** Dado un identificador que no existe, cuando lo pido, entonces el sistema responde que no lo encontró.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-302 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Un_id_que_no_existe_404` | 1 pasó |

**HC-3.3 · cumple.** Dada la ruta RN9999, cuando pido sus tramos, entonces veo RN99990020 y RN99990030.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-303 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Los_tramos_de_una_ruta_publican_solo_los_campos_decididos_con_su_tipo` | 1 pasó |

**HC-4.1 · cumple.** Dado el tramo RN99990030, cuando cambio su superficie a pavimentada, entonces la consulta muestra la superficie nueva.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-401 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Modificar_la_superficie_204_y_la_consulta_muestra_la_nueva` | 1 pasó |

**HC-4.2 · cumple.** Dado un cambio que rompe una regla del diccionario, como un destino menor que el origen, cuando lo guardo, entonces el sistema lo rechaza y el tramo queda como estaba.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-402 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Modificar_con_destino_menor_que_origen_422_con_el_dato_y_el_tramo_queda_como_estaba` | 1 pasó |

**HC-5.1 · cumple.** Dado el tramo RN99990020, de 0 a 12,5 km, cuando doy de alta un bacheo en el km 3,25 con 1,80 m², entonces queda registrado como detectado y colgado de ese tramo.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-501 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Alta_valida_201_y_la_consulta_lo_muestra_detectado_en_su_tramo` | 1 pasó |
| TC-501 | unitaria: Application | todo | `ID1-Application` · `El_alta_valida_guarda_el_bacheo_detectado_en_su_tramo_y_confirma_una_vez` | 1 pasó |
| TC-501 | unitaria: Domain | parte: crea el bacheo, no lo registra | `ID1-Domain` · `El_bacheo_del_conjunto_de_ejemplo_nace_detectado_y_colgado_de_su_tramo` | 1 pasó |

**HC-5.2 · cumple.** Dada una progresiva fuera del tramo, como el km 13, cuando intento el alta, entonces el sistema la rechaza y dice entre qué progresivas tiene que estar.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-502 | integración: API y PostGIS | parte: no mira entre qué progresivas | `ID1-WebAPI` · `Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir` ("13") | 1 pasó |
| TC-502 | unitaria: Domain | parte: no mira el mensaje | `ID1-Domain` · `Un_bacheo_fuera_del_tramo_se_rechaza` (13) | 1 pasó |
| TC-502 | unitaria: Application | parte: no mira el mensaje | `ID1-Application` · `Una_regla_del_bacheo_rota_no_guarda_ni_confirma` ("ProgresivaKm") | 1 pasó |
| TC-502 | integración: API y PostGIS | todo | `ID1-WebAPI` · `TC502_Una_progresiva_fuera_del_tramo_se_rechaza_diciendo_entre_que_progresivas` | 1 pasó |

**HC-5.3 · cumple.** Dada un área de cero o negativa, cuando intento el alta, entonces el sistema la rechaza.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-503 | integración: API y PostGIS | parte: no prueba un área negativa | `ID1-WebAPI` · `Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir` ("0","areaM2") | 1 pasó |
| TC-504 | unitaria: Domain | todo | `ID1-Domain` · `Un_area_que_no_es_mayor_que_cero_se_rechaza_al_crear_y_al_corregir` | 2 pasó |

**HC-5.4 · cumple.** Dado un tramo que no existe, cuando intento el alta, entonces el sistema la rechaza.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-505 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir` ("RN99990099") | 1 pasó |
| TC-505 | unitaria: Application | todo | `ID1-Application` · `Un_tramo_que_no_existe_o_mal_escrito_se_rechaza_nombrando_el_tramo_y_no_se_guarda` | 2 pasó |

**HC-6.1 · cumple.** Dado el bacheo del conjunto de ejemplo, cuando corrijo su área a 2,10 m², entonces la consulta muestra el área nueva.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-601 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Corregir_el_area_a_2_10_204_y_la_consulta_muestra_el_area_nueva` | 1 pasó |

**HC-6.2 · cumple.** Dado un bacheo detectado, cuando lo marco reparado, entonces su estado pasa a reparado.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-602 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Marcar_reparado_204_y_otra_vez_422_con_el_dato_estado` | 1 pasó |

**HC-6.3 · cumple.** Dado un bacheo ya reparado, cuando intento marcarlo reparado otra vez, entonces el sistema lo rechaza.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-603 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Marcar_reparado_204_y_otra_vez_422_con_el_dato_estado` | 1 pasó |

**HC-7.1 · cumple.** Dado un usuario de nivel 1, cuando consulta un tramo, entonces lo ve.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-701 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Consultar un tramo` | 1 pasó |

**HC-7.2 · cumple.** Dado un usuario de nivel 1, cuando intenta dar de alta un tramo o un bacheo por la API, entonces el sistema responde que no tiene permiso.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-702 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Dar de alta un tramo` | 1 pasó |
| TC-703 | integración: API y PostGIS | todo | `ID1-WebAPI` · `Dar de alta un bacheo` | 1 pasó |

**HC-7.3 · sin caso.** Dado un usuario de nivel 1 en el panel, cuando intenta la misma operación, entonces recibe la misma negativa, porque el panel pasa por la API.

Ningún caso de la matriz lo instrumenta.

**HC-7.4 · cumple.** Dado alguien que no se identificó, cuando intenta cualquier operación, entonces el sistema le pide que se identifique.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-704 | integración: API y PostGIS | todo | `ID1-WebAPI` · `HC7_sin_sesion_toda_operacion_que_publica_la_API_responde_401` | 1 pasó |

**HC-8.1 · cumple.** Dado un usuario de carga identificado, cuando da de alta un tramo, entonces el tramo guarda su nombre de cuenta como autor del alta y la fecha del servidor.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-801 | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_del_tramo_queda_a_nombre_de_la_sesion_y_no_del_cuerpo` | 1 pasó |
| TC-801 | integración: PostGIS | parte: escribe con el contexto, sin pedido ni sesión | `ID1-PostGIS` · `El_alta_y_la_modificacion_del_tramo_guardan_el_autor_de_cada_una_y_la_fecha_de_la_base` | 1 pasó |

**HC-8.2 · cumple.** Dado un pedido de alta que trae en el cuerpo otro autor, cuando se guarda, entonces el autor que queda es el de la identidad, no el del cuerpo.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-802 | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_del_tramo_queda_a_nombre_de_la_sesion_y_no_del_cuerpo` | 1 pasó |
| TC-802 | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo` | 1 pasó |

**HC-8.3 · parcial.** Dado un tramo modificado, cuando lo consulto con sesión, entonces veo la fecha y el autor de la última modificación; los valores anteriores no se guardan.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-803 | integración: API y PostGIS | parte: la fecha se mira en la base, no en la respuesta de la API; que no se guarden los valores anteriores no se prueba | `ID1-WebAPI` · `La_modificacion_del_tramo_queda_a_nombre_de_la_sesion_y_no_reescribe_el_alta` | 1 pasó |

**HC-8.4 · cumple.** Dado un usuario de carga identificado, cuando da de alta o modifica un bacheo, entonces el bacheo guarda su nombre de cuenta y la fecha del servidor, como el tramo, y un autor que venga en el cuerpo no cuenta.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-804 | integración: API y PostGIS | todo | `ID1-WebAPI` · `El_alta_del_bacheo_queda_a_nombre_de_la_sesion_y_no_del_cuerpo` | 1 pasó |
| TC-805 | integración: API y PostGIS | todo | `ID1-WebAPI` · `La_modificacion_del_bacheo_queda_a_nombre_de_la_sesion_y_no_reescribe_el_alta` | 1 pasó |

**HC-9.1 · parcial.** Dado un clon limpio del repositorio y una computadora con contenedores y sin datos previos, cuando sigo los pasos del README, entonces la base se crea, se migra y se siembra con el conjunto de ejemplo, sin pasos a mano.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-901 | sistema: compose | parte: no mira que el clon sea limpio ni que el equipo no tenga datos (eso es de PdC-1) | `ID1-PostGIS` · `HC9_la_base_nacio_con_todas_las_migraciones_aplicadas_y_ninguna_pendiente` | 1 pasó |
| TC-901 | sistema: compose | parte: lo mismo | `ID1-PostGIS` · `HC9_la_semilla_del_catalogo_v1_esta_en_la_base` | 1 pasó |
| TC-901 | sistema: compose | parte: lo mismo | `ID1-PostGIS` · `HC9_el_conjunto_de_ejemplo_esta_en_la_base_sin_pasos_a_mano` | 1 pasó |

**HC-9.2 · cumple.** Dado el sistema recién levantado, cuando consulto las rutas de la zona 1, doy de alta un tramo con su superficie, lo modifico y lo consulto, entonces todo funciona como en HC-1 a HC-4.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-902 | sistema: compose | todo | `ID1-PostGIS` · `HC9_las_rutas_de_la_zona_1_el_alta_la_modificacion_y_la_consulta_de_un_tramo_funcionan` | 1 pasó |

**HC-9.3 · cumple.** Dado el sistema recién levantado, cuando corro las pruebas de integración, entonces cada escritura (alta y modificación de un tramo y de un bacheo) se prueba contra PostgreSQL con PostGIS real, no contra una base simulada.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-903 | integración: PostGIS | todo | `ID1-PostGIS` · `El_alta_y_la_modificacion_del_tramo_guardan_el_autor_de_cada_una_y_la_fecha_de_la_base` | 1 pasó |
| TC-903 | integración: PostGIS | todo | `ID1-PostGIS` · `El_alta_y_la_modificacion_del_bacheo_guardan_el_autor_de_cada_una_y_la_fecha_de_la_base` | 1 pasó |
| TC-904 | sistema: compose | todo | `ID1-PostGIS` · `HC9_la_base_es_PostgreSQL_con_PostGIS_y_no_una_simulada` | 1 pasó |

**RNF-M.1 · parcial.** Dada la solución, cuando alguien agrega una referencia prohibida entre capas (el dominio a otra capa, Application a Infrastructure, el panel a algo que no sea Contracts), entonces una prueba falla: la dirección de las dependencias se comprueba con pruebas en verde en cada integración.

| Caso | Nivel | Cubre | Prueba | Resultado |
| --- | --- | --- | --- | --- |
| TC-M01 | arquitectura | parte: una capa | `ID1-Domain` · `El_dominio_solo_usa_la_biblioteca_base_de_NET` | 1 pasó |
| TC-M01 | arquitectura | parte: una capa | `ID1-Application` · `Application_solo_depende_de_Domain` | 1 pasó |
| TC-M01 | arquitectura | parte: una capa | `ID1-Infrastructure` · `Infrastructure_solo_depende_de_Application_y_Domain` | 1 pasó |

## 4. Lo que este informe no dice

- Que la historia esté terminada: la aceptación es uno de los puntos de la definición de terminado (`Definicion-De-Terminado.md`).
- Lo que no está en la matriz: un criterio sin caso no aparece aquí como fallido, sino como «sin caso».
- La usabilidad: el apartado de usabilidad del informe es otro ejemplo (EJ-N5.10).

## 5. Conformidad

| Quién | Papel | Fecha | Firma |
| --- | --- | --- | --- |
| | Ejecutó las pruebas | | |
| | Validó el criterio de cierre | | |
