| Fila | Valor |
| --- | --- |
| Tipo | informe para INFRA |
| Fecha | 2026-12-08, 15:4x |
| Autor | presidencia de la mesa (workspace-dev-9d) |
| Origen | OK de quien pidió, 2026-12-08 15:35, en la consola de workspace-dev-9d |
| Base | Plan de Desarrollo 1.1 (§6 y §7) y `Estimacion-Construccion.md` (§4 y §4 bis) |

# Las fases de la construcción de las guías (tarea 189 de INFRA)

## 1. El OK y cómo se ejecuta

**El OK, literal** (2026-12-08 15:35, transcripto 84068e68, origin human): «aprobado, no se si vos vas a ejecutar al prompt o le vas a dejar como tarea con sus fases para que INFRA te planifique la ejeución de sus fases - revisalo con INFRA y decime como lo van agestionar, por es muchisimo trabajo y tal vez lleve una, dos o tres semanas».

**Cómo se ejecuta.** Rigen tres decisiones del Plan:
- **§9.1 (a): el OK es por etapas.** Primero la 2.1 y la etapa 0, que terminan en la aprobación de quien pidió. La etapa 1, el piloto, arranca después. De la 2 a la 6 se sigue con la medida del piloto.
- **§9.2 (a): un workflow por fase,** con su carta en el expediente 0002 y su [PASE] antes de lanzarlo.
- **P4:** la sesión carga el qué (las fases, las estimaciones, las dependencias y el cómputo) y INFRA decide el cuándo (las fechas, las cuentas, las semanas y los topes). Sin fecha de INFRA no se lanza nada.

La ejecuta workspace-dev-9d, que es la presidencia de las mesas.

## 2. Las fases

La tarea 189 tiene 33 fases, de la 1133 a la 1165, y 48 dependencias.
- **Modelo:** Opus high en todos los agentes (`trabajador-liviano`). Es el mismo modelo con que se midieron los comparables. No hay líneas Fable.
- **Costo:** cada estimado incluye la parte del hilo de la presidencia (~8 %).
- **Cuentas reales:** las etapas 2 y 3 usan las cuentas reales de la 2.0, que son 76 unidades y 80 ejemplos A CONSTRUIR, más los ajustes.

