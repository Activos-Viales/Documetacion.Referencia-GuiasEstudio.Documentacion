| Fila | Valor |
| --- | --- |
| Tipo | veredicto |
| Fecha | 2026-12-08 |
| Autor | jurado de la versión 2.1 (carta `EXP2/evidencia/011`), fase 1135 |
| Documento | `ART` 2.1, 1.737 líneas; anclas `ART:L<n>` de este estado |

# Veredicto del jurado sobre la versión 2.1

1. [Completitud contra REV](#1-completitud-contra-rev) · 2. [Orden](#2-orden) · 3. [Versiones](#3-versiones) · 4. [Consistencia](#4-consistencia) · 5. [Rechazos](#5-rechazos) · 6. [Restricciones](#6-restricciones) · 7. [Lo que no cambió](#7-lo-que-no-cambió) · 8. [Veredicto y deuda](#8-veredicto-y-deuda)

## 1. Completitud contra REV

Muestreé los 9 ajustes que entran. La tabla del crítico es cierta; sus anclas se corrieron una línea por H-CC21.5.

| Ajuste | Voto | Ancla en el estado final |
| --- | --- | --- |
| AJ-1 | RESPONDIDO | tres secciones y mermaid, `ART:L693-L707`; anexo `ART:L759-L776` |
| AJ-2 | RESPONDIDO | N13, `ART:L1232-L1290`; RL-6, `ART:L433`; P-N13.1, `ART:L1614` |
| AJ-3 | RESPONDIDO | T-N2.7.4, `ART:L746`; TPH, TPT y TPC, `ART:L767-L769` |
| AJ-4 | RESPONDIDO | T-N12.3.5, `ART:L1186`; `grep -ci 'myai\|i9dev\|pushdispatch\|de la casa\|hpdev\|i7infra'` = 0 |
| AJ-5 | Diferido, no entra | `ART:L1665`, L1683, L1735; `grep -ci tailscale` = 0 |
| AJ-6 | RESPONDIDO | U-N4.9, `ART:L842`; U-N4.10, L848; T-N4.9.x y T-N4.4.1 a .6, L857-L873 |
| AJ-7 | RESPONDIDO | U-N12.9, `ART:L1163` |
| AJ-8 (a) y (b) | RESPONDIDO | T-N3.1.2, `ART:L807`; T-N3.1.4, L809, con la cita de Microsoft tal cual; T-N3.1.5, L810; fila «Proyección a DTO», L775 |
| AJ-9 | RESPONDIDO | U-N1.10, `ART:L630`, marca esencial; T-N1.10.1 a .8, L646-L653 |
| AJ-10 | RESPONDIDO | tabla de configuración, `ART:L1216-L1222`; fuentes, L1706 |

Ningún id se perdió; temas: 243 → 313 (`comm`, 70 nuevos).

## 2. Orden

- **U-N1.10:** va después de U-N1.1 en la tabla (`ART:L629-L630`) y en la ruta de la PPS (`ART:L451`): núcleo en T3 y cierre (T-N1.10.4 y T-N1.10.7) después de U-N1.3, que es lo que pide su cierre.
- **N2:** la apertura de U-N2.7 pide U-N1.10 y T-N2.1.1, y va antes de T-N2.1.3. Su cierre pide U-N2.1 y U-N2.2, y va después. U-N2.8 va después de U-N2.3 y de U-N2.7 (`ART:L693`, mermaid).
- **N13** (`ART:L1238-L1245`): pide la guía 1 (U-N1.10, U-N2.1, U-N3.1, U-N3.3, U-N3.4, U-N3.6, U-N4.1, U-N4.6), la guía 2 (U-N5.2) y el complemento de Mapas (U-N9.5). Dentro de N13 no hay prerrequisitos hacia adelante.
- **Hallazgo O-1 · P3.** RL-6 (`ART:L433`) nombra de Entorno «U-N6.1 a U-N6.3 y U-N6.6». Pero U-N6.6 pide U-N6.5 (`ART:L1305`), y U-N6.5 pide U-N6.4 (`ART:L1304`). La nota de `PLAN` §4.3 lo copia. Edit: «U-N6.1 a U-N6.3 y U-N6.6» pasa a «U-N6.1 a U-N6.6».
- **Hallazgo O-2 · P3.** En T6–T7 (`ART:L454`), EJ-N1.20 pide U-N2.7 y U-N3.1 (`ART:L630`), pero va en una línea paralela al cierre de U-N2.7, en el mismo tramo y sin orden. Edit: «y al cerrarla EJ-N1.20» pasa a «y al cerrarla, después del cierre de U-N2.7, EJ-N1.20».

Son P3: ninguno queda en un tramo posterior.

## 3. Versiones

Las abrí el 2026-12-08:

| Qué | Dice `ART` | Medido |
| --- | --- | --- |
| EF Core | 10.0.12 de referencia, 10.0.16 vigente, 11.0.1 (`ART:L783`) | https://api.nuget.org/v3-flatcontainer/microsoft.entityframeworkcore/index.json: existen 10.0.12 y 10.0.16; las últimas son 11.0.0 y 11.0.1 |
| Npgsql | 10.0.3 pide «[10.0.4, 11.0.0)» y 10.0.4 pide «[10.0.15, 11.0.0)» (`ART:L784`) | el `.nuspec` de cada una da eso mismo. Existe la 11.0.0, sin mención (nit) |
| MAUI | `Microsoft.Maui.Controls` 10.0.20 → 10.0.130, y 11.0.20 la última (`ART:L1288`) | coincide en nuget.org. https://learn.microsoft.com/en-us/dotnet/maui/user-interface/controls/hybridwebview?view=net-maui-10.0: «enables hosting arbitrary HTML/JS/CSS content in a web view», monikers 9.0 a 11.0 |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/`, en beta (`ART:L1219`, L1226) | https://aistudio.google.com/docs/openai: la misma URL y «Support for the OpenAI libraries is still in beta while we extend feature support». En https://aistudio.google.com/docs/terms, «Effective March 23, 2026»: «Google uses the content you submit to the Services … to provide, improve, and develop Google products» |
| Ollama | 0.40.11 de referencia y 0.40.21 vigente (`ART:L1707`) | Docker Hub `ollama/ollama`: existen las dos (HTTP 200). La 0.40.21 es del 2026-12-04 y la 0.40.22 sólo tiene rc; https://docs.ollama.com/api/openai-compatibility: base local `http://localhost:11434/v1/` |
| Claude | `Anthropic`, «As of version 10+», vigente 13.18.0 (`ART:L1226`) | https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp: «As of version 10+, the `Anthropic` package is now the official Anthropic SDK for C#», y `BaseUrl` por omisión es `"https://api.anthropic.com"`. En nuget.org, la última es 13.18.0 |

**Hallazgo V-1 · P2.** `Anthropic` no tiene versión de referencia (`ART:L1226`). Está declarado, pero la restricción 4 pide que diga SIN VERIFICAR. Edit: después de «sin versión de referencia», agregar «(versión de referencia: SIN VERIFICAR hasta esa corrida; candidata 13.18.0, nuget.org, 2026-12-08)».

## 4. Consistencia

Entre `ART`, `PLAN` y el prompt: las 10 notas fechadas del `PLAN` están (L191, L211, L235, L258, L273, L323, L366, L510, L550 y L572), y el prompt ya dice 2.1, N13, ENM-A a ENM-F, el expediente 0002 y la fase 594 (P:L12, L49 a L51, L87).

**Hallazgo C-1 · P3.** El propósito de N13 (`ART:L1234`) todavía dice «el aviso a quien pidió queda pendiente», mientras P-N13.1 ya está en «Respondidas» (`ART:L1614`). Edit: esa frase pasa a «el aviso se dio en el Plan aprobado (P-N13.1, §10)».

## 5. Rechazos

Todos fundados:
- **H-CS21.13:** la carta del aplicador reserva §9 al jurado. Lo asiento en §8.
- **H-CS21.9, aplicado en parte:** no dejar «criterio propio» suelto aplica la regla «nada inventado» (carta 002, §2.1).
- **Fase 1133, aplicados en parte:**
  - H7 y H11 de `ENM-D`: EJ-N1.21 lo decidió quien pidió (`REV:L31`);
  - H-ENM-F.11: las anclas sostienen;
  - H-N13.5 y H-N13.6: las fases quedan sólo en las secciones de la presidencia, y `T02:L139` sostiene.

Ninguno entero.

## 6. Restricciones

Hay 0 violadas.
1. `INPUTs/` es del 2026-12-06 y `Establecer-Planificacion-Y-Temario.md`, del 12-07. `Mis-Devoluciones/` no existe en `CT/`. Del PO, sólo cambió el prompt.
2. `RG/`: sin commits del 08, igual a `origin/main`.
3. Datos ILUSTRATIVO (L-2, §10).
4. Las versiones están fijas, o en SIN VERIFICAR, salvo V-1, que se corrige con su Edit.
5. `grep` de la infraestructura privada da 0.
6. No hubo cómputo.
7. Hay tres proveedores por configuración, y los marcos que piden suscripción se estudian sin correrlos (`ART:L1059`).

## 7. Lo que no cambió

Lo que no cambió desde la 2.0 se rige por su veredicto (`Integracion-2/Veredicto-v2.md` §4): APROBADO CON DEUDA, con E-1 a E-3 aplicadas. Siguen D2 y D3, G2, D8, PQ y PP.

**Cifras de la 2.1** (H-CS21.13), recontadas sobre los 70 temas nuevos:
- **D3:** ningún tema nuevo queda sin pregunta propia. Siguen siendo 25, ahora de 313.
- **D2:** quedan sin «qué no es» T-N13.8.3 y T-N13.8.4 (`ART:L1281-L1282`). Son 62 de 313.
- **G2:** 97 A CONSTRUIR.

## 8. Veredicto y deuda

**APROBADO CON DEUDA.** Q1 a Q10 quedan como en la 2.0. Con las cifras de §7: Q2 y Q5 siguen PARCIAL y Q4 sigue RESPONDIDA.

| Id | Deuda | Dueño | Destino |
| --- | --- | --- | --- |
| V-1 | Edit de `Anthropic` (§3) | presidencia | `ART:L1226` |
| O-1, O-2, C-1 | Edits de §2 y §4 | presidencia | `ART:L433`, L454 y L1234; nota de `PLAN` §4.3 |
| §9 | Actualizar el dictamen con las cifras de §7 y anotar Npgsql 11.0.0 | presidencia | `ART` §9 y `ART:L784` |
| D2 y D3 | 62 temas sin «qué no es» y 25 sin pregunta propia | la construcción | etapa 2, G1 |
| G2 | 97 A CONSTRUIR | la construcción | etapas 2 a 4 |
| P-NODE.1 y P-ENM-D.1 | Node, y EF Core con Npgsql | la construcción | etapa 0 y piloto |
| P-ENM-A.1, P-ENM-A.3, P-ENM-D.2, P-N13.2 y P-N13.3 | Las preguntas abiertas de §10 | quien pidió | la nota de la 2.1 |

Sigue: resolución de la 2.1 · presidencia
