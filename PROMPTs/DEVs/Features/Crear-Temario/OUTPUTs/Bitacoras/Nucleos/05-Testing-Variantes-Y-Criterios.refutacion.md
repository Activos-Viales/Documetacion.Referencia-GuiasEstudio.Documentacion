| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N5 |
| Corrige | — |
| Secciones leídas | `001` entero; `002` §1–§5; folio 003; `00-Nucleos-Y-Cohesion.md` §0, §1, N5, §3, K17/K20/K21, §5; N10 §3.2, §4, §5; R1 §3; R3 L54, L85; R4 L143; R6 L161-L162 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | Mapa de carga, fila «Sos el refutador» (L107); §2.1 paso 6 (L148); §3.2 (L269); §3.3 (L282-L295); §7, «Refutador que sólo ataca la evidencia» (L523). `Rule-Escalas-De-Juicio` §3.3 (L105-L126). IA.Knowledge.Base @ e94d7b2 |
| Lo que cargué de ellas | Atacar el objetivo y la aplicación, no sólo la evidencia: agregados y solución más chica (L148, L523). Un `C` sólo funda una pregunta (§3.3 de la Rule). Una afirmación de ausencia, sólo con E1 (L272) |

# Refutación de N5 — Testing con sus variantes y criterios

## Índice

