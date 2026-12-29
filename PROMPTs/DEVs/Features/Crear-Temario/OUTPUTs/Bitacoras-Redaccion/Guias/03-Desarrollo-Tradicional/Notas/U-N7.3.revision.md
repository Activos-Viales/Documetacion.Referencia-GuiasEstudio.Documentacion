# U-N7.3: notas de la mesa de revisión (fase 1151, 2026-12-09)

Voces: revisor de la especialidad (V-AGI, que no escribió), V-EDL y V-NOV. Anclas: `U-N7.3.md:L<n>`.

**Contrastado (2026-12-09, 14:5x).** `SG` y las tres páginas de `AA` bajadas con `curl` (200): las 10 citas están; «epic», «user stor» y «acceptance criteria» dan 0. `EG` y `CE1`, en `82b2fe1`: las 6 citas están. Plan (`FPT`, `PA`, `PC`, `PG`): las 8 anclas dicen lo citado, salvo H5. `verificar.sh` del capítulo es igual al de `SALIDA.md`. Corrido con bash en el host, sin contenedor: la salida es idéntica a la registrada, y las fallas A y B dan lo que dice el texto. Largo (`wc -m`): 3.114 · 12.305 · 11.491 · 19.751 · 11.935, todo dentro de 11.000–26.000.

**G1:** pasa, salvo H1 y H12. **G2:** sin P0. No se nombra ninguna fuente privada (`IDEA` y «SAER» no aparecen). Ninguna salida es predicha, y cada AC tiene su `SALIDA.md`. Fuera de los comentarios no queda ninguna ancla de bitácora. **G4, lectura crítica (no aprueba ni rechaza):** el par historia/tarea discrimina bien en las partes 2, 5 y 6 de T-N7.3.3. Los riesgos están en H1, H2 y H8.

## Hallazgos

**H1 · P1 · L38, L93.** La pregunta de T-N7.3.1 no es la de `ART` (L1001), ni la del paso 4 de la lámina (`TR` §6). Así se rompe la cadena: U-N7.2:L321 anuncia «¿qué grandes capacidades necesita el producto?». Además, la pregunta del texto da la definición y pide el nombre, y se responde sabiendo la palabra. La pista de L93 cita «las dos preguntas identificadoras», que no son esas. *Dirección:* usar la pregunta de `ART` con la misma respuesta, y que la pista remita a las definiciones de capacidad y de período.

**H2 · P1 · L573, L589, L615; L486; plantilla, lista «Al escribirla».** Las listas chocan con el modelo. «Ningún criterio repite un punto del terminado» falla en HC-8 (punto 5), HC-9.1 (punto 4, «levanta desde cero») y HC-9.3 (punto 3, integración contra PostGIS; `PA:L239`). «La acción no nombra tecnología» falla en HC-7 y HC-9. T-N7.3.4 no lo explica. *Dirección:* en el «qué no es» del terminado, un párrafo: cuando un objetivo del Plan pide su propia demostración (objetivos 2 y 5), el caso lo escribe como historia, y la ficha lo dice. Ajustar las dos casillas con su excepción. La plantilla, a la presidencia.

**H3 · P1 · L427-L435, L544-L552; `SALIDA.md`, «Falla provocada B».** Con la copia fuera del repo, como manda el texto (`/tmp`), el paso 8 da «EJ-N5.9: 0 carpeta(s)» y «EJ-N7.7: 0 carpeta(s)»: lo medí hoy. `SALIDA.md` afirma «los otros pasos no cambian» sin pegarlos. *Dirección:* sumar una línea en el capítulo («en una copia fuera del repo, el paso 8 da 0: busca las carpetas junto al documento»). La presidencia corrige `SALIDA.md`.

**H4 · P2 · L365, L425.** La orden marca, pero no juzga (`SALIDA.md` lo dice; el capítulo, no). Medido: con «Como usuario, quiero gestionar tramos, para gestionar tramos.», los pasos 4 y 6 no marcan nada. En las historias propias del lector, además, el paso 2 no tiene contra qué comparar. *Dirección:* decir que un paso limpio no hace buena la historia, y remitir a la revisión del compañero (L564).

**H5 · P2 · L521.** `FPT:L566-L567` («cada cláusula del criterio de cierre quede cubierta (Anexo B)») habla del criterio de cierre del compromiso, no de los rechazos por regla. El ancla no sostiene lo que afirma. *Dirección:* citarlo como «las historias cubren el criterio de cierre del compromiso», y dejar «uno por regla» como criterio de esta guía.

**H6 · P2 · L8, L13.** RL-3 lee las guías 1, 2, 4 y 6, más este capítulo (`ART:L431`), y no lee U-N7.2, que la apertura pide. *Dirección:* una línea para quien entra por RL-3: el Product Goal y los siete objetivos están en el paso 3 de EJ-N7.6.

**H7 · P2 · L8, L67, L127, L50, L164.** V-NOV: «compromiso», «porción», «Bloques», «60 h» y «Encuentro» se usan sin definir ni remitir; los cinco están en `MR` §9. Además, «núcleo» es lenguaje de bitácora. *Dirección:* remitir a `MR` §9 en el primer uso, y pasar «que sigue … su núcleo» a un comentario.

**H8 · P2 · L162, L300.** G4: historia frente a caso de uso. T-N7.3.2 manda «registrar los casos de uso actuales» y T-N7.3.3 dice que una historia no es un caso de uso, pero no dice en qué difieren. La pregunta de `ART` («¿Qué puede hacer un usuario concreto?») también la responde un caso de uso. *Dirección:* una frase: el caso de uso narra la interacción completa, con sus pasos y alternativas; la historia es la necesidad en una línea, con sus criterios.

**H9 · P2 · L286, L435.** No hay versiones de las herramientas (carta 026, l. 6; `SALIDA.md` da GNU bash 5.2.37, Awk 5.2.1, sed 4.9, grep 3.11 y diffutils 3.10). Tampoco se dice qué hace un lector en Windows, el caso probable con C#. *Dirección:* poner las versiones una vez, y para Windows, Git Bash o WSL, SIN VERIFICAR, con remisión al complemento de entorno.

**H10 · P2 · L521, L575.** «HC-1 y HC-4 tienen dos criterios porque tienen dos reglas» es inexacto: cada una tiene un caso feliz y una regla. *Dirección:* corregir la frase; la pista sigue igual.

**H11 · P2 · L164.** «No hay una medida de cuánto se parece una entrevista simulada a una real» afirma una ausencia sin evidencia (carta 019 §6). *Dirección:* acotarla («en las fuentes de esta guía no aparece») o quitarla y dejar «criterio de esta guía».

**H12 · P3 · varios.**
- Parte 3: E1 y E2 van juntas aunque aplican (L68, L179); `PL` §5.2 sólo junta las que no aplican. E4 aplica en las cuatro tablas, pero ninguna cabecera la nombra.
- El mermaid de L54-L61 muestra sólo ÉP-1: faltan ÉP-2 a ÉP-4, de los Bloques. El render queda pendiente para la presidencia.
- L28: «A partir el objetivo» se lee «a partir de»: mejor «dividir».
- L493: falta la fecha de consulta de `CE1`.
- L402: `01-Marco-De-Referencia/` todavía no existe en `RG/`; marcarlo para la etapa 6.
- L538: «con la misma forma» no tiene ancla, o va SIN VERIFICAR.

**Pendiente de corrida (presidencia):** el render del mermaid de T-N7.3.1 y la corrección de `SALIDA.md` de EJ-N7.7 (H3).
