| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador ENM-F |
| Corrige | — |
| Secciones leídas | ENM-F entero (L1-L200); carta 003 entera; carta 002 §1-§4 (ENM-F) y §5; `REV` §1-§2 bis; `PROV:L36-L42`; `PLAN` L94-L108, L200, L228, L341, L344-L345, L541, L546; N10 §5.1-§5.2; `ART` §0 (L40-L84), L305, L320, L340, L349, L373, L918-L928, L970, L1024-L1071, L1084, L1202-L1204; N11 y N12 (grep «casa»); `KAI-Chat`, `KAI-Build`, `KAI-Conv` y `V2` en las líneas citadas; `AIX/02-Cambio-De-Adaptador/` (README, Program.cs) y `AIX/_Comun` (opciones) |

Siglas: las de ENM-F (cabecera, L10). Rutas desde `/vm_ext/workspaces/workspace-dev`.

## Hallazgos

**H-ENM-F.1 · P1 · AJ-10 decidido, tratado como propuesta: Claude por la capa compatible, y el paquete oficial que lo evita quedó «SIN VERIFICAR».**
- Ancla E1: `REV:L32`: «Claude por su API […] Decidido por quien pidió»; ENM-F L157 lo marca «Adaptada» y L48 dice que `Anthropic` como oficial está «SIN VERIFICAR».
- Ancla E1 (oficial): https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp (2026-12-08): «As of version 10+, the `Anthropic` package is now the official Anthropic SDK for C#», y «The SDK provides an implementation of the `IChatClient` interface from the `Microsoft.Extensions.AI.Abstractions` library» (`client.AsIChatClient(...)`). NuGet: `Anthropic` 13.18.0 [E1: `api.nuget.org/v3-flatcontainer/anthropic/index.json`].
- Ancla E1: la misma Anthropic dice de la capa compatible: «not considered a long-term or production-ready solution for most use cases» (…/libraries/openai-sdk).
- **Impacto:** se cambia una decisión de quien pidió con un motivo («no hay adaptador nativo verificado») que una fuente oficial desmiente. El pasante aprende como camino a Claude el que su proveedor desaconseja.
- **Corrección:** Claude por `Anthropic` (`AsIChatClient`), con versión fija y fuente; la capa compatible queda como contraste en una línea. Borrar la propuesta 6 como «Adaptada»: es aplicación de AJ-10.

**H-ENM-F.2 · P1 · EJ-N12.25 no es un «cambio de adaptador», y la vía /v1 contra Ollama es la que ya falló.**
- Ancla E2: `PLAN:L100` y `REV:L32`: «el ejemplo de cambio de adaptador corre con […] tres proveedores». ENM-F T-N12.3.4 (L109): «un solo adaptador, `Microsoft.Extensions.AI.OpenAI`» para los tres.
- Ancla E1: `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Examples/02-Cambio-De-Adaptador/README.md:L32` («por `/v1`, "no (por /v1 no llega)"» para `num_ctx`) y L42: «el pedido por /v1 con tope de salida no respondió en 600 s; sin reintento» (la única corrida medida de esa vía).
- **Impacto:** el ejemplo cambia de endpoint, no de adaptador, y la prueba de «sólo la raíz nombra el adaptador» queda trivial (hay uno solo). Contra Ollama por /v1 se pierde `num_ctx` sin aviso (truncado posible, no verificable).
- **Corrección:** tres adaptadores detrás del mismo puerto: OllamaSharp (nativa) para el servidor Ollama local, `Microsoft.Extensions.AI.OpenAI` para Gemini y `Anthropic` para Claude. La tabla «qué viaja por cada proveedor» sale de ahí. Esto también cumple el «cambio de adaptador» que motiva la propuesta 7.

**H-ENM-F.3 · P1 · Nadie enseña a montar el servidor Ollama local (AJ-4), y la remisión a U-N6.2 no sostiene.**
- Ancla E1: ENM-F L51 y L66 remiten a U-N6.2. `ART:L1084`: «U-N6.2 Contenedores, imágenes, volúmenes | … | PostGIS en contenedor con volumen». No nombra Ollama; en `ART` fuera de N11/N12 «ollama» aparece sólo en L1438 (Docker Hub como registro).
- Ancla E2: `REV:L25` («que los pibes se monten ellos su propio servicio local»); `AIX/02-…/README.md:L42` (sin respuesta en 600 s con `qwen3.5:4b` en CPU).
- **Impacto:** la mesa de escritura tiene que decidir dónde va el montaje (imagen y versión, descarga de `qwen3.5:4b`, recursos mínimos, dirección por configuración). La marca 6 de V-NOV queda contestada con un ancla falsa.
- **Corrección:** un tema A CONSTRUIR, «Montar el servidor Ollama local en un contenedor» (imagen `ollama/ollama` con etiqueta fija de referencia 0.40.11, modelo, recursos y prueba de vida), con dueño explícito (U-N12.3 o una ficha de U-N6.2 vía integración) y la remisión corregida.

