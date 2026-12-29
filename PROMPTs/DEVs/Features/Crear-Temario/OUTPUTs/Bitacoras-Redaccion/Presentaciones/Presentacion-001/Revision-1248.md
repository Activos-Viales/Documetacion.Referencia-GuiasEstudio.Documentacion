# Revisión 1248 (revisor, carta 033 §2.3)

9/12. Contrasté el guion y las láminas con los tres resúmenes. `verificar.py` da ok, con 4 celdas pendientes. Miré las láminas 02, 05, 06, 17, 29, 30, 31 y 32.

**Veredicto previo: OBSERVADA.** Después del aplicador, vuelvo a mirar R1 y R2.

## A corregir
- **R1. Ninguna de las 16 láminas que cita el guion existe.** Hay que pasarlas a los nombres reales con la tabla de `Laminas.notas.md` y el orden del `LEEME.md`.
  - Faltan la 01, la 03 y la 04 en el bloque 1, y la 08, con una frase sobre cómo leer una pizarra.
  - Se quitan `LC-00-red` y `LC-00-metodo`, y la frase «los dos descensos lado a lado»: en el bloque 4 van la 26 y la 27, y después la 28 y la 29.
  - El bloque 5 pasa a la 30 y la 19, sin condicional.
  - La pausa tiene que decir lo mismo que el `LEEME.md`.
- **R2. `Generadores/verificar.py` nombra la infraestructura propia** en un repo público (200 sin credenciales; todavía sin commit). `PROHIBIDOS` lista hosts, Mi-Claudia, BOT, `workspace-dev`, `/vm_ext`, HDCM, Notions, PushDispatch, INFRA y el repo de notas, y eso va contra la regla 5 de la carta 019. La lista y `JERGA` pasan a un archivo en `PP/` y entran por `--prohibidos <archivo>`; si falta, el verificador avisa.

## Menores
- En el bloque 7, el texto para decir lleva nombres de archivo. Va «el plan tradicional», «el instructivo» y lo demás; los archivos quedan en «qué mostrar».
- En el bloque 5, «un motor, un servidor Ollama local y una sola puerta» suena a tres piezas, pero el motor es Ollama. Queda así: «un motor, Ollama, en su red interna, y una sola puerta que sólo atiende a la propia máquina».
- En Jira, paso 2: el espacio de empresa es una recomendación de la investigación (§5) y se dice como tal.
- La 29 corta abajo los recuadros de «Antes:». Se corrige bajando la zona unos 20 px.
- La 30 queda pegada a los bordes, con «OpenStreetMap» en x≈1915. Se acepta porque el %EH es 2,01.
- La 31 tiene «A: Red, mapa…» junto a «sin mapa». Es la palabra del plan, y el guion lo salva.

## Bien
- La agenda suma 120 minutos; los subtiempos de los bloques 3 y 7 también cierran.
- Coinciden con los resúmenes el alcance, las porciones, los encuentros (16, 32, 51 y 60 h), la definición de terminado, la evaluación, el estado de las piezas, la ruta y lo invariante.
- Jira: los pasos 1 a 7 tienen fuente. Las columnas y los sprints no se afirman más allá de lo verificado.
- Ni el guion, ni el `LEEME.md`, ni `fuentes/`, ni las láminas nombran la infraestructura propia. El pie de LC-00 en la 02 es una vista sin cambios y se acepta.
- Fuera de lo anotado, se puede decir en voz alta.

## Segunda vuelta
- R1: las 32 citas existen, a 1920 × 1080; pausa como el `LEEME.md`.
- R2: `verificar.py` sin términos; con `--prohibidos`, ok (22 archivos); sin él, avisa. Guion: 0.
- Menores y 29: aplicados.
- Queda: la tabla vieja de `Guion.notas.md`.

**Veredicto: CONFORME.**
