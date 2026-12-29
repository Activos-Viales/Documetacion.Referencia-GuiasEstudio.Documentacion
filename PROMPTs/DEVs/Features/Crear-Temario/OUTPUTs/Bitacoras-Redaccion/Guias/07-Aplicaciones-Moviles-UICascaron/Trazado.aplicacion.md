| Campo | Valor |
| --- | --- |
| Tipo | aplicación |
| Fecha | 2026-12-08 |
| Pieza | G7 · `Trazado.md` 1.0 → 1.1 (29.728 caracteres) |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.3 |

| Hallazgo | Verificación | Decisión | Cambio |
| --- | --- | --- | --- |
| H1 · P2 | `ART:L1284`: B usa historias, backlog y plan de pruebas (guía 3); C, spec, plan y tareas (guía 5). `ART:L433` (RL-6) no las nombra | Aplica | §1: «Por variante de metodología» con U-N7.3, U-N7.5 y U-N8.2 a U-N8.4. §9: ERRATA de RL-6 para V-COO |
| H2 · P2 | `DG:L279-L281` en `e63fe48`: `scripts/contenedor.sh dotnet build …`. U-N13.1 sólo pide U-N4.1 y U-N1.2 (`ART:L1238`). `ART:L1242` usa la fórmula «sólo para correr los ejercicios» | Aplica | §1 y §9: U-N13.1 y U-N13.2 piden U-N6.2 y U-N6.3 sólo para el ejercicio 1, y las dos aperturas lo declaran. §0: fila V-ACA |
| H3 · P2 | `ART:L1239` llama a U-N1.10 «dueña del contenedor de servicios»; el trazado usa «contenedor» también para Docker | Aplica | §0 (V-NOV), §2 (línea de U-N13.2), §4 (glosario) y §8 («contenedor Docker») |
| H4 · P2 | `ART:L466` y L800: la clave de firma de U-N3.5 es la de JWT. `ART:L1234` sólo dice que N6 no trata la firma digital. Ninguna línea de `ART` pone esa remisión | Aplica | §4: se quita. No pasa a §9: JWT y la firma del índice son cosas distintas |
| H5 · P2 | `ART:L1245`: U-N13.8 usa «EJ-N13.11 a 13.14»; `ART:L1241` da EJ-N13.13 a U-N13.4 (AC); `ART:L1437` | Aplica | §3, fila U-N13.8: «8.1 (… EJ-N13.13, lo usa)» y «EJ-N13.13 (de U-N13.4 …; espera U-1)». El dueño sigue siendo U-N13.4 |
| H6 · P2 | El boceto 1.0 no numera las preguntas y no lleva los elementos 6 ni 16. «Blazor WASM» y «Puente: 1 método» no coinciden con su texto exacto. `ART:L1242` define el arranque en frío en llano | Aplica | §6: el elemento 8 pasa a «… al abrir la app cerrada»; se suman 17 «Tienda» y 18 «Canal firmado» (ya estaban en «Qué se ve primero»). Boceto nuevo con `[n]` en texto exacto y `(P1)` a `(P8)` junto a cada artefacto. No hubo rediseño: mismo dibujo y mismas preguntas |
| H7 · P3 | `ART:L1424` pide `src/` y prohíbe copiar los existentes en la misma línea. `PLAN:L481`: `ART` 2.1 queda fija y un error va como errata | Aplica | §9: ERRATA para el expediente; la etapa 2 aplica lo que resuelva la presidencia. §3: la nota del encabezado remite a la errata |
| H8 · P3 | `PL` §3 pide ids, y «…» no se puede verificar con grep | Aplica | §7: `traces` con 8 U, 32 T y 13 EJ explícitos; EJ-N13.11 y .15, en comentario. `comm` de T-N13 contra `ART`: sin diferencias |
| H9 · P3 | `ART:L719` (U-N2.8, CLI y *scaffold*) y L720 (U-N2.9, contraste DAO): ninguna fila de N13 las usa. `PLAN:L228` respalda EF Core (U-N2.7). `ART:L1234`: «N2 (persistencia y transacción del servidor)» | Aplica | §4: U-N2.1, U-N2.7 y T-N2.1.3, cada una con su función. Se quitan U-N2.8 y U-N2.9 |
| H10 · P3 | `Trazado.md` 1.0, L41: los ids van separados con «·» y comas, y se leen como una sola lista | Aplica | §1: «U-N13.k pide …» por unidad |

**Rechazados:** ninguno.

**Comprobaciones posteriores.**
- Largo: `wc -m` da 29.728, dentro del tope de 30.000.
- `traces`: 53 ids, cada uno una vez, más 2 en comentario.
- `grep -c 'U-N3.5'` sobre el trazado da 0.
- La última línea no vacía sigue siendo la del trazador.
- Control de cambios: §11 (1.0 el trazador, 1.1 esta aplicación).
