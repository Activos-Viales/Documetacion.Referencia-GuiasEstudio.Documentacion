# UIC-ACT · Plan para adaptar las guías cada vez que sale una versión de UICascaron

2026-12-11 16:4x; versión 2, 16:3x del ajuste tras `Critica.md` (la versión 1 queda en `Plan-Actualizacion-UICascaron.v1.md`; los cambios, en la §8). Mesa UIC-ACT (fase 1658). Base: `Inventario.md` de esta carpeta (con el agregado de la §5), D35 a D39 y lo medido en las fases 1222, 1405 y 1471. Es una **propuesta**: nada de esto se construyó ni se probó acá. Los umbrales de la cadencia, el «listo al día siguiente» y los rangos de la clase C van como [SIN MEDIR]. No se hizo búsqueda web: el control nuevo (UIC-V) se investiga y se prueba en su propia fase.

Comprobado en el ajuste (16:35): UICascaron `origin/main` = `492255b`, última etiqueta `v0.1.5`, sin 0.1.6; en la guía 7 armada, `e63fe48` en 216 renglones (258 veces), `c7b7ff4` en 21 y `b5a215a` en 17; `verificar_lg07.py` lee la §6 de `G7/Trazado.md` y espera 18 elementos.

## 1. Para el PO

**Qué pasa cada vez que sale una versión.** La mesa de las guías lee qué trajo la versión y la clasifica en una de tres clases: un arreglo que nos deja quitar un rodeo de la guía, un cambio que no rompe nada, o un cambio que rompe algo que la guía enseña. Con eso decide qué se vuelve a probar. Siempre se repite el camino del lector (crear la app desde cero con la versión nueva) y la compuerta, la prueba que frena un cambio roto. El emulador se repite sólo si la versión toca lo que va dentro de la app del teléfono. Después se corrige el texto: el número de versión, las órdenes que copia el lector y los rodeos que ya no hacen falta. Lo que no se volvió a probar queda dicho en la guía, con la versión con que se probó. Un revisor que no participó en el trabajo lo controla antes de que llegue al PO.

**Un hueco que se declara.** Las pruebas instalan UICascaron desde una copia local de la versión, no desde donde la baja el lector. Para probar también eso hace falta una credencial de sólo lectura de los paquetes: se le pide a INFRA. Mientras no esté, la nota de cada versión dice que la instalación publicada no se probó.

**Cuánto tarda.** El paso de la guía 7 a la 0.1.5 llevó 46 minutos de trabajo, y las capturas en el emulador, 23. Con la espera de las máquinas, se estima que un arreglo chico queda listo para revisar al día siguiente de salir la versión, y un cambio mediano, en uno o dos días [SIN MEDIR]. Un cambio que rompe todavía no ocurrió: se avisa antes y se arma su plan.

**Qué revisa el PO.** Una nota de una página por versión:
- qué trajo la versión;
- qué cambió en la guía, párrafo por párrafo, con el antes y el después;
- qué se volvió a probar y qué dio;
- qué quedó sin probar con la versión nueva;
- si conviene publicar ahora o juntar con la próxima.

Nada se publica sin esa revisión.

**Lo de ahora.** El sábado 12 se cierra el mapa de todas las guías con la guía 8 (su complemento, como «ciudad satélite» de la 5). La versión 0.1.6 de UICascaron, que quitaría el último rodeo de la guía 7, figura para ese mismo sábado. La mesa propone no meterla en lo que el PO revisa el lunes: se adapta después de la publicación del martes 15 y sale como la primera actualización de las guías. La parte 2 de la guía 7 se escribe después, ya sobre la guía actualizada.

**Tres decisiones para el lunes 14 a las 12:15:**
1. ¿Vale esta regla de publicación? *Sale enseguida si quita un tropiezo del camino principal del lector o si la versión que cita la guía deja de instalarse; si no, se junta con la próxima; la guía nunca queda más de dos versiones ni más de 30 días atrás.*
2. ¿La 0.1.6 va después de la publicación del martes (lo que recomienda la mesa) o entra en ella, y la publicación se corre?
3. ¿Los arreglos chicos siguen esperando su revisión, o pueden publicarse con aviso y los ve después? Mientras no decida, esperan.

## 2. El disparador

