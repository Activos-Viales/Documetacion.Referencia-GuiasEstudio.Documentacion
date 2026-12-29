| Campo | Valor |
| --- | --- |
| Tipo | aplicación de la refutación del trazado |
| Fecha | 2026-12-09 |
| Pieza | G8 · Guía 8 · SDD en equipo (N14) |
| Carta | `EXP2/evidencia/038` §3.1, punto 3, y decisión 9 (fase 1239) |
| Resultado | `Trazado.md` 1.1: 12 hallazgos verificados, 12 aplicados (3 con ajuste), 0 rechazados |

| Hallazgo | Verificación | Decisión | Cambio en `Trazado.md` |
| --- | --- | --- | --- |
| H1 · P1 · el Plan pide el PR revisado | `FPT:L2122-L2123` y `L1273`, literales. Además, L660 y «gestor de incidencias» (L1734): GE-L03 | Aplicado, y ampliado a los issues | §1: RL-4, a la cohesión. §3: «complementario», propuesto, en T-N14.2.1, T-N14.2.4 y T-N14.6.1 a T-N14.6.3. §9.3, 5 y 6 |
| H2 · P1 · plan de la cuenta | Las dos citas, literales, en el recuadro «Who can use this feature?» de la página HTML (la API no lo trae); `FPT:L2125-L2126` | Aplicado | §5: aviso de plan; `CODEOWNERS` suma otra persona al dueño. T-N14.6.4, EQ-8, §9.1 (11) y §9.2. Fuente nueva: GE-F06 |
| H3 · P1 · quién decide que entra | `SK`, `agentic-sdlc.md:74-75`, literal; GE-L04 | Aplicado | T-N14.4.1, T-N14.7.2, EQ-3 y la zona «Lo que no se sabe»; T-N14.5.3, «en `v1.4.9` no aparece»; §9.1 (13) |
| H4 · P1 · inferencia atribuida al analista | `EQI:L66` y `L46`, literales; carta 028 §0.4 | Aplicado, con ajuste: la tabla queda, con la columna «Qué dice I2-F23» | T-N14.1.3 separa al analista de la Inf. de la mesa; §4 suma T-N7.5.3 |
| H5 · P1 · gestión de issues | «triage» no está en `IS/Busquedas.md`; `agentic-sdlc.md:63` y `:202` | Aplicado, con ajuste: tema nuevo sobre lo ya leído; la búsqueda queda pendiente | T-N14.2.4 (23 temas); §1; §9.1 (10) |
| H6 · P1 · EJ-N14.6 (b) | Script, `:133-136` y `:182-206`. Prueba aislada (GE-L06): el *worktree* ve la rama del otro, 1 de 1; el segundo clon, 0 de 1 | Aplicado | Dos clones de un remoto `--bare`, y otra vez con `timestamp` |
| H7 · P2 · temas sin ejemplo corrido | `extensions/github/README.md:61`; «backlog», 2 archivos; cinco etapas de `assess` | Aplicado | §3: U-N14.2 y U-N14.6, sin corrida hasta la 1165; EJ-N14.1 y EJ-N14.4; §8 |
| H8 · P2 · los tres issues | GE-L05: 0 archivos; `IS/Refutacion.md` §3.3 | Aplicado. La convención la escribí yo: la aprueba quien pidió (§9.2) | T-N14.5.1: el issue de entrada pasa a ser el padre; los de tarea, sueltos; qué cierra `Closes #n`. §9.1 (12) |
| H9 · P2 · apoyos y contras | `Inv-2:L68` y `L18`, e `Inv-4:L35`, literales | Aplicado | T-N14.5.1 y T-N14.5.2: I3-F7 y R-F03, a matices; suman I2-F22 e I4-G25 |
| H10 · P2 · lo de la guía 5 | `TR5:L130` trae la cita y el dato | Aplicado | T-N14.4.2 remite a T-N8.0.3 y cambia su pregunta; R-F03, sólo en T-N14.7.1 |
| H11 · P2 · el novato | `ART:L430`; `assess`, `README.md:28-29`; «Molde» de la LG-05E | Aplicado, los seis puntos | §1; cuatro clases en EQ-2; rama de EQ-3; «agente» y Copilot; §9.4; §6: frase del arco, «Cómo se lee» y el caso de cada paso |
| H12 · P2 · largo y orden | Carta 026 §3.13 y §4, literales | Aplicado, con ajuste: U-N14.6 va a una tanda 3, después de U-N14.5 | §3 y §7: 415.000 con la mediana, SIN MEDIR; §8: cuatro tandas |

**Errata** (`ERR`, decisión 9). §1: las tres filas de `IS/Sintesis.md` §4. §2: sus dos filas y cuatro remisiones recíprocas (guía 5, dos; guía 3; guía 4). §3: nueve propuestas del id N14, hasta el OK; entre ellas, la remisión desde el Entorno, que la decisión 9 no nombra. Cada fila lleva su origen; ninguna fila anterior cambió.

**Catálogo.** `IS/Fuentes.md`: GE-F06. `IS/Busquedas.md`: GE-B02 y GE-L03 a GE-L06.

**Para la presidencia.**
1. El largo previsto pasa de 190.000 a 415.000 caracteres: toca los 1.260 de la 1350.
2. Tres decisiones para quien pidió, junto con el OK: el plan de la cuenta de GitHub del repositorio privado, la convención de los issues y la marca «complementario».
3. Faltan dos búsquedas web (§9.1, 10 y 13). El trazado quedó en 40.524 caracteres; la 1.0 tenía 29.961.
4. No corrí Spec Kit ni nada contra GitHub; no toqué `ART`, `TR5` ni las láminas.
