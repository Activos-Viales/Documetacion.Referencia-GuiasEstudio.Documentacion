| Fila | Valor |
| --- | --- |
| Tipo | informe de la presidencia |
| Fecha | 2026-12-08, 21:3x |
| Fase | 1141, piloto (etapa 1) |
| Corrige | la estimación de las etapas 2 a 6 (`PLAN` §7; `Integracion-2/Estimacion-Construccion.md` §4 y §4 bis) |

# El piloto: lo que midió y el recálculo de las etapas 2 a 6

## 1. Lo que se midió

La sección T-N1.1.2 pasó por el flujo completo (carta 017, `wf_4ff33619-72a`).

| Rol | ktok | Qué dejó |
| --- | --- | --- |
| Escritura (V-NET, V-ACA, V-EDM, V-NOV) | 26,4 | La sección, con sus siete partes, y la apertura del capítulo |
| Revisión (revisor .NET, V-EDL, V-NOV) | 26,8 | 12 hallazgos (3 P1) y la propuesta de G4 |
| Aplicación y molde | 23,6 | 10 hallazgos aplicados enteros y 2 en parte; el molde, con 14 cambios a la plantilla |
| Ejecutor (EJ-N1.1 y dos sondas) | 29,8 | La corrida de EJ-N1.1 con el SDK 10.0.403 (turno 880) y las sondas de versiones |
| Analista de PP-4 | 11,2 | PP-4: E8 no hace falta |
| Hilo, más la falla provocada (turno 884) | ~3 | CS0246 medido con el SDK fijado |

- **Costo de una sección, de punta a punta:** 76,8 ktok entre escritura, revisión y aplicación. El ejemplo va aparte.
- **Largo:** 11.649 caracteres con código y trampa, más 1.228 de la apertura. El trazado suponía 6.000, SIN MEDIR: es **1,9 veces** lo supuesto.
- **Tiempo:** unos 18 minutos para el flujo en serie de una sección.

## 2. El modelo con que se recalcula

En la etapa 2, **un agente escribe un capítulo entero,** con todas sus secciones, y lee sus fuentes una sola vez (la regla se suma a la plantilla). En el piloto, cada agente leyó lo mismo que va a leer un capítulo y escribió una sola sección. Por eso se supone que cerca del 60 % de cada rol es fijo por capítulo y el 40 % crece con cada sección:
- **escritura:** 16 fijos y 10 por sección;
- **revisión:** 16 y 11;
- **aplicación:** 14 y 10.

Un capítulo medio tiene 3,44 secciones (313 temas en 91 unidades) y cuesta ≈ **152**. Antes eran 85.

**Ejemplos:** un A CONSTRUIR cuesta ≈ 55, entre construirlo, capturarlo y revisarlo. Un E\* cuesta ≈ 20, porque la corrida medida de un existente fue de ≈ 20 sin las sondas.

**Etapas 2 y 3:** 91 capítulos × 152 + 97 × 55 + 25 × 20 ≈ 19.670, más el hilo ≈ 21.200. Antes eran 14.520: el factor es **×1,46**, y se aplica fase por fase.

**Las demás etapas:**
- **4, el caso:** ×1,2. Lleva más texto, y el código de la integración todavía no se midió.
- **5, las piezas:** ×1,5.
- **La preliminar:** 160.
- **6, la cohesión:** ×1,8, porque lee el doble de texto, unos 3,4 millones de caracteres.

| Etapa | Antes | Ahora |
| --- | --- | --- |
| 2 y 3 (1143 a 1155 y 1180) | 14.520 | 21.195 |
| 4 (1156 a 1159) | 3.490 | 4.190 |
| 5 (1160) | 755 | 1.135 |
| Preliminar (1161) | 110 | 160 |
| 6 (1163) | 1.005 | 1.810 |
| Publicación (1165 y 1182) | 90 | 90 |

**La tarea 189:**
- **lo hecho,** 3.743,8;
- **lo que falta,** ≈ 31.100, que incluye la 1187 de las pizarras (2.200) y lo que queda de la 1141;
- **el total,** ≈ **34.900**. Antes era ≈ 24.000: pasa el rango del Plan (16.400 a 31.600).

**Provisional.** El supuesto de amortizar la lectura por capítulo se comprueba en la primera fase de escritura, la 1143 (N6-a, 3 capítulos), y se vuelve a recalcular ahí.

**Las horas** se bajan a lo medido: la 1138 corrió 28 agentes en 37 minutos. Cada fase de escritura queda en 1 a 1,5 h.

## 3. Lo que decide la presidencia

1. **La guía 1 se publica en cuatro documentos,** uno por capa, con un índice común:
   - N1, con U-N1.9 y U-N1.10: 38 temas, unos 440.000 caracteres;
   - N2: 30 temas, unos 350.000;
   - N3: 22 temas, unos 255.000;
   - N4: 33 temas, unos 385.000.

   Las guías de la casa más largas tienen 544.000, 397.000 y 285.000 caracteres (ENM-C, D1). La guía 1 en un solo documento llegaría a ≈ 1,4 millones. Se suma a la plantilla, y a `PLAN` §5.1 como nota.
2. **El largo de la sección no se fija con una sola muestra** (molde, M13). La regla es «lo necesario». El código que el lector escribe a mano va completo (M4), y no se predice ninguna salida (M5). La 1143 da la segunda medida.
3. **Las sondas** (`Sondas-Versiones.md`):
   - **P-ENM-D.1:** las dos combinaciones restauran y compilan. Rige la de referencia, EF Core 10.0.12 con Npgsql 10.0.3, y la pregunta queda cerrada.
   - **NU1605:** bUnit 2.15.2 pide WebAssembly 10.0.13. En el proyecto de pruebas de la guía 2 va `VersionOverride="10.0.13"`, sin cambiar la versión central.
4. **PP-4:** no se adopta E8, porque E1, E2 y E4 alcanzan. Se reabre si, al escribir U-N12.8 y U-N12.9, un tema necesita una situación que no esté en ellos (`PP-4.md`).
5. **PP-2 y G4:** la prueba de identificación de 4 preguntas, con un umbral de «la crítica completa y 3 de 4», queda como PROPUESTA. Hace falta un practicante real para validarla: se le pregunta a quien pidió.

## 4. Lo que va a quien pidió, con la 1142

- El pase a la escritura, con este recálculo traducido a tiempo, no a ktok.
- La pregunta del practicante para G4.
- La propuesta de mirar juntas la 1142 y la 1188 (las pizarras).

Sigue: el cierre de la 1141 y la nota a quien pidió · presidencia
