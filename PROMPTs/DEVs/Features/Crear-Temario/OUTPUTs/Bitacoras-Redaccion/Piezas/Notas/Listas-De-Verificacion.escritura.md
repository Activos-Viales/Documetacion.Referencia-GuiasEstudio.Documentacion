# Anexos/Listas-De-Verificacion/ · escritura (fase 1160, unidad 3, escritor C)

**Caracteres** (`wc -m`): `README.md` 1.040; `Guia-2-Pruebas.md` 14.333 (24 listas, 124 casillas); `Guia-5-SDD.md` 10.884 (19 listas, 101 casillas). Sin cómputo.

**Qué guías mandan listas a `Anexos/`** (despacho: `TR-G2` L148, `TR-G5` L211 y el §5 de los demás trazados, leído en los nueve):
- **Guía 2:** «Sus listas de verificación (G1 de cada caso, la del plan de una página) […] van a `Anexos/`» (`TR-G2` §5, L148).
- **Guía 5:** «La guía 5 no tiene anexo; sus listas van a `Anexos/Listas-De-Verificacion/`» (`TR-G5` §5; hoy en la L223, por los ajustes 2.1 y 2.2).
- **Complemento de Mapas:** lo contrario: sus listas van «dentro de la parte 7 de su sección, sin archivo propio» (`TR-C-MAP` §5).
- **Guías 1, 3, 4, 6, 7 y complemento de Entorno:** su §5 no nombra listas en `Anexos/` (`grep -n -i 'lista\|anexo'` sobre el §5 de cada trazado). La guía de SDD en equipo no entra (despacho).

**Método.** No se escribió ninguna casilla: cada lista se copió del capítulo, del bloque «**Lista de verificación**» de la parte 7 de cada tema, con un guion que recorre U-N5.1 a U-N5.8 y U-N8.0 a U-N8.4 (24 y 19 bloques; el `grep` da los mismos 24 de la guía 2, sin contar la fila de tabla de U-N5.6 L400, y los 19 de la guía 5). Cada lista lleva su tema y la remisión por id; los enlaces de las casillas recibieron `<!-- etapa 6 -->`. Los 43 ids de tema pasan `grep '^### <id>'`.

**Decisiones técnicas (se avisan).**
1. **Un archivo por guía,** con una sección por capítulo y una por tema, el título del tema y su id entre paréntesis, y un ancla propia `t-n…-lista` que no choca con la del tema.
2. **Los títulos no llevan `### T-…`:** el tema tiene un solo dueño; aquí va «Título (T-…)».
3. **Se quitó una sigla:** la rúbrica de T-N5.5.4 decía «sobre `E2G`, Anexo C.3»; fuera del capítulo la sigla no se explica (carta 026 §3.9) y no cambia ninguna casilla.
4. **La guía 5 va marcada** `<!-- etapa 6: guía 5 sin aprobar -->` (sin OK de la 1240 a las 20:30; ver la nota del README de `03-…`).
5. **Si una guía cambia su lista, esta copia queda vieja:** el `README.md` lo dice; la cohesión vuelve a copiarlas desde los capítulos finales.

**Barrido.** Fuera de comentarios no hay anclas de bitácora, ids K-, P- ni AJ-, hosts ni fuentes privadas. «Fase» aparece dos veces en la guía 5: son las fases de `tasks.md` de Spec Kit, no de la bitácora.

**V-NOV.** Una casilla sin su tema no se entiende: cada lista abre con «Tema: …, parte 7» y el README pide leer el tema antes. Nada BLOQUEO.
