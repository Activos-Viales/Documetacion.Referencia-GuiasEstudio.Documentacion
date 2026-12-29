# Restos · armado · 2026-12-12 17:50 · HECHO

**Al empezar (17:50:16):** HEAD `5b1cb19`, status vacío. Notas lc00 y lam: HECHO las dos, sin nada que restaurar.

| Script | rc | Resumen |
|---|---|---|
| armar.py | 0 | 27 documentos · 12 copias · 0 sin destino · 0 ambiguas · 0 ids repetidos; 159 revisiones, 6 por D10. Ningún Guias/*.md cambia sólo en renglones de revisión |
| laminas_rg.py | 0 | 12 «generador reproduce el SVG»; 0 BLOQUEO; laminas.json 17:51:00; en las 12, reproduce true, quedan [] y v1 gen [] |
| temario.py | 0 | 171706 caracteres · ids sin destino 6 · V1 0 · restos 0 · reescrituras 6; 00-Temario sin diff |
| prueba_identidad.py | 0 | 26 documentos · 0 distintos · 0 «etapa 6» · 0 comentarios · 8 Blazor |
| comprobar.py | 1 | V1 7 en 3 archivos (D11) · V2 3 en Guion.md (D13) · 0 rotos · 0 repetidas: lo mismo que antes |
| armar.sh / --comprobar | 0 / 0 | 287874, 106984, 94216; rótulos 42/9/9; 0 rotos, anclas, hosts, comentarios; orden igual; .md idénticos (md5) |

**Cambian en RG/ (27, todos M):** `01-Marco-De-Referencia/Marco-De-Referencia.md`, `02-Mapa-Conceptual/README.md`, `02-Mapa-Conceptual/LC-00` (def.json, svg, png, pantalla.png), `Guias/02-Pruebas/Pruebas.md` (frontmatter, EJ-N8.9), y def.json, svg, png y pantalla.png de LG-01, LG-02, LG-05E, LG-07 y LG-08. tools/laminas/ no cambia.

**Comprobado:** los SVG y PNG de las seis láminas en RG/ son iguales a los de LAM (cmp). El diff no tiene términos de bitácora. Miré los PNG: LC-00 2.2.1 (G6 con N6, obrador en dos renglones) y LG-08 1.1 (caso ILUSTRATIVO): se leen bien.

## Para la presidencia
- Las definiciones de RG/ llevan las claves nuevas para el verificador: `insignias_documentadas` en LC-00, con `fuente` «…Desarrollo-Tradicional.md:L12/L94», y `excepciones_a_construir` en LG-02 y LG-07, con su motivo. laminas_rg.py no las poda: poda «fuentes» y no «fuente». No dibujan nada. Falta decidir si van a RG/.
- Siguen pendientes los puntos de las notas lc00 y lam.
