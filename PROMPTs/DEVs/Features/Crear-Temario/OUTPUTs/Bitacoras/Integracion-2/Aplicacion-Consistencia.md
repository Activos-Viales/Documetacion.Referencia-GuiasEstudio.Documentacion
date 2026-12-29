| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador de consistencia (carta `EXP/evidencia/038`) |
| Aplica | `CT/OUTPUTs/Bitacoras/Integracion-2/Consistencia.md` (H-CS.1 a H-CS.14) |

Siglas: las de la carta 026 y de `Consistencia.md` (`PLAN`, `PROMPT`).

# Aplicación de la consistencia

## 1. Hallazgos

Resultado: 14 aplicados, 11 enteros y 3 en parte. Ninguno rechazado.

| Hallazgo | Verificación | Decisión | Documento y sección | Comprobación |
| --- | --- | --- | --- | --- |
| H-CS.1 · N6 entero antes de la guía 1 | `ART:L1086` U-N6.4 pide N1, N3, N4; `ART:L777` U-N5.4 pide U-N6.5; además `ART:L1088` U-N6.6 pide N5 | **En parte:** dos tramos como pide, más U-N6.6 después de la guía 2, que el hallazgo omitía | `PLAN` §6.3; `ART` §3.3, etapa 2; `PROMPT` Solicitudes, etapa 2 | «N6 antes de la 1»: 0 en `PLAN` |
| H-CS.2 · repos públicos como algo pendiente | Despacho del folio 013 (API, 02:13, `private: false`). Mi API dio 403 por límite de tasa; las dos páginas dan 200 sin sesión (02:35); `git status`: `?? PROMPTs/DEVs/`, `?? Mis-Devoluciones/` | Aplicado: dato con fecha y método; «no va al repo» no es «privado»; 9.4 suma qué se versiona del `.Documentacion` | `PLAN` §1, §5.7, §8, §9.4, §11; `ART` §8; `PROMPT` L85 | «Falta confirmarlo»: 0; `private: false` en `PLAN` y `ART` |
| H-CS.3 · código en `RG/` antes de revisar | `PLAN:L394` frente a `PROMPT:L85` y L128 | Aplicado: publicar es el push a la rama principal del remoto; el código, en rama local sin push hasta G3 y la revisión de quien pidió | `PLAN` §6.3; `PROMPT` L85, L120 | «va directo a `RG/`»: 0 |
| H-CS.4 · ancla única L81-L87 | `DEV:L81-L83` es texto de quien pidió; L85-L89, bloque [MC] (leído) | Aplicado: «L81-L83, decisión; L87 (L86), [MC] adoptada, `ENM-C` C-8 (C-7)»; en el prompt, el origen entre paréntesis | `PLAN` §2 (L-1, L-5); `PROMPT` L69, L124 | `DEV:L81-L87` y `DEV:L81-L86`: 0 en `PLAN` |
| H-CS.5 · RL-3 y guía 6 sin U-N7.3 | `ART:L396` y fila de la guía 6 en §4.1.1 | Aplicado | `PLAN` §4.1, §4.3 | 2 líneas con U-N7.3 antes de U-N12.2 |
| H-CS.6 · ruta C sin prerrequisitos | `ART` §4.3.3, «Ruta C» | Aplicado, con las horas SIN VERIFICAR | `PLAN` §4.4 | 1 |
| H-CS.7 · versiones y Agents SDK | `ART:L917` (T-N11.4.2), L919-L921 y «Versiones» de §5.4.1 | **En parte:** versiones de `ART` con su fecha; además del módulo `skills/method`, sigue SIN VERIFICAR la versión del estándar Agent Skills (`ART:L921`). En 9.3, mención, y la variante es la opción (d) | `PLAN` §8, §9.3 | «variante opcional» y el SIN VERIFICAR viejo: 0 |
| H-CS.8 · tres listas de preguntas | `PLAN` §9 sin PN-3, PN-4; pregunta 3 de `Redactor-Prompt.informe` §4 | Aplicado: 9.9 (Knowledge), 9.10 (PN-3), 9.11 (PN-4); `ART` §10 remite a `PLAN` §9 | `PLAN` §1, §9; `ART` §10 | PN-3, PN-4 y el Knowledge en `PLAN`: 1 cada uno |
| H-CS.9 · «completa y operativa» | `029:L27` leído; `ART` §7, línea C | Aplicado | `PROMPT` L50, L67 | «completa y operativa»: 1; «I0 a I5»: 1 |
| H-CS.10 · corregir el temario | `PROMPT:L79` literal; sin regla en `PLAN` ni en `ART` | Aplicado: la 2.0 fija; errata al expediente de la construcción; la presidencia resuelve; 2.x con control de cambios. El prompt no fija el número 0002, porque L83 dice «el que sigue al 0001» | `PLAN` §6.3; `PROMPT`, nota bajo la solicitud de la mesa | 1 en cada uno |
| H-CS.11 · qué responde el piloto | `ART:L239`; folio 012, decisión 2 (PP-4 al piloto) | Aplicado: el reparto de `ART`, más PP-4 | `PLAN` §6.1; `ART` §3.3 (etapa 1) y §10.1 («Reparto»); `PROMPT` L60 | «PP-2 y E8»: 0 |
| H-CS.12 · 80 frente a ~84 | `ART` §6 (80 A CONSTRUIR), 191 + 52 = 243 temas | Aplicado: una línea; las cifras de `EST` no cambian | `PLAN` §7 | 1 |
| H-CS.13 · siglas sin clave | V-EDL y V-PRO en `00-Nucleos-Y-Cohesion.md` §0 (L42-L49) y N10 §7.1; CON-3 en `ENM-C:L277` | Aplicado: clave de voces; H-N12.1 y K19 explicados; CON-3 se unió a CON-2. Además, los códigos en los roles de `ART` §3.3 | `PLAN` §3.4, §4.2, §6.2, §6.3, §11; `ART` §3.3, §8 | «Clave de voces» en `PLAN`; CON-3 en `PLAN` y `ART` |
| H-CS.14 · insumos y método | `ls ARTIFACTs/Temas`: 10 (N1 a N10); «Insumos para la segunda instancia» en 11 de 12, sin N10; `INI:L35` | **En parte:** L34 y L35 como pide. La regla del método sigue a `ART` §3.1: la pregunta identificadora abre la **definición** (parte 2). No abre la sección, que empieza con la línea «Marca PPS» (`PLAN` §5.1) | `PROMPT` L34, L35 y Reglas | 1 en cada uno |

## 2. Lo que no se tocó

- Las cifras de `EST`, en `PLAN` §7: ~77, ~245, ~84 y el total ≈ 19.600 quedan como aproximaciones declaradas (despacho).
- La versión de `ART` sigue en 2.0. Su control de cambios suma esta aplicación a la fila 2.0.
- En el prompt se conservó la voz de quien pidió. Los agregados van en primera persona o como regla impersonal, y las líneas literales de `029` y de `INI` siguen igual.
- Una dependencia anterior a esta mesa queda declarada, no corregida: U-N5.8 (guía 2) pide N6 y U-N8.4 (`ART:L781`). Ningún hallazgo la nombra.

## 3. Caracteres

Medidos con `wc -m`.

| Documento | Antes | Después |
| --- | --- | --- |
| `ART` | 231.950 | 233.706 |
| `PLAN` | 40.858 | 46.187 |
| `PROMPT` | 16.925 | 18.186 |

Sigue: jurado de la 2.0 · jurado
