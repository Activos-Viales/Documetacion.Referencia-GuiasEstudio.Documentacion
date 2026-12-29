# Refutación del trazado de la guía 1 · G1

| Campo | Valor |
| --- | --- |
| Tipo | refutación a ciegas (carta `EXP2/evidencia/012` §3.2) |
| Fecha | 2026-12-08 |
| Objeto | `BR/Guias/01-Arquitectura-NET-Clean/Trazado.md` 1.0 (`T:`) |
| Leído | `T` entero; `ART` 2.1 §4.2, §4.3.1-4.3.3, §5.1 entera, §6; `PLAN` §5.1-5.5, §5.7, §6.3; `PL` §3, §4, §8; LC-00 §3.8; N2 núcleo L308 |

**Cobertura comprobada** [E1: `grep -o` y `comm` sobre `ART:L588-L898` y `T`]: 37 unidades y 123 temas, los mismos conjuntos y sin repetir en §2; los 60 ids `EJ-N1…N4` que `ART` nombra sueltos están en `T`, y los 17 de más salen de los rangos de `ART` §6 (L1422). Nada inventado.

## Hallazgos

**H1 · P1 · Orden: EJ-N2.7 pide capítulos posteriores.** Ancla: `T:L292` (cap. 14), `T:L428` (ola 1, cadena EJ-N1.13 → EJ-N2.7), `T:L360`; N2 núcleo `02-…md:L308`: EJ-N2.7 cubre T-N2.1.4, .1.1, .1.5 **y T-N2.3.1**, «en PostgreSQL … primera migración, instantánea y actualización local». Impacto: el ejemplo del cap. 14 necesita el proveedor PostgreSQL (cap. 17) y la migración (cap. 19); la propia lámina lo rotula «la migración». Quien escriba el cap. 14 no tiene con qué crear la tabla. Dirección: EJ-N2.7 nace en el cap. 19 (o se parte: modelo y configuración en el 14, base y migración en el 19), y la cadena de código de §8 pasa a EJ-N1.13 → (cap. 17) → EJ-N2.7.

