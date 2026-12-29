# T23 · ajustes · 2026-12-20 17:38
RG al empezar: rama construccion/2.6, HEAD 565c482; status 12 ` M` y `?? Guias/Complemento-CDD/`. Al terminar: 17 (suman LG-05 .def.json, .svg, .png, -pantalla.png). Respaldos: scratchpad t23-respaldo/ajustes/.

1. P0 aplicado. laminas_rg.py (--seco y real, 14 láminas «generador reproduce el SVG»): sólo cambió LG-05; `git grep "SDD continuo"` queda en CHANGELOG.md:10 («ya no SDD continuo», historia) y :77.
2. P1 aplicado. U-N15.3.md:45 (Complemento-CDD.md:182): quitada la remisión a T-N8.4.2; texto del autor intacto. La discrepancia (carpeta nueva vs. convención, T-N8.1.2/T-N14.4.3) sigue para el autor.
3. P2 no aplicado. Complemento-CDD.md:23: el H1 = title, y el title del autor (entrada L4) ya dice «…, en contraste con SDD (Spec Kit)»; convención H1 = title (guías 1 y 4, L4 y L21).
4. P2 no aplicado. Complemento-CDD.md:248: «**Fuentes.**» es convención (Anexo-Mapeos-EF-Core.md:102; guía 7 L259, L534, L710, L923).
5. P2 aplicado. Piezas/02-Mapa-Conceptual/Rutas-De-Lectura.md:34 fila «Complemento | CDD» y :49 fila U-N15.
6. P2 aplicado. armar.py:54 guía 5 en PUBLICADOS ('0.5.0','2026-12-20') → frontmatter version 0.5.0; README.md:80 «la llevan el complemento y la guía 5».
7. P2 aplicado. Piezas/Anexos/Glosario.md:448 «SDD ágil» → T-N8.0.6 (una sola sección dueña, como dice la cabecera L5).
8. P3 queda (Guion, traspaso).

Corridas: armar.py 28 documentos, remisiones sin destino 0, ids repetidos 0; temario.py ids sin destino 0, V1 0, V2 40 (sigla CDD, ya avisado).