**Lo que hay hoy.** La mesa se entera por mensajes de la sesión de UICascaron (consultas 44 y 45; los avisos de D35, D36 y D38). Nadie mira las etiquetas, y ningún script del armado lee una versión de UICascaron. UICascaron no tiene CHANGELOG: la nota es el mensaje de la etiqueta. Esa nota no alcanza como prueba: la etiqueta v0.1.5 y el reporte dicen que R-0020 quedó cerrado, y la corrida de la 1405 mostró que seguía abierto (D38).

**Lo que se propone.**
- **Aviso por dependencia.** Cada fase de UICascaron que publica paquetes (hoy la 1494) queda como dependencia de la fase de lectura del ciclo. Al cerrarse, INFRA la habilita. Usa lo que ya existe. Como una fase de arreglo puede cerrar sin publicar, lo primero que hace la lectura es comprobar que la etiqueta `v*` exista en `origin` y que el flujo `paquetes.yml` de esa etiqueta haya terminado en verde. Si falta una de las dos, la lectura se cierra sin clasificar, lo dice y pide reprogramarse a INFRA; el resto del ciclo no se lanza.
- **Control de respaldo.** El armado suma un control que compara la última etiqueta `v*` de `origin/main` con la versión que cita «Versiones» de U-N13.1. Si hay una más nueva sin ciclo, avisa en amarillo y no frena. Una etiqueta mal anotada lo pasaría: es señal, no prueba. Se construye en una fase propia, con su prueba en verde y en rojo.
- **Pedido a UICascaron,** por consulta de la presidencia: que la nota de cada versión diga los reportes que cierra, los rodeos que se pueden quitar, la lista de subida desde cada versión anterior, si cambia una orden del lector y si rompe algo.
- **Pedido a INFRA** (credencial, no se resuelve en ninguna fase): una credencial de sólo lectura de GitHub Packages (`read:packages`) para que la fase 2 instale la versión como el lector, desde `nuget.pkg.github.com`. Sin ella, la fase 2 corre sólo con el feed local y la nota lo declara.

**Cómo se clasifica.** La fase de lectura mira `git diff <anterior> <nueva> --stat` por zona, la nota y los reportes. Además, en toda versión:
- `git diff <anterior> <nueva>` de cada archivo que la guía cita en **sus tres bases**: `e63fe48`, `c7b7ff4` y `b5a215a` (U-N13.6);
- `git diff` de `Demo/DISENO-RED-Y-AUTENTICACION.md` y de `Demo/tools/UICascaron.Receptor/`, el contrato que sigue EJ-N13.14;
- `git diff` de `Demo/Directory.Build.props`.

Si hay mezcla, vale la clase más alta.

| Clase | Criterio | Antecedente |
| --- | --- | --- |
| A · arreglo que quita un rodeo | Cierra un reporte que la guía nombra como rodeo o SIN VERIFICAR; las órdenes del lector no cambian, salvo quitar el rodeo | 0.1.4 (R-0012); 0.1.6 (R-0020), esperada |
| B · no rompe | Suma o cambia por dentro; todo lo que la guía enseña sigue andando | 0.1.5 (receptor, volúmenes, tokens) |
| C · rompe | Una orden, un archivo, el contrato del puente, el del receptor o la declaración del contenido que la guía enseña deja de andar o cambia de sentido; o se mueve una de las tres bases de los conceptos | No hubo |

La clase es una hipótesis hasta que corre el camino del lector. Si una orden enseñada falla o pide un argumento o una confirmación nueva, pasa a B o C. Si el rodeo sigue haciendo falta, se reporta a UICascaron y la guía lo muestra corrido.

**Quién decide.** La presidencia decide adoptar una versión A o B y avisa a Mi-Claudia con vencimiento (regla 9; si cumple las cinco condiciones, ejecuta y avisa). Una C que toca el temario, o cualquier publicación, es del PO.

## 3. La matriz de impacto

Del inventario (ahí están los renglones). «Diff» quiere decir: sólo si el diff de la versión toca esa pieza.

