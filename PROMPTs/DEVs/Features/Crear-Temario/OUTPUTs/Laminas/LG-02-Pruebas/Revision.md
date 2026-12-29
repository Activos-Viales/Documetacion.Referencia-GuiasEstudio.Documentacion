# LG-02 2.0 · pizarra · revisión (carta 018 §3, revisor)

Fecha: 2026-12-08. Se revisó `LG-02.def.json`, `LG-02-pantalla.png` (2400 × 7948) entera y en seis recortes (`recortes/rev20-tramo0.png` a `rev20-tramo5.png`), contra el trazado §1 a §6, `ART` 2.1.1 §5.2.1 (L902-L972), el Plan de Trabajo (`FPT:L1555-L1567`, L1607-L1619, L1663-L1670) y el mapa-simple. La revisión de la 1.1 está en `version-1.1/Revision.md`.

**Verificador:** `verificar_lg02.py`, verde en los 11 controles (8 unidades y 24 temas de la §2; 87 cajas, 475 renglones, 51 trazos; 12 términos privados pasados por `LG02_PRIVADOS`). Un grep aparte de hosts, MyAI, PushDispatch, Knowledge, IP y rutas sobre la definición y el SVG no encontró nada.

**Lo que cumple:** arco arriba y cartel de T-N5.1.1; ocho pasos en el orden de la §2 con pregunta, artefacto monoespaciado, ejemplo y remisiones; las 24 líneas «qué es · qué no es» coinciden con `ART`; cinco ramas; estratos de la guía 1 (P3); ciclo con «se realimenta» y vuelta del pipeline al paso 2; rótulo literal; texto legible al 100 %.

## Hallazgos

1. **La flecha central pone la aceptación antes del plan (paso 6 → paso 7).** El informe de aceptación «suma el de usabilidad (paso 7)», pero la flecha lo hace preceder al plan y al registro de defectos. Un novato lee que se acepta antes de planificar y de probar la usabilidad. El trazado §6 lo llevaba al final por eso. Propuesta: dejar el informe en el paso 6 sin flecha de salida hacia el plan (flecha del registro de defectos al informe, con «se cierra al final»), o una nota «se escribe al cerrar el compromiso, después del paso 7».

2. **La regla del tramo incompleto se clasifica sólo como unitaria en Domain (pasos 1, 2 y 6), y su marca dice que sale del alta desde QGIS.** Según el Plan (`FPT:L1663-L1670`), el alta desde QGIS deja el tramo incompleto «de forma automática —y ninguna cuenta cambia ese estado a mano—»: en esa vía la aplicación no corre, así que la regla también vive en la base. La pizarra enseña lo contrario de T-N5.1.4. Además, el rótulo del paso 1 dice EJ-N5.1 y el texto es de EJ-N5.7. Propuesta: una línea en el ejemplo del paso 1: «si el alta entra por QGIS, la misma regla se prueba en la base (paso 4, T-N5.4.2 «QGIS»)», y quitar EJ-N5.1 del rótulo, o usar una afirmación de EJ-N5.1.

3. **La regla queda en Domain, pero la matriz de terminado dice «2 regla en aplicación, con unitarias».** Es el texto del Plan (punto 2), pero sin glosa choca con los estratos del paso 1 (Domain: unitaria pura; Application: con dobles). Propuesta: una nota chica en la caja: «aplicación, en el Plan: fuera de la pantalla y de la base (Domain y Application)», o marcarlo como pregunta abierta si `ART` no lo resuelve.

4. **Faltan las glosas que el trazado §2 (V-NOV) pide.** No se explican: «DAL» (nota del paso 1), «compromiso» (T-N5.6.4: el alcance de 60 h, el primer incremento), «del Plan» (T-N5.4.2 y la tabla: el Plan de Trabajo de la PPS), «spec» y «SDD» (paso 8 y rama C), «tarea 8», «C2», «TC-» y «RF-», y PostGIS, que el trazado quiere explicado en una línea. Propuesta: glosa de media línea en el lugar o un recuadro «Palabras» al pie.

5. **El ejemplo del paso 4 muestra sólo lo complementario.** La unidad es «esencial con la cuenta de la app» (fecha, autor, suplantación, EJ-N5.8), y el ejemplo es la provincia, las bajas y QGIS (EJ-N5.13, complementario). Además va entre comillas latinas sin ser literal (N9 §6 dice «fuera de la provincia, capa sin bajas, la aplicación no pisa a QGIS»). Propuesta: un ejemplo de EJ-N5.8 («Escribo con la cuenta de la app → queda fecha y autor; si intento escribir como otro, la base lo rechaza», ILUSTRATIVO) y el de EJ-N5.13 marcado complementario, con la cita literal o sin comillas.

6. **A la plantilla del caso le falta «poscondiciones».** El trazado §5 enumera los campos de `TCS` §4.1 y §7: aparecen todos, más capa, cuenta y vista en rojo, salvo poscondiciones. Propuesta: «- pasos · resultado esperado · poscondiciones».

7. **«Malo frente a bueno» del paso 5 se lee de corrido.** MB5 tiene dos ítems por columna y el generador los apila sin viñeta ni separación: «reintentar hasta que pase probar una regla del dominio por la pantalla». Propuesta: viñeta o «·» por ítem cuando la lista tiene más de uno (en el generador, no a mano).

8. **Remisiones que faltan.** La guía 6 toma U-N5.2 y U-N5.3 (U-N12.6, trazado §4) y no tiene etiqueta; la guía 5 pide U-N5.2 y U-N5.3 en U-N8.3. Propuesta: «→ guía 6, U-N12.6» y «→ guía 5, U-N8.3» en los pasos 2 o 3. Sólo etiquetas.

9. **`LEEME.md`, anclas mal atribuidas.** Cita «anexos (`PA`)» con L1555-L1567, L1607-L1619 y L1663-L1670, que son líneas de `FPT` (`PA` tiene la definición de terminado en L239). Propuesta: corregir a `FPT` o a `PA:L239` y `PA:L265`.

## ¿Un novato entiende la guía entera de arriba abajo?

En lo grueso, sí: el arco, las ocho preguntas y la columna de artefactos cuentan de una prueba a las suites en verde, y las ramas (niveles, dobles, base, pantalla, B o C) ordenan los temas. Lo que hoy lo confunde son los hallazgos 1 (el orden aceptación–plan), 2 y 3 (dónde vive la regla del tramo) y las palabras sin glosa del 4. Con esos cuatro aplicados, la pizarra se sostiene sola.
