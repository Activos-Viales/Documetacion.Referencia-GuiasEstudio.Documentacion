# Retrabajo de la guía 8 · registrador de fuentes (fase 1390, 10/12/2026)

Sin cómputo. Sólo sumé bloques al final de `IS/Fuentes.md` e `IS/Busquedas.md` (`diff`: 0 líneas quitadas). Los capítulos no daban clave: tomé el número libre del bloque de cada uno.

| Clave | Capítulo | Fuente o búsqueda | Leída |
| --- | --- | --- | --- |
| GE-F103 | U-N14.1 y U-N14.6 | `templates/spec-template.md` | Entera |
| GE-L103 | U-N14.1 | `git grep priorit`: 32 líneas | Todas |
| GE-F37 | U-N14.3 | Blog de Microsoft, 26/10/2018 | Entera |
| GE-F38 | U-N14.3 | `overview.md`, `workflow.yml` y `types.md` | Enteros |
| GE-L35 | U-N14.3 | Ocho términos en `docs/`: 109 líneas | Todas |
| GE-F45 | U-N14.4 | «Leadership and Governance» | Entera |
| GE-F46 | U-N14.4 | `docs/integrations/cli.md` | Entera |
| GE-L44 | U-N14.4 | GE-L04 repetida: 1, 0, 0, 2, 0 y 11 | Sí |
| GE-F55 | U-N14.5 | «Autolinked references and URLs» | Entera |
| GE-F56 | U-N14.5 | «REST API endpoints for issues» | Parcial: sin los ejemplos JSON |
| GE-F73 | U-N14.6 | «Upgrading your account's plan» | Entera |
| GE-F74 | U-N14.6 | «Requesting a pull request review» | Entera |
| GE-F705 | U-N14.7 | zenodo.24963569 (Lacson), PDF | Entera |
| GE-F706 | U-N14.7 | arXiv 2611.21501, PDF | Entera |
| GE-F707 | U-N14.7 | zenodo.24148876, v2.0 | Sólo la ficha |
| GE-B703, GE-B704 | U-N14.7 | OpenAlex: 6 y 20 resultados | Los 26 títulos |

**Sin abrir o sin repetir (para la cohesión).**
- GE-F707: no bajé el `.zip` de 66 MB. El «experimento con control y sin personas» de T-N14.7.2 se apoya en la ficha. El capítulo ya dice «sólo el resumen del paquete».
- GE-B703 y GE-B704: hoy OpenAlex respondió HTTP 429. Las registré con las respuestas que guardó la revisión el 9/12, y los recuentos coinciden. Lo que pedía (una clave) no lo seguí.
- «Types of GitHub accounts» sigue sin abrir: «organización» en U-N14.6 (L785) se apoya en GE-F67 y GE-F73.

**Cambios a filas que ya existen: no los hice, porque el encargo los excluye.** GE-F36 pasa a «Entera»: la releí, y lo dejé anotado como relectura, sin tocar la fila. GE-F42, GE-F43 y GE-F44 pasan a «entera», con `fix`, `test` y `agentic-bugfix.md`; no los releí. A I4-G04 le falta la línea 46, a I4-G24 la 169 y a I4-G09 las líneas 74, 78, 86 y 92 a 97. Las URL finales de I4-G14, I4-G25 e I4-G06 quedan en un párrafo aparte (las comprobé con `curl -sIL`: 200). Las cuatro consultas de la revisión de U-N14.2 no entran: el capítulo no las cita.