**H-ENM-F.4 · P2 · Gemini: la compatibilidad oficial no lista el SDK de .NET.**
- Ancla E1: https://aistudio.google.com/docs/openai (2026-12-08): «Gemini models are accessible using the OpenAI libraries (Python and TypeScript / Javascript) along with the REST API» y «Support for the OpenAI libraries is still in beta». ENM-F L109 recorta la cita a «using the OpenAI libraries».
- **Impacto:** se presenta como respaldado oficialmente un camino (el SDK .NET de OpenAI contra Gemini) que la página no cubre.
- **Corrección:** citar entera; «SDK .NET de OpenAI contra Gemini: SIN VERIFICAR hasta la corrida de la mesa de escritura (K-N11.2)».

**H-ENM-F.5 · P2 · Límites de Claude incompletos: la capa común manda `Temperature`.**
- Ancla E1: …/libraries/openai-sdk: `temperature`: «On Claude 4.7 and later models and Claude Mythos Preview, any value below 1 returns a 400 error»; `top_p` idem; `tool_choice` forzado «return a 400 error» en Opus 5.5, Sonnet 5.5 y otros.
- Ancla E1: `AIX/_Comun/MovilidadUrbana.Asistente.Comun/AI/OpcionesDelProveedor.cs:L31` (`options.Temperature ??= configuracion.Temperatura;`) y `…Pruebas/CapaDeOpcionesTests.cs:L27` (valor por omisión 0).
- **Impacto:** ENM-F L48 anuncia «dos límites que el pasante va a ver», pero el primero que va a ver es un 400 por temperatura. Que la API nativa tenga la misma restricción: SIN VERIFICAR.
- **Corrección:** sumar temperatura, `top_p` y `tool_choice` a la tabla de «qué cambia entre proveedores», y que la configuración por proveedor no fije temperatura para Claude.

**H-ENM-F.6 · P2 · El token de capas modifica el sistema de diseño V2, que es de N4.**
- Ancla E2: ENM-F L49 y T-N12.9.3 (L95): «Suma un token por capa […] sobre la escala de V2». `V2:L227`: «Lo que no está tokenizado: tipografía, espaciado, `z-index` y breakpoints»; `PLAN:L345`: «Toda interfaz usa el sistema de diseño V2 (AJ-6)», cuya unidad es de N4 (`REV:L28`).
- **Impacto:** N12 define una pieza del sistema de diseño que es de otra guía: dos dueños de la escala de capas.
- **Corrección:** el token de capas va como pedido a la unidad V2 de N4 (lo integra la presidencia con ENM-E); U-N12.9 lo usa y remite.

**H-ENM-F.7 · P2 · «La guía los cita» choca con «sin nombrarlos».**
- Ancla E1: `PROV:L40`: los conocimientos privados «se leen y su contenido se traslada con ejemplos propios, sin enlazarlos ni nombrarlos». ENM-F L101: «la guía los cita como criterio, con el aviso» (apoyado en `PLAN:L541`, 9.8). Los textos «listos para integrar» de T-N12.9.1-5 llevan anclas `KAI-Chat:L…`.
- **Impacto:** la mesa de escritura puede trasladar a la guía el nombre del conocimiento privado. No hay enlace ni PushDispatch en el texto: no llega a P0.
- **Corrección:** declarar que en la guía el aviso se dice «criterio en borrador, sin aplicación en un segundo sistema», sin nombre del conocimiento; las anclas `KAI-*` quedan sólo en `ART`.

**H-ENM-F.8 · P2 · La propuesta 7 se rechaza con un ancla que no dice eso.**
- Ancla E1: ENM-F L158: «lo existente no se modifica (`PLAN:L341`)». `PLAN:L341`: «Lo existente se cita con ruta y revisión, sin copiarlo».
- **Impacto:** el motivo es defendible, pero la cita está reescrita.
- **Corrección:** citar literal: EJ-N12.2 se cita y no se copia; EJ-N12.25 lo cita como antecedente de dos adaptadores (ver H-ENM-F.2).

**H-ENM-F.9 · P3 · El barrido cuenta líneas como «veces» y omite algunas.**
- Ancla E1: `grep -c -i casa` da 17 líneas en N11 y 6 en N12, con 21 y 7 ocurrencias. Fuera de la tabla de F-1 quedan N11 L100, L322-L323, L331, L342, L345-L346, L355 y L357 («Ollama en la casa»), y N12 L345.
- **Impacto:** casi todas están en desacuerdos, propuestas o fuentes, pero «Ollama en la casa» y «lo que ya hay en la casa» no entran en los patrones de la regla de traducción.
- **Corrección:** decir «líneas» y sumar una fila genérica: «la casa» → «los ejemplos de referencia» en cualquier otro uso.

