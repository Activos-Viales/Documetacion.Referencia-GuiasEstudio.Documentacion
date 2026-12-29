# Refutación del análisis de la deuda D1

## Índice
1. [Cabecera](#1-cabecera)
2. [Anclas abiertas](#2-anclas-abiertas)
3. [Hallazgos](#3-hallazgos)
4. [Juicio global](#4-juicio-global)

## 1. Cabecera

- **Carta:** `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/022-carta-refutador-deuda-d1.md`. **Quién:** el refutador de la deuda D1. **Fecha:** 2026-12-06.
- **Objeto:** `CT/OUTPUTs/Bitacoras/Integracion/Resolucion-Deuda-D1.analisis.md` (15 922 caracteres), contra el mandato de la carta `evidencia/021`.
- **Método:** abrí cada ancla con `sed -n` o `grep -n` [E1], recorrí la propuesta fila por fila contra la columna «Prerreq.» de `ART` §5 (`ART:L413-L762`) y recalculé las sumas del decisor con otros pesos. No corregí el análisis ni `ART`.

## 2. Anclas abiertas

**36 abiertas: 33 sostienen y 3 sostienen sólo en parte.** Una quedó sin abrir: `PC:L178`, que sólo funda B-1 de T-N1.4.1.

- **D1-a (14 de 14 sostienen):** `ART:L839`, `L840`, `L503` (prerrequisito U-N3.1; objetivo «Distinguir 401 de 403 y configurar el ingreso del panel»), `L294` y `L849`. `PC:L277` («en el esqueleto, ingreso, separación de cuentas y primer registro de fecha y autor»), `L323`, `L341`, `L385` y `L386`. N3:L189 («Esencial el concepto y el ingreso»). `PA:L348` (⚠ T-24), `L352` y `L239`. `NI` §4.2, I1: «El panel consume la API por loopback». La misma fila dice además «Terminado: puntos 2, 4 y 5 sobre la entidad de ejemplo» (ver H-D1.7).
- **§3 del análisis (9 sostienen, 1 en parte):** sostienen `ART:L414`, `L417-L420`, `L505`, `L596`, `L627`, `L676`, `L761`, `PA:L386` y N5:L168. Sostiene en parte `ART:L675` con T-N5.3.1 (ver H-D1.12).
- **D1-b (10 sostienen, 2 en parte):** sostienen `ART:L136`, `L402`, `L425-L426`, `L431`, `L544`, `L545`, `L549`, `PC:L230`, `PC:L338` y N7:L319. Las capturas de EJ-N1.1 existen y fueron compiladas para `net10.0` [E1: `ls …/Dot-NET-Arquitectura-Lab/capturas`; `grep -o net10.0` en L02 a L04]. EJ-N1.1 tiene estado «existente, salida registrada» (N1:L302). Sostiene en parte `PC:L229` (ver H-D1.11). Para B-5, el «PP-1 directo» de T-N1.1.2 también sostiene sólo en parte (ver H-D1.4).
- **Marcas del elegido** [E1: `grep -n '^| T-N1.1.2' ART`, L428]: tiene pregunta propia («¿Qué le permite a un proyecto usar los tipos de otro?»), «qué no es» («no es el `using`»), nivel esencial y no lleva la marca «sin pregunta propia». Su ejemplo, EJ-N1.1, está en estado E (`ART` §6). U-N1.1 se aplica en E1 · C3 (`ART:L414`).

**Prerrequisitos, con la propuesta aplicada.** Recorrí §7 (I0 a I7 e IC) y la tabla de §4.3 (Base, T1–T2, T3, T4, T5 y T6–T7 propuestos, y T8). **No quedó ningún prerrequisito en un incremento ni en un tramo posterior** [E2].
- U-N3.1 queda antes de U-N3.3 en I1 y en T5.
- U-N4.1, que pide U-N1.0 y U-N1.3, queda bien.
- U-N3.4 está en T6–T7, después de U-N3.3 (T5).
- U-N6.4 → U-N6.5 → U-N5.4 están en I4, y U-N2.4 en I3.
- U-N8.4 está en IC, que sigue a I2.
- U-N9.4 sigue el orden U-N9.3 → U-N4.6 → U-N9.4.
- U-N1.2 y U-N1.4 llegan a I1 sólo «en lo conceptual» (I0). No hay salto, porque §4.3 los pone completos en T3.

## 3. Hallazgos

| Id | Nivel | Ancla | Qué está mal | Corrección más chica |
| --- | --- | --- | --- | --- |
| H-D1.1 | P1 | E2 | El segundo piloto entra si «U-N1.0 no tiene material». Esa condición ya se cumple hoy y no la cambia ningún paso anterior al piloto. T-N1.0.2 está «A CONSTRUIR: `ARQ` excluye C# desde cero» (`ART:L426`). U-N1.0 tiene evaluación «identificación; resto A CONSTRUIR» y ejemplo AC (`ART:L413`). El paso 1 de §8 produce sólo marco y plantilla. Con el texto propuesto, el piloto pasa siempre a T-N7.3.3. Además, lo que el C# del practicante falta o trae es justamente lo que mide PP-1. | En §8, paso 2, y en «Cuándo se pasa al segundo», suprimir «U-N1.0 no tiene material o». Queda una sola condición: «no hay cómputo para repetir EJ-N1.1 con el SDK fijado». |
| H-D1.2 | P2 | E3 | K-1 cuenta dos veces. A Alt-2 le pone 2 por el terminado de I1 (el panel llama a la API), pero K-1 se define por la tabla «prerrequisito → tramo», y con Alt-2 no queda ningún prerrequisito hacia adelante. Eso es terminado, y ya está en K-2. Con K-1 = 3, Alt-2 suma 21 contra 23. Con K-2 en peso 2 empatan (20 a 20), y con K-2 en peso 1 gana Alt-2 (19 contra 17). La frase «sólo con K-2 en peso 0, o con K-5 en peso 4» es falsa. | Poner 3 en la celda K-1/Alt-2 y llevar el argumento del panel a K-2. Reescribir la sensibilidad: «Alt-2 empata con K-2 en peso 2». |
| H-D1.3 | P2 | E3 | La sensibilidad de D1-b es falsa. Con B-4 = 0 y B-3 = 1 sale primero T-N1.2.1, con 22, antes que T-N7.3.3 (21) y T-N1.1.2 (20). Con B-4 = 0 solo, gana T-N1.2.1 por 28 a 26. T-N7.3.3 no es segundo por pesos: lo sostiene el argumento de la falla de PP-1. | Decir que el segundo se elige por ese argumento y no por la tabla. Declarar que, sin G2 (B-4 = 0), el primero sería T-N1.2.1. |
| H-D1.4 | P2 | E2 | El texto de §8, paso 2, dice «responde PP-1». PP-1 hace dos preguntas (`ART` §10.1). La segunda, «¿Cabe el tramo T3 en un novel?», pide todo T3: U-N1.1 a U-N1.4, U-N7.4, el ADR, U-N2.1 y cuatro temas de N9. Un tema solo no la responde. | Escribir: «responde la primera pregunta de PP-1 y PP-2; la carga de T3 se mide en el paso 4». Ajustar Q7 igual. |
| H-D1.5 | P2 | E2 | Dos filas de la tabla «prerrequisito → tramo» de §4.3 quedan falsas al pasar U-N3.3 a T5: «U-N3.5 (T5) / U-N3.3 (T6–T7)» y «Matriz de U-N3.4 (T4) / U-N3.3 (T6–T7)». El análisis agrega una fila nueva, pero no corrige estas dos. | En las dos filas, cambiar «U-N3.3 (T6–T7)» por «U-N3.3 (T5)». En la de U-N3.5, la clave de firma va después de U-N3.1 → U-N3.3. |
| H-D1.6 | P2 | E2 | El encabezado de §7, «Unidades (`NI` §4.2)», sigue igual, pero las filas I0, I1, I2, I4, I5 e I6 dejan de coincidir con `NI` §4.2. La nota que reemplaza L849 nombra U-N1.0, U-N1.7, U-N5.3 y U-N5.4. No nombra el paso de U-N6.4 y U-N6.5 a I4 ni el orden nuevo de I6. | Encabezado: «Unidades (`NI` §4.2, corregidas por la resolución D1)». En la nota, sumar U-N6.4 y U-N6.5 (de I5 a I4) y el orden de I6. |
| H-D1.7 | P2 | E2 | §5 del análisis deja abierto sólo el punto 5 del terminado de I1. `NI` §4.2 pide en I1 los «puntos 2, 4 y 5», y el punto 4 exige que «el sistema levanta desde cero» (`PA:L239`). Eso es U-N6.5, que la propuesta pone en I4. En K-2, Alt-1 saca 3, aunque cubre sólo una de las tres cosas que `PC:L277` pide al esqueleto. Con K-2 = 2 para Alt-1, H-D1.2 corregido y K-5 fuera de la suma (H-D1.10), Alt-1 gana por 19 a 18. | Sumar el punto 4 a lo abierto y bajar K-2/Alt-1 a 2. Fundar la recomendación en las dos anclas E2 (`PC:L277` y el «loopback» de `NI` §4.2, I1), no en la diferencia de puntos. |
| H-D1.8 | P2 | E2 | Falta un candidato de N1: T-N1.3.2 Composition root. Es esencial (`ART:L435`) y tiene pregunta propia, la n.º 4: «¿Quién decide qué implementación recibe cada interfaz?». Su «qué no es» es «no es permiso para llamar a `Infrastructure` desde la UI». Va en T3, sólo pide U-N1.2 y U-N1.3 se aplica en E1 · C2 (`ART:L416`). EJ-N1.3 figura como E en `ART` §6, pero en N1:L304 el estado es «`[Compilado: … l. 14–18]`», sin la palabra «salida registrada». Con los criterios del decisor suma entre 32 y 35, así que a lo sumo empata. | Agregar la fila y declarar el desempate: U-N1.1 va antes que U-N1.3 en T3 (`ART:L291`). La elección no cambia. |
| H-D1.9 | P2 | E2 | Preexistente, pero el texto propuesto lo repite. I2 «39 h» lleva U-N4.1 a U-N4.3, que es pantalla, y `PC:L386` dice «39 h: A integra el tramo en modelo y base, sin pantalla». | Llevarlo a «Lo que queda abierto». No es materia de D1. |
| H-D1.10 | P3 | E4 | K-5 está marcado [C] («no desempata»), pero entra en la suma. La regla de escalas (§3.3) dice que un C funda «Sólo una pregunta». | Sacar K-5 del total y dejarlo como pregunta del piloto. |
| H-D1.11 | P3 | E2 | Para B-1 de T-N1.1.2 cita `PC:L229`. Esa línea es «Lenguaje y plataforma» y es el ancla de U-N1.0 (`ART:L413`), no de U-N1.1. | Citar `ART:L414` y N1:L271, donde la ficha dice «esencial». |
| H-D1.12 | P3 | E2 | Partición de U-N5.3. El análisis escribe «200 y 400 (T-N5.3.1)», pero `ART:L675` dice «201 y 400», y T-N5.3.1 (`ART:L690`) es `WebApplicationFactory`, sin códigos. La partición sí tiene ancla, pero es `COH:L111` («Endpoints y autorización», U-N3.1 y U-N3.4), no N5:L168. | Corregir a «201 y 400» y citar `COH:L111`. |
| H-D1.13 | P3 | E2 | El análisis dice que U-N3.3 «usa U-N4.1», pero la fila T5 propuesta las separa con «;», como líneas paralelas. Además, U-N4.1 y U-N5.2 se repiten en I1 e I2 sin el rótulo que sí lleva U-N1.5. | En T5, escribir «U-N4.1 → U-N3.3». Rotular las repeticiones como «(entidad de ejemplo)» y «(tramo)». |

**Cuenta:** 0 P0, 1 P1, 8 P2 y 4 P3; 13 hallazgos en total. Ninguno viola una restricción dura de `002` §5: el análisis no inventa unidades, temas ni ejemplos, y la partición de U-N5.3 tiene ancla en `COH`.

## 4. Juicio global

**D1-a sobrevive: U-N3.3 en I1, con U-N3.1 sobre la entidad de ejemplo.** No encontré ningún prerrequisito hacia adelante en §7 ni en §4.3 con la propuesta aplicada. La recomendación se apoya en dos anclas E2 que sostienen:
- `PC:L277` pone el ingreso en el esqueleto;
- `NI` §4.2, I1, pide que el panel consuma la API por loopback, lo que exige U-N3.1 en I1 también con Alt-2.

La suma de puntos es frágil: corregida por H-D1.2, H-D1.7 y H-D1.10, el margen baja de 5 a 1. Antes de adoptarla hay que corregir H-D1.2 y H-D1.5 a H-D1.7.

**D1-b sobrevive con corrección: el piloto es T-N1.1.2, y el segundo, T-N7.3.3.** Las marcas del elegido sostienen y EJ-N1.1 tiene salida en `net10.0` [E1]. Ningún tema de N7 puede ganarle con los criterios del decisor: sin columna de escenario y con ejemplos que son documentos, su máximo es 33. El único rival de N1 es T-N1.3.2, que a lo sumo empata.

Así como está escrito, la condición de paso al segundo convierte la elección en T-N7.3.3 (H-D1.1). Hay que suprimirla antes de adoptar el texto de §8, paso 2, y de Q7, y bajar «responde PP-1» a su primera pregunta (H-D1.4).

Sigue: aplicación · aplicador de la deuda D1 y D6
