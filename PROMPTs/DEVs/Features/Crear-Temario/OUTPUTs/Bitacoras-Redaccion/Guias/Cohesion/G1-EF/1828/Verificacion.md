# 1828 · verificación · mié 16/12/2026 17:45 · HECHO, 0 rojos

**Al empezar:** rama `construccion/2.2`, HEAD `022dbbd`, status con 12 M: los mismos que lista Armado.md (nada más). Igual al terminar. No toqué el repo ni archivos ajenos. Logs: `scratchpad/verif-logs/`.

**Corridas**
- `correr_todo.py`: rc 0. V1 a V9 VERDE (5146 archivos; V4 12660 enlaces, rotos 0; V6 huecos 0; V8 CHANGELOG 66 enlaces, rotos 0).
- `probar.py <tmp>`: rc 0, **16 de 16** en `PASA`; usó 145 MB; carpeta borrada.
- `verificar_todas.py LG-01-Arquitectura-NET-Clean`: rc 0, VERDE en los trece controles; A CONSTRUIR VERDE (8 marcas, 0 en rojo). Con `--vacia`: rc 1, ROJO (1 falla), como debe.
- `Presentacion-001/.../verificar.py --pizarras … --prohibidos …`: rc 0, «RESULTADO: ok» (22 archivos, 987 textos; celdas pendientes 0). El json estaba en la ruta dada.

**Comprobaciones**
- Guía 1: `t-n2-7-6`, `t-n2-8-4` y `t-n2-8-5`, un `<a id>` cada una en `Arquitectura-NET-Clean-2-Persistencia-EF-Core.md` (L3210, L4842, L5095), en el índice; enlaces resuelven (V4). LG-01 en `Guias/` igual a `OUTPUTs/Laminas` (svg, png); el def difiere sólo en `fuentes`, quitado al instalar; versión 2.2.2. El póster LG-01E no aparece.
- Temario: filas con ids únicos, 98 unidades y 347 temas; guía 1, 127 (N2, 34): lo que pide Diseno §3. Las tres filas nuevas enlazan a su ancla. Las 6 líneas que cambian no tienen siglas de fuente, renglones, D-nn ni términos de bitácora. (`T-N8.0.2` aparece fuera de las filas, ya estaba en HEAD.)
- Ejemplos EJ-N2.15, EJ-N2.17 y EJ-N2.19 (los tres que cambia `022dbbd`): README.md y SALIDA.md, en ese commit.
- CHANGELOG: entrada «Guía 1» en «Sin publicar · temario 2.2», con enlaces (V8), sin términos de bitácora.
- Status: 12 M, todo en lo que armado y cohesión dicen haber tocado; sólo `!!` ignorados (bin/obj).

**Rojos:** ninguno.

**Observaciones (no rojas):**
- V9 tiene la lista CON-4 a CON-10 fija: no controla CON-11 ni CON-12. Las dos filas existen y enlazan a T-N2.8.4 y T-N2.7.6. Haría falta sumarlas a `CANDIDATAS` en V9.
- El LEEME de la LG-01 (fuera del repo) conserva 123 temas en «Cobertura» y «Verificación» (lo dice la nota LG-01).
- Lo que queda pendiente de la 1827: la prueba no da rojo sin `ExcludeFromMigrations`. Va después de la revisión.
