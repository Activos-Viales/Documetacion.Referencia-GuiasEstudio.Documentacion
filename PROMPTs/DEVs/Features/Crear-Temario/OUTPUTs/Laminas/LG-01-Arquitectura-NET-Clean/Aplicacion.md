Método: aplicación de la revisión de la pizarra (carta 018, §3), fase 1187
Fecha-hora: 2026-12-08
Quién: aplicador de LG-01

# Aplicación de la revisión de LG-01 2.0 · pizarra

Se aplicaron los diez hallazgos de `Revision.md`; ninguno se rechazó. Los cambios van en `LG-01.def.json`, salvo los que piden código (H3, H4).

| # | Decisión | Qué se hizo |
| --- | --- | --- |
| H1 | Aplicado | Nombre corto en castellano en las 17 cajas y, por lo mismo, en la del paso 23 («EJ-N2.12 · EJ-N2.I volcado y restauración»). Sale de la carpeta o del contenido del trazado §3. D3 se ajustó |
| H2 | Aplicado | V2 dice «vuelve»: «corte del ciclo U-N2.5 ↔ U-N3.6: con la identidad de N3 se completa la prueba de autor por vía de U-N2.5» (`ART:L471`, `L717`). V1 queda como el único «se realimenta». D5 se rehízo |
| H3 | Aplicado | Las nueve preguntas del trazado §6 van como recuadro «Hilo de la guía · n · pregunta → artefacto» en los pasos 2, 5, 4, 8, 9, 12, 19, 26 y 34. Cada capa del stack dice sus pasos y su número del hilo (por ejemplo, «pasos 14 a 22 y 24 · hilo 6»), sacados del campo «Capa» de cada paso. Es el generador, con el campo `hilo` en el paso y `pasos` en el estrato. Ver D11 |
| H4 | Aplicado | El control 11 da rojo si `LG01_PRIVADOS` está vacía. El LEEME dice de dónde salen los términos, sin escribirlos |
| H5 | Aplicado (se declara) | La impresión, de 3.600 × 36.726 px, sigue en un solo PNG. `magick` no la abre (se comprobó: «Image height exceeds user limit»). Partirla obligaría a salir de la regla 5, así que queda como límite conocido en el LEEME. Es el mismo SVG que la de pantalla, y los detalles se miran en ésta |
| H6 | Aplicado | Las capas se llaman «Panel», «WebAPI», «Infrastructure», «Application» y «Domain», sin el «·» colgado, y el rótulo va debajo |
| H7 | Aplicado | «→ guía 5, T-N8.2.1» en el paso 26, junto a U-N8.1 |
| H8 | Aplicado | Paso 41: «existentes · EJ-N4.17 A CONSTRUIR». El cierre de la parte 3 explica la ficha de hueco y el I5 («el incremento I5, el cierre desde cero», `ART:L1477`). El pie suma ABM, BEM, CLI, LTS, MVVM y SDD |
| H9 | Aplicado | La leyenda suma «vuelve», «recuadro», «ramas» y «Hilo n». También se sumó un renglón a «Cómo leer esta pizarra» |
| H10 | Aplicado | Paso 40, malo: «la accesibilidad declarativa: «indistinguible de no haber escrito nada»», la cita literal de `ART:L885`, sin la frase que no está en `ART` |

Además, el texto de D6 lleva ahora la cita literal y la URL que dio la revisión.

## Verificación y render

- `python3 Generadores/lg01.py`: 2.400 × 24.484 px, 1.495 renglones, 131 cajas y 242 trazos.
- `verificar_lg01.py`, con nueve términos en la variable: **verde en los once controles**, salida 0.
- **Prueba aislada del cambio de H4:**
  - sin la variable, rojo y salida 1, con una sola falla: la de la variable vacía;
  - con un término privado en un ejemplo, rojo y salida 1.
- **Render con la regla 5:** pantalla, 4,4 s; impresión, 8,1 s. No hubo BLOQUEO.
- **Mirados con Read,** en `recortes/apl-*.png`:
  - la cabecera y los estratos;
  - el paso 2 con su hilo;
  - los pasos 22 y 23;
  - el paso 26, con su hilo y sus dos remisiones;
  - el paso 32, con el rótulo de V2;
  - los pasos 40 y 41;
  - el cierre de la parte 3, la leyenda y el pie.

  Nada se sale ni se pisa.

## LEEME

Se actualizaron:
- los archivos y las medidas;
- el molde (filas 2 y 8);
- los estratos;
- cómo se genera y la variable;
- la verificación;
- D3, D5, D6 y D9;
- D11 (el hilo) y D12 (la leyenda), que son nuevas;
- la fila 2.0 del «Control de cambios».
