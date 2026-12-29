| Campo | Valor |
| --- | --- |
| Tipo | aplicación de la refutación del trazado |
| Fecha | 2026-12-08 |
| Pieza | G4 · Guía 4 · Agentes (N11, `ART` 2.1 §5.4) |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.3 |
| Resultado | `Trazado.md` 1.1: 10 hallazgos verificados, 10 aplicados, 0 rechazados |

| Hallazgo | Verificación | Decisión | Cambio en `Trazado.md` |
| --- | --- | --- | --- |
| H1 · P1 · T-N12.5.4 retirado | `ART` L1208: «T-N12.5.1 y T-N12.5.4 no existen»; L1171: MCP es de T-N11.3.3. No es un hueco: el tema es de esta guía | Aplicado | §4: la fila remite a T-N12.5.2 (caso de uso como herramienta) y dice que MCP queda entero en T-N11.3.3; §8: T-N12.5.4 → T-N12.5.2. `grep -c T-N12.5.4` = 0 |
| H2 · P1 · EJ-N11.9 después de quien lo usa | `ART` L1059: «Los marcos se leen contra `00-Comun/`»; la fila U-N11.4 ya lista EJ-N11.9 | Aplicado | §3: EJ-N11.9 se presenta en la apertura de U-N11.4; U-N11.5 y T-N11.6.1 lo nombran por id. §10: ajuste 5 de `PL` (bloque «ejemplo base» en la apertura del capítulo, que `PL` §4 no prevé) |
| H3 · P1 · clave de OpenAI frente a los tres proveedores | `PLAN` L362: tres proveedores (AJ-4, AJ-10); `ART` L1059: «o una clave de API del proveedor». El cruce existe y no estaba declarado | Aplicado | §4: la fila T-N12.3.4 va a la apertura de U-N11.4, sin «alternativa de la clave»; §9: el cruce para quien pidió (excepción para EJ-N11.11 o Gemini por endpoint compatible, SIN VERIFICAR) |
| H4 · P2 · U-N6.2 como prerrequisito y RL-1/RL-2 | Filas U-N11.x de `ART` sin U-N6.2; `ART` L428-L429: RL-1 y RL-2 no leen la 6; L435: los complementos se leen donde la ruta los usa | Aplicado | §1: U-N6.2 y T-N12.3.5 «para ejecutar, no para leer», con la vía de la `SALIDA.md`; frontmatter sin U-N6.2; §4 y §8 marcados «para ejecutar» |
| H5 · P2 · la grilla de la lámina | `ART` L1056: columnas reales de T-N11.6.2; elementos 4-11 son ocho; `LC-00.def.json` L1525: «Ejemplo común: el asistente de inspección de tramos» | Aplicado | §6: «ocho piezas» con subagente; la grilla con las columnas reales; el elemento 3 lleva el texto de `G4-MON`; «Debe coincidir» suma el elemento 3 |
| H6 · P2 · la primera corrida es de MAF | `ART`, fila U-N11.1: EJ-N11.12 es de U-N11.1; la elección es de `ART` | Aplicado (primera vía) | §3, fila U-N11.1: la corrida se muestra sin código ni nombre de marco, con «se arma en T-N11.4.3»; §9: el piloto mide si se entiende |
| H7 · P3 (P2 en efecto) · `traces` con «…» | `PL` §3, L69 y L81: los ids que la guía cubre | Aplicado | §7: lista explícita de 39 ids (6 U, 17 T, 16 EJ), comprobada con `grep` |
| H8 · P3 · nombres de carpeta | `PLAN` L373: nombres cortos; `PLAN` L343 (§5.4) da `00-Comun/ … 06-Agent-Skills/`; los demás trazados usan `RG/Guias/<nn-corto>/<corto>.md` | Aplicado | §7: `RG/Guias/04-Agentes/Agentes.md`; EJ-N11.8 en `04-Agentes/07-Skill-Del-Caso/` (propuesta en §9, fuera del árbol); ancla de las carpetas corregida a `PLAN` §5.4 |
| H9 · P3 · índice para el novato | El índice no nombraba fabricantes ni expandía MAF | Aplicado | §2: la línea de U-N11.4 y U-N11.5 nombra fabricantes, expande MAF y dice «marcos de construir / de organizar»; títulos de `ART` intactos; nota V-NOV actualizada |
| H10 · P3 · `Plantilla-CLAUDE.md` y `AGENTS.md` | `MEM` es oficial (`ART` §0); `PLAN` §3.4 (L157) y `ART` L1139: «`CLAUDE.md` o `AGENTS.md`» | Aplicado | §5: quien escribe contrasta las secciones con `MEM`; una línea sobre `AGENTS.md` con remisión a T-N8.2.1; §9 ajustado |

**Comprobaciones** [E1, 2026-12-08]: `grep -o` de U-N11, T-N11 y EJ-N11/N12 sobre `ART` L1022-L1064 y sobre `Trazado.md`, `comm -23` vacío; `traces` = 39 ids. Respaldo del 1.0 fuera del repo, en el directorio temporal de la sesión.

**Largo:** `Trazado.md` 1.1 tiene unos 32.400 caracteres (`wc -m`), por encima del tope de 30.000 del trazador (el 1.0 tenía 29.969). Lo suman los hallazgos (la lista de `traces`, los cruces de §4 y §9) y el control de cambios. No recorté contenido para no rediseñar: queda para V-COO o para quien pidió.

**Agregado:** «Control de cambios» al final (1.0 trazador, 1.1 esta aplicación) y su entrada en el índice.
