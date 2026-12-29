# LG-01E · aplicación de la revisión de la extensión (la «1.1» del pedido) · aplicacion-11 · 2026-12-17 05:10

La 1.2 (PARCIAL) se guardó entera en `LG-01E/version-1.2/`. La nueva es la **1.3**. Las fuentes se leyeron con `git show c0919ba:`. Los cambios están en la definición y en los generadores; el SVG sale del generador.

**H1 · aplicado.** Las filas 14 y 15 entran **en obra** en la reserva, en su forma mínima (§3.3.4): el panel E «leer lo que calcula la base, con una función» (literal de L10), su carril y las dos cabezas (escudo, caso, ejemplo vial, «→ T-N2.7.6»). Las celdas 14 y 15 del tablero llevan la letra E. El ejemplo de esas celdas va cortado con «[…]»: el resto con el caso pide 900 px o más y la celda deja 681. Queda abierta para la presidencia la hoja compañera, con los postes completos.

**H2 · aplicado.** Las citas pasan de L53 a L55 (leyenda y marco rayado), de L55 a L57 y de L86 a L88. Las «fuentes» internas también se corrigen: ANX L53 → L55 y mojón L57 → L59. El mojón dice «17 pruebas en verde, las 15 filas y 2 de la función», literal de L59.

**H3 · verificado, aplicado como registro.** `FromSql(…)` mide 1972 px en Mono 60, no 1934. El poste completo de la fila 14 pide 2050 px de ancho o más, y `Inventario-1.2.casos.json` no está listo para la opción 2. Sigue sin dibujarse completo, y el control 2 no cambia (LEEME, Y1).

**H4 · aplicado, con un apartamiento medido.** La forma mínima entra, pero no con el panel de T1: la necesidad mide 1718 px, el panel tiene lugar para 1682, así que iría en dos renglones (205 de alto) y no entraría. Por eso el panel lleva la letra a 76 y la necesidad a 64 en un renglón, sin renglón de filas (los números están en los escudos). La obra termina en 4729; la reserva, en 4771 (LEEME, Y2).

**H5 · aplicado.** Dos controles nuevos. El 31 compara las filas del `--anexo` con las dibujadas más las que están en obra; para cada fila en obra pide caso, ejemplo y dueño literales, celda con la letra del panel, panel literal y cabeza dentro de la reserva, y además que el mojón cuente las filas. El 32 resuelve cada «(Lnn)» de la leyenda y del marco contra el anexo. Contra la 1.2, con el anexo de `c0919ba`, dan **ROJO 31, 32**: faltan las filas 14 y 15, el mojón cuenta 13, y L53, L55 y L86 no coinciden. Los controles 4, 9, 18 y 22 se ajustan para admitir la obra declarada; nada más se relaja.

**H6 · aplicado en parte.** (a) y (b) ahora llegan **al dueño** en unos 6 s: celda 14 o 15 → panel E → cabeza → T-N2.7.6. La respuesta misma (`ExcludeFromMigrations`, `NotSupportedException`) queda en el tema, porque la forma mínima no la dibuja; así lo dice la tabla de 10 s del LEEME. El testigo «23505» sigue llegando: A → 9.

**H7 · conforme, verificado.** El PNG contra la 1.2 difiere sólo en las celdas 14 y 15, la reserva, el mojón, tres dígitos de cita y el rótulo. El resto del cuerpo da diferencia nula.

**H8 · conforme.** El 31 confirma caso, ejemplo y dueño contra L38 y L39. `ContrasteDbContext.cs` L58-L62 coincide con lo que se cita. La nota 2 (LEEME) no se dibuja: sin cambio.

**Verificación.** VERDE · 32 controles, con la lista privada (32 términos), `--anexo` de `c0919ba` y `--png`. Con la lista vacía: ROJO 14. Inkscape, un núcleo: pantalla 2400 × 1697 en 0,7 s; impresión 7016 × 4961 en 2,4 s. Miré el PNG entero y los recortes `LG-01E/recortes/apl-11-reserva.png`, `apl-11-tablero.png`, `apl-11-mojon.png` y `apl-11-leyenda.png`. El LEEME suma la fila 1.3 y los apartamientos Y1 a Y3.

**Rutas finales.**
- `/vm_ext/workspaces/workspace-dev/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/G1-MAP/Poster/LG-01E/LG-01E-pantalla.png`
- `/vm_ext/workspaces/workspace-dev/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/G1-MAP/Poster/LG-01E/LG-01E.png`
