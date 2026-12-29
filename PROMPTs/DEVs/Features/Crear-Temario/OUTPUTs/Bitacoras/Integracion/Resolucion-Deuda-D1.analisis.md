# Análisis de la deuda D1: U-N3.3 en los incrementos y tema piloto

## Índice
1. [Cabecera](#1-cabecera)
2. [D1-a · Dónde va U-N3.3](#2-d1-a--dónde-va-u-n33)
3. [Otras unidades de §7 con prerrequisito hacia adelante](#3-otras-unidades-de-7-con-prerrequisito-hacia-adelante)
4. [D1-b · Tema piloto](#4-d1-b--tema-piloto)
5. [Lo que queda abierto](#5-lo-que-queda-abierto)

## 1. Cabecera

- **Carta:** `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/021-carta-decisor-deuda-d1.md`. **Quién:** el decisor de la deuda D1, para la presidencia (folio 008). **Fecha:** 2026-12-06.
- **Objeto:** las dos P1 de D1 (`Veredicto-Del-Jurado.md` §5): D1-a, dónde va U-N3.3 y toda unidad de §7 con un prerrequisito posterior; D1-b, el tema piloto de §8, paso 2.
- **Método:** `KB/Knowledge-Excepcion-A-Un-Conocimiento.md` §5.3 (pesos antes de puntuar, 0 a 3 con evidencia, dos caminos). Anclas de `ART` §0.
- **Leído:** `ART` §0, §3.1, §3.3, §4.3, §5 (las tablas de unidades y las de temas de N1, N3 y N7), §6 a §9 y §10.1; `NI` §4; `COH` §3.1-§3.2; N1, N3, N5 y N7 en su §4 y N1 y N7 en su §5; N10 §8; veredicto §2 y §5; `PC:L275-L277`, `L323`, `L338-L345`, `L380-L402`; `PA:L239`, `L346-L352`, `L384-L388` [E1: `sed -n`].

## 2. D1-a · Dónde va U-N3.3

**El hecho.** `ART:L839` pone U-N3.3 en I1 (36 h); `ART:L503` le da el prerrequisito U-N3.1, que entra en I2 (`ART:L840`); §4.3 la pone en T6–T7 (`ART:L294`) [E2].

**Lo que el Plan dice del esqueleto.** La porción C lleva «en el esqueleto, ingreso, separación de cuentas y primer registro de fecha y autor» (`PC:L277`) [E1: `sed -n 277p`]; la tarea 5 es un «esqueleto por referente con entidad de ejemplo de punta a punta sin geometría» (`PC:L341`), con «36 h: primera integración aprobada» (`PC:L385`). N3 ancla el nivel esencial de U-N3.3 en esa línea: «Esencial el concepto y el ingreso» (N3 §4, L189) [E2]. D.4 fija para el esqueleto «ingreso, entidad de punta a punta, autor, API documentada» (`PA:L352`), con la marca «⚠ T-24» (`PA:L348`) [E1]. El terminado de I1 dice «El panel consume la API por loopback (K-I.1)» (`NI` §4.2) [E2]: I1 ya necesita U-N3.1, con o sin U-N3.3. Y U-N3.3 busca «configurar el ingreso del panel» (`ART:L503`): usa U-N4.1.

```text
ANÁLISIS DEL CAMINO DE COMPROMISO — D1-a (U-N3.3)
  Sigue rigiendo:   ART §5.1.3 (prerrequisitos de N3); NI §4.2 (qué demuestra cada incremento); Plan T-22.
  Alternativas:
    Alt-1  U-N3.3 sigue en I1 y se suma U-N3.1 a I1, sobre la entidad de ejemplo; §4.3 lo acompaña en T5.
           Es la más cercana a cumplir el Plan (PC:L277) y NI §4.2.
    Alt-2  U-N3.3 sale de I1 (queda en I4) y §4.3 no cambia: la salida que nombra el jurado.
    Alt-3  Alt-1 más U-N3.2 en I1, por «API documentada» de D.4 (PA:L352).
    Descartada antes de ponderar: Alt-0, U-N3.3 en I1 sin U-N3.1: contradice ART:L503 y K-I.1
      (la cookie del panel viaja en loopback hacia la API, ART §5.1.3) [E2].
  Criterios y pesos (fijados antes de puntuar):
    K-1 Ningún prerrequisito hacia adelante — 3 — ART §4.3, tabla «prerrequisito → tramo»
    K-2 Fidelidad a hitos y terminado     — 3 — PC:L382-L402, PC:L340, PC:L277, PA:L239. Es el
        «cercanía a cumplir» del método: el orden se ancla al Plan (ART §4.3, Fundamento)
    K-3 Reversibilidad                     — 1 — método §5.3 (fijo). Pesa poco: las tres se deshacen editando texto
    K-4 Cambio mínimo en ART               — 1 — carta 021 §2
    K-5 Carga del tramo para un novel      — 1 — PP-1 (ART §10.1). Es [C]: no desempata
```

| Criterio (peso) | Alt-1 | Alt-2 | Alt-3 |
| --- | --- | --- | --- |
| K-1 (3) | 3: U-N3.1 antes de U-N3.3 en I1; el endpoint que pide el terminado de I1 existe | 2: el terminado de I1 (panel → API) sigue pidiendo U-N3.1, en I2 | 3: como Alt-1 |
| K-2 (3) | 3: el ingreso queda en el esqueleto (`PC:L277`, N3 §4 L189) a las 36 h (`PC:L385`) | 1: saca el ingreso del esqueleto contra `PC:L277`, y NI §4.2, I1, «e ingreso», queda sin unidad | 3: «API documentada» es de D.4, marcada T-24 |
| K-3 (1) | 3: cambio de texto, sin contrato publicado | 3 | 3 |
| K-4 (1) | 1: filas I1 e I2, L849 y tres filas de §4.3 | 3: un ítem de I1 y L849 | 0: Alt-1 más U-N3.2 |
| K-5 (1) | 1 [C]: T5 suma U-N3.1, U-N3.3 y U-N4.1; la T5 se reparte por referente (`PC:L323`) | 3 [C]: T5 igual | 0 [C]: más U-N3.2 |
| **Total (máx. 27)** | **23** | **18** | **21** |

**Caminos.**
- **C-1 (recomendado): Alt-1.** Pone el ingreso donde el Plan lo pide y da a I1 su endpoint. Reversible: si rige T-24 (L-5), §4.3 y §7 se rehacen igual.
- **Sin C-2.** Quedó segunda Alt-3, que Alt-1 domina: no gana con ningún peso mientras rija T-22; sólo cuenta si rige T-24 y con él D.4. Alt-2, la del jurado, saldría primera sólo con K-2 en peso 0, o con K-5 en peso 4 o más, que es más que el Plan y apoyado en [C]: no es razonable.
- **Mientras se decide:** rige `ART` 1.1 con la diferencia declarada en L849.

**Texto exacto que se propone para `ART` §7** (filas I1, I2, I4 e I5; las de I0, IC e I6, en §3):

```text
| I1 | Esqueleto de punta a punta, sin geometría; prueba de dirección de dependencias en verde | 36 h | U-N1.1, U-N1.3, U-N1.5 (entidad de ejemplo), U-N1.6; T-N1.7.3 (ficha de paquete, versiones fijadas); U-N5.1, U-N5.2; U-N6.2, U-N6.3; U-N3.1 (entidad de ejemplo) → U-N3.3 (ingreso del panel); U-N3.5 en su parte esencial (cadena de conexión); U-N4.1 |
| I2 | Porción A: tramo con superficie (E1) | 39 h | U-N1.4, U-N1.5 (tramo); U-N2.1 a U-N2.3; U-N3.1 (tramo), U-N3.2; U-N5.2, U-N5.3 sin la matriz de niveles; U-N4.1 a U-N4.3 |
| I4 | Porción C: niveles 1 y 2, autor sin suplantación | 46–49 h | U-N3.3 (401 frente a 403) → U-N3.4 → U-N3.6; U-N2.5; U-N4.5; U-N5.3 (matriz nivel × operación, 200 y 403); U-N6.4 → U-N6.5 → U-N5.4 |
| I5 | Cierre desde cero (E4) | 51–60 h | U-N6.5 (desde cero, en otra computadora); U-N5.6; U-N4.7 → U-N5.7; U-N2.2 a U-N2.4 vía EJ-N2.I; fichas H-1 y H-2, A CONSTRUIR |
```

**Nota que reemplaza `ART:L849`:**

> El terminado de cada incremento está en `NI` §4.2. **U-N3.3, resuelta (deuda D1, folio 008).** El ingreso va en el esqueleto: «en el esqueleto, ingreso, separación de cuentas y primer registro de fecha y autor» (`PC:L277`), línea en la que N3 §4 ancla el nivel de U-N3.3. Por eso I1 suma U-N3.1 sobre la entidad de ejemplo, antes de U-N3.3, que es además el endpoint que el panel consume por loopback (K-I.1). En I4, U-N3.3 se completa con el 403, que llega con U-N3.4. §4.3 se alinea en T5. Las demás unidades que apuntaban a un incremento posterior se corrigieron con el mismo criterio (U-N1.0, U-N1.7, U-N5.3, U-N5.4).

**Texto exacto para `ART` §4.3**, filas T5 y T6–T7:

```text
| T5, primera integración a 36 h | U-N6.2 → U-N6.3; U-N1.5 con U-N5.2; U-N1.6 con la prueba de arquitectura (K-I.2); T-N1.7.3 (ficha de paquete, versiones fijadas); U-N3.5 en su parte esencial (cadena de conexión); U-N4.1; U-N3.1 sobre la entidad de ejemplo → U-N3.3 (ingreso del panel, `PC:L277`) |
| T6–T7, hasta 51 h | U-N2.2 → U-N2.3 → U-N2.4; U-N3.1 sobre el tramo → U-N3.2 → U-N3.4 (niveles 1 y 2), que completa U-N3.3 con el 403 → U-N5.3; U-N2.5 (columnas de fecha y autor) → U-N3.6 → prueba de autor de U-N2.5; U-N4.2 → U-N4.3 (después de U-N3.1) → U-N4.5 (después de U-N3.4); U-N6.4 → U-N6.5 → U-N5.4 |
```

Fila nueva de la tabla «prerrequisito → tramo»:

```text
| U-N3.3 (T6–T7 en 1.1; I1 en §7) | U-N3.1 | §4.3 y §7 no coincidían | U-N3.1 (entidad de ejemplo) y U-N3.3 (ingreso) a T5; el 403, en T6–T7 con U-N3.4 | `PC:L277`; N3 §4, U-N3.3, Nivel [E2]; deuda D1 |
```

## 3. Otras unidades de §7 con prerrequisito hacia adelante

Cada unidad de I0 a I7 e IC (`ART:L838-L846`) contra la columna «Prerreq.» de §5 [E1: `awk` sobre las filas `U-N…` de `ART:L395-L800`]. Criterios: los de D1-a, K-1 y K-2 primero; la alternativa descartada va en la fila.

| Unidad (inc.) | Pide, y dónde está | Decisión | Frente a | Ancla |
| --- | --- | --- | --- | --- |
| U-N1.7 (I0) | ficha de paquete: U-N1.6 (I1) | I0 lleva «U-N1.7 en su parte de ADR (T-N1.7.1, T-N1.7.2)»; T-N1.7.3 va a I1 | toda U-N1.7 en I1: pierde el ADR de las 32 h (`PA:L386`) | `ART:L420`; §4.3, fila U-N1.7 |
| U-N1.1 (I0) | U-N1.0, que no figura en ningún incremento | I0 empieza con «U-N1.0 (C#) y U-N6.1, desde el inicio» | dejarla fuera: la base exigida queda sin lugar en el caso | `ART:L414`; §4.3, fila «Base» |
| U-N1.5, U-N1.6, U-N5.2 (I1) | U-N1.4: I0 «en lo conceptual»; I2, el tramo | Sin salto: I0 da el concepto (T3, sin código). U-N1.5 queda en I1 e I2, rotulada: entidad de ejemplo (`PC:L341`) y tramo (`PC:L386`) | quitarla de I1: el esqueleto queda sin caso de uso («de punta a punta») | `ART:L417-L419`, `L674` |
| U-N3.5 (I1) | U-N3.3 sólo para la clave de firma | Se escribe «en su parte esencial (cadena de conexión)», como en §4.3; con Alt-1, U-N3.3 está igual en I1 | — | `ART:L505`; H-INT.3 |
| U-N4.1 (I1) | U-N1.0, U-N1.3: antes | Sin salto; en §4.3 pasa a T5 (§2): el ingreso del panel la usa | — | `ART:L627`, `L503` |
| U-N5.3 (I2) | U-N3.4 (I4) | Se parte: en I2, el alta en proceso con 200 y 400 (T-N5.3.1), que pide U-N3.1; en I4, la matriz nivel × operación con 200 y 403 | toda en I4: I2 queda sin prueba en proceso de la API que expone | `ART:L675`, `L504`; N5 §4 pide «U-N5.2; N3» (N5:L168) |
| U-N5.4 (I4) | U-N6.5 (I5) | U-N6.4 → U-N6.5 pasan a I4, antes de U-N5.4, como en §4.3; I5 conserva U-N6.5 para «desde cero» | U-N5.4 en I5: la porción C no se prueba contra PostGIS antes del Encuentro 3 (`PC:L386`; `PA:L239`, punto 3) | `ART:L676`, `L693` (base del Compose, K-I.4) |
| U-N9.4 (I6) | T-N9.3.3, U-N4.6, U-N3.1 | Mismo incremento: se declara el orden U-N9.3 → U-N4.6 → U-N9.4 | — | `ART:L761` |
| U-N8.4 (IC) | U-N5.3, U-N3.2 | Sin salto: IC sigue a I2, que los trae | — | `ART:L596`; `NI` §4.2 |

**Texto exacto para la fila I0 de §7:**

```text
| I0 | Del problema a la lista, sin código (E7) | T1–T4, 16 y 32 h | U-N1.0 (C#) y U-N6.1, desde el inicio; U-N7.1 a U-N7.5, U-N7.7 y lo esencial de U-N7.6; U-N9.1, U-N9.2; U-N1.1 a U-N1.4 en lo conceptual y U-N1.7 en su parte de ADR (T-N1.7.1, T-N1.7.2); U-N2.1 |
```

En I6 se agrega, al final de la celda de unidades: «; orden: U-N9.3 → U-N4.6 → U-N9.4». IC no cambia.

## 4. D1-b · Tema piloto

**Mandato.** «Un tema esencial recorre el flujo completo de §7.2. Propuesta: un tema de N7 o de N1, porque abren el orden de estudio. Lo elige la integración» (N10 §8.2, paso 2) [E2]. El flujo incluye G2, «Existentes con salida capturada y `sdk_validado`» (`ART` §3.3) [E2]: un piloto sin código la pasa sin ejercerla.

```text
ANÁLISIS — D1-b (tema piloto)
  Candidatos: T-N7.2.1 Problema; T-N7.3.3 Historia de usuario; T-N7.6.2 Sprint Goal;
              T-N1.1.2 Solución, proyecto, referencia; T-N1.2.1 Regla de dependencia;
              T-N1.4.1 Entity, Value Object, regla, invariante.
    Descartados antes de ponderar: T-N7.1.3 (complementario, ART:L544); T-N1.0.1, T-N1.0.2,
      T-N1.2.2 (sin pregunta propia, ART:L425-L426, L431).
  Criterios y pesos (fijados antes de puntuar):
    B-1 Nivel esencial                         — 2 — N10 §5.4; ART §3.1, Nivel
    B-2 Lugar temprano en el orden              — 2 — ART §4.3; N10 §8.2, paso 4
    B-3 Ejerce la plantilla completa            — 3 — ART §3.1; N10 §5: pregunta propia que cumple
        las tres condiciones, «qué no es» con vecino, escenario para la sección 3
    B-4 Ejemplo E con salida registrada (o PdC) — 3 — ART §6 y §7; es lo que G2 necesita
    B-5 Responde PP-1 a PP-3 y deja medir G4    — 2 — ART §10.1 y §3.3
    B-6 Poca dependencia de otros núcleos       — 1 — carta 021 §2
```

| Tema | B-1 (2) | B-2 (2) | B-3 (3) | B-4 (3) | B-5 (2) | B-6 (1) | Total (39) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-N7.2.1 | 3: tarea 1 (`ART:L545`) | 3: T1–T2 | 1: «¿Qué problema queremos resolver?» nombra el término (condición 1, `ART:L136`); N7 sin columna de escenario (`ART:L402`) | 2: EJ-N7.2 E, documento: G2 sin `sdk_validado` | 1: PP-2; el vecino es «la solución» | 3: sólo U-N7.1 | **26** |
| T-N7.3.3 | 3: tarea 2 (`PC:L338`) | 3: T1–T2 | 2: pregunta propia y «no es una tarea ni una tecnología»; sin escenario (`ART:L402`) | 2: EJ-N7.3 E (`CE1`, malo y corregido; N7 §5 L319), documento | 2: PP-2 y G4 con vecinos T-N7.4.2 y T-N7.3.4; PP-3 sólo en parte (C es N8, sin fuente, L-1) | 3: U-N7.2 | **31** |
| T-N7.6.2 | 3: Goal esencial (`ART:L549`) | 1: T4, tras U-N7.5 | 2: completas, pero «el Sprint no aplica en un plan por horas» (`ART` §5.2.1, Guías) | 2: EJ-N7.1, el mapa | 1: pregunta y negación son las del mapa del método (`ART:L134`): quien lo recuerda pasa G4 sin identificar | 3: U-N7.5 | **25** |
| T-N1.1.2 | 3: `PC:L229` (`ART:L414`) | 2: T3, primer tema de N1 con ejemplo | 3: «¿Qué le permite a un proyecto usar los tipos de otro?» · «no es el `using`»; E1 · C3 | 3: EJ-N1.1 E, salida registrada, L02 a L04 [E1: `ls LAB/capturas`] | 2: PP-1 directo (pide U-N1.0 y abre T3); PP-2 con vecino `using`; PP-3 no (U-N1.1 no es C1) | 3: sólo U-N1.0, de N1 | **35** |
| T-N1.2.1 | 3: `PC:L230` | 2: T3 | 3: pregunta propia, «no es una ubicación en disco», C1 y C2 | 0: sin ejemplo propio; PdC-4 usa EJ-N1.11 (AC) y EJ-N1.8 (Er), en el paso 5 (`NI` §6) | 3: PP-1 (T3), PP-2, PP-3 (C1) | 3: U-N1.1 | **28** |
| T-N1.4.1 | 3: `PC:L178` | 2: T3, tras U-N1.2 | 3: pregunta propia, «no es la fila de la tabla», E1, E2 · C4 | 3: EJ-N1.4 E, L09 y L10 (N1 §5 L305) | 2: PP-1 en parte, PP-2; PP-3 no | 2: pide T2 de N7 (`ART:L417`) | **34** |

**Caminos.**
- **C-1 (elegido): T-N1.1.2 Solución, proyecto, referencia (U-N1.1).** Ejerce G2 con salida y SDK, la plantilla con escenario y PP-1.
- **Segundo, por si el primero no sirve: T-N7.3.3 Historia de usuario (U-N7.3).** Por puntaje quedó segundo T-N1.4.1 (34), pero la falla que prevé PP-1, un novel sin el C# de U-N1.0, cuyo material está A CONSTRUIR (`ART:L426`), alcanza también a T-N1.4.1, de la misma cadena (`ART:L414-L417`). T-N7.3.3 no pide C# ni cómputo. Sale primero si B-4 pesa 0 y B-3 pesa 1 (20 contra 21), es decir, si el piloto no mide G2.
- **Cuándo se pasa al segundo** (lo comprueba el coordinador al empezar): si U-N1.0 no tiene material o no hay cómputo para repetir EJ-N1.1 con el SDK fijado (`ART` §8, condición previa).
- **Qué responde:** PP-1 y PP-2, y fija los umbrales de G4 (`ART` §3.3). PP-3 no lo responde un tema solo: lo mide PdC-6 (paso 5).

**Texto exacto que se propone para `ART` §8, paso 2:**

```text
| 2 | Piloto: el tema **T-N1.1.2 Solución, proyecto, referencia** (U-N1.1) recorre el flujo completo de §3.3, con EJ-N1.1. Si U-N1.0 no tiene material o no hay cómputo para repetir la salida de EJ-N1.1 con el SDK fijado, el piloto es **T-N7.3.3 Historia de usuario** (U-N7.3), con EJ-N7.3. Mide G4 y responde PP-1 y PP-2 de §10.1; PP-3 lo mide PdC-6 en el paso 5. **Quién eligió:** la presidencia, en la resolución de la deuda D1 (folio 008). **Quién lo conduce:** el coordinador (V-COO), que lleva «turnos, asignación de revisores y seguimiento de compuertas» (N10 §7.1) | G1 a G5 | N10 §8.2; resolución D1 |
```

**Texto exacto para `ART` §9, Q7:**

> **Q7 · Segunda instancia.** La de §8, en ese orden y con esas compuertas: el tema piloto es T-N1.1.2 y, si no sirve, T-N7.3.3; lo eligió la presidencia en la resolución de la deuda D1 y lo conduce el coordinador (§8, paso 2). Los umbrales de G4 y los diez documentos por tema quedan A CONSTRUIR y A PRODUCIR.

## 5. Lo que queda abierto

- **Punto 5 del terminado de I1.** `NI` §4.2 lo pide en I1 y `PC:L277` pone en el esqueleto el «primer registro de fecha y autor», pero U-N2.5 y U-N3.6 están en I4: terminado sin unidad, no prerrequisito. Queda para la presidencia.
- **U-N5.6.** §4.3 la pone en T4 y §7, en I5: va después, sin romper prerrequisitos; no se tocó.
- **T-24.** D.4 (`PA:L348`) lleva la marca T-24; si L-5 resuelve T-24, este análisis se rehace con §4.3 y §7.
- **Carga de T5 (PP-1).** Alt-1 suma tres unidades a T5: [C], lo mide el piloto.

Sigue: refutación · refutador de la deuda D1