| Pieza | Qué depende de la versión | A | B | C |
| --- | --- | --- | --- | --- |
| Guía 7, texto («0.1.5» 69 veces; 13 «SIN VERIFICAR con la 0.1.5») | «Versiones» y órdenes de instalación (U-N13.1, U-N13.4); rodeos (U-N13.1, U-N13.5); compuerta y lista de subida (U-N13.7); la versión de cada ejemplo (U-N13.3, .5, .6) | sí | sí | sí, todos los capítulos |
| Conceptos citados en las tres bases: `e63fe48` (216 renglones), `c7b7ff4` (21) y `b5a215a` (17, U-N13.6); las dos plantillas de la guía | Fijos por el temario; cambian si el diff del archivo citado no es vacío | no | diff | sí; mover una base es de la presidencia |
| EJ-N13.1 (camino del lector), EJ-N13.10 (compuerta) | Se vuelven a correr; sección nueva al final de su SALIDA. Con credencial, también la instalación desde GitHub Packages | sí | sí | sí |
| EJ-N13.14: `Ejemplos/07-Movil/Directory.Packages.props`, su `README.md` (L11, L29, L37), `Program.cs:L8`, `Envios/Contratos.cs:L7` | El `.props` se alinea con `Demo/Directory.Build.props`; el README y el código siguen `Demo/DISENO-RED-Y-AUTENTICACION.md` y el receptor (hoy 428 en `v0.1.3` contra 409 del ejemplo) | diff | diff (props, diseño de red o receptor) | sí |
| EJ-N13.3 (navegador), EJ-N13.6 (firma) | Hoy en la 0.1.3; contenedor, sin emulador | 13.6, si el rodeo era suyo | diff | sí |
| EJ-N13.7 y EJ-N13.9 (emulador, cinco capturas cada uno) | Corrieron con la 0.1.5 y la 0.1.2 | diff en `Demo/src` o en la app de la plantilla | diff | sí |
| EJ-N13.2, .4, .5 y .8 (de lectura) | Un `git diff` por archivo citado, sin cómputo | no | diff | sí |
| LG-07 (`.def.json`, `.svg`, `Aplicacion.md:L12` con la declaración literal del paso 4) | No nombra ninguna 0.1.x; cita la declaración del paso 4, U-1 y U-2 | no | diff | sí |
| LC-00 y LG-MAP (`.def.json`, `.svg` en Láminas y en RG, `LEEME.md` de cada una) | El rótulo «espera a UICascaron» (con `verificar_lc00.py`); «lo decide UICascaron» | no | no | si cambia el estado |
| Presentación 001 | Recortes `LC00-G7` y `LG07-paso1`; guion L135-L142 | no | no | si cambia LG-07 |
| Temario (§5.7) | U-1 y U-2, si UICascaron suma esas capacidades | no | no | sí, con el PO |
| Anclas `#t-n13-*`, `#u-n13-*`: marco, mapa conceptual (también `Rutas-De-Lectura.md`), glosario, guía 1 (también `…-1-Clean-Y-Arranque.md`), guía 2, `Complemento-Entorno-Contenedores-Git-CI.md`, Mapas | Enlaces a la guía 7 | no | no | si cambian las anclas |
| Rutas y títulos con la carpeta `07-Aplicaciones-Moviles-UICascaron` (`Ejemplos/README.md`, `Arquitectura-NET-Clean.md`, `lg07.py`, `verificar_lg07.py`) | No dependen de la versión | no | no | si se renombra la guía |
| README y CHANGELOG de la raíz | Entrada nueva por cada versión publicada | sí | sí | sí |

No entran: el `Directory.Packages.props` de la raíz y sus nueve copias (D25, van a la 2.2). Con la 1180 se suman a la matriz U-N13.8, EJ-N13.11, .12, .13 y .15, LG-07 con la parte 2 y los rótulos de estado de LC-00 y del mapa.

## 4. El ciclo por versión

Anclas medidas, en miles de tokens: 1405 (0.1.4 y 0.1.5 juntas, siete agentes, con emulador), 274,8 contra 430; 1222 (dos ejemplos en el emulador, tres agentes), 86,5; 1471 (seis láminas y la presentación), 173,5; revisiones de la tarea 189 desde el 9/12, mediana 131 (1504: 117,5; 1505: 143,8). Sale a unos 39 por agente en la 1405 y a 29 en las otras. Cada fase declara sus agentes; el rango sale de multiplicarlos por 29 a 39 y de su ancla, cuando la hay. La C no tiene ancla: su rango se fija en la fase 1 de cada caso.

