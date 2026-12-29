| Campo | Valor |
| --- | --- |
| Tipo | refutación a ciegas |
| Fecha | 2026-12-08 |
| Pieza | C-ENT (N6, `ART` §5.8.1) |
| Carta | `EXP2/evidencia/012` §3.2 |
| Leído | `Trazado.md` (T); `ART` 2.1 §0, §4.2, §4.3.3, §5.8.1, §6, §7 y las filas citadas; `PLAN` §4.1, §5, §6.3; `PL` §2, §3, §10; `MR` §8; `N6`; `PA`/`PC` |

**Comprobado sin hallazgo.** Cobertura: `grep -o` y `comm` sobre `ART` y T, con los rangos de `ART` expandidos («EJ-N6.1–6.3»): 6 unidades, 20 temas, EJ-N6.1 a 6.17 y H-2, una vez cada uno; nada fuera de `ART`. Anclas `PA:L205`, L228, L239, L280, L342, L352, L392, L418-L424, L466 y `PC:L341`, L345: dicen lo citado. «Sube a complementario» de U-N6.6 está en `N6:L265`. Docker Engine 29.10.1, 2026-11-24: confirmado en docs.docker.com/engine/release-notes/ (2026-12-08).

## Hallazgos

**R1 · P1 · orden · U-N5.8 depende de U-N6.6, que T pone después.**
Ancla: `ART:L914` (U-N5.8, prerrequisito «N6 (CI)»); `ART:L1305` (U-N6.6 pide «N5»); T:L53, L150, L275, L282.
Impacto: en RL-1 y RL-2 el lector llega a U-N5.8 sin la CI que esa unidad pide. T lista la dependencia (L150) pero no la declara. El ciclo viene de `ART` y `PLAN` §6.3, y T lo hereda en silencio.
Dirección: declararlo en §8 y §9 como dependencia hacia adelante, con la misma forma que `ART` §4.3.3 usa para U-N1.6. Proponer al coordinador que U-N6.6 pida U-N5.4 y no N5 entero, y que se lea entre U-N5.4 y U-N5.8. Como `ART` está fijo, va como errata.

**R2 · P2 · orden · «N6» de U-N2.6 sin resolver, con T-N6.5.3 apoyada en U-N2.6.**
Ancla: `ART:L717` (U-N2.6 pide «N6»); T:L49, L141, L149, L281.
Impacto: si la guía 1 lee «N6» como U-N6.5, queda un ciclo: U-N2.6 pide U-N6.5 y T-N6.5.3 pide U-N2.6.
Dirección: fijar en T que el «N6» de U-N2.6 es U-N6.2 (el contenedor limpio), con el orden U-N6.2 → U-N2.6 → T-N6.5.3, y pasarlo al coordinador con G1.

**R3 · P2 · dueños · EJ-N6.12 duplica EJ-N2.12.**
Ancla: `ART:L717` (el objetivo de U-N2.6 es «restaurar en un contenedor limpio con permisos intactos», con evaluación `PA:L228`, y su ejemplo es EJ-N2.12, A CONSTRUIR); `N6:L292` (EJ-N6.12, la misma cláusula); T:L113, L141.
Impacto: T dice «aquí sólo se prueba en un contenedor limpio», pero esa prueba es justamente lo que tiene U-N2.6. Quedan dos ejemplos A CONSTRUIR para la misma evidencia, contra `PLAN` §5.1, que pide no duplicar.
Dirección: T-N6.5.3 muestra sólo lo que suma Compose (restaurar sobre el servicio y el volumen de EJ-N6.11) y remite a EJ-N2.12 para la cláusula. Hay que dejar escrito qué ejemplo es dueño de la evidencia de `PA:L228`.

**R4 · P2 · Plan · la metodología de §5.8.1 no está trazada.**
Ancla: `ART:L1331` y L1296; `grep -c` sobre T da 0 para «no sólo corriendo», «exploratoria», «entre pares», «P-10» y «asistente».
Impacto: faltan las preguntas guía («¿qué archivo no debería estar en el repositorio?», «¿cómo sé que la base está lista y no sólo corriendo?» y el cierre en una rama sin integrar), el ensayo de E4 entre pares, la variante C de U-N6.3 (el asistente corre en el entorno fijado) y lo excluido (CD, SBOM, Kubernetes). La etapa 2 «no vuelve a decidir» (carta 012), así que o vuelve a `ART` o lo pierde.
Dirección: sumar a cada fila de §3 las preguntas guía y la diferencia entre B y C, y en §1, lo que no tiene unidad.

