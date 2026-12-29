# 1828 · cohesión · mié 16/12/2026 17:39 · HECHO

Al empezar: rama `construccion/2.2`, HEAD `022dbbd`, status vacío (al cerrar, igual: RG no se tocó). Respaldo: `scratchpad/g1ef-respaldo/cohesion/`. `U-` = `01-Arquitectura-NET-Clean/U-…`.

**Anclaje: P1 2/2 y P2 8/8, aplicados.** P1-1: `U-N2.7:L1270`, `L1320` sin archivo ni renglón. P1-2: `L1372` nombra `EJ-N2.17/SALIDA.md` (L257, L358-L365 y L259, cotejadas). P2: `L1433` cita desde «Specifies»; `L1281` «adaptado de»; `L1429` «Un entero, que el ejemplo no lee»; `L1378` sin la repetición; `U-N2.8:L771` sin comillas en las filas; `L771`, `L773`, `L959` «Creating a Model»; `L798` «recortada» (`func`/`proc` vistos en L104-L107); `L997` suma `L936`-`L942`.

**§6.** U-N2.3: `L6` (la clase primero, una de tres → T-N2.8.4) y `L470` (42P07 → T-N2.8.5). U-N2.7: marca `L4`, «Qué es» `L6` (cierre: cuatro temas), «Qué deja» `L10` (con las variantes de EJ-N2.17), «Qué hay que saber antes» `L15`, «Temas» `L19`. U-N2.8: marca `L4`, «Qué es» `L6`, «Qué deja» `L10` (EJ-N2.19, pasos 1 a 3 y 7; 4 a 8, complementario), «Temas» `L21`. T-N2.8.2: «Qué no es» `L302` («el camino de *este* proyecto» → T-N2.8.4), E7 `L320` → T-N2.8.5, `L412` → EJ-N2.19 paso 3a, antipatrón `L436` «En este proyecto»; `L442` sigue igual. U-N2.9: `L40`, `L588`, `L745` (D → D-EF), `L785`; la tabla de las siete, igual. La remisión de `P2:L2097` está en `U-N2.2.md:L349`, no en U-N2.1 (§6 nombra mal la unidad).

**Trazado.** §2: `L143`, `L153`, `L157`-`L158`; ahora 127 temas (N2 34), contados en §2. §3: `L300`, `L302`, `L306`, `L307` (15 filas). Cobertura `L327`: 127 temas y 79 ejemplos (N2 20), recontados. §5: `L347`. Los `traces` no se tocaron. Cada tema nuevo tiene su «Ejemplos:», y EJ-N2.19 está en el temario (`L738`, `L780`).

**Anexo.** Las filas 14 y 15 coinciden con EJ-N2.15 (L2000-L2011, L2071-L2078, L2094-L2095 y el código de `Fila14`/`Fila15`). Prosa: `L10`, `L59` (17 pruebas, pasos 22 y 28), `L84`.

**Glosario.** Hay 11 entradas nuevas, ordenadas en su letra; se amplían Inyección de SQL y Procedimiento almacenado con una remisión en el texto, porque no hay entradas con dos dueños.

**Preguntas.** Van como **CON-11 y CON-12**, no 9 y 10: esos ids ya los usa la guía 6 (`L81`-`L82`). Son textuales y salen del pedido de D63; el corchete completa «llamos». Encabezado §5: «CON-4 a CON-12», con su índice.

**Pruebas.** Copias antes y después de los 8 archivos publicables. V2 da verde y 0 en los dos casos. V1 pasa de 710 a 732 coincidencias, todas `<!-- etapa 6 -->` (la marca de etapa que llevan las vecinas), y no suma anclas de bitácora.

**Fuera de mi parte:** `Visibilidad-Fuentes.md` ya tiene sus filas (otro agente, 17:32). Quedan para quien sigue: el CHANGELOG, la LG-01, el armado, la columna «Largo» de §3 (sin medir) y el rojo de `ExcludeFromMigrations` (PARCIAL de la 1827).