| # | Fase | Qué hace | Agentes | Cómputo | Depende de | A | B | C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Lectura e impacto | Comprueba etiqueta y publicación; lee la nota, el diff por zona, las tres bases, el contrato de EJ-N13.14 y los reportes; marca la matriz; clasifica; escribe el despacho y dice si va el emulador | 1 (A); 1-2 (B); 3-4 (C) | Ninguno | La fase de UICascaron que publica | 20-35 | 30-50 | 100-140 |
| 2 | Ejemplos y compuerta | Feed local desde la etiqueta; EJ-N13.1, EJ-N13.10 y lo que marque la fase 1; con credencial, instalación desde GitHub Packages | 1-2 | i9dev, contenedores con turno (2 CPU y 4 GB) | 1 | 35-55 | 40-60 | 90-140 |
| 3 | Emulador | APK, receptor y capturas del mismo tamaño; al cerrar, baja el emulador y borra lo suyo | 3 | APK en i9dev (4 CPU y 8 GB) con turno; emulador sólo en hpdev, con turno de KVM | 1; en paralelo con la 2 | 0 o 80-100 | 80-120 | 110-150 |
| 4 | Texto | Las filas marcadas en los capítulos fuente; cada ejemplo dice con qué versión corrió; lo no repetido, SIN VERIFICAR | 1-2 | Ninguno | 2 y 3 | 35-60 | 60-90 | 150-250 |
| 5 | Láminas | LG-07 y recortes, si la fase 1 los marcó | 0-2 | Ninguno | 4 | 0 | 0 o 40-70 | 60-175 |
| 6 | Cohesión y V1 a V9 | El armado en su orden y las nueve verificaciones | 1-2 | Ninguno (scripts) | 4 y 5 | 45-60 | 50-70 | 70-110 |
| 7 | Revisión independiente | Contra las notas y los diffs: nada de la construcción en las guías, el clon de UICascaron intacto, nada encendido | 3 | Ninguno | 6 | 100-130 | 110-145 | 130-170 |
| 8 | Revisión del PO | La nota de una página | — | — | 7 | 0 | 0 | 0 |
| 9 | Publicación | Versión de la guía, entrada del CHANGELOG y push | 2 | Ninguno | 8 | 60-80 | 65-90 | 70-100 |

Totales: **A, de 295 a 420** (de 375 a 520 con emulador); **B, de 435 a 695**; **C, de 780 a 1235** [SIN MEDIR]. La 9 se ancla en el estimado de la 1165 (70), que todavía no corrió. Las fases 6, 7 y 9 cuestan de 205 a 270 aunque la versión sea mínima: es la parte fija de cada ciclo, y es la razón para juntar versiones cuando el lector no ve la diferencia.

## 5. La cadencia de publicación

Como la guía fija la versión que instala el lector, una versión nueva de UICascaron no rompe la guía publicada. No hay urgencia impuesta, y se puede elegir.

**Regla propuesta.**
- **Sale enseguida,** con ciclo y versión propios de las guías, si quita un rodeo o un SIN VERIFICAR del camino principal del lector (crear la app o la compuerta), o si la versión que cita la guía deja de poder instalarse. Esto último sólo lo detecta la prueba de instalación desde GitHub Packages (§2, pedido a INFRA); sin ella, depende de un aviso de UICascaron o de un lector.
- **Se junta con la próxima** si es B y el lector no ve la diferencia, o si es A y el rodeo está en un ejemplo secundario.
- **Tope del atraso:** la guía no queda más de dos versiones ni más de treinta días detrás [SIN MEDIR].
- **Congelado:** desde que se arma lo que el PO va a revisar hasta que se publica, ningún ciclo ni ninguna otra fase escribe en las guías. La lectura (fase 1) sí puede correr.

**Criterio:** cada publicación pide una revisión del PO y paga la parte fija; el tropiezo del lector es lo único que justifica no esperar.

**Los nombres.** Las guías están en su versión 0.1.0 y UICascaron va por la 0.1.5. Se escribe siempre «guías 0.1.1» y «UICascaron 0.1.6».

## 6. Lo de ahora