**H-ENM-F.10 · P3 · Las cuentas de §6 quedan a medias.**
- Ancla E1: `ART:L1204`: «**A CONSTRUIR** (80)»; con EJ-N12.25 y EJ-N12.26 son 82, y ENM-F L136 no lo dice. `PLAN:L200` ya dice «Con la 2.1 suma la consola conversacional en el panel (AJ-7) y tres proveedores por configuración (AJ-10)»; ENM-F L176 lo propone otra vez.
- **Corrección:** «(80)» pasa a «(82)», o lo deja a la integración; en `PLAN:L200` sólo cambia el «8».

**H-ENM-F.11 · P3 · Anclas corridas.**
- Ancla E1: los cortes de V2 (991.98, 768 y 560) están en `V2:L234-L235`, no en L227/L232. «Un nombre de clave por dato» está en `KAI-Build:L237` (E-4), no en L454-L458; y «la clave sólo por variable» está en L279 (R6) y L454, no en L237.
- **Corrección:** reanclar.

**H-ENM-F.12 · P3 · Una pregunta identificadora con dos conceptos (V-NOV).**
- Ancla E1: T-N12.9.1 (L93): «¿Qué pieza de la consola dice sobre qué pantalla pregunto, y cuál cuánto confiar en la respuesta?». Pregunta por el chip de contexto y por el rótulo de origen a la vez.
- **Corrección:** una pregunta por el rótulo de origen, que es el concepto del título; el chip queda como pregunta guía.

## Anclas verificadas

| Grupo | Abiertas | Sostienen | Nota |
| --- | --- | --- | --- |
| `REV` L25, L29, L32 | 3 | 3 | |
| `PLAN` L94, L97, L100, L200, L228, L344, L541, L546 | 8 | 8 | |
| `PLAN:L341` | 1 | 0 | H-ENM-F.8 |
| `PROV` L38, L40, L42 | 3 | 3 | |
| `ART` L305, L320, L340, L918, L926, L928, L1024, L1032, L1043, L1061, L1069, L1071, L1202, L1204 | 14 | 14 | |
| `ART`: `grep -c` de U-N12.9, T-N12.9., EJ-N12.25/26, T-N12.3.4 = 0 | 1 | 1 | |
| U-N6.2 (`ART:L1084`) como montaje de Ollama | 1 | 0 | H-ENM-F.3 |
| `KAI-Chat` L19, L189, L234, L244, L248, L287, L305, L309, L328, L330-L335, L376-L378, L389 | 12 | 12 | |
| `KAI-Build` L19, L234, L273, L279, L459 | 5 | 5 | |
| `KAI-Build` L237, L454-L458 (para lo que se les atribuye) | 2 | 0 | H-ENM-F.11 |
| `KAI-Conv` L279, L284 | 2 | 2 | |
| `V2` L232 (z-index) · L227 (cortes) | 2 | 1 | H-ENM-F.11 |
| `AIX/02` README L3, L14, L24, L42, L48-L55; `Program.cs:L3-L4`; `Directory.Packages.props:L24`; `AIL` L131, L1374 | 9 | 9 | Lab-Documentos @ `19fa5b9` |
| N11/N12, «casa» 17 y 6 | 1 | 0 | H-ENM-F.9 |
| `ls ARTIFACTs/Temas/`; `grep` de chat en `04-…` = 0 | 2 | 2 | |
| NuGet: M.E.AI.OpenAI 11.0.1, M.E.AI 11.0.1, `Anthropic` 13.18.0; `git ls-remote` de Ollama, v0.40.21 la última | 4 | 4 | |
| URL: docs.ollama.com/api/openai-compatibility; aistudio …/docs/openai; …/docs/terms («Effective March 23, 2026» y las tres citas); platform.claude.com …/openai-sdk (redirige a …/cli-sdks-libraries/libraries/openai-sdk, `status: stable`); learn.microsoft.com …/microsoft-extensions-ai (2026-09-15) | 5 | 5 | Gemini: cita recortada (H-ENM-F.4) |
| **Total** | **75** | **69** | |

Lo privado: en ENM-F no hay enlaces a `IA.Knowledge.Base`, ni PushDispatch, hosts, MyAI o «de la casa» en el texto para las guías [E1: `grep -n -i` sobre ENM-F]. Los datos son inventados y van ILUSTRATIVOS. No hay P0.

## Lo que revisé y está bien

1. **El aviso de datos de Gemini (F-5).** Las tres citas y la fecha de vigencia coinciden con https://aistudio.google.com/docs/terms (2026-12-08).
2. **La resolución del desacuerdo 1.** Que la consola no escriba y que la aprobación viva en la pantalla del producto cumple `KAI-Conv:L284` (CD-6) y `KAI-Chat:L287` sin romper U-N12.5 (`ART:L1032`).
3. **Ids y versiones.** Los ids nuevos no existen en `ART`. Las versiones vigentes (11.0.1, 0.40.21) y las de referencia (10.11.0, 0.40.11) coinciden con NuGet, con `git ls-remote` y con `Directory.Packages.props:L24`.

Sigue: aplicación · aplicador ENM-F
