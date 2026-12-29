# T24 · Láminas (LG-01 2.2.3, LG-01E 1.5, HC-01E 1.1)

Inicio 18:50: rama construccion/2.7, HEAD 6b9b028; status: M 00-Temario/README.md, CHANGELOG.md, Ejemplos/README.md; ?? EJ-N4.22 (otras partes). Sin git de escritura. Respaldo: scratchpad/t24-respaldo/laminas/.

## LG-01 2.2.3 (Laminas/LG-01-Arquitectura-NET-Clean/)
- Paso 27 suma T-N4.1.3 (complementario); cabecera 128 temas; rótulo 2.2.3 · 2026-12-21; fila en el LEEME.
- Verificador: `sumar_temario` (trazado ∪ temario; el trazado no tiene el tema). Rojo: temario 2.3 (127) y def 2.2.2 (falta T-N4.1.3, rótulo). Verde con el 2.4, trece controles; vacía: rojo.

## LG-01E 1.5 (Poster/LG-01E/; 1.4 entera en version-1.4/)
- 34 cabezas 14 y 15 «→ HC-01E»; 35 leyenda nombra la hoja y trae L11 (con «[…]»: entera desbordaba 100 px la zona S); 36 «(anexo L10)», «(anexo L6)». 19 verde contra el anexo de origin/main (031cf01).
- Rojo 1.4: def → 19, 35, 36; generador → 34. Verde 36 con lista y --png; vacía: rojo (14). Recortes v15-*.png.
- Queda: (L55), (L57), (L88) sin prefijo (no estaban en la revisión).

## HC-01E 1.1 instalada
- Laminas/HC-01E-Fuera-De-Las-Tablas/ (def, SVG idéntico, PNG, generador + copia de lg01e y verificar_lg01e, LEEME). Laminas/LG-01E-Mapeos-EF-Core pasa de 1.3 a 1.5 (su LEEME no se tocó).
- Armado: laminas_rg LAMINAS (+ USA: el compositor de la LG-01E para la prueba del generador público), armar PIEZAS, verificar_todas (VERIF y ARGS; la LG-01E con --contrato), render.sh (LG-01E y HC-01E). hc01e.py busca lg01e también en tools/laminas/LG-01E.
- Guía: Anexo-Mapeos.md (bloque «Hoja compañera, HC-01E») y U-N2.7.md, T-N2.7.6 (párrafo de EJ-N2.15 filas 14 y 15).
- verificar_todas: LG-01 verde 13, LG-01E verde 36, HC-01E verde 21 (con --filas y --p2); vacías: rojo las tres.

## Armado y RG
- render.sh: LG-01 4,0/7,6 s; LG-01E 0,7/2,4 s; HC-01E 0,5/1,2 s.
- armar.py: 0 remisiones sin destino; 171 revisiones cambiadas (también 1-Clean y 3-API, de otras fuentes). laminas_rg.py: las tres reproducen el SVG. En RG/Guias/01-…: LG-01*, LG-01E*, HC-01E*; tools/laminas/HC-01E/. V2 sobre esos archivos y tools/laminas: 0.
- CHANGELOG 0.6.0: viñeta «Láminas de la guía 1».
