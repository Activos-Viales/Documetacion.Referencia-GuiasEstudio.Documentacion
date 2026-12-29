Método: aplicador del capítulo (carta 019 §2.5; despacho 1221, unidad 1)
Fecha-hora: 2026-12-09 · Quién: aplicación de U-N5.8 (fase 1221)

# U-N5.8 · Aplicación

Cotejé cada hallazgo con su fuente antes de aplicarlo. Aplico los 12 y no rechazo ninguno. Ninguno pide una corrida.

| H | Qué hice |
| --- | --- |
| H-1 P1 | En la fila E4 dice ahora que EJ-N5.13 lleva `Base` pero pide otra base y dos variables más (lo comprobé en su `README.md` y en `BaseDeLaPrueba.cs`:19-21 y 31-34), que no entra con sólo sumar su proyecto y que necesita un paso propio o una base de los Bloques. En la parte 6 sumé el antipatrón «Una categoría para dos bases distintas». En `EJ-N5.8/db/` no aparece «provincia» (grep). |
| H-2 P2 | En el paso 3, cada verde tiene su motivo: `…no_tiene_ruta` es un falso verde real (`U-N5.2`:L243), y `…con_codigo…` mira el otro lado de la regla (`TramoIncompletoTests.cs`:29). Sumé una primera pregunta guía con ese caso real y dejé la del ILUSTRATIVO. También corregí la fila «Lo demás de la suite» del anexo. |
| H-3 P2 | En la parte 2 y en C1 de la parte 3 seguí a `U-N5.2`:L69: en B la prueba se escribe con el código y el rojo se provoca; en C se escribe antes y nace en rojo (U-N8.3), y la generada nace en verde. |
| H-4 P2 | La cita literal es ahora «viéndola en rojo una vez» (`U-N5.2`:L48). |
| H-5 P2 | En L16 la protección pasa a T-N6.6.1 y `paths` a T-N6.6.2. Lo comprobé en `U-N6.6`:L72-L76 y L359. |
| H-6 P2 | En L403 y en el anexo dice ahora que las siete respuestas van en la única celda «Vista en rojo», que no tiene campo de origen (`Plantilla-Caso-De-Prueba.md`:L58). |
| H-7 P3 | Extendí la evidencia a `.github/workflows/` en `1f02f40`: hay seis workflows; `uses: ./.github/workflows/e2e.yml` está en `ci.yml`:104 y `--list-tests` en L97; el grep da sólo `e2e.yml`:297. |
| H-8 P3 | Cambié «En una rama» por «en el árbol de trabajo, sin commit». Puse «…» donde se quitaron renglones del rojo. La vuelta al verde remite ahora a la corrida 1 y aclara que no hubo una corrida aparte. |
| H-9 P3 | Agregué `<!-- etapa 6: PA:L352 -->` al perfil A. |
| H-10 P3 | El enlace va al commit `7ab575f` (de `ls-remote HEAD`, 9/12), L54. Bajé el archivo de ese commit: `VSTestTestCaseFilter="$(VSTestTestCaseFilter)"` está en L54 y L91. |
| H-11 P3 | Agregué una glosa de MSBuild en los términos de apoyo de la parte 2. |
| H-12 P3 | «De qué va» quedó en 3 frases. La glosa de «spec» y la remisión a U-N8.4 van en una línea aparte, «La spec, en una línea». |

**Caracteres finales (`wc -m`).** Apertura 6.855; T-N5.8.1 25.021; T-N5.8.2 14.259; total 46.135. Las dos secciones quedan dentro de 11.000–26.000.

**Para la presidencia.**
1. H-8, la parte de `RG/`: `README.md` y `SALIDA.md` §2 de EJ-N5.12 todavía dicen «En una rama». No son de mi rol.
2. H-6: si se suma un campo «Origen» a la plantilla. Es otro archivo, de U-N5.6.
3. H-1: cómo entra EJ-N5.13 a la CI, con un paso propio o con la base de los Bloques. El texto deja las dos opciones abiertas.
