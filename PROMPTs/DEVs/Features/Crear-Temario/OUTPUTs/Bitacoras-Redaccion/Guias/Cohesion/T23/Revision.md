# T23 · revision · 2026-12-20 17:36
RG: rama construccion/2.6, HEAD 565c482; status: 12 ` M` (temario, mapa 3, glosario, CHANGELOG, guía 5, guion, recorte 29, LEEME, recortes.def, README) y `??` Guias/Complemento-CDD/. No toqué nada.

## Hallazgos
1. **P0** Guias/05-Desarrollo-Con-SDD/LG-05.def.json:199, LG-05.svg:184 y LG-05-pantalla.png (título, visto): dicen «SDD continuo». Complemento-CDD.md:69 y CHANGELOG.md:10 afirman «Variante: SDD ágil» en la LG-05: falso hasta regenerar. Corrige: laminas_rg.py desde la fuente LG-05 2.2 y repetir el git grep (hoy da CHANGELOG y esos dos archivos).
2. **P1** Complemento-CDD.md:182: la remisión nueva a T-N8.4.2 respalda «se crea otra carpeta… hay que leer las dos», y T-N8.4.2 dice que nueva o revisada lo decide la convención (T-N8.1.2) y EJ-N8.9 revisó la existente. Corrige: quitar esa remisión (o llevarla a T-N8.1.2/T-N14.4.3) y pasar la discrepancia al autor; su texto no se toca.
3. **P2** Complemento-CDD.md:23: el H1 suma «, en contraste con SDD (Spec Kit)» (el autor tenía sólo «…corpus de requisitos»). Si la convención es H1 = title, anotarlo; si no, volver al H1 del autor.
4. **P2** Complemento-CDD.md:248: el pie «Fuentes.» es texto nuevo. Vale si es convención del material; si no, se quita.
5. **P2** Rutas-De-Lectura.md:20-46: dice «tres complementos» y la tabla trae dos; la de ids no tiene U-N15. Corrige en la pieza fuente: fila «Complemento · CDD» y fila U-N15.
6. **P2** Desarrollo-Con-SDD.md:5 sigue `version: 0.1.0` aunque cambió el texto; README.md:80 dice que la 0.5.0 «la lleva el complemento». Corrige: guía 5 a PUBLICADOS 0.5.0 o decirlo en README.
7. **P2** Glosario, «SDD ágil» → T-N15.1.2; la que presenta la variante en el núcleo es T-N8.0.6. Propuesta: remitir a T-N8.0.6 (o a las dos).
8. **P3** Guion.md: la línea nueva del traspaso (tarea 9 del Plan) cae fuera del encargo CDD/nombre; confirmar qué decisión la cubre.

## Comprobado sin hallazgo
- Fidelidad (diff por palabras contra la entrada): fuera de 1-4, sólo frontmatter, ids, anclas, `####`, remisiones, «SDD ágil», «el dueño de producto del caso» y la línea del porqué. «fase previa» y «1203» son del autor.
- 12 anclas nuevas = 3 U + 9 T en el temario, cada una con «opcional». Las 10 remisiones restantes van a la sección dueña (vistas en guías 5 y 8).
- Opcional: RL-2 paso 4 y RL-4 §6.7 «fuera de la ruta»; el guion dice «opcional». RL-7: 20 anclas existen, manda la apertura (U-N2.2, U-N1.10), salta la PPS, cada paso con su pregunta.
- Consulta suelta: definición (T-N15.2.1, glosario), ejemplo (T-N15.3.1), aplicado (ejemplo vial), CON-13/14.
- Público: sin «PO», bitácora ni nombres en lo cambiado. Recorte 29 dice «Variante: SDD ágil» (visto).
- Temario 101 U / 356 T (contado) = CHANGELOG; versión 0.5.0 en README, CHANGELOG y complemento.
