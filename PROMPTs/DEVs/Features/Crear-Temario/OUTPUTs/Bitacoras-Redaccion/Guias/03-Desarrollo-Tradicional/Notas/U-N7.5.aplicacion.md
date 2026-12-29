# U-N7.5: notas del aplicador (fase 1151, 2026-12-09)

Recotejado: `FPT` L566-568, L613-617, L877, L879, L1783-1785, L2361-2363; `ART:L988`; `MR` §9 (KML y KMZ); `CDE` anclas `cde-historias` (§3) y §3.2 sin ancla; `G3-Pruebas.md` ancla `g3-pruebas-4`; U-N7.6 (T-N7.6.3) y U-N7.7 (T-N7.7.1); tabla de incrementos de `Backlog-Priorizado.md` (L67-71).

## Hallazgos
- **H1 aplicado.** T-N7.5.1: parte 4 («Arriba, el detalle») suma la tarea 2 y que EJ-N7.8 trae sólo el título, con remisión al ejercicio de T-N7.5.2; par de la parte 6 y lista de verificación piden «título y criterio principal». **A la presidencia:** sumar el criterio principal a EJ-N7.8 o cambiar su etiqueta (pendiente de corrida si se toca el documento).
- **H2 aplicado.** T-N7.5.1, «qué no es»: Sprint Backlog (→ T-N7.6.3) y «hoja de ruta» (tarea 4 frente al glosario del Plan, citas literales). T-N7.5.3: «tampoco es un hito», 68 h, → T-N7.7.1.
- **H3 aplicado sin tocar la tabla.** La tabla es copia de EJ-N7.8 y se deja igual; abajo, la fila del Plan §7 del 3.º incremento, textual, y que la del 3.º resume. Los ítems que faltan en EJ-N7.8: **pendiente de corrida**, presidencia.
- **H4 aplicado en parte.** Probé la orden 4 sobre copias en el borrador (GNU awk, sin contenedor; no es `SALIDA.md`): «Bloque 3» en la fila 20 pasa sin aviso (rc 0), y no falla como dice H4; «1 a 40» en la 32 sí se marca (32 -> 40, rc 1). Se escribe lo que la orden realmente no ve: números dentro de texto y dependencias escritas con palabras. Columna sólo con números en el ejemplo: presidencia.
- **H5 aplicado.** «Para la PPS es opcional: así la marca la ficha», `ART:L988` en comentario de etapa 6.
- **H6 aplicado.** Wireframes (bocetos de pantalla): criterio de esta guía con razón propia, más la opción «wireframe, si el ítem tiene pantalla».
- **H7 aplicado.** OpenStreetMap y KMZ, glosados antes de la lista (KMZ → MR §9); PostgreSQL y PostGIS, debajo de la tabla del paso 14 (tabla copiada sin cambios).
- **H8 aplicado.** L13 «§3»; 8.4 → `#g3-pruebas-4`.
- **H9 aplicado.** Sale la fecha de consulta de T-N7.5.2 (queda en Fuentes); la explicación de E1-E7 y C1-C5 pasa antes de la tabla de T-N7.5.1, parte 3.
- **H10 sin acción** (lo fija la presidencia al hacer el commit).

## Caracteres (`wc -m`, con comentarios)
Apertura 3.585 → 3.583 · T-N7.5.1 23.302 → 24.848 (+6,6 %) · T-N7.5.2 13.791 → 14.080 (+2,1 %) · T-N7.5.3 13.872 → 14.786 (+6,6 %) · total 54.550 → 57.297 (+5,0 %).

Ninguna sección suma más del 10 %. Las tres, entre 11.000 y 26.000; ninguna pasa de 30.000. Se quitó: la fecha de L276 y «Por eso».

Controles: anclas de bitácora fuera de comentario 0; SAER, SIGMAVIAL, `IDEA` y hosts 0; tablas copiadas de EJ-N7.8 y EJ-N7.6 sin cambios.