**La 1499 (sáb 12/12, de 08:00 a 10:00; estimado 300).** Cierra LC-00 2.2 con la guía 8 como ciudad satélite de la 5 (D40 y sus enmiendas), la especialización en el marco y el glosario, LG-08 en la Presentación 001, y los arreglos de D39. Depende de la 1504 y la 1505, ya hechas. De ella dependen la 1164, la 1165 y la 1501. No depende de ninguna versión de UICascaron, y la crítica lo confirmó contra la base. Dos avisos para la presidencia:
- la segunda enmienda de D40 dice que G7 no se mueve; conviene que su revisor confirme que el recorte `LC00-G7` no cambió;
- el guion de la Presentación 001 (L135-L142) dice de la guía 7 «Hoy está trazada», y la parte 1 ya está construida. No es de versión.

**La 1180 (parte 2 de la guía 7; estimado 585; sin fecha).** Hoy no se puede lanzar: esperan la 1372 (los conocimientos de MAUI y Blazor) y la 1191 (RelevamientoVial), las dos pendientes y sin fecha. La 1494 de UICascaron, que publicaría la 0.1.6, figura en la base de INFRA para el sáb 12/12 de 08:00 a 10:00 (D38 la daba sin fecha). Lo más probable es que la 0.1.6 salga antes de que la 1180 pueda correr. Se propone:
- la 1180 toma la versión que la guía ya adoptó (la que cita «Versiones» de U-N13.1), no la última etiqueta;
- **camino principal:** la 1180 suma la dependencia de **UA6-7** (la publicación de «guías 0.1.1»), no de UA6-4: así no escribe en las guías mientras se revisa y se publica (congelado, §5). D38 (a) y (b) pasan al ciclo de la 0.1.6, y su estimado puede volver a 545, si INFRA lo acepta;
- **camino alternativo** (para que INFRA lo cargue si se da): si la 0.1.6 no se publica, o si UA6-2 muestra que R-0020 sigue abierto, la guía no adopta la 0.1.6. Entonces UA6-1 o UA6-2 lo declara; UA6-3 a UA6-7 se dan de baja; la 1180 pierde la dependencia de UA6-7, queda con la 1372 y la 1191, corre con la 0.1.5 como dice D38 y con su estimado de 585; el `chmod` se muestra corrido y se reporta a UICascaron; el ciclo de la versión siguiente cubre también la parte 2 (de 40 a 60 más);
- al lanzarse, corrige «paquetes 0.1.0» de `Trazado.md` L99 y corre `verificar_lg07.py`, que lee la §6 de ese archivo y espera 18 elementos. Sigue en la 2.2, con las fases de D42.

**El primer ciclo: la 0.1.6.** Clase esperada: A, como hipótesis. Por la descripción de la 1494 tocaría la plantilla y los guiones, no `Demo/src`, así que iría sin emulador. La 1494 usa la acción posterior `chmod` de `dotnet new`; si eso pide confirmación o un argumento nuevo al lector está [SIN VERIFICAR] (no lo dicen la página de `dotnet new` de learn.microsoft.com ni el registro de acciones posteriores de dotnet/templating, según la crítica). UA6-1 clasifica con el diff; la clase se confirma en la corrida de UA6-2, no en la nota.
- Se corre EJ-N13.1 sin `chmod` (`scripts/contenedor.sh` directo, que en la 0.1.5 dio rc 126) y con `@0.1.6`; la compuerta; y EJ-N13.6, que hoy lleva `::0.1.3` y el `chmod`. Con credencial, también la instalación desde GitHub Packages.
- Cambian en el texto: «Versiones» y las órdenes de U-N13.1 y U-N13.4 (`::` pasa a `@`); los «tres rodeos» y su SIN VERIFICAR; la frase del `chmod` de U-N13.5; la compuerta y la lista de subida de U-N13.7 (D38 c); README y CHANGELOG.
- No cambian, si el diff lo confirma: láminas, presentación, temario, marco y EJ-N13.14. EJ-N13.7 y EJ-N13.9 quedan con su versión.
- Orden: 1494 → UA6-1. UA6-2 en adelante esperan a la 1165, por el congelado. Después, UA6-7 → 1180. Sale como «guías 0.1.1», sin esperar a la 2.2.

## 7. Las fases a cargar

Tarea 189, sin fecha. El tope lo pone INFRA con su regla.

