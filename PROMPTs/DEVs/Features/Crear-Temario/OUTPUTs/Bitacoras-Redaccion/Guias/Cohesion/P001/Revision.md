# Revisión P001 (0.4.1)

2026-12-20 15:33. Rama `construccion/2.5`, HEAD `04ec1d8` (= origin/main), 8 archivos M, sin nuevos.

## Cambios: ciertos
Los 9 del Cotejo se comprueban: CL `#cl-0-2-0` (T-N2.7.6, 2.8.4, 2.8.5; T-N12.4.4, 12.4.5) y `#cl-0-4-0` (U-N13.8; audio, video y GPS A CONSTRUIR, guía 7 L2999-3000); anclas de la guía 8 `t-n14-5-1` L3550, `t-n14-2-2` L824, `u-n14-6` L4200; README L21: capítulo = U, así que 37 sigue. Agenda, bloques y minutos iguales. 01, 09, 19 y 21 vistas: coinciden con su zona de LG-01/06/07; portada sin versión.

## Hallazgos
1. **P1** Plan-Ejecucion-SDD.md:251 y Plan-Ejecucion-Tradicional.md:193: «Cómo se integran dos specs que tocan el mismo código está A CONSTRUIR», y la L174 del SDD ya remite a la guía 8. Se contradicen. Corrección: «… lo trae la guía 8 (T-N14.5.1); Spec Kit no». Fuente: guía 8 L3550-3562.
2. **P1** README.md:78: «La versión vigente es la 0.4.0 (cl-0-4-0)». Con la 0.4.1 queda vieja (lo anota el Cotejo §3). Corrección: «0.4.1 (cl-0-4-1): sólo la Presentación 001; las guías siguen en 0.4.0». Fuente: CHANGELOG L5-10.
3. **P2** CHANGELOG.md:10: «La guía 1 suma…; la guía 6, dos modelos…» parece un cambio de las guías en la 0.4.1, y la misma entrada dice que no cambian. Corrección: «El guion nombra lo que la 0.2.0 sumó a la guía 1 (…) y a la guía 6 (…)», con enlace a `#cl-0-2-0`.
4. **P2** Plan-Ejecucion-SDD.md:174: «Spec Kit no lo resuelve» es tajante, y dos frases después dice «en las fuentes leídas… no encontramos nada». Corrección: «En las fuentes leídas de Spec Kit no está; lo trae la guía 8…».
5. **P2** Guion.md:138: «dos modelos y un almacén» no se entiende en voz alta. Corrección: «un modelo que redacta, otro que da los vectores, y un almacén para guardarlos». Fuente: T-N12.4.4, «Qué se aprende».
6. **P2** Guion.md:149: «la API de la guía 1 lo recibe» dicho como hecho, pero el paso desde el teléfono queda SIN VERIFICAR (CL `#cl-0-4-0`). Corrección: sumar «probado en el navegador; desde el teléfono, todavía sin verificar».
7. **P1, abierto, fuera de alcance** Lámina 04 (LC-00): «200 ejemplos; 117 con su salida», de antes de EJ-N2.19, EJ-N12.27, EJ-N13.12 y 13.13. Hay 107 carpetas `Ejemplos/*/EJ-*`; la cuenta queda SIN VERIFICAR. Es pizarra de guía: va para la próxima versión de LC-00 (Cotejo §1).
8. **P3** Guion.md:83 es largo para una sola frase; se puede partir en «SQL propio» / «esquema y línea base».

Lo público: el cambio no trae nombres, hosts, fechas de reunión ni palabras de bitácora; la entrada 0.4.1 no se pasa de lo cambiado (fuera del n.º 3). Sin P0.
