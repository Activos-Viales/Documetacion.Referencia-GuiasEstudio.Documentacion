# Aplicación de la revisión (Revision-Base.md)

Fecha: 2026-12-12 · Copia previa: `Knowledge-Laminas-Poster-Con-Metafora.antes-de-revision.md`. La revisión no trae P0 ni P1: **el PR no se frena.** Se aplicaron los 8 hallazgos y no se rechazó ninguno.

| # | Nivel | Estado y por qué |
| --- | --- | --- |
| 1 | P2 | Aplicado. En §6, la tabla de elementos completa escrita por el jurado pasa a `[obligatorio]`, y se suma un `[obligatorio]` `[enumerable]` por el inventario armado. Como es una 1.0 sin adoptantes, no deja a nadie sin conformidad |
| 2 | P2 | Aplicado. Nuevo `[obligatorio]`: el mínimo se calcula para el formato (pt × ppp / 72), con la cuenta escrita. Comprobado: 11 pt a 300 ppp dan 45,8, o sea 46 px |
| 3 | P3 | Aplicado. El ítem de una figura por tipo alcanza también al veredicto con sus injertos y a la especificación |
| 4 | P3 | Aplicado, por D47. La fila 1.0 de §10 dice 26 recursos (contados en §1.2: 26 filas) y nombra en una frase lo que sumó el ensayo. La versión sigue en 1.0 |
| 5 | P3 | Aplicado. Se comprobó en Aplicacion L33 de LC-00 («H3 y H9 se ampliaron… H6 y H14 se eligió una opción»; H14 «con apartamiento») |
| 6 | P3 | Aplicado. §3.1, ítem 5, remite a `Diseno-Por-Criterios` §2, paso 1 (dependencia ya declarada) y deja lo propio: «una convención es estilo, no garantía de lectura» |
| 7 | P3 | Aplicado. Ahora dice «La revisión lo marcó como P2, no como puntaje». Es H5 de la revisión de LC-00: el jurado le había dado 5 a la cobertura |
| 8 | P3 | Aplicado. Se agregó «sobre los siete criterios de entonces». El veredicto de LC-00 tiene siete filas y suma 30, 27 y 29 |

**Fuentes (Aviso-CDD, aceptado):** en §9, «Fuentes externas» pasa a la tabla «Fuentes» de Rule-Forma-De-Conocimiento (Fuente · Qué funda acá · Estado). Lleva WCAG 2.2 de W3C, criterios 1.4.3 y 1.4.11, con nivel, página *Understanding* y URL. Suma Birman (2017), *Smashing Magazine*, por la convención octilineal citada en §3.1, ítem 5, que antes iba sin fuente. Las tres se abrieron hoy y la cita literal coincide: estado F.

**Controles:** la cabecera quedó igual (la Fecha ya es 2026-12-12) y §6 tiene 29 ítems. El grep de neutralidad sale vacío (rc=1). En una copia de HEAD, con el índice regenerado, `verificar.py --perfil nucleo` da «las once verificaciones pasan», con 0 fallas en [9], [10] y [11]. La copia se borró al terminar. Nada privado. El borrador de Tool-Prompt queda fuera del aporte.
