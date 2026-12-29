# T25 · alrededor · T-N1.7.4, ADR, RL-8, marco, glosario, consulta, temario

Inicio 2026-12-21 19:33. Rama `construccion/2.8`, HEAD `532e643`; `status --porcelain`: ` M CHANGELOG.md` (la sección 0.7.0 de guia3).

## Hecho
- `01-Arquitectura-NET-Clean/U-N1.7.md`: T-N1.7.4 (complementario, siete partes) tras T-N1.7.3; la apertura (marca, «Para quién», «Temas») y el Anexo de T-N1.7.2 enlazan la plantilla. Fuentes abiertas hoy (R3): Fowler y GDS Way, citas literales.
- `01-Arquitectura-NET-Clean/Plantillas/Plantilla-ADR.md`: el texto de EJ-N12.24 con encabezado de guía 1; sale en `Guias/01-Arquitectura-NET-Clean/Plantilla-ADR.md` (armado.json).
- Rutas: §10 RL-8 (pasos y tabla de horas), fila, diagrama, índice, «Hay ocho»; Fuentes pasa a §11. README §3: fila RL-8 y «Hay ocho».
- Marco §5: la línea de I5; versión 0.7.0 y fila en su control de cambios.
- Glosario: entregar y recibir un sistema; etiqueta (de una versión, en git), separada de la de imagen que ya existía; traspaso. Consulta: CON-16; el rango pasa a «CON-4 a CON-16» (ancla nueva; corregí los dos enlaces viejos del CHANGELOG).
- Temario: 2.5; N7 con 8 unidades; filas U-N7.8 (EJ-N7.11), T-N7.8.1–3, T-N1.7.4; fila 2.5 en §12. Mi recuento con la lógica de temario.py: +1 unidad y +4 temas (357 → 361).
- CHANGELOG: mi viñeta bajo la de guia3.
- `armar.py --seco`: rc 0, 28 documentos, 0 remisiones sin destino, 0 ids repetidos. `temario.py --seco`: 5 ids sin destino (los nuevos), porque RG/Guias todavía no se rearmó.

## Para revisar
1. Corrí `temario.py` sólo en seco: escribir 00-Temario antes de `armar.py` dejaría 5 enlaces rotos. Orden: `armar.py` y después `temario.py`.
2. EJ-N7.11 repetido (ver Guia3.md, punto 1): lo usé como pide el encargo.
3. El frontmatter de la guía 1 (0.1.0) lo arma el armado; no lo toqué.
4. Respaldos en el scratchpad, `t25-respaldo/alrededor/`. Barrido de palabras de bitácora en mis agregados: 0.
