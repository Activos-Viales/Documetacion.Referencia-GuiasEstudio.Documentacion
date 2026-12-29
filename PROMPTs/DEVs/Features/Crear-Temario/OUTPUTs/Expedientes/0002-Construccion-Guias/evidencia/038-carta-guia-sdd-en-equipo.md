Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T12:4x-03:00 (borrador de la fase 1334, firmado por la presidencia)
Quién: presidencia de la mesa

# Carta — la guía de SDD en equipo, «la adaptación» (fases 1239 y 1350)

**Qué es.** La guía nueva que pidió quien pidió (carta 028 §0.2): cómo trabaja un equipo con SDD. Va **después de la guía 5**, que la nombra en una línea (`TR5` §4 y T-N8.3.2), y remite a las guías 3 (Scrum) y 4 (agentes). Si el despacho y esta carta chocan, rige el despacho.

## 0. Lo que decidió quien pidió y rige

- **Sus preguntas** (literal, `NR/Guia-Equipo.semilla.md` §1): «como hace un equipo de desarrollo para coordinar tareas y getionarlas, relevar requerimientos, e introducir nuevos requerimientos».
- **El alcance que sumó:** «en la segunda guia podes introducir como conformar los PR, sumar metodologias de gestin de las issues / pero busca referencias del standar de la industria». **Sólo GitHub:** «basate en github no mas - no gastes recursos en gitlab».
- **Su hipótesis** (carta 028 §0.3): una spec, un issue, un desarrollador con su agente.
- **La referencia es Spec Kit, de GitHub** (carta 034); Kiro y BMAD, sólo contraste.
- **La guía 5 queda sin el puente a Scrum** (carta 028 §0.1): esta mesa no toca `TR5`, sus capítulos, la LG-05E ni la LG-05.

## 1. Rutas, siglas e insumos

Las de la carta 019 y la 028 §2; `IS` y `NR`, de la 034; `LAM` = `CT/OUTPUTs/Laminas/`. `GE` = la carpeta de la pieza en `BR/Guias/` y `LGE` = la de su lámina en `LAM/` (los nombres llegan en el despacho).

Leés, enteros:
- **`IS/Sintesis.md`** (existe, 9/12 12:1x): §1, las cinco preguntas; §3, la tesis, los ocho capítulos tentativos y los avisos; §4, las filas de la errata. Su §3 reemplaza los §2, §3, §5 y §7 de la semilla.
- **`NR/Guia-Equipo.semilla.md`,** §1, §4 (lo que salió de la guía 5: T-N8.0.2, su tabla y EJ-N8.11) y §6.
- `IS/Inv-2.md` a `Inv-4.md` e `IS/Refutacion.md`. Las claves (I2-F…, R-F…, R-B…) se resuelven en `IS/Fuentes.md` e `IS/Busquedas.md`.
- `TR5` 2.2, §2 y §4, y los trazados de la guía 3 (U-N7.3, U-N7.5 y U-N7.6), de la guía 4 (U-N11.2 y U-N11.5) y del complemento de entorno (U-N6.1, rama corta y PR aprobado; U-N6.6, CI en cada PR).

## 2. Reglas de la mesa

