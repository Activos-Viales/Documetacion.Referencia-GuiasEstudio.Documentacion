| Campo | Valor |
| --- | --- |
| Tipo | verificación de la fase 1239 (G8-a) |
| Fecha | 2026-12-09, 13:4x |
| Pieza | G8 · Guía 8 · SDD en equipo (N14) y LG-08 |
| Veredicto | **OBSERVADA** en el punto 2 (una ausencia sin búsqueda, declarada); los otros cinco, CONFORME |

Con `grep`, `find`, `cmp` y los dos generadores, sin escribir en su carpeta.

1. **Cobertura e ids — CONFORME.** `Trazado.md` §1 (L41-L51) trae la tabla «Cada pedido… en su capítulo» con los nueve pedidos de la carta 038 §0 y su unidad. `grep -c 'N14' ART` = 0; los 37 ids (7 U, 23 T, 7 EJ), uno por uno con `grep -cF`: 0; `EQ-n` y «LG-08»: 0.
2. **Claves y ausencias — OBSERVADA.** Las 87 claves distintas del trazado, más las seis intermedias de los rangos, resuelven: las `-F`, `-G`, `-E` y `-S`, en `IS/Fuentes.md`; las `-B` y `-L`, en `IS/Busquedas.md` (bucle de `grep -c`, ningún 0 en su catálogo). Muestra leída fila por fila: 15 fuentes y 19 búsquedas; cinco citas literales están en `Inv-1`, `Inv-2` e `Inv-4`. **Observación:** la ausencia de T-N14.2.4 («un método con nombre no aparece en las fuentes leídas») no tiene búsqueda en `IS/Busquedas.md`; el trazado lo declara (§1 y §9.1, 10) y la deja para quien escriba U-N14.2. Es un pedido literal de quien pidió («metodologias de gestin de las issues»): la búsqueda va antes de escribir. La de §9.1, 13 sólo tiene la del clon (GE-L04), y también lo dice.
3. **Hipótesis y GitLab — CONFORME.** L48, L64, L108 y L206: «convención de la guía», «no la prescriben Spec Kit ni GitHub, ni está probada con un equipo»; ningún «prescri…» afirma lo contrario (`grep -n -i`). «gitlab»: 0 en `Trazado.md`, la definición, el SVG y el `LEEME.md`; sólo aparece en la refutación y en la lista de gestores prohibidos del verificador (L80).
4. **Errata — CONFORME.** `Errata-2-1-3.md`: §1 es L5-L32 y «N14» no aparece ahí; las propuestas del id están en §3 (L72-L81). §2 (L59-L62) lleva las cuatro remisiones recíprocas, como manda la decisión 9.
5. **Lámina — CONFORME.** Regenerada en una carpeta temporal desde `LG-08.def.json`: `cmp` con `LG-08.svg`, idéntico. Verificador con 18 términos propios por `LG08_PRIVADOS`: «VERDE: los dieciocho controles», sale con 0. Sin la variable, y con « , ,»: «ROJO… 10 privado: LG08_PRIVADOS está vacía», sale con 1. Prueba de que el control mira: con un término que sí está en la hoja, rojo (17 fallas del 10). Búsqueda a mano de IP, rutas de máquina, hosts y URL en los cuatro archivos: 0. La lista del constructor no la conozco: la mía no es la suya.
6. **LG-05E, LG-05 y TR5 — CONFORME.** Lo último de la LG-05E es de las 12:31 y de la LG-05, del 8/12 21:30; `TR5`, 12:30:55. La carta 038 es de las 12:4x y `GE` se creó a las 12:46: `find -newermt '12:40'` da 0 en las dos láminas, y en la guía 5 sólo `IS/Fuentes.md` e `IS/Busquedas.md` (13:22), que la carta manda ampliar.

**Fuera de los seis puntos:** `Trazado.md` mide 40.524 caracteres (`wc -m`) y la carta §3.1 pide de 12.000 a 30.000; el aplicador lo avisa.

## Retrabajo (1.2)

**Punto 2 — CONFORME** (9/12, 13:47). Claves de T-N14.2.4 (L100) y de §9.1, 10 y 13 (L271, L274), con `grep -c '^| clave |'`: I2-F3, I4-G12, I4-G14, I4-G20 y GE-F07 a GE-F12 en `IS/Fuentes.md`; GE-B03 a GE-B10 y GE-L04 en `IS/Busquedas.md`: todas 1. La ausencia de un método con nombre ya tiene búsqueda (GE-B03 a GE-B08, con consulta, aciertos y lo leído) y está escrita «en las fuentes leídas… no aparece». Sólo GitHub para issues; GE-F12 rotulado autopublicado; lo no abierto, SIN VERIFICAR. Cotejo con `curl` (HTTP 200) y `grep -F`: GE-F08, las dos «Recommended for…», «Apply/dismiss labels», «Close, reopen, and assign…», «Apply milestones», «Push to (write)» y «Merge a pull request» (con Triage, ✗): 7 de 7; GE-F09, 2 de 2; GE-F07, 4 de 4. GE-F11, además: 5 de 5. «PR más chicos» sale de I4-G20 (L13 de la página), no de GE-F07: la base conjunta lo cubre. **Arrastre, no de evidencia:** `Trazado.md` L46 (§1) todavía dice «la búsqueda propia falta (§9.1, 10)»; contradice L271 y va al aplicador o a la pasada con el OK. T-N14.4.1 y T-N14.7.2 siguen con GE-L04 sola, declarado en L274. No pude rehacer los «10 primeros» de GitHub Docs.
