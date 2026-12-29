# Aplicación de la deuda D1 y D6 (artefacto 1.1 → 1.2)

## Índice
1. [Cabecera](#1-cabecera)
2. [Anclas abiertas antes de aplicar](#2-anclas-abiertas-antes-de-aplicar)
3. [D1: hallazgos del refutador](#3-d1-hallazgos-del-refutador)
4. [D6: decisión de la presidencia](#4-d6-decisión-de-la-presidencia)
5. [H-PRES.1: vigencia del Plan](#5-h-pres1-vigencia-del-plan)
6. [Hallazgos propios del aplicador](#6-hallazgos-propios-del-aplicador)
7. [Comprobación global](#7-comprobación-global)

## 1. Cabecera

- **Carta:** `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/023-carta-aplicador-deuda-d1-d6.md` (con el agregado §3 bis, H-PRES.1). **Quién:** el aplicador de la deuda D1 y D6. **Fecha:** 2026-12-06.
- **Objeto:** `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, de la versión 1.1 a la 1.2.
- **Insumos:** `Resolucion-Deuda-D1.analisis.md` (decisor), `Resolucion-Deuda-D1.refutacion.md` (13 hallazgos: 1 P1, 8 P2, 4 P3), `Veredicto-Del-Jurado.md` §2 (Q6, Q7) y §5 (D1, D6), y las decisiones de la presidencia de la carta §3 y §3 bis.
- **Copia previa:** `ART` 1.1 en `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-1.1.md` (`cp`, antes de la primera edición).
- **Método:** cada ancla, abierta con `sed -n` o `grep -n` [E1]; `ART` editado con Edit, sin reescribirlo; sin scripts ni cómputo.
- **Resultado:** 13 de 13 hallazgos aceptados (ninguno rechazado); D6 y H-PRES.1 aplicadas tal cual; 2 hallazgos propios con cambio y 2 observaciones sin cambio. `ART` 1.2: 1010 líneas, 125 834 caracteres [E1: `wc -lm`]; 117 337 en la 1.1.
- **Folio 008:** todavía no existe [E1: `ls actuaciones` llega hasta `007-constancia-integracion-wf3a.md`]. Las remisiones de `ART` al folio 008 quedan a la espera de que la presidencia lo asiente.

## 2. Anclas abiertas antes de aplicar

**30 filas de anclas abiertas (algunas agrupan varias líneas del mismo archivo); todas sostienen** [E1: `sed -n` o `grep -n`, 2026-12-06].

| Grupo | Ancla | Texto que sostiene |
| --- | --- | --- |
| D1-a | `PC:L277` | «en el esqueleto, ingreso, separación de cuentas y primer registro de fecha y autor» |
| D1-a | `PC:L341` | «esqueleto por referente con entidad de ejemplo de punta a punta sin geometría» |
| D1-a | `PC:L385` | «36 h: primera integración aprobada» |
| D1-a | `PC:L386` | «39 h: A integra el tramo en modelo y base, sin pantalla» |
| D1-a | `PA:L239` | punto 4 «revisada […], integrada, y el sistema levanta desde cero»; punto 5 «fecha y autor en toda escritura» |
| D1-a | N3 `03-Web-API-Identidad-Y-Autorizacion.md:L189` | «Esencial el concepto y el ingreso («en el esqueleto, ingreso, separación de cuentas», …L277)» |
| D1-a | `NI:L309` (§4.2, I1) | «Terminado: puntos 2, 4 y 5 sobre la entidad de ejemplo; […] El panel consume la API por loopback» |
| D1-a | `NI` §4.2, I5 (L327) | «desde otra computadora, […] con contenedores desde cero» (`PA:L205`) |
| D1-a | `COH:L111` | «U-N5.3 \| Endpoints y autorización \| U-N3.1, U-N3.4» |
| D1-a | `ART` 1.1 L503 | U-N3.3: «Distinguir 401 de 403 y configurar el ingreso del panel», prerrequisito U-N3.1 |
| D1-a | `ART` 1.1 L839, L840, L842, L849, L294 | U-N3.3 en I1 y en I4; U-N3.1 en I2; nota «queda para el jurado»; §4.3 la pone en T6–T7 |
| D1-a | `ART` 1.1 L413-L420, L462-L466, L501-L507, L627-L631, L673-L679, L717-L722, L758-L761 | columna «Prerreq.» de cada unidad recorrida en §7 |
| D1-b | `ART` 1.1 L413, L426 | U-N1.0 «identificación; resto A CONSTRUIR», AC; T-N1.0.2 «A CONSTRUIR: `ARQ` excluye C# desde cero» |
| D1-b | `ART` 1.1 L428, L430, L435, L563 | T-N1.1.2, T-N1.2.1, T-N1.3.2 y T-N7.3.3, con pregunta propia y «qué no es» |
| D1-b | `ART` 1.1 L675, L690 | U-N5.3 «201 y 400 con falla provocada»; T-N5.3.1 `WebApplicationFactory`, sin códigos |
| D6 | `MSV:L7` | «con persistencia SQL Server por procedimientos almacenados y DataManager» |
| D6 | `ESQ:L7` | «después de haber cargado el padre» |
| D6 | `PC:L233` | «PostgreSQL con PostGIS» |
| D6 | `EXC:L92-L93` | «las piezas de la base cuya `Condicion-de-carga` cumple la tarea»; «Dejar de seguir un documento que rige se hace por contradicción, y deja la ficha de §5.1» |
| D6 | `MSV:L31-L35` | «un producto carga el contrato más **una** de ellas, según su ADR de persistencia […] No se cargan los dos» |
| D6 | `EFL` | el archivo existe [E1: `ls -la`, 34 677 bytes] |
| D6 | N2 §7.1 (L332-L336) | «El temario carga **`EFL` como realización** […]; `MSV` y `ESQ` quedan como contraste» |
| H-PRES.1 | `P-README:L42-L44` | «la foto del corte **T-22** (60/200 h)»; «plan vertical T-24 (sólo en el repo compañero)»; «la vía PPS se cayó en favor de una nota *ad honorem* (2026-10-15)» |
| H-PRES.1 | `P-README:L25` | «plan de trabajo de una práctica profesional supervisada (PPS)» |
| H-PRES.1 | `PV-04:L134`, `L137` | Final T-22: «**No.** T-24 lo dejó desalineado y la vía PPS se cayó»; nota: «**Sí** (último documento producido)» |
| H-PRES.1 | `PV-04:L139` | «No hay que presentarlos como la decisión vigente sin aclarar lo de T-24 y la nota» |
| H-PRES.1 | `PV-04:L65` | «200 h como estimación propia. Fuera del marco PPS no rigen ni el mínimo de 60 h ni el tope «reglamentario»» |
| H-PRES.1 | `PV-04:L156` | «Decidir qué documento rige: […] Abierto; decide el PO» |
| H-PRES.1 | `PM:L13-L14` | «mínimo de 60 h por practicante, techo de 200 h, 4 fases y 10 tareas»; «plan **vertical** T-24 (6 fases, 12 tareas» |
| H-PRES.1 | `PC:L273-L277` | tabla de practicantes A, B y C con su porción (ancla de los perfiles en §1.1) |

## 3. D1: hallazgos del refutador

La decisión del análisis sobrevive en las dos partes: D1-a es Alt-1 (U-N3.3 en I1 con U-N3.1 sobre la entidad de ejemplo) y D1-b es T-N1.1.2, con T-N7.3.3 de segundo. El único P1 (H-D1.1) no deja sin sostén la elección: corrige la condición de paso al segundo, con la corrección más chica que propone el refutador. No hizo falta el segundo camino del análisis.

### H-D1.1 (P1) · condición de paso al segundo piloto

| Campo | Contenido |
| --- | --- |
| Verificación | `ART` 1.1 L413: U-N1.0 «identificación; resto A CONSTRUIR», ejemplo AC; L426: T-N1.0.2 «A CONSTRUIR». El paso 1 de §8 sólo produce marco y plantilla. La condición «U-N1.0 no tiene material» se cumple hoy: el piloto pasaría siempre a T-N7.3.3. Sostiene |
| Decisión | Aceptado |
| Cambio | §8, paso 2, y §9, Q7: queda una sola condición, «Si no hay cómputo para repetir la salida de EJ-N1.1 con el SDK fijado». Lo comprueba el coordinador al empezar |
| Comprobación | `grep -c 'no tiene material' ART` = 0 [E1] |

### H-D1.2 (P2) · K-1 contado dos veces

| Campo | Contenido |
| --- | --- |
| Verificación | K-1 se define por la tabla «prerrequisito → tramo»; con Alt-2 no queda ningún prerrequisito hacia adelante: el argumento del panel es de terminado (K-2). Con K-1 = 3, Alt-2 suma 21 contra 23. Sostiene |
| Decisión | Aceptado. La tabla de puntos está en el análisis, no en `ART` |
| Cambio | `ART` §7, nota: la decisión «descansa en esas dos anclas (`PC:L277` y el loopback de `NI` §4.2, I1), no en la suma de puntos del análisis», con remisión a H-D1.2, H-D1.7 y H-D1.10. El análisis no se edita (la carta sólo autoriza dos archivos) |
| Comprobación | `grep -n 'no en la suma de puntos' ART` = 1 línea, en §7 [E1] |

### H-D1.3 (P2) · sensibilidad de D1-b

| Campo | Contenido |
| --- | --- |
| Verificación | Con B-4 = 0, T-N1.2.1 gana por 28 a 26 sobre T-N1.1.2. Rehecho a mano sobre la tabla del análisis §4: T-N1.2.1 = 3·2 + 2·2 + 3·3 + 0 + 3·2 + 3·1 = 28; T-N1.1.2 = 6 + 4 + 9 + 0 + 4 + 3 = 26; T-N7.3.3 = 6 + 6 + 6 + 0 + 4 + 3 = 25. T-N7.3.3 no es segundo por la tabla. Sostiene |
| Decisión | Aceptado |
| Cambio | §8, paso 2: T-N7.3.3 «es segundo porque no pide C# ni cómputo, no por la tabla de puntos». Que sin G2 el primero sería T-N1.2.1 queda dicho aquí, no en `ART`: el piloto mide G2 |
| Comprobación | `grep -n 'no por la tabla de puntos' ART` = 1 línea, en §8 [E1] |

### H-D1.4 (P2) · «responde PP-1»

| Campo | Contenido |
| --- | --- |
| Verificación | `ART` §10.1, PP-1: dos preguntas; la segunda («¿Cabe el tramo T3 en un novel?») pide todo T3. Sostiene |
| Decisión | Aceptado |
| Cambio | §8, paso 2: «responde la primera pregunta de PP-1 y PP-2 […]; la carga de T3, segunda pregunta de PP-1, se mide en el paso 4, y PP-3, con PdC-6 en el paso 5». §9, Q7: igual |
| Comprobación | `grep -c 'primera pregunta de PP-1' ART` = 3: §8, §9 (Q7) y la fila 1.2 de §12 [E1] |

### H-D1.5 (P2) · dos filas de la comprobación de §4.3

| Campo | Contenido |
| --- | --- |
| Verificación | `ART` 1.1 L304 y L307: «U-N3.3 (T6–T7)» en las filas U-N3.5 y «Matriz de U-N3.4». Con U-N3.3 en T5, quedan falsas. Sostiene |
| Decisión | Aceptado |
| Cambio | Las dos filas dicen «U-N3.3 (T5 desde la 1.2; T6–T7 hasta la 1.1)»; la de U-N3.5 suma «Desde la 1.2, la clave de firma va después de U-N3.1 → U-N3.3, en T5». Se conserva la columna «Antes (1.0)», que es historia |
| Comprobación | `grep -c 'U-N3.3 (T6–T7)' ART` = 0 [E1] |

### H-D1.6 (P2) · encabezado y nota de §7

| Campo | Contenido |
| --- | --- |
| Verificación | Encabezado 1.1 «Unidades (`NI` §4.2)»; las filas I0, I1, I2, I4, I5 e I6 dejan de coincidir con `NI` §4.2 (L303-L327). Sostiene |
| Decisión | Aceptado |
| Cambio | Encabezado: «Unidades (`NI` §4.2, corregidas por la resolución D1)». Nota: nombra U-N1.0, U-N1.7, U-N5.3, U-N6.4 y U-N6.5 (de I5 a I4) y el orden de I6 |
| Comprobación | `grep -c 'corregidas por la resolución D1' ART` = 1; `grep -c 'U-N6.4 y U-N6.5 pasan de I5 a I4' ART` = 1 [E1] |

### H-D1.7 (P2) · puntos 4 y 5 del terminado de I1

| Campo | Contenido |
| --- | --- |
| Verificación | `NI:L309`: «Terminado: puntos 2, 4 y 5»; `PA:L239`, punto 4: «el sistema levanta desde cero», que es U-N6.5 (I4); punto 5: U-N2.5 y U-N3.6 (I4). Sostiene |
| Decisión | Aceptado. La bajada de K-2/Alt-1 a 2 es del análisis; en `ART` la recomendación queda fundada en las dos anclas E2 (ver H-D1.2) |
| Cambio | §7, «Queda abierto, sin decidir en la 1.2»: los puntos 4 y 5 del terminado de I1, como terminado sin unidad, no como prerrequisito hacia adelante |
| Comprobación | `grep -n 'Es terminado sin unidad' ART` = 1 línea, en §7 [E1] |

### H-D1.8 (P2) · candidato T-N1.3.2

| Campo | Contenido |
| --- | --- |
| Verificación | `ART` 1.1 L435: T-N1.3.2 esencial, pregunta propia, «qué no es»; L291 (§4.3, T3): «U-N1.1 → U-N1.2 → U-N1.3». A lo sumo empata con T-N1.1.2. Sostiene |
| Decisión | Aceptado, sin cambio en `ART`: la elección no cambia; desempata el orden de T3 (U-N1.1 antes que U-N1.3) |
| Cambio | Ninguno en `ART`; queda registrado aquí |
| Comprobación | `grep -n 'T-N1.1.2' ART` en §8 y §9 sin T-N1.3.2 [E1] |

### H-D1.9 (P2) · I2 «sin pantalla»

| Campo | Contenido |
| --- | --- |
| Verificación | `PC:L386`: «39 h: A integra el tramo en modelo y base, sin pantalla»; I2 lleva U-N4.1 a U-N4.3 desde `NI:L313`. Preexistente. Sostiene |
| Decisión | Aceptado como abierto: no es materia de D1 |
| Cambio | §7, «Queda abierto, sin decidir en la 1.2», segundo ítem. Las unidades de I2 no se tocaron por esto |
| Comprobación | `grep -c 'sin pantalla» (`PC:L386`)' ART` = 1 [E1] |

### H-D1.10 (P3) · K-5 [C] dentro de la suma

| Campo | Contenido |
| --- | --- |
| Verificación | `ART` §0, clases de ancla: «[C] conjetura, que sólo funda una pregunta». Sostiene |
| Decisión | Aceptado, sin cambio en `ART`: la carga de T5 ya es pregunta del piloto (PP-1) y `ART` no lleva la suma |
| Cambio | Ninguno; la nota de §7 remite a H-D1.10 |
| Comprobación | — |

### H-D1.11 (P3) · ancla de B-1 de T-N1.1.2

| Campo | Contenido |
| --- | --- |
| Verificación | `PC:L229` es «Lenguaje y plataforma», ancla de U-N1.0 (`ART` 1.1 L413); U-N1.1 es «esencial» en L414. Sostiene |
| Decisión | Aceptado, sin cambio en `ART`: el texto aplicado de §8 no cita `PC:L229` |
| Cambio | Ninguno |
| Comprobación | `grep -n 'PC:L229' ART`: L85 (§1.2, stack), L425 (U-N1.0) y L957 (PP-1), las tres como en 1.1; ninguna en §8 [E1] |

### H-D1.12 (P3) · partición de U-N5.3

| Campo | Contenido |
| --- | --- |
| Verificación | `ART` 1.1 L675: «201 y 400 con falla provocada»; L690: T-N5.3.1 sin códigos; `COH:L111`: «Endpoints y autorización», U-N3.1 y U-N3.4. Sostiene |
| Decisión | Aceptado |
| Cambio | I2: «U-N5.3 en su parte de alta en proceso (201 y 400), sin la matriz de niveles»; I4: «U-N5.3 (matriz nivel × operación, 200 y 403)»; la nota cita `COH:L111`. No se nombra T-N5.3.1 |
| Comprobación | `grep -c '200 y 400' ART` = 0; `grep -c 'COH:L111' ART` = 1 [E1] |

### H-D1.13 (P3) · U-N4.1 antes de U-N3.3; rótulos de repetición

| Campo | Contenido |
| --- | --- |
| Verificación | `ART` 1.1 L503: U-N3.3 «configurar el ingreso del panel», que usa U-N4.1 (L627); U-N4.1 y U-N5.2 repetidas en I1 e I2 sin rótulo. Sostiene |
| Decisión | Aceptado |
| Cambio | §4.3, T5: «U-N4.1 → U-N3.3». §7, I1: «U-N3.3 (ingreso del panel, después de U-N4.1)»; rótulos «(entidad de ejemplo)» en I1 y «(tramo)» en I2 para U-N1.5, U-N3.1, U-N4.1 y U-N5.2 |
| Comprobación | `grep -c 'U-N4.1 → U-N3.3' ART` = 1; `grep -c 'U-N4.1 (entidad de ejemplo)' ART` = 1; `grep -c 'U-N4.1 (tramo)' ART` = 1 [E1] |

## 4. D6: decisión de la presidencia

| Campo | Contenido |
| --- | --- |
| Verificación | Los cinco pasos, abiertos (§2, grupo D6): `MSV:L7`, `ESQ:L7`, `PC:L233`, `EXC:L92-L93`, `MSV:L31-L35`. Los cinco sostienen. `EFL` existe; N2 §7.1 lo carga como realización y deja `MSV` y `ESQ` como contraste |
| Decisión | Aplicada tal cual: P-6 resuelta, no usar `ESQ` como realización no pide ficha de excepción |
| Cambio | §0: siglas `EXC` y `EFL` (y `EFL` sale de la fila «Otras», donde figuraba como sigla de núcleo). §4.6, P-6: «Resuelta por la presidencia (deuda D6, folio 008)», con el porqué. §5.1.2, «Propósito»: los cinco pasos con sus anclas, la conclusión, la acotación «como con K-I.1» y F13 por N2 §7.1. §9: «Pendiente de la presidencia» pasa a «Resuelta por la presidencia», con remisión al folio 008; el aviso sobre `ESQ` se conserva |
| Comprobación | `grep -c 'Pendiente de la presidencia' ART` = 0; `grep -ci` da 1, en la fila 1.1 de §12 («P-6 pendiente de la presidencia»), que es historia y no se toca. `grep -c 'deuda D6, folio 008' ART` = 3 [E1] |

## 5. H-PRES.1: vigencia del Plan

| Campo | Contenido |
| --- | --- |
| Verificación | Los cinco pasos, abiertos (§2, grupo H-PRES.1); los cinco sostienen. `ART` 1.1 §1.2 presentaba el Plan como «plan de trabajo de una práctica profesional supervisada (PPS)» sin decir que la vía PPS se cayó; L-5 sólo preguntaba T-22 o T-24 |
| Decisión | Aplicada tal cual |
| Cambio | 1) §1.2: «En su corte T-22 (ver «Vigencia del Plan», abajo), fija:» y, después de la viñeta del Plan, el párrafo «**Vigencia del Plan.**» con los pasos 1 a 5, sus anclas y la decisión de la presidencia (folio 008). 2) §1.1, «Para quién»: los perfiles A, B y C son «los practicantes del Plan en su corte T-22 (`PC:L273-L277`)»; no se agregan ni se quitan perfiles. 3) §10, L-5: tres opciones (T-22, 60 h y diez tareas; T-24, seis fases y doce tareas; lo que siga a la nota, 200 h estimadas), recomendación (a) con la marca, SI NO RESPONDÉS: rige T-22 con la marca. 4) L-2 y P-15: «el marco del trabajo (PPS o nota *ad honorem*)». 5) `grep -n 'PPS'`: la única otra mención es la cita textual de `P-README:L25` en §1.2, que se conserva. Además, §4.3, «Corte T-22», remite a la vigencia de §1.2. Siglas `P-README` y `PV-04` en §0 |
| Comprobación | `grep -n 'PPS' ART`: L82 (cita), L88, L89, L91 (pasos de la vigencia), L404 (P-15) y L946 (L-2); ninguna la presenta como vigente [E1] |

## 6. Hallazgos propios del aplicador

| Id | Nivel | Qué | Decisión y cambio |
| --- | --- | --- | --- |
| H-APL.1 | P3 | El texto del análisis para T5 separa U-N3.1 de U-N1.5 con «;» (líneas en paralelo), pero U-N3.1 pide U-N1.5 (`ART` 1.1 L501). Quedaría un caso «mismo tramo, sin orden», como los que §4.3 ya corrigió (U-N5.4, U-N5.7) | Aplicado: T5 dice «U-N1.5 con U-N5.2 → U-N3.1 sobre la entidad de ejemplo → U-N3.3 (ingreso del panel, `PC:L277`); U-N4.1 → U-N3.3». No agrega unidades |
| H-APL.2 | P3 | La fila nueva de la comprobación de §4.3 (texto del análisis) no nombraba U-N4.1, que H-D1.13 pone antes de U-N3.3 | Aplicado: la fila dice «U-N3.1; U-N4.1, para el ingreso del panel» y «con U-N4.1 antes» |
| H-APL.3 | Observación | U-N8.4 (IC) pide U-N5.3, que ahora está partida: en I2, su alta en proceso; en I4, la matriz. IC no tiene hito («según L-1») y `NI` §4.2 la pone después de I2. Si la verificación contra la spec necesitara la matriz, IC iría después de I4 [C] | Sin cambio: no hay ancla que diga cuál parte pide U-N8.4. Queda para el veredicto complementario |
| H-APL.4 | Observación | §1.1 y la cabecera («Audiencia») dicen «perfiles A, B y C»; la carta pide atribuirlos en §1.1. La cabecera se dejó igual | Sin cambio: la vigencia queda dicha en §1.2 y §1.1 |

## 7. Comprobación global

Sobre `ART` 1.2 y la copia 1.1, 2026-12-06 [E1]:

| Medida | 1.1 | 1.2 | Comando |
| --- | --- | --- | --- |
| Unidades en §5 | 60 | 60 | `awk '/^## 5\. /{f=1} /^## 6\. /{f=0} f && /^\| U-N[0-9]+\.[0-9]+ /' \| wc -l` |
| Temas en §5 | 191 | 191 | ídem con `/^\| T-N[0-9]+\.[0-9]+\.[0-9]+ /` |
| Filas de unidades y temas de §5 | idénticas | idénticas | `md5sum` de las filas `^\| [UT]-N` de §5: `3b5136f6…` en las dos |
| Ejemplos (§6, «Cuenta»: 126) | §6 idéntico | §6 idéntico | `md5sum` de §6: `9c1d48f5…` en las dos; identificadores `EJ-N…` distintos citados en todo `ART`: 72 y 72 |
| `grep -c 'queda para el jurado\|lo elige el jurado\|Pendiente de la presidencia'` | 4 | **0** | `grep -c` |
| Líneas y caracteres | 984 · 117 337 | 1010 · 125 834 | `wc -lm` |
| Líneas distintas | — | 88 (`<` y `>`) | `diff \| grep -c '^[<>]'` |

**Tabla de §7 contra la columna «Prerreq.» de §5**, unidad por unidad, en el orden de los incrementos (I0, I1, I2, I3, I4, I5, IC, I6, I7):
- **I0:** U-N1.0 (—); U-N6.1 (terminal); U-N7.1 a U-N7.7 (en cadena, U-N7.4 con U-N1.2 en paralelo); U-N9.1, U-N9.2; U-N1.1 → U-N1.4 en lo conceptual; U-N1.7 en su parte de ADR (U-N1.2); U-N2.1 (U-N1.3, U-N1.4, diccionario de T3). Sin salto.
- **I1:** U-N1.5 (U-N1.3, U-N1.4, historia); U-N1.6 (U-N1.2 a U-N1.5); T-N1.7.3 (U-N1.6); U-N5.1 (U-N1.2); U-N5.2 (U-N1.4, U-N1.5); U-N6.2, U-N6.3 (U-N6.1); U-N4.1 (U-N1.0, U-N1.3); U-N3.1 (U-N1.5, U-N1.3); U-N3.3 (U-N3.1; U-N4.1); U-N3.5 (U-N1.3; U-N3.3 sólo para la clave de firma). Sin salto.
- **I2:** U-N2.2 (U-N2.1; U-N6.2); U-N2.3 (U-N2.2; U-N6.1); U-N3.2 (U-N3.1); U-N5.3, parte de alta (U-N5.2; U-N3.1); U-N4.2 (U-N7.3; U-N4.1); U-N4.3 (U-N4.1, U-N4.2; U-N1.5, U-N2.1, U-N3.1). Sin salto.
- **I3:** U-N2.4 (U-N2.3; catálogo de T2). Sin salto.
- **I4:** U-N3.4 (U-N3.3); U-N3.6 (U-N3.3, U-N3.4; U-N2.5, mismo incremento, ciclo cortado en §4.3); U-N2.5 (U-N2.2, U-N2.3); U-N4.5 (U-N3.3, U-N3.4; U-N4.3); U-N5.3, matriz (U-N3.4); U-N6.4 (U-N6.3); U-N6.5 (U-N6.2, U-N6.4); U-N5.4 (U-N5.3; U-N2.2 a U-N2.4; U-N6.5). Sin salto.
- **I5:** U-N5.6 (U-N7.3; U-N5.1); U-N4.7 (U-N4.2, U-N4.3); U-N5.7 (U-N5.6; U-N4.7). Sin salto.
- **IC:** U-N8.1 a U-N8.4 (N7, N1, U-N5.2, U-N6.1, U-N5.3, U-N3.2), después de I2 (ver H-APL.3).
- **I6:** U-N2.6 (U-N2.2, U-N2.3); U-N9.3 (U-N9.2); U-N4.4, U-N4.6 (U-N4.1); U-N9.4 (T-N9.3.3, U-N3.1, U-N4.6, U-N1.3), con el orden declarado. **I7:** U-N9.2, U-N5.4. Sin salto.

**Ningún prerrequisito hacia adelante en §7.** Tampoco en §4.3: U-N3.1 → U-N3.3 en T5, con U-N4.1 antes; U-N3.4 en T6–T7, después de T5; la matriz de U-N3.4 en T4 sigue resuelta como documento.

Sigue: veredicto complementario · jurado
