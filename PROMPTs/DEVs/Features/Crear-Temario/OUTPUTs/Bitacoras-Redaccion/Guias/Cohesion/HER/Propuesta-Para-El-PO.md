# Propuesta: las guías para un grupo que hereda

20/12/2026. Las guías se pensaron para un grupo que empieza de cero; el año que viene llega otro que sigue lo que deje este. Aquí va lo mínimo para recibirlo; nada se escribió aún en las guías.

## Índice
1. La ruta · 2. El traspaso · 3. La prueba de la herencia · 4. La presentación · 5. El temario · 6. Lo que decidís vos

**Palabras.** *PPS*: la práctica profesional supervisada; su *Plan* de Trabajo, en el corte T-22 que usa la ruta RL-4, fija 60 horas mínimas, diez tareas y encuentros a las 16, 32, 51 y 60 h. *Incremento*: cada etapa del sistema, de I0 a I7, que se puede ver andando. *Etiqueta*: la marca de git que congela el código de un incremento (hoy, `id1-i1` a `id1-i5`). *HC-1 a HC-14*: las historias del caso con sus criterios de aceptación. *ADR*: el registro de una decisión de arquitectura y su porqué. *Traspaso*: lo que el grupo que se va le entrega al que llega para que siga sin preguntarle. *Marca PPS*: la de cada sección: esencial (60 h), complementario (hasta 136 h), opcional (hasta 200 h) o sin fuente en el Plan.

## 1. La ruta
**Qué es.** Una ruta nueva, RL-7 «Recibo un sistema hecho», con los tramos de horas de RL-4:
- **1 a 16 h:** el traspaso, el caso y lo que quedó sin decidir; con el organismo, qué cambió.
- **17 a 24 h:** levantar el sistema desde la última etiqueta y leer código ajeno sin tocarlo (U-N1.9).
- **25 a 32 h:** revisar los ADR heredados (aceptar o reemplazar) y priorizar lo que quedó por construir.
- **33 a 51 h:** una pieza del incremento siguiente, no el incremento entero: RL-4 pone I6 a las 92 h.
- **52 a 60 h:** su propio traspaso y la defensa.

**Por qué.** Ninguna ruta dice «recibo un sistema»: RL-1 es empezar de cero y RL-4 manda a relevar y armar el esqueleto.
**Qué lleva.** Una sección nueva en las rutas y una línea en el marco: «un grupo puede entrar por I5». Si rige otro plan que el T-22, RL-7 se rehace, como RL-4.

## 2. El traspaso
**Qué es.** Un `TRASPASO.md` en la raíz del repositorio, dentro de la etiqueta que se entrega, con siete partes: estado de cada incremento, su etiqueta y el resultado de sus pruebas; las decisiones con su ADR; lo que queda por construir; cómo se levanta desde cero; los issues con dueño saliente y entrante; quién toma cada perfil (A, B y C del marco, §4) y los dueños del repo (guía 8); y dónde están las claves, sin escribirlas.
**Por qué.** La tarea 9 (52 a 57 h: documentación, estudio e informe de traspaso) nombra el informe y las guías no lo enseñan. El estado real tiene matices: I5 pasa 96 de 96 pruebas, pero la aceptación falla en una de HC-9. Y la etiqueta no se explica sola: en `id1-i3` a `id1-i5` el README describe I2; lo de I5 está sólo en la rama.
**Quién lo llena.** El grupo que se va; lo revisa el tutor del organismo y el que llega lo firma de recibido después de levantar el sistema.
**Qué lleva.** La plantilla en la guía 3, junto a los hitos, y un ejemplo lleno sobre `id1-i5`, con ese defecto declarado.

## 3. La prueba de la herencia
**Qué es.** Una prueba de concepto, «continuar sin los autores»: alguien que no construyó el sistema parte de `id1-i5` en una computadora limpia, con el traspaso como única ayuda; lo levanta, corre las pruebas y agrega una pieza de I6 sin romper lo anterior.
**Por qué.** ID-3 ya construyó I6 sobre `id1-i5` (HC-10 a HC-14), pero lo hicieron sus autores; sirve de referencia para comparar. Si la corre quien escribió el código, pasa siempre: por eso la hace otro, y cada pregunta que el traspaso no responde cuenta como falla.
**Qué lleva.** El ejemplo de traspaso primero; después, la prueba y su informe.

## 4. La presentación
**Qué es.** Una Presentación 002: repite las cinco primeras partes de la 001 y cambia las dos últimas: «El proyecto que tienen que construir» pasa a «Lo que reciben», con el sistema levantado en vivo desde la etiqueta; «Jira desde cero», a «El tablero que heredan».
**Por qué.** La 001 habla a «ustedes tres», arranca en el sprint 1 y crea Jira desde cero. A este grupo le basta una frase: lo que construyan lo continúa otro.
**Qué lleva.** Un guion y pocas láminas.

## 5. El temario
| Id propuesto | Qué | Marca PPS |
|---|---|---|
| U-N7.8 | El traspaso: entregar y recibir un sistema (guía 3) | esencial |
| T-N7.8.1 | Qué lleva el informe de traspaso y cómo se llena | esencial |
| T-N7.8.2 | Recibir: levantar desde la etiqueta y verificar antes de cambiar | complementario |
| T-N7.8.3 | Lo pendiente del caso como lista de trabajo heredada | complementario |
| T-N1.7.4 | Leer un ADR heredado y aceptarlo o reemplazarlo (guía 1) | complementario |

La plantilla comentada del ADR ya está en la guía 1 (anexo que cita T-N1.7.2); falta publicar `Plantilla-ADR.md`, que hoy existe sólo en EJ-N12.24 (guía 6). **Horas:** las 6 de la tarea 9 son para documentación, estudio y traspaso juntos, y RL-4 ya pone ahí otras tres piezas (la guía de instalación, la guía de usuario por nivel y el manual técnico); que U-N7.8 entre no está medido. Recibir excede esta pasantía y queda como consulta (complementario); en RL-7 es el recorrido.

## 6. Lo que decidís vos
| Decisión | Opciones | Recomendada |
|---|---|---|
| Ruta del grupo que hereda | RL-7 nueva · variante de RL-4 | RL-7 nueva |
| Alcance en 60 h | Una pieza del incremento siguiente · el incremento entero | Una pieza, medida con el primer grupo |
| Dónde vive el traspaso | `TRASPASO.md` en la etiqueta · documento aparte · Jira | `TRASPASO.md` en la etiqueta |
| Quién lo llena y lo aprueba | Saliente, revisa el tutor, firma el entrante · otra | Esa |
| El defecto de HC-9 en I5 | Arreglarlo antes · declararlo en el ejemplo | Declararlo y arreglarlo después |
| Prueba de la herencia | Con alguien ajeno al código · sin prueba | Con alguien ajeno |
| Presentación | 002 aparte · bloque en la 001 | 002 aparte, y una frase en la 001 |
| Marcas del temario | Entregar esencial y recibir complementario · todo complementario | Entregar esencial, recibir complementario |
