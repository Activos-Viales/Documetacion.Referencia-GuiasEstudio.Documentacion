# Refutación a ciegas — fase 1136 (0a)

Fecha: 2026-12-08. Rol: refutador (carta `evidencia/001-carta-0a-marco-y-plantilla.md`, §2.3). Se leyeron sólo los borradores y sus fuentes. `MR` = `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`; `PL` = `BR/00-Forma/Plantilla-Capitulo.md`. Tamaños medidos con `wc -m`: MR 24.822, PL 17.571 (dentro de rango).

## P1

**H1 · MR:L1-L8 · El marco no tiene frontmatter YAML.** Evidencia: `ART` §3.3, etapa 0, aplica «G1 y G3 sobre el marco», y G1 verifica «frontmatter» (`ART` §3.3; `N10` §7.3); `Rule-Dual-Audience` pide «Frontmatter YAML en todo documento». MR abre con una tabla de campos. Corrección: frontmatter con los campos de `REST`/`ARQ` más `traces` (E1–E7, C1–C5, I0–I7), sin `sdk_validado` o con «no aplica».

**H2 · PL:L220 · La regla de la suscripción queda ambigua y contradice el `PLAN`.** Evidencia: PL dice «Nunca se usa una suscripción como motor: lo que está prohibido es usar la suscripción como motor para otros». `PLAN` §5.5: «Ningún ejemplo usa una suscripción de consumo como motor»; la fila del gateway de `REV` es «sólo una idea para el material» y no una regla. Una mesa leerá que la suscripción propia vale. Corrección: dejar sólo «nunca una suscripción como motor» (`PLAN` §5.5; AJ-4, AJ-10) y quitar la cláusula del gateway.

**H3 · PL:L45, L101 · El ancla «estable» no está definida.** Evidencia: PL dice que «el id da el ancla estable» pero no fija cómo se escribe; MR usa `<a id="…">` explícitos. Con el ancla automática del título, el enlace depende del texto entero y no sólo del id (comportamiento del generador: SIN VERIFICAR en esta corrida). Dos mesas enlazarán distinto. Corrección: prescribir un `<a id="t-n1-1-2"></a>` (forma a fijar) antes de cada `###`/`##` y usarlo en el esqueleto y en las remisiones.

## P2

**H4 · MR:L224-L233 (y L39, L60-L66, L102, L216) · Citas a fuentes que no van al repo y siglas sin ruta.** Evidencia: carta §1, regla 3: «Lo que viene del temario se cita con su sección de `ART` o de `N10`». MR cita `NI`, `MAPA`, `R1`, `PA:L205`, `IDEA:L113-L129`, `S:indexes/…`; `PLAN` §5.7 deja las bitácoras fuera del repo, y la tabla de siglas no da rutas. El novato no puede seguirlas ni el revisor verificarlas. Corrección: citar la sección de `ART` que ya las recoge (§2, §7) y, si se conserva la línea, ponerla como nota de trazado, no en el cuerpo.

**H5 · MR:L93-L98 · Los actores no dicen responsabilidad ni alcance.** Evidencia: `PRF`, «Enfoque»: actores «con responsabilidades y alcance»; «qué le toca decidir y qué no». MR agrupa; «analista» y «técnico QGIS» no dicen qué deciden ni si el compromiso los construye. Corrección: una línea por actor con qué decide y qué no, sólo con lo que dicen `ART` §2.3 y `NI` §1.1; lo que no esté, SIN VERIFICAR.

**H6 · MR:L43, L81, L110, L174 · Términos sin definir para el novato.** Evidencia: carta §1, regla 1. Se usan sin definición «compromiso», «Bloques 1 a 3», «porción», «corte T-22», «extensión X», «núcleo/unidad/tema», «compuerta». Además el Plan habla de «tres incrementos» y MR de I0 a I7 sin reconciliar los dos usos. Corrección: sumarlos al glosario (§9) y una frase que relacione los tres incrementos del Plan con I0–I7.

