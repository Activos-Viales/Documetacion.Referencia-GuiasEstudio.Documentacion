# Costura G6-d · ejecutor (fase 1328, 2026-12-09)

Lista: `Pendientes-Presidencia-G6.md`, «Para la 1328», U-N12.7 y U-N12.8, más los «pendiente de corrida» de sus aplicaciones. Turnos 1433 (sdk 10.0.403, 2/4, terminado) y 1450 (sonda compose, terminado; el 1448 salió en i7infra y lo cancelé). No quedó nada encendido.

| Pendiente | Estado |
| --- | --- |
| U-N12.7 H1: revisión de compañero en `SALIDA.md` de EJ-N12.24 | Hecho: sección «La revisión de un compañero», sin vocabulario de bitácora; dice qué cambió después y que eso no se volvió a revisar. |
| U-N12.7 H11: L17, «Quién» | Hecho: «verificación con asistencia de IA». |
| U-N12.7 H12: «Fuentes» del ADR 0003 | Hecho: el caso, L54, y `ENUNCIADO.md`, «Las dos tareas». Copia del capítulo = `RG/` (diff). |
| U-N12.7 H2: filas del ADR 0004 | Hecho: «Dónde se nombra un proveedor» nombra `DependencyInjection` (EJ-N12.20, guion y ollama) y `RaizDeIA.cs` (EJ-N12.25); «Pruebas» suma EJ-N12.25, pasos 1, 5 y 6, y «Fuentes» lo nombra. Copia de T-N12.7.2 = `RG/`. |
| U-N12.7 H2: pruebas de EJ-N12.25 por nombre (corrida) | Corrida hecha (turno 1433, 20:28): pasan 16 de 16 con verbosidad normal. **No se nombran en el ADR:** `verificar.sh` las busca como `Passed <nombre>` en la `SALIDA.md` de EJ-N12.25, que es de G6-b (la está rehaciendo: ya dice 19), y 12 de los 16 son casos con parámetros (`SinClave_NoArranca("gemini")`) que el control 5 no reconoce. Se dice en «Lo que no se verificó» de la `SALIDA.md`. Si se quieren por nombre: paso 1 de EJ-N12.25 con verbosidad normal (G6-b) y un cambio de `verificar.sh` (lo copia el capítulo): a la cohesión. |
| U-N12.7 H2: `verificar.sh` otra vez, sha y salida | Hecho, 20:37: salida y cuatro fallas iguales a las pegadas (diff); sha nuevos de los dos ADR; los demás sha coinciden. El ADR no fija el número de pruebas de EJ-N12.25. |
| U-N12.8: `README.md` L50 | Hecho con corrida (turno 1450): sin el archivo, `up` se detiene con «couldn't find env file», no nombra claves; sin `--env-file`, nombra tres. Era falsa. Nueva sección I y fila 11 en `SALIDA.md`; capítulo L73 sin el SIN VERIFICAR, y «Dónde» pasa a «A a I». |
| U-N12.8: tabla del README con las 10 filas | Hecho: copia de la del capítulo; el enlace a U-N12.7 pasa a texto. |
| U-N12.8: `SALIDA.md`, paso 9 | Hecho: las mismas consultas y cuatro respuestas distintas, con su motivo; cotejado con ID-1 en `95c5fdd`, §5. |
| U-N12.8: comentario del `Dockerfile` del panel | Hecho: sólo lo medido (`project.assets.json`, «7 of 8», 200) y que la causa no se averiguó. Copia del capítulo = `RG/` (diff); el párrafo que lo llamaba hipótesis, ajustado. Los comentarios no cambian las capas: no hace falta otra construcción. |
| U-N12.8 H8: revisión en «Dónde» y «Fuentes» | No es mío. Ojo: `5550b64` (decisión 3) no trae la sección I ni la tabla nueva; corresponde la revisión del commit de la 1328. |

**Para el revisor:** `RG/` tiene cambios de otros grupos en EJ-N12.20, .25 y .26; si cambia la `SALIDA.md` de EJ-N12.20, el sha de la `SALIDA.md` de EJ-N12.24 deja de coincidir. Sin BLOQUEO.