1. [Siglas y alcance](#1-siglas-y-alcance)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Filas K asignadas](#4-filas-k-asignadas)
5. [Lo que revisé y está bien](#5-lo-que-revisé-y-está-bien)

## 1. Siglas y alcance

Rigen las siglas de N5 (`PC`, `PA`, `PG`, `PAN`, `TG/`, `TPL`, `TCS`, `LE/`). Sumo una:
`FPT` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md`,
la fuente primaria que los índices `P:` resumen (`P:indexes/00_MASTER-INDEX.md`, «Fuente primaria»).

Ataqué el documento `05-Testing-Variantes-Y-Criterios.md` (333 líneas) contra el pedido (`001:L36`) y contra las
fuentes. La raíz común de H-N5.1 a H-N5.3 es una sola: N5 leyó el Plan **por sus índices** y no abrió `FPT`, que
dice más de lo que los índices resumen (riesgo 3 del mapa, «Tomar los índices como verdad»).

## 2. Hallazgos

**H-N5.1 · P1 (falta un tema que el proyecto necesita) · E2.** «Fuera de alcance» (L54-L56) excluye rendimiento,
seguridad y cobertura, pero el Plan los pide. `FPT:L623-L625`: «métricas de calidad: rendimiento (tiempo de
respuesta de los listados), usabilidad (…) y mantenibilidad (dirección de dependencias entre capas y cobertura de
pruebas de las reglas de negocio, de autorización y de trazabilidad)». La tarea 8 pide pruebas de autorización y de
suplantación (`PC:L344`), que son de seguridad. El motivo citado es del laboratorio, no del proyecto: «nada del
laboratorio lo ejercita» (`TG/README.md:L53-L55`). Además, esas líneas no nombran «rendimiento»: nombran carga,
contrato, mutación, seguridad y cobertura.
- *Impacto:* la segunda instancia no escribe guía para tres métricas que el compromiso evalúa.
- *Dirección:* separar «no lo cubre la base» de «no lo necesita el proyecto». Las tres métricas de `FPT:L623-L625` van
  a T-N5.7.3 como A CONSTRUIR. La exclusión de la cobertura queda como «no como meta» (`TPL:L225`), no como tema ausente.

**H-N5.2 · P1 (contenido mal delimitado) · E2.** La afirmación «el número queda sin fuente del Plan» (T-N5.7.2) es
falsa. `FPT:L758`: «una prueba de usabilidad guiada breve —una tarea: dar de alta un tramo y un bacheo— con un usuario
de carga del organismo» (también en `FPT:L1801`). El Plan fija una tarea, un participante y su perfil. Los actores de
§1 dicen «los usuarios del sistema», sin el perfil. La evaluación de U-N5.7 omite el entregable «informe de pruebas
de aceptación y de usabilidad» (`FPT:L764`).
- *Impacto:* la guía de usabilidad sale con un hueco que el Plan ya resuelve, y la evaluación no coincide con el
  entregable de la tarea 8.
- *Dirección:* anclar T-N5.7.2 y EJ-N5.10 en `FPT:L758`, y sumar el informe a la evaluación de U-N5.7.

**H-N5.3 · P1 (nivel inadecuado para noveles, F2) · E2.** T-N5.4.2 y EJ-N5.8 (esencial, prioridad 1 en §8) mezclan
casos del compromiso con casos de los Bloques. `FPT:L754-L756`: «En el compromiso, las de las escrituras del tramo y
del bacheo con la cuenta de la aplicación, incluidos la fecha, el autor y el rechazo de la suplantación por esa vía;
las demás, en los Bloques 1 y 2». EJ-N5.8 incluye «código repetido». La pregunta 6 nombra «geometría», y el primer
incremento es «sin datos espaciales» (`FPT:L616`).
- *Impacto:* el novel de 60 h recibe como esencial lo que el Plan deja para los Bloques, sin marca.
- *Dirección:* partir T-N5.4.2 según `FPT:L754-L756`. Lo del compromiso es esencial; lo demás, complementario. EJ-N5.8 y
  la pregunta 6 se ajustan a esa partición.

**H-N5.4 · P2 (aceptación incompleta) · E2.** El desacuerdo 4 lee sólo el punto 1 de terminado. El Plan pide además
«Ejecutar las pruebas de aceptación del criterio de cierre del compromiso, con cada prueba vinculada a su historia»
(`FPT:L757`), y ese criterio de cierre «es la prueba de aceptación del plan» (`FPT:L1566-L1567`). U-N5.6 no enseña a
ejecutar esa prueba ni a informarla.
- *Dirección:* sumar a U-N5.6 la ejecución de la prueba de aceptación del compromiso. «Automatizada u opcional» sigue
  siendo la resolución de la comisión, pero sobre la prueba completa.

**H-N5.5 · P2 (pregunta guía débil, F7) · E3.** La pregunta 7, «¿Cómo sé que la persona ve cumplida la promesa?»,
no discrimina (N10 §3.2, condición 2, L89). *Contraejemplo:* la usabilidad de la pregunta 11 también la responde, y
con una persona real. Su «qué no es» nombra la prueba de componente, no al vecino que el novel confundiría. La
pregunta 9 dice «tarea», pero terminado se define para «Una historia de usuario» (`FPT:L1555`), y en el Plan «tarea»
designa las tareas 1 a 10.
- *Dirección:* reformular la 7 para que excluya a la persona real («sin una persona», «en cada cambio») y poner la
  usabilidad en su «qué no es». En la 9, cambiar «tarea» por «historia».

**H-N5.6 · P2 (agregado y solución más chica) · E2 + E4.** El desacuerdo 2 agrega Testcontainers con
`postgres:15.1` y deja para la segunda instancia la tarea de medir dos variantes y elegir una (§8, prioridad 1). El
Plan ya fija la base: «Docker: base, API y panel en contenedores levantados juntos» (`PC:L236`), y terminado pide que
el sistema «levanta con contenedores desde cero» (`FPT:L1562`). Nadie pidió Testcontainers. La imagen
`postgres:15.1` es la del ejemplo de la página, no la del proyecto.
- *Solución más chica:* la base del compose de E4 como variante esencial, y Testcontainers como opcional, sin
  medición previa.
- *Dirección:* sacar la medición de la prioridad 1 y declarar Testcontainers como agregado de la comisión.

**H-N5.7 · P2 (ejemplo existente sin asignar) · E1.** U-N5.2 no cita la guía que la base dedica a su tema:
`grep -c 'Pruebas-Unitarias-Y-Arquitectura' 05-…md` da `0`. Esa guía existe (`ls TG/` la lista), y su «Qué deja» (L5) promete
«La definición operativa de «unidad»» y «el criterio para elegir el doble». Tampoco usa las pruebas de
arquitectura de `LE@1f02f40` (`git ls-tree`: `Arquitectura/ArquitecturaTests.cs`), que sirven a la métrica «dirección
de dependencias entre capas» (`FPT:L624`). N1 las marca opcionales porque «el Plan no la pide»
(`01-…md:L227`), lo que choca con esa línea.
- *Dirección:* asignar la guía a U-N5.2 y llevar la métrica de dependencias a la integración con N1.

**H-N5.8 · P2 (forma de la ficha, N10 §5.2) · E2.** N10 exige «la identificadora de cada concepto y al menos dos
guías» (`N10:L195`). U-N5.8 no tiene pregunta identificadora ni metodología, y T-N5.5.3 (Móvil) no tiene preguntas.
- *Dirección:* completar los campos de la ficha o fundir T-N5.5.3 con T-N5.5.1.

**H-N5.9 · P3 (vigencia de las horas) · E2.** §4 calibra el nivel con «La tarea 8 tiene 3 h» (`PC:L326`). Esa cifra
es del corte T-22. Después hubo un plan T-24 «sin horas por tarea» (`P:indexes/00_MASTER-INDEX.md:L13-L14`; K16).
- *Dirección:* declarar que las horas son del corte T-22.

## 3. Anclas verificadas

E2 = abrí la línea y comparé el texto. E1 = comando y salida, 2026-12-06.

| Ancla de N5 | Clase | Resultado |
| --- | --- | --- |
| `PC:L56`, `L178`, `L230`, `L232`, `L236`, `L237`, `L326`, `L340`, `L344` | E2 | Coinciden las nueve |
| `PA:L131`, `L226`, `L239`, `L249-L255`, `L261`, `L265` | E2 | Coinciden |
| `PG:L69`, `L70`, `L216` | E2 | Coinciden |
| `PAN:L466`, `L514`, `L529`, `L568`, `L606`, `L610`, `L618`, `L728`, `L989`, `L1030` | E2 | Coinciden. La cita de L478 está en L480, y la del «repositorio como interfaz» en L621 (§5.1) |
| `TPL:L30`, `L34`, `L42`, `L44`, `L225`, `L232-L234`; `TCS:L42`, `L106` | E2 | Coinciden |
| `TG/README.md:L8`, `L26`, `L53-L55` | E2 | L8 y L26 coinciden. L53-L55 no dice «rendimiento» (H-N5.1) |
| `E2G/Del-Requerimiento-Al-Caso.md:L18`; `Template-SDD-Aplicado.md:L116` | E2 | Coinciden |
| `E2E-00` a `E2E-04` | E1 | `grep -m1 '^doc_id'`: Beginner-Guide E2E-00, Quick-Guide-ABM E2E-01, Caso-Encuesta-Page E2E-02, Mapa-Del-Conjunto E2E-03, Del-Requerimiento-Al-Caso E2E-04 |
| EJ-N5.1, EJ-N5.2, EJ-N5.3, EJ-N5.5 en `LE/tests/` | E1 | `ls`: existen los cuatro. El clon está en `59399ba` y tiene 7 suites |
| EJ-N5.4 en `LE@1f02f40` | E1 | `git ls-tree`: `Componentes/` con 5 archivos. `git show …csproj`, línea 12: `bunit` 2.15.2 |
| EJ-N5.6 (`TPL`, `TCS`) | E1 | `ls 60-Desarrollo/`: existen |
| «10 paquetes» sin Npgsql ni Testcontainers | E1 | `grep -rhoi … \| sort -u \| wc -l` da 10, ninguno de los dos |
| «0 líneas» de E2E en `PC` y `PA` | E1 | `grep -c` da 0 y 0. Lo repetí sobre `FPT`: 0 |
| `grep -rli 'autoriz' TG/` da 0 | E1 | 0 |
| R6 §5 (Microsoft Learn); R3 L54 (443 y 533) | E2 | `R6:L161-L162` y `R3:L54` coinciden |
| https://dotnet.testcontainers.org/modules/postgres/ y https://bunit.dev/ (2026-12-06) | E2 | Coinciden: «new PostgreSqlBuilder("postgres:15.1").Build()» y la página no menciona PostGIS; «bUnit is a testing library for Blazor Components». Extractor de WebFetch: literalidad SIN VERIFICAR |
| «sin fuente del Plan» (T-N5.7.2) | E2 | **Falla** (H-N5.2) |

## 4. Filas K asignadas

| K | ¿Tratada? | Observación |
| --- | --- | --- |
| K17 | Sí | Medida con `ls` y `git ls-tree`, con `ruta@commit` y sin recuentos tomados como hecho. Lo reproduje: 7 suites en el clon y 8 en `1f02f40` |
| K20 | En parte | Construye las unidades desde la base y el Plan, pero deja fuera «seguridad», que el Plan pide (H-N5.1) |
| K21 | En parte | No inventa umbrales [E4]. Pero «sin valores» no es «sin forma»: `FPT:L623-L625` da la magnitud de cada métrica, y T-N5.7.3 no la toma (H-N5.1) |

## 5. Lo que revisé y está bien

1. **Las anclas del Plan por índice son literales.** Abrí 18 y coinciden todas. Las fallas son de omisión, no de cita.
2. **Las rutas de los ejemplos existentes resuelven,** en el clon o en `1f02f40`, como declara N5.
3. **La prueba exploratoria queda bien fuera.** `PG:L70` la define como estudio de factibilidad (un KMZ, con tope de
   horas), no como técnica de prueba. N5 corrige al mapa con ancla.

Sigue: aplicación · aplicador N5
