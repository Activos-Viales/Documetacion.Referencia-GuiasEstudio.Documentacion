# Revisión · LG-ENT 2.0 (pizarra)

Revisor de la carta 018 §3 · 2026-12-08. La revisión de la 1.1 está en `version-1.1/Revision.md`.

## Qué se hizo

- `verificar_lgent.py` con 11 términos privados: **verde en los nueve controles**; cobertura de 27 ids (U-N6.1 a U-N6.6, 20 temas y H-2).
- Se miró la imagen entera y siete recortes (`recortes-revision/r01` a `r07`), contra el mapa-simple, `Trazado` §1 a §6, `ART` §5.8.1 y `N5X/README.md` L11 a L16.
- Lo privado: nada a la vista ni en la definición.

## ¿La entiende un novato de arriba abajo?

**Sí, en lo grueso.** El arco, la pregunta que abre, los seis pasos con su artefacto encadenado y la llegada E4 cuentan la guía entera, y el molde del mapa-simple está completo: pasos, preguntas, cajas monoespaciadas, ejemplos, notas, malo y bueno, ramas y la vuelta. **Se pierde** en los códigos sin explicar (H4), en «seis capas» sin nombrarlas (H5) y en la nota del SDK, que se contradice (H1).

## Hallazgos

| # | Gravedad | Dónde | Hallazgo | Propuesta |
| --- | --- | --- | --- | --- |
| H1 | alta | Paso 3, nota «Mismo SDK no es misma imagen» | La prueba que cita va en contra del título. EJ-N6.17 (E5-6) muestra dos imágenes «de .NET 10» con **SDK distintos**: eso prueba que una imagen no fija el SDK, y por eso hace falta `global.json`. La que prueba «mismo SDK, otra imagen» es EJ-N6.16 (E5-2): «mismo SDK, distinto OpenSSL, Perl, expat, tzdata» (`N5X/README.md:L12`, L16). | Cambiar a: «La etiqueta `sdk:8.0.425` trae hoy el mismo SDK con otro OpenSSL y otro tzdata (EJ-N6.16).» EJ-N6.17 puede ir en T-N6.3.2 como la prueba de `global.json` (`L16`: «un `global.json` en el repo rechaza la imagen de desarrollo desalineada»). |
| H2 | media | T-N6.4.2 | La línea dice «por variables de entorno, no escrita en un archivo», pero el bueno es «Variables desde .env», que también es un archivo. El novato lee una contradicción. `ART:L1328` sólo da el contraejemplo: la clave en claro en `compose.yaml`. | «…por variables de entorno, no escrita en un archivo versionado.» |
| H3 | media | Paso 3, ejemplo EJ-N6.7 («existente») | El ejemplo dice que con `.gitattributes (eol=lf)` «el mismo clon queda limpio». La fuente pide dos cosas: `.gitattributes` **y** `git update-index --chmod=+x` (`N5X/README.md:L13`). El `bash\r` lo arregla lo primero; el `Permission denied`, lo segundo. Si el ejemplo dice «existente», no puede decir más que su fuente. | «…Con `.gitattributes` (`eol=lf`) y el bit de ejecución en el repo, el mismo clon queda limpio.» |
| H4 | media | Fichas, T-N6.2.4, pie | Hay códigos que el novato no puede descifrar y que la leyenda no explica: «Windows: L-3», «C1» y «C3», «DoD 4», «T5» y «T6–T7», «I5», «RL-n». El mapa-simple no tiene ninguno. «L-3» es la pregunta abierta del motor en Windows (`ARTIFACTs/Temas/06-…:L175`). | En T-N6.2.4: «En Windows, el motor lo fija el organismo (pregunta abierta L-3).» Sumar a «Cómo se lee» una línea para E, C, DoD, T e I («E = escenario · C = contexto · DoD = definición de terminado · Tn = tarea del plan · In = incremento»), o sacar de las fichas lo que no hace falta. |
| H5 | media | T-N6.3.1 | «Seis capas; bastan las 1 a 4» no dice cuáles son. Es una rama natural, como la de análisis funcional y técnico del mapa-simple, y la columna derecha del paso 3 tiene lugar. | Una rama o una lista: «1 bytes del fuente · 2 toolchain (SDK) · 3 dependencias · 4 SO e imagen base», con fuente `GEN:L288-L300`, que el trazado cita para U-N6.3 (`Trazado:L113`). |
| H6 | baja | Remisiones de entrada y pie | Las «← la piden» van sólo en los pasos 2, 5 y 6 (decisión 7 del `LEEME`, sin motivo). Faltan las del paso 1: guía 1 U-N2.3, la metodología de la guía 3, guía 5 U-N8.3 y guía 7 U-N13.7. Falta la del paso 3: guía 7 U-N13.5. Y en el paso 2 falta guía 1 U-N2.6 (`Trazado` §4, «Lo que otras guías toman»). En el pie, «RL-1 a RL-3» pierde lo propio de RL-2 y RL-3 (`Trazado:L54-L55`). | Sumar las entrantes del paso 1 y del paso 3, y U-N2.6 en el paso 2. En el pie: «RL-2 y RL-3: igual que RL-1; la guía 6 pide el paso 2 antes de U-N12.3.» |
| H7 | baja | T-N6.1.2 | «Rama de 8 h o menos (7 días como tope)»: el novato lee 8 horas de reloj. La regla es de 8 h de trabajo y 7 días corridos (`ARTIFACTs/Temas/06-…:L139`). | «Rama de 8 h de trabajo o menos, y 7 días corridos como tope.» |
| H8 | baja | Rótulo y `LEEME` | El rótulo y el `LEEME` dicen «temario 2.1»; `ART` está en la 2.1.1, del 2026-12-08. El `LEEME` habla de los recortes `c01` a `c04`, y la carpeta tiene también `c05`. | Confirmar que §5.8.1 no cambió y poner «2.1.1»; corregir la lista de recortes. |

## Lo que se comprobó y está bien

- Los 27 ids de la §2 del trazado están dibujados, en su orden y en sus tres partes.
- Las líneas «qué es · qué no es» son fieles a `ART:L1315-L1334`.
- Los malos y los buenos tienen fuente.
- Versiones: Docker Engine 29.10.1 y Compose v5.8.1 van con «las confirma el piloto», y PostGIS 18-3.7 como candidata SIN VERIFICAR, como en `Trazado` §3.
- Lo que dicen E1, E2 y E4 coincide con `ART:L163-L166`.
- EJ-N6.5 y EJ-N6.16 son fieles a `N5X/README.md:L12`, L14.
- El rótulo es el de la carta.
- El paso 6 va punteado y la vuelta «se realimenta» no cruza texto.
- Todo se lee al 100 %: no se vio texto fuera de su caja en los recortes.