1. **Evidencia.** Cada afirmación lleva una clave de `IS/Fuentes.md`, con cita literal, URL y fecha. Una fuente nueva se abre, se lee entera y se suma a `IS/Fuentes.md` e `IS/Busquedas.md` con el prefijo `GE-`. Lo que no se abrió va SIN VERIFICAR. La inferencia se rotula («Inf.»), separada de lo que dicen las fuentes. Lo autopublicado y lo de un proveedor o parte interesada llevan su rótulo.
2. **Ausencias** (carta 019 §6): qué se buscó, dónde, con qué términos y qué se leyó. «En las fuentes leídas (…) no aparece», nunca «no existe».
3. **La hipótesis es convención de la guía.** Ningún texto dice que Spec Kit o GitHub la prescriben: en lo que leyó la 1250 no aparece prescrita (R-B06, con resultados sin abrir). Va con lo que tiene a favor, sus matices y lo que tiene en contra (`IS/Sintesis.md` §1, pregunta 4), y no se da por probada con un equipo.
4. **Sólo GitHub.** Nada de GitLab ni de otro gestor. Las extensiones comunitarias se nombran rotuladas (`verified: False`, código sin leer). Lo que GitHub tiene en vista previa (formularios, estados, asignación a Copilot) se fecha.
5. **«SDD debajo de Scrum» entra sólo como hipótesis a contrastar,** con la única fuente leída (I2-F23, analista, en parte). La experiencia de quien pidió con su SDD y su CDD es contexto, no fuente (carta 028 §0.4).
6. **Dueños.** No se vuelve a explicar el ciclo de Spec Kit (guía 5), la rama y el PR básico (U-N6.1), el CI (U-N6.6), las historias, el backlog y el Sprint (guía 3) ni los agentes (guía 4): se remite por id de tema.
7. **El largo:** las 13 líneas de la carta 026 §3, enteras.
8. **Ejemplos.** Sobre el caso de estudio (`BR/01-Marco-De-Referencia/Caso-De-Estudio.md`), con datos ILUSTRATIVOS. No se escribe ninguna salida que no haya salido de una corrida (M5). Lo que pide un repositorio en GitHub (issues, Projects, rulesets, `taskstoissues`, `Closes #n`) no se corre desde acá («Para la presidencia», 3).
9. **Las de siempre:** carta 019 §1 (reglas 4 a 8: sin push, sin commit y sin instalar) y §7. En `RG/`, nada de la bitácora.

## 3. Las fases de la mesa

### 3.1 El trazado

Con la forma y los roles de la carta 012 §3.1 a §3.3:

1. **Trazador.** Escribe `GE/Trazado.md`, de 12.000 a 30.000 caracteres, con §1 a §10.
   - **Propone el id de la guía en el temario** y los de sus unidades, temas y ejemplos. Ninguno repite uno de `ART` (`grep -c`). Cada unidad lleva su marca PPS, o «sin fuente en el Plan».
   - Parte de los ocho capítulos de `IS/Sintesis.md` §3. Puede fundir o partir, con motivo. **Cada pedido de §0 queda en un capítulo, y §1 dice en cuál.**
   - Cada tema, con su pregunta identificadora y su «qué es · qué no es»; cada ejemplo, con su estado (E, E\*, AC, Ext), su carpeta y quién lo construye.
   - §4: las remisiones a las guías 3, 4 y 5 y al complemento de entorno, recíprocas. §5: las plantillas (formulario de issue, plantilla de PR, `CODEOWNERS` y un ruleset), con la página de GitHub Docs de la que sale cada campo.
   - §6: el concepto de la lámina (3.4). §9: lo SIN VERIFICAR y lo que falta leer (R-F10; de R-F08, un curso universitario, y R-F09, sólo el resumen).
   - Dice si la tabla de T-N8.0.2 y EJ-N8.11 entran, como hipótesis a contrastar, o no.
