| Fila | Valor |
| --- | --- |
| Tipo | aplicación de consistencia, 2026-12-08 |
| Autor | aplicador de consistencia de la 2.1 (carta `EXP2/evidencia/010`), fase 1135 |
| Entrada | `Integracion-21/Consistencia-2-1.md` (H-CS21.1 a H-CS21.14) |

# Aplicación de la consistencia de la 2.1

## 1. Hallazgos

| Hallazgo | Verificación | Decisión | Documento y sección | Comprobación |
| --- | --- | --- | --- | --- |
| H-CS21.1 | `PLAN` §9: «Rige la opción recomendada en cada punto, de 9.1 a 9.11»; en `ART` §10 seguían abiertas D-1 a D-6, P-ENM-A.2, PA-1, PN-1, PN-3, PN-4; §8 decía «lo decide quien pidió» | Aplicar | `ART` §10 (párrafo inicial y tabla «Respondidas»), §8 «Lo que no va en el repo» | `grep -c 'Quien pidió, en la revisión'` = 0; L-3 y L-4 siguen como propuesta (9.6) |
| H-CS21.2 | 9.8 (a) dice «los cita»; `PLAN` §5.7 «no se enlazan ni se nombran»; prompt L44 «se traslada… con ejemplos propios» | Aplicar: la regla de lo privado manda; la mitad del segundo sistema se conserva. Es lectura de la mesa: se avisa a quien pidió | `PLAN` §9 (nota); `ART` §10, PN-2 a respondidas | PN-2 en «Respondidas», con las dos mitades |
| H-CS21.3 | `grep -c V-MOV` en `ART` = 0; prompt L111, `PLAN` §6.2 la tienen | Aplicar | `ART` §3.3 «Roles», R-N10.8 (§5.9), §11 | `grep -c V-MOV` = 4 |
| H-CS21.4 | `PLAN` §4.3 RL-6 sin Entorno; U-N13.5 pide U-N6.2-3, U-N13.7 pide U-N6.1 y U-N6.6 | Aplicar (nota) | `PLAN` §4.3 y §5.4 (notas) | Filas aprobadas sin tocar |
| H-CS21.5 | `PLAN` §4.1: guía 7 «por definir», 76 unidades; `ART`: 37/9/8, 91; N13 «opcional» | Aplicar (nota) | `PLAN` §4.1 y §4.4 (notas) | Tabla y cuenta aprobadas sin tocar |
| H-CS21.6 | Prompt L12 y L48 «2.0»; L49 sin N13; L50 sólo ENM-A a C y N1 a N12; L51 sólo 0001 | Aplicar en la voz de quien pidió | Prompt, Contexto (L12, L48-L51) | `ls`: N13 con refutación y aplicación, ENM-D a F y `0002-Construccion-Guias/` existen |
| H-CS21.7 | Medido: §5 de `ART` 91 U y 313 T (2.0: 76 y 243); guía 1 37 y 123 (2.0: 31 y 92); temas nuevos 31+7+32; 97 AC (2.0: 80), 25 E\* | Aplicar (nota) | `PLAN` §7 y §8 (notas) | Cifras de `EST` y de la tabla sin tocar |
| H-CS21.8 | `ART` §8, ajuste 6, sin la regla; fuentes privadas en §0 y §5.1.5 | Aplicar | `ART` §8, ajuste 6 | El ajuste nombra §0 «Lo privado» y el barrido de G5 |
| H-CS21.9 | Anclas sólo `KB-…`/`KAI-…` en T-N4.3.4/5, T-N4.4.x, T-N4.9.x, T-N4.10.x, U-N12.9; prompt L142 «evidencia verificable» | Aplicar en parte: sin «criterio propio» suelto; lo sin ancla pública se demuestra con un ejemplo o va SIN VERIFICAR | `ART` §0 «Lo privado»; `PLAN` §5.5 (nota) | EJ-N4.19 a EJ-N4.21 y EJ-N12.26 existen en `ART` (`grep`) |
| H-CS21.10 | `ART` §4.1.1 fija U-N4.10/U-N9.4, T-N12.3.5 y N13 para U-N4.8 y U-N3.7 | Aplicar (nota con tabla) | `PLAN` §4.2 (nota) | Tres filas, tabla aprobada sin tocar |
| H-CS21.11 | «`ART` 2.0» en `PLAN` L141 a L526 (más de las seis citadas) | Aplicar (nota) | `PLAN` §4 (nota al inicio) | Rige la 2.1 desde el voto del jurado |
| H-CS21.12 | `PLAN` §2 bis, AJ-2 «no Blazor Hybrid (consulta 40)», aprobado 15:35; prompt L70 | Aplicar | `ART` §10, P-N13.1 a respondidas | Fila con ancla en el Plan, `REV` y el prompt |
| H-CS21.13 | `ART` §9: 60 temas, 80 AC, 25 de 243 | Rechazar acá: lo asienta el jurado, según el hallazgo | — | Dictamen de la 2.0 intacto |
| H-CS21.14 | Prompt L87 sólo «fase 537»; `ART` §4.1.1 y `PLAN` §6.3 suman la 594 | Aplicar | Prompt, Solicitudes, etapa 2 | `grep -c 594` = 1 |

Además: `ART` §12, fila 2.1, registra esta aplicación. Ninguna pregunta nueva va a §10: no hubo decisión de quien pidió por tomar. Los IDs no cambian (filas `| <ID> ` iguales antes y después, `diff`). `grep` de «de la casa», MyAI y PushDispatch en `ART` = 0.

## 2. Caracteres (`wc -m`)

| Documento | Antes | Después |
| --- | --- | --- |
| `ART` | 342.814 | 345.496 |
| `PLAN` (10 notas fechadas) | 60.275 | 64.726 |
| Prompt | 22.076 | 22.359 |

Sigue: jurado de la 2.1 · jurado
