| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N4 |
| Corrige | — |
| Secciones leídas | `Mesa-De-Expertos-A-Pedido` cabecera (L11, «Versión: 3.3»), §3.2 (L265-L280) y §3.3 (L282-L295); `Rule-Escalas-De-Juicio` §3.3 (L105-L125). Cargué: `C` sólo como pregunta; quien aplica verifica; la unidad de aplicación es el documento. También `001` entero, `002` §1-§5, `003`, el mapa §0-§5 (N4, K14, K20) y N10 §3.2 y §5 |

# Aplicación N4 — Interfaz Blazor, diseño UI y flujo de usuario

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` (N4), versión 1.0 → 1.1. Refutación: `…/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.refutacion.md`. Siglas: las de N4 §0. Raíz `/vm_ext/workspaces/workspace-dev`.

## Índice

1. [Hallazgos y decisión](#1-hallazgos-y-decisión)
2. [Comprobación posterior](#2-comprobación-posterior)
3. [Forma de trabajo](#3-forma-de-trabajo)

## 1. Hallazgos y decisión

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N4.1 · P1 · E1+E2 | `grep -rn 'IJSObjectReference\|DisposeAsync' MU/` sin salida; `ReconnectionNotice.razor:L5` `type="module"`; `Dialog.razor.cs:L42` `mqDialogo.abrir`; `App.razor:L24` script global; `TUS` L2, L59, L76, L199-L205 y `R2:L81` coinciden (`sed -n`) | Aplicar | §4.6 con T-N4.6.1; EJ-N4.18 nuevo en §5; EJ-N4.4 y `Dialog` como contraste | U-N4.6 cita EJ-N4.18 como el ejemplo que demuestra el objetivo |
| H-N4.2 · P1 · E2+E4 | N10 §5.2 pide por concepto «qué no es», la identificadora y dos guías; T-N4.3.2, T-N4.4.4, T-N4.2.3, T-N4.7.1 y T-N4.8.2 eran citas a listas; U-N4.6 sin temas | Aplicar | §4: cada unidad trae una tabla de temas (qué es, qué no es, identificadora, dos guías), con ancla en Lab-E2E, DOC-UX o KB-PANEL; nota de ficha al inicio de §4 | 23 temas, 23 filas `^| T-N4` (`grep -c`) |
| H-N4.3 · P2 · E3 | Los cuatro contraejemplos se sostienen contra §3 de 1.0 | Aplicar | §3: preguntas 2, 7 y 9 reformuladas; la 6 partida en 6a (asistente) y 6b (diálogo); mermaid con dos nodos | La 9 se ancla en `DOC-UX:L117`; la 6b distingue con `ReconnectionNotice.razor:L2`, «No es un modal» |
| H-N4.4 · P2 · E2 | `grep -n Wizard Encuesta.razor` → L29 | Aplicar | §10.2 dice sólo «la página de resultados» | Sin «ni el asistente» (`grep`) |
| H-N4.5 · P2 · E1 | `grep -c -i '\btus\b'` → 0; `IDEA:L198`, `L210` coinciden | Aplicar | §7.1 (anclas, resolución, elevación); §6, tabla «No cubre» | `grep -c -i '\btus\b'` → 11 |
| H-N4.6 · P2 · E2 | `PC:L344` y `PA:L309` no tienen Nielsen ni tiempo; `DOC-UX:L126` da al tiempo «Comparación entre versiones» | Aplicar | U-N4.2: nivel por F6 (`001:L36`), y la necesidad para la usabilidad, marcada como criterio de la comisión; U-N4.7: éxito esencial; heurísticas, tiempo y accesibilidad complementarios; SUS opcional; desacuerdo 3 | Objetivo de U-N4.7: «registrar si la completa sin ayuda» |
| H-N4.7 · P2 · E1+E4 | `grep -n '^### U-N1'` → L121, L173; `U-N7.3` en L202; N3 1.0 tiene U-N3.1, U-N3.3, U-N3.4 y U-N3.6 | Aplicar | Prerrequisitos de U-N4.1, U-N4.2, U-N4.3 y U-N4.5 por ID; tabla «Toma» de §6 por ID; §11.2 sobre los ID de N3 | `grep 'a fijar por N1'` sin salida |
| H-N4.8 · P2 · E2 | KB-PANEL L68, L156 y L1705 coinciden; `IDEA:L208` lo nombra | Aplicar | T-N4.6.1 cita L68 y §5.8; T-N4.4.5 y EJ-N4.13 citan §2.1 (L156-L161), marcados como esqueleto sin salida; §9 | §9 trae KB-PANEL con sus líneas |
| H-N4.9 · P2 · E2 | Ninguna unidad trataba la capacidad 15; `PA:L261` y `PC:L178` coinciden; la capacidad 15 no tiene núcleo (`grep -n -i 'usuario por nivel'`) | Aplicar | §1.2: 13 y 15 fuera de la tabla de cobertura, con su destino; §6 «No cubre»: 13 → N2 (U-N2.5) y N3 (U-N3.6); 15 → NI; §11.1: si el panel debe mostrar fecha y autor | Ninguna capacidad declarada sin unidad |
| H-N4.10 · P3 · E2 | `PA:L239`: «4) revisada (por los dos cuando corresponde, D.3)…» | Aplicar | Evaluación de U-N4.4 con el literal del punto 4 | Sin «revisada por un compañero» (`grep`) |
| H-N4.11 · P3 · E2 | `00_MASTER-INDEX.md:L45` tiene «200 h»; L95-L97 no; T-N4.7.3 de 1.0 sólo nombraba 2.1.1 | Aplicar | U-N4.8 ancla las 200 h en L45; desacuerdo 4 nombra 2.1.1 y 3.3.1; T-N4.7.4 cita el literal de 3.3.1 (WCAG 2.2, WebFetch del 2026-12-06: «(Level A)», «If an input error is automatically detected, the item that is in error is identified and the error is described to the user in text.»), que `DOC-UX:L323` ya traía | §9 dice «criterios 2.1.1 y 3.3.1» |

Ningún hallazgo es de clase `C` y ninguno se rechazó. §11 recibe dos preguntas que salen de aplicar H-N4.7 y H-N4.9: no tienen fuente que las cierre.

## 2. Comprobación posterior

- La última línea del documento es `Sigue: integración (WF3) · presidencia` (`tail -n 2`).
- §12, «Control de cambios», registra 1.0 (comisión) y 1.1 (esta aplicación), con los once hallazgos.
- El índice suma §11 y §12. Las siglas `TUS` y `KB-PANEL` se agregaron a §0.
- Tamaño: 48.813 caracteres (`wc -m`), antes 31.695. El aumento sale casi todo de las fichas de tema que pide H-N4.2.
- Toda ancla nueva se abrió con `sed -n` o `grep -n` antes de escribirla: `Grid.razor:L2`, `L6`; `Localidades.razor.cs:L66`, `L82`; `Tokens.css:L4-L5`; `Componentes.css:L879`; `Dialog.razor.cs:L18`; `LocalidadesPage.xaml.cs:L12`; `LocalidadesViewModel.cs:L14`; KB-PANEL L161, L265, L818, L1190 y L1712; `DOC-UX:L117`, `L119`, `L125-L129`, `L381-L389`, `L413`.
- Paginación: `grep -rli 'pagin'` sobre los `.razor` y `.cs` de MU no da resultados. Queda dicho en T-N4.3.2, con el esqueleto de KB-PANEL.

## 3. Forma de trabajo

- **Edición:** todo con Edit, salvo §3. Ahí usé un script `python3` de reemplazo literal de texto, con verificación de que cada cadena apareciera una sola vez. No ejecuté ejemplos ni builds, pero sigue siendo una ejecución de código que la regla 4 de la carta no prevé. Queda declarado.
- **Web:** una sola consulta, a w3.org/TR/WCAG22/, para el literal de 3.3.1.
- **Archivos tocados:** sólo N4 y este informe.

Sigue: integración (WF3) · presidencia