**H2 · P1 · Lámina: el boceto dibuja N capas, no Clean.** Ancla: `T:L386-L392` (Panel / WebAPI / Application→Domain / Infrastructure, de arriba abajo; la única flecha, [17], entra por el costado). Impacto: el corte apilado pone Application encima de Infrastructure, la imagen de «la lógica depende de la base» que U-N1.9 (T-N1.9.2, P1) y U-N1.2 desarman; el elemento 17 lo dice pero el dibujo lo contradice, y es lo primero que se ve (`T:L365`). Además, los textos 14-16 no son los del corte de LC-00 (§3.8: «Web API REST con OpenAPI», «EF Core · PostgreSQL con PostGIS», «.NET 10 y C#»), y se piden a LG-02 «tal cual» (`T:L367`). Dirección: especificar las flechas de dependencia (Infrastructure, WebAPI y Panel → Application → Domain) dentro del corte, o marcar el centro como núcleo con las capas externas apuntando hacia él; alinear los rótulos de capa con LC-00 antes de pedirlos a LG-02.

**H3 · P2 · Orden: EJ-N1.21 y EJ-N1.22 traen temas posteriores.** Ancla: `T:L282`, `T:L285`; `ART:L1432`: EJ-N1.21 es el arranque «con registros sueltos y **por capa**»; EJ-N1.22 incluye «**autorización antes de autenticación**». Impacto: la versión por capa es T-N1.10.4 (cap. 7, tras U-N1.3), no del cap. 4; el error de autorización pide U-N3.3 y U-N3.4 (caps. 29-30), no disponibles en el cap. 7. Dirección: EJ-N1.21 se presenta en el cap. 4 con dos versiones y se completa en el 7; el caso de autorización de EJ-N1.22 se cita desde el cap. 30 (o se declara hacia adelante en §9).

**H4 · P2 · Lámina: pasos fuera del orden de lectura.** Ancla: `T:L357` (paso 2 → EJ-N1.20), `T:L304` y `T:L430` (EJ-N1.20 se hace al cerrar el cap. 25, ola 3), `T:L363` (paso 8, ADR, que es el cap. 12). Impacto: la lámina promete un artefacto en el paso 2 que el lector recién tiene en el cap. 25, y pone la decisión después del panel; el recorrido de la lámina no es el de la guía. Dirección: el paso 2 deja EJ-N1.21 (cap. 4); el ADR pasa entre el paso 4 y el 5 (después de U-N1.6, antes de N2), o la lámina declara que el paso 8 recorre toda la guía.

**H5 · P2 · Dueños: falta la remisión a U-N5.2.** Ancla: `T:L329`; `ART:L620` («el cierre, después de U-N1.5 con U-N5.2») y `ART:L453` (T5: «U-N1.5 con U-N5.2»); `ART` fila T-N1.5.3 («Repositorio falso en el proyecto de pruebas»), frente a U-N5.2 «Unitarias y dobles» (`ART:L908`). Impacto: T-N1.5.3 y U-N5.2 enseñan lo mismo (la prueba unitaria con doble) sin frontera; el cierre de U-N1.9 pierde su compañera. Dirección: sumar U-N5.2 a «lo que toma de la guía 2», con la frontera (T-N1.5.3: que la regla se prueba sin base; U-N5.2: cómo se escribe la unitaria y el doble) y la mención en el cap. 10.

**H6 · P2 · Lo privado: capítulos sin ancla pública.** Ancla: `T:L314-L315` (caps. 35 y 36: sólo `KB-HPC`, `KB-HPR`, `KB-PANEL`, `KB-HV2`, `KB-BV2`); `PLAN:L366` («T-N4.3.4, T-N4.3.5, T-N4.4.x … sólo tienen anclas en conocimientos privados … el ancla es el ejemplo propio con su `SALIDA.md` … o una fuente oficial pública»). Impacto: el cap. 28 nombra su ancla pública (EJ-N4.19) y los 35 y 36 no; quien escriba T-N4.4.6 o T-N4.3.5 sólo tiene fuente privada. Dirección: por tema, el ancla pública (EJ-N4.20 para T-N4.3.4-5; para T-N4.4.x, EJ-N4.13 o EJ-N4.19 con `SALIDA.md`) o «criterio del material, SIN VERIFICAR».

**H7 · P3 · Remisiones incompletas.** Ancla: `T:L336`, `T:L42`, `T:L414`. (a) La guía 7 usa EJ-N4.15, 4.16 y 4.18 sin ser dueña (`ART:L1428`): no figuran en «lo que otras toman». (b) «U-N6.4 y U-N6.5 piden N2, N3 y N4»; `PLAN:L468` dice N1, N3 y N4 (`ART` §4.2, N2). (c) RL-5 omite la entrada por U-N7.4 (`ART:L620`). (d) `related` omite las guías 4 a 7, que §4 sí remite. Dirección: completar las cuatro.

**H8 · P3 · Orden: la evaluación de U-N1.6 va hacia adelante y no se declara.** Ancla: `T:L333`, §9 `T:L448`; `ART:L473` (U-N1.6: «evaluación hacia adelante … con U-N6.5»). Impacto: §9 declara el «N6» de U-N2.6 pero no este. Dirección: sumarlo a §9 y a la apertura del cap. 11.

**H9 · P3 · Novato: el índice muestra códigos internos.** Ancla: `T:L50`, `T:L117`, `T:L179` («(N1)», «(N2)», «(N3 y N4)»); `T:L191` («en B y en C»); `T:L266` («(C2)»); `T:L56` («DAL»); `T:L410` («perfiles A, B y C»). Impacto: el lector no sabe qué es un núcleo, B, C ni C2 (se presentan en las guías 3 y 5 y en el marco); `PL` §3 pide `audience` «en el lenguaje del lector». Dirección: las partes sin código de núcleo; la línea de pregunta glosa B/C, C2 y DAL donde los títulos fijos de `ART` los traen; `audience` sin perfiles.

**H10 · P3 · Partición sin la consecuencia en la plantilla.** Ancla: `T:L420`; `ART:L225` («cuatro documentos … uno por capa»); `PL` §3 («uno solo por guía, no por capítulo»). Impacto: la propuesta de tres documentos es razonable (el ciclo N3↔N4 está bien visto), pero §10 no pide a `PL` qué pasa con el frontmatter, `traces` y las anclas si se parte. Dirección: sumar el punto a los ajustes de `PL`.

**H11 · P3 · Lectura menor que la pedida.** Ancla: `T:L11` (Temas 01-04 no leídos; `ENM-A` y `ENM-E` sólo índice); carta 012 §2, punto 4. Impacto: la columna de fuentes cita `ENM-E` E1, E4, E6, E9 y §2 (D1-D5) (`T:L307`, `L318`) sin haberlas leído; pueden venir de `ART`, pero no está dicho. Dirección: el aplicador comprueba esas anclas con `grep -n` en `ENM-E`, o se rotulan «vía `ART`».

## Lo que revisé y está bien

1. Cobertura de unidades, temas, alias (T-N4.8.1, T-N4.8.3) y ejemplos, y las particiones de U-N1.9, U-N1.10, U-N2.7 y U-N2.1, como en `ART:L620` y el diagrama de §5.1.3.
2. Los prerrequisitos de `ART` §5.1 se cumplen en el orden de §2, salvo H1, H3 y H8; U-N4.1 → U-N4.9 → U-N3.3 está anclado en `ART:L453`.
3. Las dos citas de T-N1.10.8 se abrieron el 2026-12-08 y dicen lo citado: https://docs.spring.io/spring-framework/reference/core/beans/introduction.html y https://docs.nestjs.com/providers.

Sigue: aplicación · aplicador G1