| Fase | Orden | Qué | ktok | Cómputo |
| --- | --- | --- | --- | --- |
| 1133 | 1 | 2.1a · ENM-D, ENM-E, ENM-F y N13, con constructora, refutador y aplicador (12 agentes, 3 con web) | 685 | — |
| 1134 | 2 | 2.1b · Integración a `ART` 2.1 | 375 | — |
| 1135 | 3 | 2.1c · Consistencia y jurado | 160 | — |
| 1136 | 4 | 0a · Expediente 0002 (contrato), marco y plantilla del capítulo | 165 | — |
| 1137 | 5 | 0b · Base técnica de `RG/` (rama local, sin push) | 130 | ~0,3 CPU-h |
| 1138 | 6 | 0c · Trazado de las 7 guías y los 2 complementos (27 agentes) | 1.070 | — |
| 1139 | 7 | 0d · Láminas en borrador (9) y LC-00 llevada a la 2.1 | 1.135 (antes 485, reestimada con la 1129) | Inkscape, 1 núcleo |
| 1140 | 8 | **Espera: quien pidió aprueba la 2.1, el trazado y las láminas** | — | — |
| 1141 | 9 | 1 · Piloto, con medida y recálculo de las etapas 2 a 6 | 345 | ~0,2 CPU-h |
| 1142 | 10 | **Espera: quien pidió ve la medida y da el pase de la etapa 2** | — | — |
| 1143 | 11 | N6-a · U-N6.1 a U-N6.3 | 470 | ~0,5 |
| 1144 | 12 | G1-a · U-N1.9, N1 y el arranque de .NET (AJ-9) | 1.635 | ~1,5 |
| 1145 | 13 | G1-b · N2, EF Core, herencia, DAO y anexo de mapeos (AJ-1, AJ-3) | 1.615 | ~2 |
| 1146 | 14 | G1-c · N3, controladores con DTO y Minimal APIs como contraste (AJ-8) | 1.320 | ~1,4 |
| 1147 | 15 | G1-d · N4, sistema de diseño V2 y bundle JS (AJ-6) | 1.465 | ~2 |
| 1148 | 16 | N6-b · U-N6.4 y U-N6.5 | 300 | ~0,3 |
| 1149 | 17 | G2 · N5 | 1.150 | ~1,5 |
| 1150 | 18 | N6-c y N9 · U-N6.6 y Mapas y GIS | 1.265 | ~2,5 |
| 1151 | 19 | G3 · N7 | 940 | ~0,8 |
| 1152 | 20 | G4 · N11 | 1.025 | ~1,5 y modelo local SIN VERIFICAR |
| 1153 | 21 | G5 · U-N8.0 y N8 | 935 | ~1,2 |
| 1154 | 22 | G6 · N12 y la consola conversacional (AJ-7, AJ-10) | 1.240 | ~1 |
| 1155 | 23 | G7 · N13, móviles con UICascaron (SIN MEDIR) | 1.000 | build MAUI SIN VERIFICAR |
| 1156 | 24 | 4a · ID-1, de I0 a I2 (D8 antes de I1 e I2), PdC-4 y PdC-2 | 725 | ~2, con PostGIS |
| 1157 | 25 | 4b · ID-1, de I3 a I5, PdC-3 y PdC-1 | 725 | ~2 |
| 1158 | 26 | 4c · ID-2C, `Comparacion.md` y PdC-6 | 1.640 | ~3 |
| 1159 | 27 | 4d · ID-3 y PdC-5 | 400 | ~0,5 |
| 1160 | 28 | 5 · Piezas transversales | 755 | — |
| 1161 | 29 | P · Versión preliminar de las guías 1 a 3 | 110 | — |
| 1162 | 30 | **Espera: quien pidió revisa la preliminar** (no frena a las demás fases) | — | — |
| 1163 | 31 | 6 · Cohesión final | 1.005 | — |
| 1164 | 32 | **Espera: quien pidió revisa antes de publicar** | — | — |
| 1165 | 33 | Pub · Barrido de G5 y publicación (§9.4 a), con [REGLA] antes del push | 60 | — |
| | | **Total** | **≈ 23.850** (23.200 antes de reestimar la 1139) | **≈ 25 CPU-h** |

**Cómo cuadra con el Plan.** El Plan §7 da ≈ 23.300, de 16.400 a 31.600. Las fases suman 23.195. La diferencia sale de las cuentas reales: 76 unidades y 80 ejemplos, contra los ~77 y ~84 que supone la estimación.

**Lo provisional.** Desde la 1143, todo es provisional: el piloto (1141) mide un capítulo real y con esa medida se reescriben los estimados antes de la espera 1142.

**El cómputo** corre en contenedor y con turno, en i9dev:
- `dotnet` con el SDK de `global.json`;
- PostgreSQL con PostGIS, en las fases 1145, 1150 y de la 1156 a la 1159;
- un servidor Ollama local para la guía 4 y la 6, con recursos SIN VERIFICAR.

Ninguna fase usa la GPU.

## 3. Dependencias

- **La cadena principal:**
  1. 2.1, con la 0a en paralelo;
  2. 0b y 0c, y después 0d;
  3. la espera 1140;
  4. el piloto, y después la espera 1142;
  5. N6-a;
  6. G1, con sus cuatro capas en paralelo (Plan §6.3: «dentro de una guía, los capítulos van en paralelo»);
  7. N6-b, G2, N6-c con N9, y G3;
  8. G4, G5, G6 y G7.
- **La etapa 4:**
  - ID-1 espera la G3;
  - ID-2C espera la G5 y la 4a;
  - ID-3 espera la N9 y la 4a.
- **La etapa 5 y la preliminar** esperan la G3, así que pueden ir en paralelo con las guías 4 a 7.
- **La cohesión** espera las guías 6 y 7, la etapa 4 y la 5.
- **Dependencia externa:** la 1155 (G7) depende de la fase 537 de UICascaron, que es la T1-7 (`inicio_plan` 9/12). Faltan dos más, que van en la nota de la fase porque no tienen fase propia:
  - la 594, sólo si la guía cubre estilo;
  - el cierre de RelevamientoVial, que todavía no tiene fases.

  Si la 7 se demora, la presidencia propone cohesionar las seis guías y sumar la 7 después, con una pasada propia (nota de la 1163).