**H7 · PL:L167 · El esqueleto trae E7 ya marcado «No aplica» y con «—».** Evidencia: la regla es «la fila que no aplica se conserva y se explica» (`N10` §4); un esqueleto con un valor puesto se copia tal cual. Corrección: las siete filas en blanco (`<…>`), y el ejemplo de «No aplica: <motivo>» fuera del bloque para copiar.

**H8 · PL:L113 · «Por ejemplo:» vuelve opcionales los campos del ejemplo.** Evidencia: `N10` §4, parte 4: «Para cada uno, qué demuestra, sus precondiciones y su resultado esperado» (`Rule-Dual-Audience`: «Contextualizar todo ejemplo»). Corrección: «Cada ejemplo lleva:» y la lista como obligatoria.

**H9 · PL:L112, L159 · Falta CTX-EXISTENTE.** Evidencia: `ART` §2.2: la guía 6 lo usa «en sus ocho unidades, con C1 y C2». PL limita la parte 3 a «C1 a C5». Corrección: «C1 a C5 y CTX-EXISTENTE donde aplique».

**H10 · PL:L111, L149-L155 · No dice cómo se escriben varios conceptos en la parte 2.** Evidencia: `N10` §4: la definición va «Por concepto»; el esqueleto trae uno solo y no fija título o separador por concepto. Corrección: fijar la forma (p. ej., un bloque repetido por concepto con su pregunta en negrita) y mostrar dos en el esqueleto.

**H11 · PL:L113, L241 · G2 por tema contra ejemplos de integración que todavía no existen.** Evidencia: `ART` §3.3: G2 corre en la etapa 2; las etiquetas de ID-1 e ID-2C se producen en la etapa 4. PL pide «el incremento y su etiqueta de git» y «ningún AC… sin `SALIDA.md`». Una mesa bloqueará el tema; otra lo pasará. Corrección: decir que la referencia a una integración va A CONSTRUIR con el incremento, y que G2 la verifica en la etapa 4.

**H12 · PL:L207 · La regla de versiones pierde dos condiciones.** Evidencia: `ART` §3.1, «Versiones»: la versión de la casa es «la que usan los laboratorios y las guías de referencia; la versión vigente entra sólo con una corrida que la pruebe». PL omite ambas; además «de la casa» quien pidió lo encuentra raro (`REV`, AJ-4). Corrección: copiar la definición y la condición de la corrida.

## P3

**H13 · MR:L56, L64 · Preguntas de escenario propias, con un término ambiguo.** Evidencia: `ART` §2.1 no trae preguntas; MR las rotula PROPUESTA DEL REDACTOR (correcto), pero afirma que cumplen «encadena» sin mostrarlo, y E5 dice «un agente en el camino», que el novato confunde con los agentes de la guía 4. Corrección: «una persona de la cuadrilla» y quitar la afirmación sobre las tres condiciones o mostrarla.

**H14 · MR:L49, L70, L108 · Nombre e ids del sistema relevado.** Evidencia: MR nombra «SigmaVial» y su ingeniería inversa, y usa ESC-02…08, RD-01…08, CTX-02/05 sin explicarlos. La carta prohíbe datos reales y nombres privados de la casa; nombrar el sistema real en un repo público no lo decide ninguna fuente leída (SIN VERIFICAR). Corrección: decir «el sistema de referencia», explicar los códigos o quitarlos, y dejar la decisión del nombre al trazado.

**H15 · PL:L32-L40, L44, L51, L226-L236 · Huecos menores para las mesas.** Evidencia: `R-Dual-Audience`, `CONV` y `R2` se usan sin estar en la tabla de siglas; no se fija el nombre del archivo de trabajo ni en cuál va el frontmatter de la guía; G1 no chequea el índice (`N10` §7.3). Corrección: completar siglas, fijar `BR/<nn>-<Guia>/<U-…>.md` (o la forma que se elija) y dónde va el frontmatter, y sumar «índice» a G1.