**R5 · P2 · lámina · las preguntas no aparecen en la lámina.**
Ancla: T:L180-L190 frente a L196-L215 y el boceto (L219-L231); T:L233.
Impacto: el mapa-simple es «pregunta → artefacto», pero los 16 elementos y el boceto sólo traen artefactos. Con la lámina sola, las once preguntas no se ven. Además, la expansión de «PR» y «CI» que pide V-NOV se deja a la fase de láminas, cuando la carta pide el texto exacto ya en el trazado.
Dirección: que cada caja lleve su pregunta corta y su artefacto, juntando cajas para no pasar de 20 elementos. Fijar ya «PR (pedido de integración)» y «CI (integración continua)».

**R6 · P2 · lo privado · la publicidad de `PV/` y `LE/` quedó sin medir.**
Ancla: T:L291; `PLAN:L383` y siguientes (§5.7: que un repo sea público «es un dato medido», con la API anónima).
Impacto: la guía enlaza tres ejemplos E de esos repos (EJ-N6.2, EJ-N6.8 y EJ-N6.13). Si alguno es privado, T cambia tres ejemplos E por AC, con su estado, su esfuerzo y su orden, y eso no se ve al aprobar.
Dirección: que la presidencia lo mida antes de la aprobación (1140), como en §5.7. Si resulta privado, aplicar ya en §3 el reemplazo que T propone.

**R7 · P3 · orden · el texto y el diagrama dicen cosas distintas.**
Ancla: T:L271-L273 («Guía 1 escrita» → parte 2) frente a T:L281 (sólo espera algunas unidades); T:L48 acota el «N1, N3, N4» de `ART:L1303` a U-N1.6, U-N3.1 y U-N4.1, sin ancla.
Dirección: anclar el acote en `ART` §4.3.3 (tramo T6–T7, `ART:L454`) y hacer que el mermaid diga lo mismo que el texto.

**R8 · P3 · novato · el índice usa jerga de la mesa.**
Ancla: T:L92 («ficha de hueco; no es un tema ni una unidad: A CONSTRUIR»).
Impacto: el índice que ve el lector muestra marcas internas.
Dirección: poner un título de lector («El manual técnico: entregable de la tarea 9») y dejar la marca en §3.

**R9 · P3 · cobertura · escenarios que `ART` no da.**
Ancla: T:L113 (U-N6.5, «E4 (E1 y E2 encima)») frente a `ART` §5.8.1 (U-N6.5: sólo E4).
Dirección: dejar E4 y pasar «encima» a una nota.

**R10 · P3 · anclas.**
Ancla: T:L116 cita «`PL` §10, ajuste 4», pero `PL` §10 punto 4 es «la parte 3 con las siete filas»; la regla del ejemplo doble es el ajuste 4 a `PL` del §10 de T. T:L13, L110 y L112 usan `TUS/` sola, y `ART:L65` dice que la sigla sola no se usa (N4 le da otro sentido).
Dirección: corregir la cita y escribir la ruta `LD/Guides/Media-File/Tus-Service/Demos/` o una sigla propia.

**R11 · P3 · forma.**
Ancla: T:L255 (`traces` con «…»); T:L265 (con 4.000 por sección, el piso es 80.000 + 9.000 + 1.000 + 5.000 = 95.000, no 93.000).
Impacto: `traces` con «…» no se puede comprobar con `grep`, y el coordinador cuenta ids.
Dirección: escribir la lista literal de los 44 ids (6 + 20 + 17 + H-2) y corregir el rango.

**R12 · P3 · lámina · la hermana es unilateral.**
Ancla: T:L194; `PLAN` §5.2 (no le asigna hermana); carta 012 §3.4 (el coordinador comprueba que las hermanas pidan lo mismo).
Impacto: el cruce no va a cerrar, porque G1 y G2 no piden esta hermana.
Dirección: pasarla a §9 como pregunta para quien pidió (P-CENT.5), o retirarla.

Sigue: aplicación · aplicador C-ENT