2. **Refutador, a ciegas.** Ataca la cobertura de §0, las afirmaciones sin clave, las ausencias sin búsqueda, lo que es de otra guía, la hipótesis presentada como prescripción, lo que un novato no entendería y los ejemplos que no se pueden correr. Escribe `GE/Trazado.refutacion.md`, de 8.000 caracteres como máximo, con hasta 12 hallazgos (P0 a P3).
3. **Aplicador.** Aplica o rechaza cada hallazgo, con motivo, y suma el control de cambios. Suma a `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §1 **sólo sus filas**: las tres de `IS/Sintesis.md` §4 y las del id nuevo, con su origen. Escribe `GE/Trazado.aplicacion.md`, de 5.000 caracteres como máximo.

**Compuerta.** Quien pidió aprueba el trazado antes de que se escriba un capítulo (`PLAN` §6.1, etapa 0). **Sin su OK, la mesa termina acá,** con la lámina en borrador.

### 3.2 Los capítulos

Con los roles de la carta 019 §2.2 a §2.5 y su despacho propio (carta 030 §2), que se arma sobre el trazado aprobado. Un agente escribe un capítulo entero, en `GE/U-<id>.k.md`, con sus notas en `GE/Notas/` y las plantillas en `GE/Plantillas/`.

### 3.3 La revisión

1. **Por capítulo:** la mesa de revisión y el aplicador de la carta 019 §2.4 y §2.5, con G4 como lectura crítica (PP-2).
2. **Verificador de la guía, al final.** Comprueba que cada clave citada existe en `IS/Fuentes.md` y que cada cita literal está en su fuente (una muestra de 15, por lo menos); que cada ausencia lleva su búsqueda; que la hipótesis va como convención; que no hay GitLab, nada privado ni un host; que la vista previa lleva su fecha; que las remisiones por id existen en los trazados, y que la guía 5 no cambió. Escribe `GE/Notas/Verificacion.md`, de 3.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

### 3.4 La lámina

**Constructor de la lámina** (después del aplicador del trazado; puede ir junto con 3.2). La hace como pizarra (carta 018), **en el molde de la serie SDD**: la misma estructura de pasos, la misma caja de artefacto y el mismo estilo que la LG-05E y la LG-05, para ponerlas lado a lado.
- Copia a `LGE/Generadores/`, adaptados, `lg05e.py` y `verificar_lg05e.py` de `LAM/LG-05E-SDD-Estandar/Generadores/`. **Nunca edita la LG-05E ni la LG-05.**
- El contenido sale de `GE/Trazado.md` §6: el recorrido de un requerimiento en un equipo (issue → clasificar → assess, bug o spec → la spec con su dueño y su rama → plan y tareas → PR → revisión → fusión), con lo que deja cada paso y quién lo hace: la persona, el agente o GitHub. Una zona marca lo que es convención de la guía y otra, lo que no se sabe.
- Cada texto sale de una fuente con clave; el verificador da rojo ante un nombre privado.
- Genera el SVG y los PNG y escribe `LEEME.md`, como el de la LG-05E. Queda como borrador para la revisión de quien pidió.

## 4. Lo que la mesa no hace

- Volver a meter el puente a Scrum en la guía 5.
- Editar `ART`, `PLAN`, `PL`, `MR` u otro trazado: la errata la aplica la cohesión.
- Rehacer la investigación: parte de `IS`.
- Publicar, crear repositorios o issues en GitHub, o usar una credencial.

Cada rol termina con un texto de 3 líneas como máximo.

## Para la presidencia

1. **El id, la carpeta y la lámina.** «N14» no aparece en `ART` (`grep -c`, 0; 12:27). La base llama «G5-E» a la fase, pero la E de la LG-05E ya es «estándar»: conviene otra letra para `GE` y `LGE`.
2. **La compuerta de quien pidió** (3.1) no está en la base: la 1239 sólo depende de la 1237 y la 1250. Sin ese OK, a las 18:45 sólo salen el trazado y la lámina en borrador; los capítulos van en otra fase.
3. **GitHub en vivo.** Sin push (carta 019 §1.6) no se corre lo de la regla 8. Dos caminos: (a) plantillas como archivos y «se captura con la publicación» (1165), como EJ-N6.3; (b) un repositorio de práctica, que es una pregunta a quien pidió (cuenta, visibilidad y credencial). Recomiendo (a) para hoy.
4. **Lo que tiene que existir al escribir** y no está en `BR/` (12:27): los capítulos de las guías 5 (1153) y 3 (1151), U-N6.6 y `NR/Verificacion-4.md` (1251). Están U-N11.1 a U-N11.5 y U-N6.1.
5. **La cohesión (1163, 20:10)** no va a tener esta guía escrita: la suma después con una pasada propia, como la guía 7, o la espera.
6. **P-9** (vence 14:30): si «estándar» pasa a «de referencia», cambia la apertura.
7. **EJ-N8.11:** la errata §2 saca `Mapa-En-Dos-Niveles.md` de `ART` y `PLAN`; la semilla §4 lo manda a esta guía. Si se retoma, lleva id nuevo.
8. **La previsión** (1.340: 8 × 150, trazado 80, verificación 60) no trae el refutador ni el aplicador del trazado, ni la lámina: va a INFRA como demanda.

## Decisiones de la presidencia (9/12 12:4x), que rigen sobre lo de arriba

1. **El id, la carpeta y la lámina.** Es la **guía 8, núcleo N14**:
   - `GE` = `BR/Guias/08-SDD-En-Equipo/`;
   - `LGE` = `LAM/LG-08-SDD-En-Equipo/`, y la lámina, **LG-08**.

   La «E» queda para la LG-05E. En las rutas de lectura (`ART` §4.3), la guía 8 va después de la guía 5.
2. **La compuerta ya está en la base.**
   - **La 1239 (G8-a)** hace el trazado, la refutación, la aplicación y la lámina en borrador (§3.1 y §3.4). Estimado: 330.
   - **La 1349** es la espera del OK de quien pidió al trazado.
   - **La 1350 (G8-b)** hace los capítulos, su revisión y el verificador (§3.2 y §3.3). Estimado: 1.260. Depende de la 1349, la 1151 y la 1153.
   - **El OK.** Cuando cierra la 1239, la presidencia le manda el trazado a quien pidió por Mi-Claudia, con vencimiento. Es contenido: sin respuesta, la 1350 queda en pausa y no se aplica nada.
3. **GitHub en vivo: rige (a).** Las plantillas van como archivos (formulario de issue, plantilla de PR, `CODEOWNERS` y un ruleset), y lo que pide un repositorio «se captura con la publicación» (1165), como EJ-N6.3. Nada se corre contra GitHub, ni se usa una credencial.
4. **Lo que tiene que existir.** Para el trazado, los trazados de las guías 3, 4 y 5 y del Entorno, que ya existen, y `NR/Verificacion-4.md`, que existe desde las 12:3x. Para los capítulos, la guía 3 (1151) y la guía 5 (1153) escritas: son dependencias de la 1350.
5. **La cohesión (1163)** lleva de la guía 8 el id (si hay OK) y la lámina en borrador. Los capítulos se suman después, con una pasada propia (carta 037, decisión 4).
6. **P-9:** si quien pidió cambia «estándar» por «de referencia», la presidencia lo asienta acá antes de lanzar la 1350. Mientras, se escribe «el estándar de referencia», como en la carta 034.
7. **EJ-N8.11:** si el trazado lo retoma, lleva un id nuevo de la guía 8. No vuelve a la guía 5.
8. **La previsión** queda partida: 330 la 1239 y 1.260 la 1350. Si el refutador, el aplicador y la lámina no entran en los 330, se pide ampliación al 85 %.
9. **Las filas de la errata** (choque A de la revisión cruzada).
   - El aplicador del trazado suma a `ERR` §1 las tres filas de `IS/Sintesis.md` §4 que ya decidió la 1250, y a `ERR` §2 sus dos filas «para su §2».
   - **Las filas del id N14 (guía, unidades, temas y ejemplos) van a `ERR` §3 (propuestas)** hasta el OK.
   - Las remisiones recíprocas desde las guías 3, 4 y 5 hacia la guía 8 también van a `ERR` §2, para la cohesión.
10. **Las horas:** rige la ventana de la base (la 1239, desde las 16:30), no las de la carta 036.

## Decisión de quien pidió (9/12 13:50, por Mi-Claudia), que rige sobre lo de arriba

«P-10 ok, diría el plan que tenga la cuenta y como foco GitHub» (literal: «P-10 ok , diria el plan que tenga la cuenta y como foco GitHub»).
- **El trazado de la guía 8 (1.3) está aprobado,** con la convención de issues (T-N14.5.1) y los cinco temas complementarios. La espera 1349 está cerrada. La 1350 escribe sobre ese trazado y espera sólo a la 1151 y la 1153.
- **El plan de GitHub: el que tenga la cuenta.** La guía no supone uno. Enseña `CODEOWNERS` y los rulesets, explica qué se hace cumplir según el plan (gratuito en un repositorio privado, de pago o educativo), cada caso con su página de GitHub Docs, y deja la revisión por convención cuando el plan no la impone. El foco es GitHub.
- Las filas de N14 pasaron del §3 al §1 de la errata (decisión 9).
- **P-9 resuelta** (quien pidió, 14:34): la guía 5 se llama «SDD (Spec Kit)». La guía 8 la nombra así, y donde la carta dice «estándar de referencia» se lee «Spec Kit, de GitHub».
