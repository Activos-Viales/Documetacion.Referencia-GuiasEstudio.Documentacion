Lector, tramo 3 de 12 (fase 1163) · 2026-12-10 · U-N1.4, U-N1.5, U-N1.6, U-N1.7, U-N1.8 (247.629 car.)

| Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- |
| PEND/V1 | U-N1.7:L403-L415 | «(`PC:L217`)», `PC:L115`, `L120`, `L159`, `L188` dentro del `~~~` del ADR 0002 | A comentario o fuera: están en un bloque, la limpieza no los toca (1236, G3) |
| PEND/NE | U-N1.5:L745, L787 | «EJ-N1.16 (AC, integración: se construye en la etapa 4)»; «A CONSTRUIR en la etapa 4» | ID-2 existe (`Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md`, `dbde341`): enlazarlo y quitar «etapa 4» (decisión 10) |
| V1 | U-N1.5:L211, L222 | «¿Qué necesita saber quien pidió?» | «quien hizo el pedido», como en la guía 8 (despacho §3) |
| NE/V1 | U-N1.6:L4, L90, L199, L215, L241, L443; U-N1.7:L8, L81, L432, L632; U-N1.8:L8, L10, L19; U-N1.5:L83 | «(`ART` §4.4)», «`ART` §5.1.2», «K-I.1» | Remitir a `00-Temario/` o decir «el temario», sin sigla; quitar K-I.1 |
| NE/V1 | U-N1.7:L466, L668 | «(`PLAN` §5.3)» | Quitar el paréntesis |
| NE | U-N1.7:L132, L692; L582 | «en `RG/01-Marco-De-Referencia/`»; «`LAB/capturas/L24…`» | «en `01-Marco-De-Referencia/` del repositorio de guías»; ruta de Lab-Documentos completa |
| NE | U-N1.6:L393 | «(Lo que hace la prueba en ese caso no se corrió en esta guía.)» | Contradice L368 (paso 9 corrido, `Passed: 1`): quitar el paréntesis (1236, G3) |
| NE | U-N1.4:L38; U-N1.5:L42; U-N1.6:L39 | «(`ARQ`, `L543` y `L548`)» | `ARQ` se define recién en «Fuentes»: definirla en el primer uso de cada capítulo |
| VOC | U-N1.6 (7) y U-N1.7 (10) `ARQ:L…`; U-N1.4 «`ARQ`, `L543`»; U-N1.5 «`ARQ` §4.1, L1033» | Tres formas del ancla | Una forma; `X:L` es la del ancla de bitácora y puede dar falso rojo en V1 |
| VOC/NE | U-N1.8:L41 vs L76 | «La guía de microservicios de `LD`» / «`LD`, guía de microservicios» | Un solo sentido (en `TR`, el repositorio); definirla al usarla |
| VOC | U-N1.4:L8 | «C5, el tramo incompleto» | Marco §3: «C5, estado de carga del dato»; el tramo incompleto, como ejemplo (manda el marco) |
| PAR | U-N1.4:L97; U-N1.5:L72; U-N1.6:L79; U-N1.7:L59 | «Los escenarios E1 a E7 y los contextos C1 a C5 de estas tablas…» | Sólo en estos 4 de la guía (`grep -l`): una vez y remitir |
| PAR | U-N1.4:L272-L289 y U-N1.5:L292-L309 | `ITramoRepository` entero dos veces | En U-N1.5, una línea y remitir a T-N1.4.1, parte 4 |
| REP leve | U-N1.5:L421 | fake, *stub*, *mock* | Dueña U-N5.2: una línea y remitir |
| NE | U-N1.7:L413 | `[T-N2.5.1](#t-n2-5-1)` dentro de `~~~` | Dentro del bloque no es enlace: el texto, sin corchetes |
| PEND | U-N1.5:L87 | `<!-- etapa 6: sumar la revisión publicada… -->` | La limpieza lo borra: el armador pone el hash de `git log` (`aa7a889`) |

**REM.** Todas las `](#id)` de los cinco capítulos resuelven: `grep -o '](#[a-z0-9-]*)'` por capítulo y `grep -rln 'id="<id>"'` en `BR/Guias/` y `BR/01-Marco-De-Referencia/`. 0 faltan, también las `#mr-…` y `#u-n1-9-cierre`.

**PAR, secciones.** Ninguna pasa de 30.000 caracteres (la mayor, T-N1.7.2: 27.230; `awk`).

**PEND, de `Pendientes-Presidencia-G1.md`.**
- **Hecho:** U-N1.4, la sonda 22003 y el 422 (L293, L307). U-N1.5 H1, la copia previa (L645). U-N1.6 H3, el paso 9 está en `SALIDA.md`:L354. EJ-N1.15, el ADR «tal como está en la carpeta»: `diff` de U-N1.7:L185-L246 contra `docs/adr/0001-…md`, vacío. «Una invariante»: `Tramo.cs`:L13 y el capítulo coinciden.
- **Vigente:** las filas de arriba marcadas PEND. Para toda la guía, las marcas E, Er y AC (U-N1.4:L19, L26) siguen sin explicarse en estos capítulos: va la línea de la apertura.

**Los tres más graves.**
1. U-N1.7:L403-L415: anclas `PC:L…` en un bloque de código, que la limpieza no quita (V1 rojo).
2. U-N1.5:L745 y L787: EJ-N1.16 figura «A CONSTRUIR en la etapa 4», pero ID-2 ya está en el repositorio de guías. Falta el enlace de la decisión 10.
3. Las siglas de bitácora a la vista (`ART`, `PLAN`, `RG/`, `LAB/`, K-I.1) y «quien pidió» en U-N1.5: el pasante no las resuelve, y V1 las marca.