| Nombre corto | Tipo | Modelo | Est. | Depende de | Cómputo |
| --- | --- | --- | --- | --- | --- |
| UA6-1 · Lectura de la 0.1.6 y su impacto (1 agente) | razonamiento | fable | 30 | 1494 (tarea 81) | Ninguno |
| UA6-2 · Corridas: EJ-N13.1, compuerta, EJ-N13.6 e instalación publicada si hay credencial (2 agentes) | ejecucion | opus | 55 | UA6-1 y 1165 | i9dev, contenedores con turno |
| UA6-3 · Emulador: EJ-N13.7 (3 agentes; se da de baja si UA6-1 no lo pide) | ejecucion | opus | 90 | UA6-1 y 1165 | APK en i9dev con turno; emulador en hpdev con turno de KVM |
| UA6-4 · Texto, armado y V1 a V9 (2 agentes) | escritura | opus | 100 | UA6-2 (y UA6-3) | Ninguno |
| UA6-5 · Revisión independiente (3 agentes) | revision | opus | 120 | UA6-4 | Ninguno |
| UA6-6 · El PO revisa la nota de la 0.1.6 | espera | ninguno | 0 | UA6-5 | — |
| UA6-7 · Publicación de «guías 0.1.1» (2 agentes) | sello | opus | 70 | UA6-6 | Ninguno |
| UIC-V · Control de versión vigente en el armado y matriz al día (1-2 agentes) | ejecucion | opus | 40 | 1164 | Ninguno |

Ciclo de la 0.1.6: 375, o 465 con emulador; con UIC-V, 415 o 505. Cambios a fases que ya existen: la 1180 suma la dependencia de **UA6-7** y, si INFRA lo acepta, vuelve a 545. Camino alternativo (§6): si la guía no adopta la 0.1.6, bajas de UA6-3 a UA6-7, la 1180 pierde esa dependencia y queda en 585. Pedido a INFRA aparte: la credencial `read:packages` (§2). Para cada versión siguiente se carga primero su lectura; el resto, con la clase y los números que ella dé.

**Sin comprobar acá:** que EJ-N13.6 corra sin emulador; que las corridas puedan dejar sus notas fuera de las guías, lo que permitiría adelantar UA6-2; lo que la 0.1.6 cambia de verdad; si la acción posterior `chmod` le pide algo al lector; y si hay notas de versión en GitHub Releases (el inventario no pudo verlo).

## 8. Cambios tras la crítica

Recuento de la crítica: P0 0 · P1 6 · P2 5. Se aplicaron los seis P1 y los cinco P2; no se rechazó ninguno.

| Hallazgo | Qué se hizo |
| --- | --- |
| P1 · Contrato de EJ-N13.14 | La fase 1 hace `git diff` de `Demo/DISENO-RED-Y-AUTENTICACION.md`, `Demo/tools/UICascaron.Receptor/` y `Demo/Directory.Build.props` (§2); fila de EJ-N13.14 ampliada (§3) |
| P1 · Tres bases | La regla del diff por archivo citado vale para `e63fe48`, `c7b7ff4` y `b5a215a` (§2, §3); recuento comprobado en el ajuste |
| P1 · Nunca se prueba lo que instala el lector | Prueba de instalación desde GitHub Packages en la fase 2, condicionada a una credencial `read:packages` pedida a INFRA; mientras no esté, la nota lo declara (§1, §2, §5) |
| P1 · Estimados | Columna de agentes por fase; emulador 80-100 (ancla 1222), revisión 100-130 (mediana 131), publicación 60-80 (ancla 70); totales rehechos (§4, §7) |
| P1 · Decisión 1 sin la regla | La regla va en dos renglones dentro de la decisión (§1) |
| P1 · Dependencia de la 1180 | Depende de UA6-7, no de UA6-4; camino alternativo escrito para que INFRA lo cargue, que cubre la 0.1.6 atrasada y R-0020 abierto (§6, §7) |
| P2 · `verificar_lg07.py` | Se corre en la 1180 (§6); comprobado que lee la §6 de `Trazado.md` |
| P2 · La 1494 puede cerrar sin publicar | La fase 1 comprueba etiqueta y flujo `paquetes.yml` en verde antes de clasificar (§2) |
| P2 · Clase A como hipótesis | Escrito en §6; la orden nueva o la confirmación pasan a B o C (§2) |
| P2 · «Listo al día siguiente» | Marcado [SIN MEDIR] (§1) |
| P2 · «El mapa con la guía 8» | Dicho como «el mapa de todas las guías» (§1) |

Lo que la crítica encontró que faltaba en el inventario (17 archivos vigentes) está en la §5 de `Inventario.md`.
