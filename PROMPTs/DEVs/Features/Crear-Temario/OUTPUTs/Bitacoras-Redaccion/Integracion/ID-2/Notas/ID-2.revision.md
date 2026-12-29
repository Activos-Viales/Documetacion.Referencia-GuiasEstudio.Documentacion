# ID-2 · Revisión (V-QA, V-SDD, V-NOV; 1158, punto 6)

2026-12-09, sin cómputo: lectura, `git`, `grep`, `docker ps` y `volume ls`. Ningún contenedor. Leí `Comparacion.md`, los tres README, `SALIDA-I1` a `I3`, la `SALIDA.md` de PdC-6, las sesiones de la spec 002 y las notas.

**Sin hallazgo:** 138 + 53 y 34/34 de B (`id1-i2:SALIDA-I2.md`); 91 tareas con 88 marcadas en la 001 y 80/77 en la 002; 52 + 108 + 68 + 18 = 246; tiempos de C contra las `SALIDA.md` de EJ-N8.5 a 8.9; enlaces (`test -e`); sin hosts, rutas, tokens ni siglas de la bitácora; nada encendido (0 y 0). P0: ninguno.

## Hallazgos

1. **P1 · etiquetas.** `id2c-i5` (`025baa0`) dice «incremento 5», pero i5 queda A CONSTRUIR (`ERR` §2: «no se etiqueta»; README de C L36: «una etiqueta por funcionalidad cerrada»). Y en `id2c-i3` (`45bbf05`) falta `sesiones/002-alta-bacheo/`, que citan `SALIDA-I3` §1 y el README (L62, L89). **Dirección (presidencia):** mover `id2c-i3` a `025baa0` y borrar `id2c-i5`.
2. **P1 · B, README L3.** «La construye como enseña la guía 3: la historia…, las tareas…, el código, las pruebas y la revisión» choca con `Comparacion.md` L111 (el código es anterior a las historias y las tareas) y con la falta del PR revisado. **Dirección:** «reúne sobre E1 los artefactos de la guía 3; el código es anterior a ellos (ver la comparación)», sin «y la revisión».
3. **P1 · «¿leyó a B?»: qué copia mala lo pasa.** En `sesiones/002-alta-bacheo/SK-*.txt`, «<archivo temporal del agente>» (73 veces) tapa también la ruta del repo de trabajo (`cd <archivo temporal del agente> && tail -n +1 EJ-N1.11.Tramos.Domain/…`). Una lectura de ID-1 por ruta absoluta quedaría tapada igual, así que el «0 en 46» (PdC-6 §2 y §3; `Comparacion.md` L54) no puede ver el caso positivo. Lo cubre la búsqueda en los jsonl crudos (0 en 35, `PdC-6.construccion.md`), que no está en `RG/`. Además, el agente corrió `ps aux` aunque no estaba en `--allowedTools` (SK-8-implement-2): «recibió sólo el repo» describe lo que se le dio, no un límite. **Medí:** `EJ-N1.11` está en 25 de los 46 archivos (`grep -rIl`), así que la búsqueda los lee. **Dirección:** `SALIDA-I3` §1 da la regla exacta y un marcador neutro («<ruta local>»); PdC-6 §4 y la fila «Orden» dicen que la copia tapa rutas y que la búsqueda en las sesiones crudas dio 0; `leyo-a-b.sh` suma un control positivo (pendiente de corrida).
4. **P1 · V-SDD, i3 «Converged» ≠ terminada.** Implement corrió con D1 CRITICAL abierto (condición 6: «La documentación y el registro de avance están al día», `constitution.md` L163). Faltó la ronda de decisiones que E1 sí tuvo (EJ-N8.8 §6), y el propio agente lo pidió (SK-7, L130). Tampoco hay revisión (condiciones 1 y 4). **Dirección:** en el «Estado» y la tabla del README, y en `SALIDA-I3` §3: «Converged; no terminada según su constitución (D1 abierto, sin revisión)», con analyze «sin ronda de decisiones». Cerrarlo es una corrida nueva: pendiente de corrida para la presidencia, o un defecto que se declara a propósito.
5. **P2 · `SALIDA-I3` §5.** El bloque con `$` está reescrito: `\d bacheos` en líneas con «·», y los pedidos como «1 POST … 201». Por M5 no va como captura. **Dirección:** «resumen de la corrida del 9/12, 21:49 a 22:29», fuera del bloque de salida, o el tramo crudo.
6. **P2 · i2 sin corrida propia.** El 118/118 es de EJ-N8.9, y está declarado (`SALIDA-I2` L49; README L93). Pero i3 subió a 300 s el timeout de dos fixtures de la 001 porque, con el host cargado, el DROP y el CREATE pasaban los 30 s, y eso debilita la deducción. Además, «En `id2c-i2` eran 118» (`SALIDA-I3` §5) suena a medida. **Dirección:** «en EJ-N8.9 eran 118». `dotnet test` sobre `git archive id2c-i2`: pendiente de corrida.
7. **P2 · «Orden» (L54).** «B, primero» vale sólo para EJ-N4.20 (09:11). Las historias y tareas de B (15:23) y la integración (16:03 a 16:33) se solapan con C (15:37 a 19:55), según L49. **Dirección:** decir qué fue primero y qué se solapó.
8. **P3 · `Comparacion.md` L5.** «Ninguna cifra sale de una corrida hecha para ella», pero PdC-6 se corrió para esta comparación. **Dirección:** «salvo las de PdC-6».
9. **P3 · constitución de C, L2.** «(borrador para revisión; se quita antes del commit)»: viene de EJ-N8.5 (mismo L2). No se toca en C, porque es copia declarada. Si va, se corrige en EJ-N8.5 (1163).
10. **P3 · PdC-6 `SALIDA.md` L1051.** «turno 1490 cerrado» es gestión interna en `RG/`. **Dirección:** «al terminar · 22:49:13».
11. **P3 · V-NOV.** En `Comparacion.md`, «mutante» (L48, L122) no se define, y «∥» (L66 a L68) recién se explica en L78; en B L32, «ÉP-1». **Dirección:** una línea en «Las siglas».

## G4, lectura crítica (umbral PROPUESTA: no aprueba ni rechaza)

- **C, «Para pensar» 1:** se responde copiando la L95 de la misma página («converge no lo vuelve a mirar»). Propuesta: «¿qué lee converge y qué no?», sin esa frase cerca.
- **Comparación, pregunta 2:** la pista «el mutante M12» nombra el concepto oculto. **Pregunta 3:** la pista casi da la respuesta (SK-4, `contracts/`).
- **B, preguntas 1 y 2:** ocultan el concepto, y la pista dice dónde está la respuesta sin darla.
- **PdC-6:** no tiene preguntas; no aplica.

Para el aplicador: 2, 4 (texto), 5 a 8, 10 y 11. Para la presidencia: 1, 3 (regla de la copia y control), 4 (corrida) y 6 (corrida).
