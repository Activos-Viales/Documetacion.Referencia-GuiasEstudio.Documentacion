# U-N2.6 · EJ-N2.I · Revisión (fase 1215, pieza 2)

2026-12-09. Voces: revisor .NET/PostgreSQL que no escribió, V-EDL, V-NOV. Leído: el bloque (L284; L432-L566) con T-N2.6.2 entera, `SALIDA.md`, `README.md`, guiones, `Program.cs`, `VIS`, Profile, `PL` §5.2 y §9, MR §5, TR §3/§8, carta 026 §3.

**Cotejo.** Toda salida del bloque está en `SALIDA.md` (2.1 a 3.2, host). `/capas` sin base: `Program.cs` L25-31. `CatalogoYSemilla` = EJ-N2.9 (`diff` mío, rc 0); `Inicial`/`Bacheos` = EJ-N3.16. Sin fuentes privadas, hosts ni datos reales; marca «ola 3»: 0. **Ningún P0.** G1 y G2 del bloque pasan, salvo H5 y H6. **G4 (PROPUESTA, no aprueba):** el concepto oculto, «el repositorio reconstruye; el volcado trae lo trabajado», se identifica desde 2.6 contra 3.2 sin leer la prosa.

**Largo (reglas 12-13).** T-N2.6.2: 29.390 (`wc -m`); bloque: 10.995. Lo que piden H2-H4 suma unos 1.000-1.400 (+4 %) y lleva la sección a más de 30.000: se señala a la presidencia (regla 13). Por M4/M5 no se recorta.

## Hallazgos

**H1 · P2 · `U-N2.4.md` L83 (fuera del bloque).** Dice «EJ-N2.I (A CONSTRUIR: se construye en la ola 3)». EJ-N2.I ya está construido y la remisión es falsa. El cotejo de la presidencia la leyó como nombre de escenario, pero es la marca literal (regla 8). → Presidencia/costura: «EJ-N2.I ([T-N2.6.2](#t-n2-6-2), parte 4)».

**H2 · P2 · L432-L436 (alcance por incremento).** MR §5: I5 = «U-N2.2 a U-N2.4 vía EJ-N2.I»; U-N2.6 es de I6 (Bloque 1). El bloque presenta el volcado y la restauración como parte de I5, y «junta en una sola aplicación… el volcado» mezcla un procedimiento con la aplicación. → Decir que los pasos 1 y 2 son el cierre desde cero (I5, compromiso, E4), y que el volcado restaurado (host y 3.x) es lo de este capítulo, de los Bloques (I6), como dice la apertura. I5 e I6 se remiten al marco por id (regla 9).

**H3 · P2 · L489-L500 (regla 11).** En la lista de órdenes a mano, `dotnet run … &` va seguido de `curl` sin espera: el guion espera hasta 60 s (`comun.sh`, `levantar_api`), y a mano el lector recibe «connection refused». No hay orden para parar la API ni se dice desde qué carpeta, ni con qué variable. → Que la lista empiece en la carpeta del ejemplo, con `export ConnectionStrings__Tramos=…`; agregar `until curl -s -o /dev/null http://127.0.0.1:5080/capas; do sleep 1; done` y `kill %1`, tomados de `comun.sh`.

**H4 · P2 · L510-L515 (paso 2.2, V-NOV).** El tramo no dice «recortado» y omite el `fail: … An error occurred using the connection to database 'tramos'`, que el lector ve por primera vez acá. La explicación recién aparece en 2.4 (L534). → Marcar «recortado» y pasar la explicación del `fail:` a 2.2 («la base todavía no existe»), con una remisión en 2.4.

**H5 · P2 · L455, L462-L478 y L489 (órdenes de host frente a la corrida).** `SALIDA.md` escribió el volcado en `respaldo/` («fuera del repositorio»), y el texto y el README lo escriben en `../respaldo`. Las bases corrieron en primer plano: el `-d` y el `until … pg_isready` no se corrieron. «el resto es igual» no es exacto. → Corregir la frase: el volcado fue a otra carpeta fuera del repositorio. Para la presidencia, como pendiente de corrida: el README tal cual, desde la raíz, con su salida en `SALIDA.md`.

**H6 · P2 · L446 «Dónde» (G2, presidencia).** No tiene revisión: la carpeta está sin versionar (`git status`: `??`, rama `construccion/escritura`). La parte 7 no lista la carpeta de EJ-N2.I, y `Ejemplos.sln` no la incluye. → Al cerrar: hacer el commit, poner la revisión en «Dónde», sumar la fila a «Fuentes» (la propuesta de la escritura) y sumar el ejemplo a `Ejemplos.sln`.

**H7 · P2 · L568-L574, parte 5 (regla 10; fuera del bloque).** Ninguna pregunta toca EJ-N2.I y ninguna tiene pista. → Costura 1234: «Levantaste la API en otra computadora y `/capas` da 200. ¿Ya funciona? Pista: parte 4, EJ-N2.I, paso 2.3». «¿Qué te trae el repositorio y qué sólo el volcado? Pista: pasos 2.6 y 3.2». La de cierre: pista a 2.6 y 3.2.

**H8 · P3 · L438.** Dice «cada una vive en su ejemplo, con su propia migración», pero las cuentas por vía no tienen migración: EJ-N2.10 las crea en la prueba, y EJ-N2.12 con `sql/cuentas.sql`. → «la geometría y U-N2.5, con su migración; las cuentas, con su script (EJ-N2.12)».

**H9 · P3 · L510 (versiones fijas).** `dotnet tool restore` avisa «A newer version of tool 'dotnet-ef' is available (version '11.0.1')» (2.1). El novato puede actualizarla. → Una línea: no se actualiza; `dotnet-ef` va fijo con EF Core 10.0.12 del manifiesto.

**H10 · P3 · L438 y L446 (reglas 8 y 9).** El comentario de cohesión lleva anclas de la bitácora (`ART` §7, TR-G1 §3) fuera de `<!-- etapa 6 -->`, y «revisión del commit» es un aviso a la presidencia. Ya están en las notas de escritura (decisión 1). → Prefijar con `etapa 6` o dejar sólo en las notas.

**H11 · P3 · L441-L442 (V-NOV).** «digest» y «*restore*» van sin definir. → Una frase cada uno («la huella que identifica la imagen exacta»; «la descarga de los paquetes que pide la compilación»), o la remisión a la sección que los define.

**H12 · P3 · RG `README.md` L5 y parte 6 (fuera del bloque).** El README dice «integración parcial de U-N2.2 a U-N2.6» y después «no integra U-N2.5». → Alinear: «T-N2.2.1, U-N2.3, U-N2.4 y U-N2.6». En la parte 6, para la costura: el par «Malo: `/capas` da 200 y "levantó" · Bueno: una consulta que lea la base (EJ-N2.I, 2.3)».

**Aplicador:** H2-H5, H8-H11 en el bloque. H1, H6, H7 y H12 son de la presidencia o de la costura, fuera del bloque. Ninguno pide una corrida nueva, salvo la de H5, que queda opcional para la presidencia.
