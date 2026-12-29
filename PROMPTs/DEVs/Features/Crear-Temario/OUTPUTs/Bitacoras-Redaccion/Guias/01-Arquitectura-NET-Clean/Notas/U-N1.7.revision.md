Método: mesa de revisión (carta 019 §2.4; despacho 1144) · Fecha: 2026-12-09 · Voces: revisor .NET que no escribió, V-EDL, V-NOV

# U-N1.7 · revisión

**Contrastado y bien:** el ADR 0001 y `ArquitecturaTests.cs` son idénticos a los de `RG/` (diff vacío); la tabla de referencias coincide con los `.csproj` de EJ-N1.11; los pasos 1 a 4 y 6 coinciden con `SALIDA.md` de EJ-N1.15, y los 5 a 7 de EJ-N1.11 con la suya; L24 coincide con `203ebd7` (`19fa5b9` = `origin/main`). `ARQ` L2405 a L2724, `PA:L239`, `L386`, `PC:L115` a `L341`, `PG:L65` y el ADR 0003 de `LE` en `1f02f40` dicen lo citado. Abiertas hoy, literales: PostgreSQL 18 (tabla 9.71) y Microsoft Learn CPM. G1: siete partes y siete filas en los tres temas; T-N1.7.2 usa la forma «sin pregunta propia». G2: sin P0; las fuentes son públicas (`VIS`) o el Plan; los enlaces a N2, N3, N8 y N9 llevan `<!-- etapa 6 -->`.

## Hallazgos

**H1 · P1 · L385.** «Desde QGIS se comprueba en el complemento de Mapas ([U-N9.4])»: U-N9.4 es «Leaflet con OSM en el panel». Quien conecta QGIS y comprueba el autor es U-N9.3 («editar y comprobar autor», `ART:L1348`). El diseño de las cuentas, que pide el punto 3 del ADR 0002, es de T-N2.2.2 (`ART:L1363`). **Dirección:** cambiar a [U-N9.3] y remitir el punto 3 a [T-N2.2.2], los dos con `<!-- etapa 6 -->`.

**H2 · P2 · L340; también L174, L344 y L10.** El paso 5 no es «la falla del paso 4». En la copia de EJ-N1.11 el archivo es otro: `return Tramos.Infrastructure.Capa.Nombre;`, no el repositorio en memoria. Ese archivo no está en EJ-N1.11, y la orden que lo escribe no figura en `SALIDA.md`. «Qué deja» pide reproducir los pasos 3 a 5, pero el lector no tiene el código del 5 (M4). **Dirección:** decir «una falla equivalente: el dominio nombra `Tramos.Infrastructure.Capa` dentro de un método», y transcribir el archivo de 9 líneas tal como lo muestra el `cat` del paso 5. «La misma falla» de `SALIDA.md` y del `README.md` (punto 3) la corrige la presidencia, porque el aplicador no edita `RG/`.

**H3 · P2 · L495.** La cita de «Deploy» de RPL-1.5 corta un calificativo. La página dice «…within Your business or organization other than for Research and/or Personal Use…» (https://opensource.org/license/rpl-1-5, abierta hoy). Así, «aun en el uso interno» generaliza de más (`PL` §7: la cita conserva los calificativos). **Dirección:** completar la cita y decir «salvo la investigación y el uso personal».

**H4 · P2 · L416-L451 contra L346-L383, L404 y L459.** La plantilla que se va a publicar como `Plantilla-ADR.md` no tiene la forma del ADR abierto: le falta el campo `vence:` y las secciones Pregunta, Opciones, Lo que falta para decidir y Consecuencias de dejarla abierta. Sin embargo, la lista de verificación y la tabla de criterios piden «qué falta y cuándo vence». **Dirección:** sumar `vence:` como optativo y un bloque comentado «si el estado es abierta», que reemplaza a Decisión y Alternativas.

**H5 · P2 · L353 y L382.** `ART:L740` dice para T-N2.5.1: «mecanismo: lo decide el ADR de T3». El capítulo deja el ADR 0002 abierto hasta I6 y no lo une con T3. El lector de la guía 1, parte 2, no sabe qué ADR esperar. **Dirección:** una línea que diga que en T3 el ADR se escribe abierto (P-14, `ART:L573`), que T-N2.5.1 sigue por la vía de la aplicación (`PC:L159`) y que el ADR vence antes de I6.

**H6 · P3 · L557.** «Corregido sólo en 15.1.1 y 16.1.1»: el «sólo» no está en `ARQ:L2515`, y hace creer que ninguna versión posterior trae la corrección. **Dirección:** quitar «sólo».

**H7 · P3 · L370.** La opción 1 dice que, «al modificar una fila, la base lo vuelve a poner», pero no nombra el mecanismo. Un valor por omisión sirve sólo para el alta; para la modificación hace falta otra cosa, y el novato no puede juzgar el costo de la opción. **Dirección:** nombrarlo (un disparador de la base, definido en una frase) y marcarlo SIN VERIFICAR hasta T-N2.5.1.

**H8 · P3 · L193 y L218 (ADR en `RG/`).** «Capas según [7]» y «segundo cliente (E-B)» son referencias internas del Plan y de `ARQ` que el lector no puede resolver. Además, «E-B» se confunde con E1 a E7 y con la línea B. **Dirección:** quitar «[7]» y glosar o quitar «(E-B)». En `RG/` lo cambia la presidencia.

**H9 · P3 · L471, L519 y L533.** EJ-N1.9 nombra la imagen `sdk:10.0` sin el digest que trae la cabecera de L24 (`sha256:e1ffd2a92ae8…`; `PL` §7, versiones fijas). Además, en L24 el NU1903 sale en la restauración que hace `dotnet list package --vulnerable`. La salida de `dotnet add` está cortada por `tail -3`. **Dirección:** agregar el digest y decir «al restaurar, dentro de `dotnet list package`».

**H10 · P3 · L61, L163-L164, L509 y L68.** En la columna de contexto, «C3: I0» y «C3: I1» usan C3 como incremento, pero el marco define C3 como el alcance: el compromiso o los Bloques. Además, la base de «metodología común» no está en `ART` §5.1.2 sino en `N` (tabla de temas, L291). **Dirección:** llevar el incremento a la columna 2, dejar C3 para el alcance y corregir el ancla.

**H11 · P3 (G4; para la presidencia) · L483.** «¿Puedo sumar este paquete al proyecto?» repite «paquete», el término del tema: es el modo de falla de G4 («Preguntas que repiten el término», `ART:L318`). La pregunta es de `ART`, y el aplicador no la cambia. **Dirección:** errata a `ART`, por ejemplo «¿Qué compruebo antes de que código ajeno entre a la solución?».

## G4 · lectura crítica (umbral PROPUESTA, PP-2; no aprueba ni rechaza)

- **T-N1.7.1.** Con el concepto oculto, el novato llega a «capas» o a «arquitectura», no a «escalera». El vecino, la sobreingeniería, sí lo nombra, porque la parte 2 lo opone con la cita. La pregunta junta dos conceptos, y el segundo (el ADR) lo responde T-N1.7.2.
- **T-N1.7.2.** Su segundo bloque identifica bien la alternativa descartada.
- **T-N1.7.3.** Ver H11. La de CPM identifica bien, con su vecino `global.json`.

El largo es 2,8 veces el del trazado. No se recorta (carta 019 §5); si la presidencia lo pide, primero sale el ADR 0001 entero, que remitiría a `RG/`.
