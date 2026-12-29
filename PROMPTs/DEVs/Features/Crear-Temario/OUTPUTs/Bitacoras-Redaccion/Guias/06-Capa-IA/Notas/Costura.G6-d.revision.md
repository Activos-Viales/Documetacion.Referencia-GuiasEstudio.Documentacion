# Costura G6-d · revisión (fase 1328, 2026-12-09, 20:4x)

Contra `Pendientes-Presidencia-G6.md` («Para la 1328», U-N12.7 y U-N12.8), las dos `*.aplicacion.md` y `Costura.G6-d.ejecutor.md`. Sin contenedores; sólo `verificar.sh` (bash).

**Veredicto: CONFORME** en lo del grupo, con una observación para la presidencia (H8).

| Control | Resultado |
| --- | --- |
| Pendientes, uno por uno | Las 9 filas están hechas en `RG/` (diff contra HEAD): H1, H11, H12 y H2 de U-N12.7; README L50, tabla, paso 9 y Dockerfile de U-N12.8. La corrida «nombrar las pruebas de EJ-N12.25» queda con su motivo en `SALIDA.md` de EJ-N12.24 («Lo que no se verificó»), y es correcto: el control 5 busca `Passed <nombre>( \|$)` y los casos con parámetros no lo cumplen (lo leí en `verificar.sh`). El «pendiente de corrida» de U-N12.8 (sin archivo de claves) está corrido: sección I y paso 11. |
| Afirmaciones contra la fuente | Paso 9: cotejado con E y con `SALIDA.md` de ID-1 en `95c5fdd`, §5 (las cuatro respuestas distintas y las tres iguales; `probar.sh` no tiene `psql`). ADR 0004: el paso 1 de EJ-N12.25 sigue con verbosidad mínima (19 pasan, sin nombres); los pasos 5 (código 2) y 6 (`RaizDeIA.cs`) existen; `RaizDeIATests` y `ArquitecturaTests` no tienen categoría. |
| Código del capítulo = `RG/` | Iguales byte a byte: ADR 0003 y 0004, `verificar.sh` y la ficha en U-N12.7; los 10 bloques de U-N12.8 (el Dockerfile del panel incluido). La tabla de delta del capítulo y la del README difieren sólo en el enlace a U-N12.7, que en el README es texto. |
| sha y salida de EJ-N12.24 | Los 8 sha de `SALIDA.md` coinciden con los archivos. `verificar.sh`, corrido a las 20:4x: «sin fallas», salida igual a la pegada; ADR 0004 con 9 pruebas, como dice T-N12.7.2. |
| Marcas de otra fase | Ningún «A CONSTRUIR» ni «pendiente de corrida» en U-N12.7 y U-N12.8. Los `<!-- etapa 6 -->` de remisiones a otras guías son de la cohesión. Queda uno para la presidencia (abajo). |
| Remisiones dentro de la pieza | Las 29 `#u-n12-…`/`#t-n12-…` de los dos capítulos existen. La lista no pedía corregir ninguna. |
| Bitácora en `RG/` | `grep` de fase, presidencia, mesa, hallazgo, H1-H12, carta, despacho, turno, `etapa 6` y `<!--` en EJ-N12.24 y EJ-N12.I: nada (sólo los comentarios guía de `Plantilla-ADR.md`, que son del ejemplo). |
| Nada encendido | Del grupo, nada. A las 20:47 corre `guias-1328-ej-n12-12` (EJ-N12.12 es de U-N12.5, G6-c). |

**Observación (H8, no es de este grupo).** La decisión 3 de la 1154 dice que la revisión en «Dónde» es `5550b64`, pero `5550b64` no trae la sección I, la tabla de 10 filas ni el comentario nuevo del Dockerfile. Corregí sólo el comentario de U-N12.8, L32, para que lo diga: al cerrar va el commit de la 1328, en «Dónde» y en «Fuentes» de T-N12.8.1 y T-N12.8.2.

**Para el barrido y la cohesión.** El sha de `EJ-N12.20/SALIDA.md` en la `SALIDA.md` de EJ-N12.24 vale mientras otro grupo no la cambie (hoy no está modificada). T-N12.8.1 y T-N12.8.2 siguen por encima de 30.000.
