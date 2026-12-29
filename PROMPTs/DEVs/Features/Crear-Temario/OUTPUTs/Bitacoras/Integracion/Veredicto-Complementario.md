# Veredicto complementario sobre el temario 1.2

## Índice
1. [Cabecera](#1-cabecera)
2. [Votos de Q6 y Q7](#2-votos-de-q6-y-q7)
3. [D6](#3-d6)
4. [Rechazos del aplicador](#4-rechazos-del-aplicador)
5. [Alcance del cambio](#5-alcance-del-cambio)
6. [Restricciones duras](#6-restricciones-duras)
7. [Veredicto global](#7-veredicto-global)

## 1. Cabecera

- **Carta:** `evidencia/024`. **Objeto:** `ART` 1.2, con 1010 líneas (`ART:Ln`). La copia 1.1 tiene 984 [E1: `wc -lm`].
- **Leído:** el veredicto anterior, el análisis, la refutación y la aplicación, las cartas 021 a 023 y `002` §3 a §5. De `ART`: §1.1, §1.2, §4.3, §4.6, §5 («Prerreq.»), §7 a §10 y §12. `diff` 1.1 → 1.2: 30 bloques.
- **Comprobado con `grep` y `diff`, 2026-12-06 [E1]:** siguen 60 unidades y 191 temas. Las filas `U-N` y `T-N` de §5 no cambiaron, y tampoco §3 ni §6 (el `diff` da 0 líneas en cada caso). `grep -c 'queda para el jurado\|lo elige el jurado\|Pendiente de la presidencia'` pasa de 4 a 0. El folio 008 todavía no existe: `actuaciones/` llega hasta el 007.

## 2. Votos de Q6 y Q7

| Q | Voto | Motivo y ancla |
| --- | --- | --- |
| Q6 | **RESPONDIDA** | Recorrí la tabla de §7 (`ART:L857-L866`) fila por fila contra la columna «Prerreq.» de §5. Ninguna unidad tiene un prerrequisito en un incremento posterior [E2]. U-N3.1 (entidad de ejemplo) → U-N3.3 en I1, con U-N4.1 antes; el 403 queda en I4 con U-N3.4. U-N5.3 está partida: el alta (201 y 400), que es su evaluación en §5 (`ART:L694`), va en I2; la matriz (200 y 403), que es la evaluación de U-N3.4 (`ART:L523`), va en I4. La partición tiene ancla en `COH:L111` («Endpoints y autorización», U-N3.1 y U-N3.4). U-N6.4 → U-N6.5 → U-N5.4 están en I4, e I6 declara su orden. §4.3 coincide con §7 en T5 y en T6–T7 (`ART:L304-L305`, `L323`) |
| Q7 | **RESPONDIDA** | El piloto es T-N1.1.2 y el segundo, T-N7.3.3 (`ART:L904`). La elección tiene fundamento: un análisis con criterios y pesos que la refutación no pudo tumbar. T-N1.1.2 es esencial, tiene pregunta propia y «qué no es» (`ART:L440`), y su ejemplo, EJ-N1.1, tiene salida registrada. La condición para pasar al segundo es una sola (H-D1.1). El mandato viene de N10 §8.2, «Lo elige la integración», que adopta la presidencia. Lo conduce V-COO, que se encarga de «Turnos, asignación de revisores y seguimiento de compuertas» (N10:L254) [E1]. **Condición:** la remisión al folio 008 se cumple recién cuando la presidencia lo asiente |

**Observaciones de Q6 (P3; no cambian el voto):**
- La celda «Prerreq.» de U-N5.3 en §5 no anota la partición, como sí lo hacen las de U-N1.7 y U-N3.5.
- En I2, U-N1.4 no lleva el rótulo «(tramo)».
- U-N6.4, U-N6.5 y U-N2.6 tienen prerrequisitos por núcleo entero (N1, N2, N3, N4, N6). No se pueden leer al pie de la letra: U-N5.8 ↔ U-N6.6 formarían un ciclo, y U-N4.8 es opcional. Esto viene de antes de la 1.2.
- H-APL.3: `NI:L332` pone IC después de I2. No hay ancla de que U-N8.4 necesite la matriz de U-N5.3: es una conjetura [C] y sólo funda una pregunta.

## 3. D6

**Saldada.** Abrí las anclas con `sed -n` [E1]:
- `MSV:L7`: el padre se carga para un proyecto «con persistencia SQL Server por procedimientos almacenados y DataManager»;
- `ESQ:L7`: «después de haber cargado el padre»;
- `PC:L233`: «PostgreSQL con PostGIS»;
- `EXC:L92-L93`: rigen «las piezas de la base cuya `Condicion-de-carga` cumple la tarea», y la ficha aparece al «Dejar de seguir un documento que rige»;
- `MSV:L31-L35`: «No se cargan los dos».

`EFL` existe. Sostienen el silogismo de la carta 023 §3. `ART` lo aplica tal cual en la fila P-6 de §4.6 (`ART:L395`), en §5.1.2 (`ART:L470-L477`) y en §9 (`ART:L935`).

**H-PRES.1, también saldada.** Abrí `P-README:L42-L44` y `PV-04:L134-L139`, `L65` y `L156`. Las cinco citas de §1.2 (`ART:L86-L94`) coinciden con esas líneas. Además:
- `ART` aclara lo de T-24 y la nota *ad honorem*, como pide `PV-04:L139`;
- §1.1 atribuye los perfiles al corte T-22 (`ART:L74`);
- L-2 y L-5 quedaron reformuladas (`ART:L946`, `L949`), y la fila P-15 también (`ART:L404`);
- `grep -n PPS` no muestra ninguna mención que presente la PPS como vigente.

## 4. Rechazos del aplicador

El aplicador **no rechazó ningún hallazgo**: aceptó los 13. Los aceptados sin cambio en `ART` están fundados:
- **H-D1.8:** desempata el orden de T3, U-N1.1 antes que U-N1.3 (`ART:L302`);
- **H-D1.10 y H-D1.11:** `ART` no lleva la suma ni cita `PC:L229` en §8;
- **H-D1.2 y H-D1.3:** el análisis no se corrige, porque la carta autorizaba dos archivos; §7 y §8 dicen que la decisión no descansa en los puntos.

Las observaciones sin cambio también: H-APL.4 (la carta 023 §3 bis limita a §1.1) y H-APL.3 (es [C], ver §2).

## 5. Alcance del cambio

Los 30 bloques del `diff` caen en la cabecera, §0, §1.1, §1.2, §4.3, §4.6, §5.1.2, §7 a §12. Tres quedan fuera de lo mandado, todos P3 y sin efecto sobre el contenido:

| Id | Bloque | Por qué queda fuera |
| --- | --- | --- |
| H-VC.1 | `ART:L11`, cabecera, «Insumos leídos» | La carta 023 §4 sólo manda Versión, Estado y Autor |
| H-VC.2 | `ART:L294`, §4.3, párrafo «Corte T-22» | Es una remisión a la vigencia. §4.3 no está entre las secciones de H-PRES.1, y D1 no cambia ese párrafo |
| H-VC.3 | `ART:L971`, §11, fila WF3 | Ninguna carta lo manda. Es trazabilidad |

Son coherentes con lo decidido; no se revierten.

**Q1 a Q5:** rigen los votos anteriores. §5 y §6 siguen idénticos; la tabla de §4.3 se corrigió sin perder filas (sus líneas se corrieron 11).

## 6. Restricciones duras

**Ninguna quedó violada: no hay P0.**
1. **No inventar:** cada ancla nueva que abrí sostiene, y las 60 unidades, los 191 temas y los 126 ejemplos siguen sin cambios.
2. **Archivos del PO:** tool-prompt a las 12:01 e `INPUTs/` a las 11:56 o antes [E1: `ls`]; en `CT/`, sólo `ART` y la aplicación son posteriores a la copia 1.1 [E1: `find -newer`].
3. **Fuentes:** el Plan es del 2026-11-19; `MSV`, `ESQ`, `EFL` y `EXC`, de octubre.
4. **Sin cómputo:** sólo lectura.

## 7. Veredicto global

**APROBADO CON DEUDA.** D1 y D6 quedan saldadas en `ART` 1.2. Su cierre formal es el asiento del folio 008. H-PRES.1 queda aplicada. No hay P0 ni P1 nuevos.

Deuda que sigue abierta:
- **D2 · Segunda instancia, G1:** 57 temas sin «qué no es».
- **D3 · Segunda instancia:**
  - preguntas propias para los 23 temas marcados, empezando por T-N1.2.2;
  - la pregunta y el ejemplo .NET 10 de T-N5.7.3.
- **D4 · Segunda instancia:** las fichas H-1 y H-2.
- **D5 · A PRODUCIR:**
  - los 10 documentos por tema;
  - glosario, listas, README y mapa por contexto.
- **D7 · Quien pidió:** L-1 a L-5. L-5 ahora tiene tres opciones de plan.
- **D8 · Presidencia en el cierre (nueva, P2 y P3):**
  - darle dueño a los dos puntos abiertos de §7 (`ART:L872-L874`): el terminado de I1 sin unidad (puntos 4 y 5 de `PA:L239`) y la pantalla de I2 frente a «sin pantalla» (`PC:L386`);
  - las precisiones de forma de §2: la celda de U-N5.3, el rótulo de U-N1.4 y los prerrequisitos por núcleo;
  - nota de H-VC.1 a H-VC.3.

Sigue: resolución y cierre · presidencia