**Actualización (8/12, 18:1x, por pedido de INFRA para acortar).** Las guías de la 3 a la 7 ya no van en serie: se encadenan por los prerrequisitos reales de las unidades de `ART` 2.1 §5:
- la G4 (1152) espera la guía 1 completa, porque N11 pide N1, y U-N11.5 sólo recomienda U-N8.1;
- la G5 (1153) espera la G3 (U-N8.0 pide U-N7.3 a U-N7.6) y la G4;
- la G6 (1154) espera la G3 (U-N12.2 pide U-N7.3) y la G4 (U-N12.5 pide U-N11.1 y U-N11.2, y el asistente de N11 es su semilla);
- la G7 (1155) espera la G2 (U-N13.7 pide U-N5.2), la N6-c con N9 y la fase 537 de UICascaron.

Quedan en paralelo la G2 con la G4, y la G5 con la G6 y la G7.

**O2, de la coordinación de los trazados (19:37).** La variante C de U-N13.8 (guía 7) usa U-N8.2 a U-N8.4 (guía 5). La presidencia decide que la 7 siga en paralelo con la 5: esa variante se escribe sobre el trazado de la 5, y la cohesión (1163) la coteja con la 5 ya escrita. Así la cadena no se alarga.

**La guía 7, partida (8/12, 19:5x; devolución 0002 de quien pidió, folio 003 del expediente 0002):**
- la 1155 (G7-a, 750) toma lo que ya existe;
- la 1180 (G7-b, 410) toma lo que depende de RelevamientoVial y de los conocimientos de UICascaron, y va después de la cohesión de las seis, con su propia pasada;
- la 1181 es la revisión de quien pidió y la 1182, la publicación de la parte 2.

La tarea suma 24.035.

## 4. Lo que espera a quien pidió

Son cuatro esperas, y ninguna tiene vencimiento:
- **1140:** aprobar la 2.1, el trazado y las láminas;
- **1142:** ver la medida del piloto y dar el pase de la etapa 2;
- **1162:** revisar la preliminar antes de llevarla a los pasantes;
- **1164:** revisar antes de publicar.

## 5. El calendario de INFRA

INFRA (fase 1132) fechó la etapa 0. A las 16:09, quien pidió pidió acortar el plan, y INFRA lo adelantó: desde entonces corren hasta tres fases de esta sesión a la vez. Los topes son el máximo entre «estimado + 15» y «estimado × 1,25».

| Fase | Franja | Tope |
| --- | --- | --- |
| 1136 (0a) | mar 8/12, de 16:00 a 18:00 | 206 |
| 1133 (2.1a) | mar 8/12, de 17:00 a 21:00 | 856 |
| 1134 (2.1b) | mar 8/12, de 19:15 a 21:00 | 469 |
| 1135 (2.1c) | mié 9/12, de 09:00 a 10:15 | 200 |
| 1137 (0b) | mié 9/12, de 10:15 a 11:30 | 163 |
| 1138 (0c) | mié 9/12, de 10:15 a 13:30 | 1.338 |
| 1139 (0d) | mié 9/12, de 13:30 a 16:15 | 606 |

**Lo que INFRA propone a quien pidió,** en simulación. Las fechas firmes llegan cuando quien pidió confirme sus revisiones:
- la 1140 vence el jue 10/12 a las 09:00, y el piloto (1141) corre ese jueves de 09:00 a 11:15;
- la 1142 vence el jue a las 14:00, y la guía 1 arranca el jue a las 16:30;
- la preliminar sale el sáb 12/12;
- la cohesión es el lun 14/12, la 1164 vence el mar 15/12 a las 09:00, y se publica ese martes.

Si una fase se pasa del doble de sus horas declaradas, va [DESVÍO].

**La 1139, reestimada (16:2x).** La 1129 midió ~300 para componer, revisar y aplicar una lámina compleja. La 1139 pasó de 485 a 1.135: nueve láminas de guía a ~110 cada una, con el generador de LC-00 reutilizado, más LC-00 llevada a la 2.1 y el hilo. INFRA ajusta su fecha y su tope, sin otro [PASE].

Sigue: las fases de la etapa 0, en sus franjas · presidencia
