| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador ENM-F |
| Insumos | carta `EXP2/evidencia/004` y `002` §1-§3; ENM-F 1.0 (L1-L200); su refutación (12 hallazgos) |

Rutas desde `/vm_ext/workspaces/workspace-dev`; siglas, las de ENM-F (L10). Toda URL se abrió el 2026-12-08.

## Hallazgos

| Hallazgo | Verificación | Decisión | Cambio | Comprobación |
| --- | --- | --- | --- | --- |
| H-ENM-F.1 · Claude por la capa compatible | Abrí …/sdks/csharp: «As of version 10+, the `Anthropic` package is now the official Anthropic SDK for C#» y la implementación de `IChatClient` (`AsIChatClient`). NuGet `Anthropic` 13.18.0. `REV:L32` dice «Decidido por quien pidió» | Aplicar | Desacuerdo 2 reescrito; propuesta 6 pasa a «Adoptada» (aplicación de AJ-10); fila .NET de §2; F-7 suma `Anthropic` 13.18.0 sin versión de referencia | `grep` ya no tiene «SIN VERIFICAR» sobre el SDK oficial |
| H-ENM-F.2 · un solo adaptador; `/v1` contra Ollama | `AIX/02-…/README.md:L32` («por /v1 no llega») y L42 («no respondió en 600 s»); `Program.cs:L3-L4` | Aplicar | T-N12.3.4 pasa a «Tres proveedores, tres adaptadores, un puerto»: OllamaSharp (nativa), `M.E.AI.OpenAI` (Gemini), `Anthropic` (Claude). Tabla de configuración: `IA__Proveedor` elige el adaptador, endpoint nativo `http://localhost:11434` (`ConfiguracionDelModelo.cs:L28`), sin clave para Ollama. EJ-N12.25 nombra «los tres adaptadores». F-7 suma OllamaSharp 5.5.0 de referencia (`Directory.Packages.props:L32`), 5.5.2 vigente | `grep -n 'un solo adaptador'` = 0 |
| H-ENM-F.3 · nadie monta el servidor Ollama local | `ART:L1084`: U-N6.2 es «PostGIS en contenedor con volumen»; `grep -n -i ollama` en `ART` fuera de N11/N12 sólo da L1438. `grep -c T-N12.3.5` en `ART` = 0; etiqueta `ollama/ollama:0.40.11` en Docker Hub (HTTP 200) | Aplicar | Tema nuevo T-N12.3.5 «Montar el servidor Ollama local en un contenedor» (A CONSTRUIR), en U-N12.3, con U-N6.2 como prerrequisito; recursos mínimos SIN VERIFICAR; la guía 4 remite. Marca 6 de V-NOV y la fila `ART:L1024` de F-1 remiten a T-N12.3.5 | Ninguna remisión «U-N6.2» como montaje queda en el texto |
| H-ENM-F.4 · cita de Gemini recortada | Abrí aistudio.google.com/docs/openai: «Gemini models are accessible using the OpenAI libraries (Python and TypeScript / Javascript) along with the REST API»; «Support for the OpenAI libraries is still in beta»; no nombra .NET | Aplicar | Cita entera en T-N12.3.4; «SDK .NET de OpenAI contra Gemini: SIN VERIFICAR hasta la corrida de la mesa de escritura (K-N11.2)» | Cita literal igual a la página |
| H-ENM-F.5 · temperatura de Claude | Abrí …/libraries/openai-sdk: `temperature` «any value below 1 returns a 400 error»; `top_p` 400 salvo `0.99`; `tool_choice` forzado da 400 en Opus 5.5 y Sonnet 5.5, entre otros. `OpcionesDelProveedor.cs:L31` (`Temperature ??=`) y `CapaDeOpcionesTests.cs:L27` (0) | Aplicar | Fila `IA__Temperatura` en la tabla de configuración: sin valor para Claude, con la cita; los tres parámetros entran a la tabla «qué viaja» de EJ-N12.25; la API nativa, SIN VERIFICAR | Fila presente con cita literal |
| H-ENM-F.6 · el token de capas modifica V2 | `V2:L227` («no está tokenizado: … `z-index`»); `PLAN:L345`; `REV:L28` (AJ-6 en N4) | Aplicar | Desacuerdo 3 y T-N12.9.3: la capa usa el token de la unidad V2 de N4; F-6 suma «Pedido a la unidad V2 de N4»; EJ-N12.26 usa ese token | `grep -n token` sólo da usos y el pedido |
| H-ENM-F.7 · «la guía los cita» | `PROV:L40`: «sin enlazarlos ni nombrarlos» | Aplicar | «Borrador declarado»: en la guía, «criterio en borrador, sin aplicación en un segundo sistema», sin nombre; las anclas `KAI-*` son para `ART` | Texto ya no dice «la guía los cita» |
| H-ENM-F.8 · ancla de `PLAN:L341` reescrita | `PLAN:L341`: «Lo existente se cita con ruta y revisión, sin copiarlo» | Aplicar | Cita literal en la propuesta 7 y en el párrafo de EJ-N12.2, que EJ-N12.25 cita como antecedente | Cita igual a la fuente |
| H-ENM-F.9 · el barrido cuenta líneas como veces | Conteo propio: N11, 17 líneas y 21 ocurrencias; N12, 6 y 7. N11 L357 «Ollama en la casa»; L100, L322-L323, L331, L342, L345-L346, L355 y N12 L345 fuera de la tabla | Aplicar | F-1 dice «líneas (ocurrencias)»; «Ollama en la casa» en la fila de rótulos; fila genérica «la casa» → «los ejemplos de referencia» | Todas las líneas del conteo están cubiertas por una fila |
| H-ENM-F.10 · cuentas de §6 | `ART:L1204`: «**A CONSTRUIR** (80)»; `PLAN:L200` ya nombra AJ-7 y AJ-10 | Aplicar | F-6: «(80)» → «(82)», con la salvedad de la integración; §6 del documento: en `PLAN:L200` sólo cambia el «8» | Texto de F-6 y §6 |
| H-ENM-F.11 · anclas corridas | `V2:L232-L233` (z-index) y L234-L235 (cortes): sostiene. `KAI-Build:L455`: «un solo nombre de clave por dato» y `KAI-Build:L237`: «los secretos sólo por variable de entorno o almacén de secretos» | Aplicar en parte | Reanclé V2 (desacuerdo 3). Las anclas de `KAI-Build` (L237, L454-L458) sostienen lo que se les atribuye: se rechaza esa parte | `sed -n` de las líneas citadas |
| H-ENM-F.12 · pregunta con dos conceptos | T-N12.9.1 preguntaba por el chip y por el rótulo a la vez | Aplicar | Pregunta identificadora sólo por el rótulo de origen; el chip pasa a las preguntas guía de la Metodología | Una pregunta, un concepto |

## Cierre

- **Resultado:** 11 aplicados, 1 aplicado en parte (H-ENM-F.11), 0 rechazados enteros. Sin hallazgos de clase C ni decisiones reservadas a quien pidió: no hay «Preguntas abiertas».
- **Documento:** sección 9 «Control de cambios» (1.0 comisión, 1.1 esta aplicación) y última línea nueva. Cierra en 29.212 caracteres (`wc -m`). Pasa en un 22 % el rango de la comisión (14.000 a 24.000). Lo que suma son los textos que piden H-1 a H-5. No recorté nada que no pidiera un hallazgo.
- **Ids nuevos de la aplicación:** T-N12.3.5 (`grep -c` en `ART` = 0).
- **Investigación:** tres páginas abiertas (SDK de C# y capa compatible de Claude, compatibilidad de Gemini) y tres registros (NuGet, `git ls-remote`, Docker Hub). No queda nada de memoria: lo que no se abrió va SIN VERIFICAR.
- **Para la integración:** el dueño de T-N12.3.5 es N12, con U-N6.2 como prerrequisito. El pedido del token de capas tiene que cruzarse con ENM-E.

Sigue: integración de la versión 2.1 (fase 1134) · presidencia
