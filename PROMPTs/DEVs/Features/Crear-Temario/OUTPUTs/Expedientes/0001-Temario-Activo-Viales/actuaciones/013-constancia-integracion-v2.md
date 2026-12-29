| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-08 |
| Autor | presidencia de la mesa |
| Corrige | La carta 026, regla 7: atribución de las marcas de la PPS (§4) |

# Constancia — integración de la versión 2.0, Plan de Desarrollo y prompt de construcción (WF4b)

## Índice

1. [Corridas](#1-corridas)
2. [Productos](#2-productos)
3. [Crítica, refutación y aplicación final](#3-crítica-refutación-y-aplicación-final)
4. [Error propio de la presidencia](#4-error-propio-de-la-presidencia)
5. [Visibilidad de los repos](#5-visibilidad-de-los-repos)
6. [Medición](#6-medición)

## 1. Corridas

| Workflow | Fase de INFRA | Horario (−03:00) | Agentes | Cartas |
| --- | --- | --- | --- | --- |
| `wf_9181df9f-ff3` (WF4b-1) | 1105 | 2026-12-08, de 01:47 a 02:02 | 4 Opus de esfuerzo alto, en paralelo, sin errores | 030, 031, 032 y 033 |
| Inserción (B1) | 1105 | de 02:00 a 02:04 | La presidencia, con `scratchpad/b1_insertar_bloques.py` | — |
| `wf_ad88f99b-4eb` (WF4b-2) | 1105 | de 02:08 a 02:24 | 3 Opus de esfuerzo alto: crítico y refutador en paralelo; después, el aplicador final | 034, 035 y 036 |

Entre las dos corridas, INFRA subió el tope de la 1105 de 670 a 760 con un [PASE] (02:08). La proyección pasaba el 85 % porque la 2.0 quedó más larga de lo supuesto.

## 2. Productos

| Producto | Estado al cerrar la 1105 | Caracteres (`wc -m`) |
| --- | --- | --- |
| `ART` 2.0 | 76 unidades, 243 temas y 168 ejemplos (80 A CONSTRUIR). Estado «EN REVISIÓN: jurado de la versión 2.0 (WF4c)» | 231.950 |
| `OUTPUTs/Plan-De-Desarrollo.md` | Versión 1.0, «PROPUESTA para la revisión de quien pidió» | 40.858 |
| `Redaccion-Guias-Y-Ejemplos.md` | Editado con la autorización de quien pidió. La copia del original es la evidencia 029 | 16.925 |
| `OUTPUTs/Bitacoras/Integracion-2/` | Informes del integrador, del redactor de bloques, del Plan y del prompt; los bloques; la constancia de inserción; la estimación; la crítica, la refutación y la aplicación final | — |

La inserción y las cuentas están en `Integracion-2/Insercion.constancia.md`, que esta constancia incorpora por cita.

## 3. Crítica, refutación y aplicación final

| Rol | Informe | Resultado |
| --- | --- | --- |
| Crítico de completitud (034) | `Critica-Completitud-v2.md` | Los 10 puntos de la lista de `DEV` §8 y §7 están. Hay 11 hallazgos: 1 P1, 4 P2 y 6 P3. No se perdió ningún id de la 1.5 |
| Refutador (035) | `Refutacion-v2.md` | 9 hallazgos, ninguno P0 ni P1, con 31 filas de anclas verificadas |
| Aplicador final (036) | `Aplicacion-Final-v2.md` | 20 hallazgos aplicados, 17 enteros y 3 en parte, y ninguno rechazado. `ART` pasa de 225.883 a 231.950 caracteres. A §10 va PN-4 (Semantic Kernel frente a MAF) |

**Lo que sigue SIN VERIFICAR:** las fechas de publicación de Agent OS y de BMAD Method, porque la API de GitHub cortó por límite, y si la etiqueta de BMAD es la del módulo `skills/method`.

## 4. Error propio de la presidencia

**La carta 026, regla 7, atribuyó a quien pidió la regla de las marcas de la PPS.** Decía «Nivel (respuesta de quien pidió a L-1 y L-5, `DEV:L81-L87`)».
- Lo de quien pidió es L81 a L83: las guías como referencia, de las que la PPS «tal vez sólo usen el 20 %».
- L85 a L87 son un bloque [MC]: «"Esencial", "complementario" y "opcional" quedan como marcas de la ruta de la PPS».

El crítico lo halló (H-CC2.1, P1). Cae en la letra del P0 del folio 011 §4, pero el origen es la carta de la presidencia y no los autores.

**Resolución de la presidencia:** las guías completas, con la PPS usando una parte, son decisión de quien pidió (`DEV:L81-L83`). Las marcas de la ruta son una propuesta [MC] (`DEV:L87`), que adoptó ENM-C (C-8) y que la presidencia confirma.

El aplicador final ya partió el ancla en `ART`: §3.1, §5.4.1, §5.6.1, R-N10.4 y L-1 en §10. `grep -c 'DEV:L81-L87'` da 0. Se despachó con esta aclaración a la WF4c.

## 5. Visibilidad de los repos

Medida por la presidencia a las 02:13 con la API anónima de GitHub:
- **`Activos-Viales/Documetacion.Referencia-GuiasEstudio`**, el repo de guías (`RG/`): público, con 200 y `private: false`.
- **`Activos-Viales/Documetacion.Referencia-GuiasEstudio.Documentacion`**, donde viven este expediente, el temario y la devolución: también público, con 200.
- **Nada de esta mesa está versionado:** `git status` da `PROMPTs/DEVs/` y `Mis-Devoluciones/` sin seguimiento.

Antes de versionar o publicar, rige el criterio de la casa para repos públicos: quitar sólo lo peligroso que no sirve para volver. Va al Plan, §9.4, y a la nota para quien pidió.

## 6. Medición

| Fase | Agentes | Hilo | Total | Estimado | Relación |
| --- | --- | --- | --- | --- | --- |
| 1105 | 464,8 (WF4b-1: 280,5; WF4b-2: 184,3) | 57,4 (de 01:46 a 02:26) | 522,2 | 535 (tope 760) | 0,98× |

Sigue: consistencia, aplicación de consistencia y jurado (WF4c, fase 1106) · presidencia · Despachos abiertos: WF4c (`wf_3ca3f1da-9de`), con las cartas 037 a 039 · Insumos: `ART` 2.0, el Plan y el prompt · Escaladas abiertas: «mapa-medio.png», L-3 y L-4, y las de `ART` §10, a quien pidió, sin vencimiento
