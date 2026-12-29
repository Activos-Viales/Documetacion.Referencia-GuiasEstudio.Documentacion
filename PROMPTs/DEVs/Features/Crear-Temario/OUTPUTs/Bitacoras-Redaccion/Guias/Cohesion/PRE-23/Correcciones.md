# PRE-23 · Correcciones (G7E-5, por D99)

Sáb 19/12, 18:56-19:05. RG: `construccion/2.3`, HEAD `2276790`, status vacío al empezar. Respaldo: scratchpad `pre23-respaldo/correcciones/`. BR = fuentes de la guía 7.

## Texto (T) y corridas (C)
- T1 P1, aplicado: BR U-N13.3:581, EJ-N13.3/README:L11 y SALIDA §14 L1618: ingreso «de la 0.5.0». Visto: `.txt` 12:21 y `git log` (52da754).
- T2 P1 (=C2), aplicado: BR U-N13.1:26 y EJ-N13.9/README:L20: sin «Cancelar»; Atrás no se probó.
- T3 P1, aplicado: LG-07.def.json L210-L212, con `CAMERA`, `WRITE_EXTERNAL_STORAGE` y «(las dos, desde la 0.4.0)». Comprobado en `v0.5.3` (manifiesto L16-L20) y en `v0.3.1`, donde hay 3. Se regeneró: el SVG y los dos PNG. Recorte: `recortes/apl-permisos-0.4.0.png`. La versión sigue en 2.2.
- T4 P1, aplicado: BR U-N13.1:26, la lámina, como dice def.json L510.
- T5 P2 (=C1), aplicado: EJ-N13.9/SALIDA L201 y L252, «se verificó después, en §9.7».
- T6 P2, aplicado: `@0.5.3` en EJ-N13.7/SALIDA L1416 y BR U-N13.5:92.
- T7 P2, aplicado: EJ-N13.9/SALIDA L250 y README L10. Comprobado: `.csproj` en `v0.5.3`, L44-L45 (≥1.1.0); `VarianteDeLaPoc.cs`, L4.
- T8 P2, no se aplicó: la guía no dice nada de la letra al 200 % (búsqueda en U-N13.*: 0). Así lo pide D99, punto 8.
- T9, T10 y T11 P3: quedan, porque van a UICascaron (D99).
- T12 P3, aplicado: BR U-N13.7:571, la 08 sólo con el emblema y el nombre (vi la captura).
- T13 P3, aplicado: EJ-N13.7/SALIDA L1408, mismo SHA-256 (lo comprobé).
- T14 P3, aplicado: BR U-N13.6:1073 y EJ-N13.9/README L8, «Ingresar» tapado (§9.5).
- T15 P3, aplicado: BR U-N13.4:306, `v0.1.3` L160 y `v0.5.3` L162-L165, abiertos.
- T16 P3, aplicado: CHANGELOG, LG-07 2.2.
- C3 P2, no se aplicó: el túnel ssh, por D99 y D26.
- C4 P3, aplicado: EJ-N13.3/SALIDA §14 L1619, la frase de D98 sobre la 22 y la 28.

## Versión 0.3.0
- CHANGELOG: «Sin publicar» pasa a `0.3.0 · 2026-12-19 · temario 2.2` (ancla `cl-0-3-0`). También suma lo de ingreso y lo de Cancelar.
- README L78: la versión vigente es la 0.3.0.
- `armado/armar.py` L49: la guía 7 queda en `('0.3.0', '2026-12-19')`.
- Se volvieron a correr `armar.py` (rc 0) y `laminas_rg.py` (LG-07: el generador reproduce el SVG). `correr_todo.py` da V1-V9 en verde: V1 12, V2 3.
- En RG sólo cambian Guias/07 (el .md y LG-07), los 5 archivos de Ejemplos, el CHANGELOG y el README.
- Cambio por capítulo: menos del 0,5 % (U-N13.1 0,46). Sumado al ciclo, queda lejos del 15 %.

## Para la presidencia
- Ningún P0, de limpieza ni del PIN.
- D97 lo corrige D99; Decisiones no se tocó.
- Falta el mensaje a UICascaron: C-19, C-4, C-12, C-5/C-7 y lo de Atrás.
- `verificar_lg07.py` da rojo solo por «SIN LISTA»: la lista V2 son expresiones, así que no se pasó. La revisé con `v2lista.contar` sobre el SVG y el def.json: 0.
- La edición de `armar.py` no está en las fuentes que nombra el encargo. Es el número de versión.
- `correr_todo` reescribió `salida/*.json`.
- Si la publicación pasa a mañana, cambiar la fecha del CHANGELOG y la de `armar.py`.
