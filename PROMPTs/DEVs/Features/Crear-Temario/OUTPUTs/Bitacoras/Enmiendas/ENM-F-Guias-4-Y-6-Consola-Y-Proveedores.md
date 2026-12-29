| Campo | Valor |
| --- | --- |
| Ítem | ENM-F · guías 4 y 6: la consola conversacional, los tres proveedores y el servidor Ollama local |
| Fecha | 2026-12-08 |
| Autor | comisión constructora de ENM-F (carta `EXP2/evidencia/002`, §4), un agente con las voces de §2 |
| Corrige | `ART` 2.0: §4.1 (L305, L340), §5.4.1 (L918, L926, L928), §5.6.1 (L1024, tabla de unidades L1026-L1035, L1043, L1061, L1069, L1071, L1073) y §6 (L1202, L1204) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice (`grep -n '^#'`); §3.2 y §3.3 de `KB/Knowledge-Mesa-De-Expertos-A-Pedido.md`; `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3 |
| Insumos leídos | carta 002; `REV`; `PROV` §3; `PLAN` §2 bis, §4.1, §4.2, §5.3, §5.5, §9; N10 §4-§5; `ART` §0, §2, §4.1-§4.3, §5.4, §5.6; N11 y N12 por sección; `KAI-Chat`, `KAI-Build`, `KAI-Conv` por índice y sección; `AIX/02-…` |

Abreviaturas de la carta 002: `CT/`, `EXP1/`, `EXP2/`, `REV`, `ART`, `PLAN`, `KB/`. Además: `PROV` = `EXP2/actuaciones/001-providencia-contrato-de-la-construccion.md`; `N11`, `N12` = `CT/OUTPUTs/Bitacoras/Nucleos/11-…` y `12-…`; `AIX/`, `AIL` = las de `ART` §0 (Lab-Documentos @ `19fa5b9`, 2026-11-27, público); `KAI-Chat`, `KAI-Build`, `KAI-Conv` = `KB/Knowledge-AI-Layer-Chat-Console-Interface.md`, `…-Console-Assistant-Building.md`, `…-Conversational-Design.md` (privados: no se enlazan desde una guía); `V2` = `KB/Knowledge-Template-HTML-Sistema-De-Diseno-V2.md`.

# ENM-F — La consola conversacional en el panel, el cambio de adaptador con tres proveedores y el servidor Ollama local

## Índice

0. Cabecera (arriba)
1. [Alcance](#1-alcance)
2. [Voces y desacuerdos](#2-voces-y-desacuerdos)
3. [Lo que cambia, punto por punto](#3-lo-que-cambia-punto-por-punto)
4. [Propuestas evaluadas](#4-propuestas-evaluadas)
5. [Lo que no cambia y por qué](#5-lo-que-no-cambia-y-por-qué)
6. [Efecto sobre `Temas/` y sobre `PLAN`](#6-efecto-sobre-temas-y-sobre-plan)
7. [Fuentes](#7-fuentes)
8. [Lo que revisé y está bien](#8-lo-que-revisé-y-está-bien)
9. [Control de cambios](#9-control-de-cambios)

## 1. Alcance

| Ajuste | Texto de quien pidió | Qué decide | Puntos |
| --- | --- | --- | --- |
| AJ-4 | `REV:L25` | La IA local es un «servidor Ollama local» que monta cada pasante; ninguna guía nombra infraestructura propia; la dirección sale de la configuración (`PLAN:L94`, L106; `PROV:L40`, L42) | F-1 (barrido), F-2, F-4 (T-N12.3.5) |
| AJ-7 | `REV:L29` | La consola o el asistente conversacional dentro del panel, como diseño de interfaz, en N12, con el sistema de diseño V2; la guía 1 (N4) remite (`PLAN:L97`, L228, L345) | F-3, F-6 |
| AJ-10 | `REV:L32`, decidido | El ejemplo de cambio de adaptador corre con tres proveedores por configuración: servidor Ollama local, Gemini en su nivel gratuito por su endpoint compatible con OpenAI y Claude por API; aviso de datos y sólo datos inventados (`PLAN:L100`, L344, L546) | F-4, F-5, F-7 |

**Fuera:** AJ-5, diferido (`REV:L26`), y el gateway, «sólo una idea» (`REV:L27`; `PLAN:L103`).

## 2. Voces y desacuerdos

| Voz | Aportó | Objetó |
| --- | --- | --- |
| V-CAI | El dueño único de la consola en N12 (`PLAN:L228`), entre U-N12.2 y U-N12.8 | Que la consola decida la forma de la respuesta: la decide el código (`KAI-Conv:L279`, CD-1) |
| V-AGT | El cambio de proveedor prueba que el puerto aísla al caso de uso (`ART:L1042`) | Una consola que confirme escrituras (desacuerdo 1) |
| UX y flujo | Anatomía, estados, superficies, teclado y capas (`KAI-Chat:L237-L379`) | Anchos y capas distintos de V2 (desacuerdo 3) |
| .NET | Tres adaptadores detrás del mismo puerto `IChatClient`; la clave sólo por variable (`KAI-Build:L237`, L279) | Un solo adaptador por `/v1` para los tres (desacuerdo 2) |
| V-NOV | Leyó la cadena de F-3 y F-4 | Seis marcas (abajo) |

**Desacuerdos.**
1. **¿La consola escribe?** `KAI-Conv:L284` (CD-6): «El asistente no actúa ni dice que actúa», y `KAI-Chat:L287`: «Lo irreversible no se confirma en la consola». La guía 6 registra el bache con aprobación (`ART:L1032`; K-N12.3, `ART:L1069`) [E2 las dos]. **Resolución:** no chocan si la aprobación vive en la pantalla del producto. La herramienta de escritura arma la propuesta con argumentos del código (T-N12.5.3); la consola sólo ofrece el destino «Revisar y registrar», que abre el alta del panel con esos argumentos cargados, y la persona aprueba en el diálogo del sistema de diseño V2. La consola no tiene ningún control que escriba. Así se cumplen T-N12.5.3 y la regla de `KAI-Chat` [E2].
2. **¿Un adaptador por `/v1` para los tres, o uno por proveedor?** AJ-10 está decidido: «Claude por su API» y el ejemplo es «de cambio de adaptador» (`REV:L32`; `PLAN:L100`). Anthropic dice de su capa compatible que «is not considered a long-term or production-ready solution for most use cases» (https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk, 2026-12-08), y de su SDK: «As of version 10+, the `Anthropic` package is now the official Anthropic SDK for C#» y «The SDK provides an implementation of the `IChatClient` interface from the `Microsoft.Extensions.AI.Abstractions` library» (https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp, 2026-12-08) [E1]. Contra Ollama, la vía `/v1` no lleva `num_ctx` y su única corrida medida «no respondió en 600 s» (`AIX/02-Cambio-De-Adaptador/README.md:L32`, L42) [E1]. **Resolución:** tres adaptadores detrás del mismo puerto (T-N12.3.4). La capa compatible de Claude queda como contraste, en una línea.
3. **Anchos y capas.** `KAI-Chat:L376-L378` recomienda lateral desde 992 px, hoja inferior entre 576 y 991 px y pantalla completa debajo, y capas como tokens (L389, regla 6.2). V2 no tokeniza `z-index` ni los breakpoints (`V2:L227`): 50 topbar, 200 paneles de menú, 900 overlay de modal (L232-L233), y corta en 991.98, 768 y 560 px (L234-L235) [E2]. **Resolución:** la consola usa los cortes de V2 (lateral desde 992 px, hoja entre 561 y 991 px, pantalla completa hasta 560 px). La capa de la consola va entre la barra superior y los paneles de menú, para que el menú de sesión quede encima (CI-5, `KAI-Chat:L332`). La escala de capas es del sistema de diseño V2, cuyo dueño es N4 (`REV:L28`; `PLAN:L345`): el token de capas va como **pedido a la unidad V2 de N4**, que la presidencia integra con ENM-E; U-N12.9 lo usa y remite. El valor del token es ILUSTRATIVO (A CONSTRUIR).

**V-NOV marcó, y quedó así:** (1) «endpoint compatible con OpenAI» → «la misma forma de pedido que la API de OpenAI, así sirve el cliente de OpenAI» (sólo Gemini, T-N12.3.4); (2) «nivel gratuito» → servicios sin pago (*Unpaid Services*), como en las condiciones; (3) «proveedor», «adaptador» y «modelo» → definidos en T-N12.3.4; (4) «hoja inferior» → «panel que sube desde abajo» (T-N12.9.3); (5) «región viva» → definida en T-N12.9.4; (6) «¿quién monta el servidor Ollama local?» → el pasante, en un contenedor, con el tema T-N12.3.5 (F-4); U-N6.2 enseña contenedores con PostGIS y no nombra Ollama (`ART:L1084`).

**Declarado:** la guía 6 supone leídas la 4 y la unidad del sistema de diseño V2 de la guía 1.

## 3. Lo que cambia, punto por punto

### F-1 · Barrido de infraestructura propia y «de la casa» (AJ-4)

[E1: búsqueda de «casa», del nombre del servicio privado, de los nombres de host, de «hogare» y de «tailscale» en `ART:L889-L1074`, N11 y N12, 2026-12-08]. Todo, salvo «casa», da 0 coincidencias. «Casa» aparece en `ART` L918, L928, L970 y L1071; en N11, en 17 líneas (21 ocurrencias), y en N12, en 6 líneas (7 ocurrencias) [E1: `grep -c -i` y conteo por ocurrencia].

| Dónde | Dice hoy | Texto listo para integrar |
| --- | --- | --- |
| `ART:L918` (T-N11.4.3) | «Versión fija, la de la casa:» | «Versión fija, la de los ejemplos de referencia (`AIL` Anexo F):» |
| `ART:L928` | «se fija la versión de la casa; […] Sin versión de la casa, se fija la vigente» | «se fija la versión de referencia, la de los ejemplos que ya corrieron (`AIL` Anexo F); […] Sin versión de referencia, se fija la vigente» |
| `ART:L928` | «servidor Ollama 0.40.11, la de la casa, con `qwen3.5:4b`» | «servidor Ollama local 0.40.11, la versión con que corrieron los ejemplos de referencia, con `qwen3.5:4b`» |
| `ART:L1024` | «Modelo local con Ollama (`DEV:L223`; `AIL:L131`)» | «El modelo se elige por configuración: el servidor Ollama local, que cada pasante monta en un contenedor (T-N12.3.5), Gemini en su nivel gratuito o Claude por API (T-N12.3.4). Ninguno usa una suscripción de consumo como motor (`REV:L25`, L32)» |
| `ART:L1071` | «se fija la versión de la casa»; «Casa → nuget.org»; «Servidor Ollama: 0.40.11, la de la casa» | «se fija la versión de referencia»; «Referencia → nuget.org»; «Servidor Ollama local: 0.40.11, la de referencia» |

**Regla de traducción para la mesa de escritura (N11 y N12).** Los núcleos 1.1 no se reescriben: son bitácoras citadas por sección. Su texto pasa a la guía con esta regla:

| En el núcleo | En la guía |
| --- | --- |
| «la casa fija / usa / corrió» (versiones, Ollama: N11 L106, L228, L235, L243, L244; N12 L129-L133, L303) | «los ejemplos de referencia fijan / usan / corrieron» |
| «criterio / posición de la casa» (N11 L197, L228, L367; N12 L78); «una skill real de la casa» (N11 L290) | «criterio de la guía de referencia», con su ancla; «una skill existente», con ruta |
| «segundo servidor», «Ollama propio», «estación» (`AIX/02-Cambio-De-Adaptador/README.md:L3`, L24, L42); «Ollama en la casa» (N11 L357) | «servidor Ollama local». La guía cita el ejemplo por ruta, sin repetir esos rótulos |
| «la casa» en cualquier otro uso (N11 L100, L322-L323, L331, L342, L345-L346, L355; N12 L345) | «los ejemplos de referencia» |

### F-2 · El motor nunca es una suscripción de consumo (AJ-4)

- **Se conserva** `ART:L926`: «los que piden suscripción se estudian sin correrlos».
- **Se agrega** a la «Metodología» de §5.4.1: «Los ejemplos de la guía 4 que corren con modelo usan el servidor Ollama local o una clave de API del proveedor. Un agente de código con suscripción es una herramienta del pasante para su propio trabajo; nunca es el motor de una aplicación ni sirve a otros (`REV:L25`, L27; `PROV:L42`)».
- **Se agrega** a T-N12.1.3 (`ART:L1043`), después de «Endpoint y modelo por entorno»: «y el proveedor (T-N12.3.4); la dirección del servidor Ollama local también sale de la configuración (`REV:L25`)».

### F-3 · Unidad nueva U-N12.9: la consola conversacional en el panel (AJ-7)

[E1: `grep -c` en `ART` da 0 para `U-N12.9`, `T-N12.9.` y `EJ-N12.26`, 2026-12-08]. Va como fila nueva de la tabla de `ART:L1026-L1035`. En la lectura se ubica después de U-N12.2, y U-N12.8 la suma a sus prerrequisitos.

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N12.9 La consola conversacional en el panel: superficie, estados y operación | derivado de A · E1, E2 · C2, CTX-EXISTENTE | Montar en el panel de la guía 1 una consola con sus seis piezas y sus diez estados, sobre el sistema de diseño V2, operable con teclado, y mostrar que no escribe ni guarda texto en el navegador | U-N12.2; U-N4.1, U-N4.4, U-N4.7; la unidad V2 de N4 (id que fija la integración) | sin fuente en el Plan (N12 §1.1: `grep -c` en `FPT` da 0) | DoD 1 (un recorrido por estado ante un compañero); DoD 2 (pruebas de componente por estado); identificación | EJ-N12.26 (AC); de lectura, EJ-N12.18 y EJ-N12.19 (Er) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N12.9.1 Anatomía y rótulo de origen | Seis piezas: cabecera, chip de contexto, lista del diálogo, tarjeta de respuesta, sugerencias y compositor, cada una con lo que hace y lo que no hace (`KAI-Chat:L234-L244`). Cada respuesta lleva su rótulo de origen, «Respuesta fija» o «Redactado con IA: verificá» (L248) · no es una página de chat aparte: es un componente del panel, montado una sola vez en el layout (`KAI-Build:L234`, E-1) | ¿Qué pieza de cada respuesta me dice cuánto confiar en ella? |
| T-N12.9.2 Estados visibles | Vacío, pensando, redactando (sólo con streaming), respuesta, error, sin permiso, aclaración, IA apagada, consola apagada y conversación no disponible (`KAI-Chat:L296-L307`). Con la IA apagada la consola sigue útil con respuestas fijas y dice el motivo (L305; `KAI-Build:L459-L475`) · no es un indicador de carga eterno | ¿Qué ve la persona cuando el modelo no contesta o no está configurado? |
| T-N12.9.3 Superficies y capas sobre V2 | Lateral desde 992 px, hoja inferior (panel que sube desde abajo) entre 561 y 991 px y pantalla completa hasta 560 px. Todas leen un solo estado del hilo (CI-1, `KAI-Chat:L328`). La consola nunca tapa el menú de sesión (CI-5, L332); su capa usa el token que la unidad V2 de N4 define (desacuerdo 3) · no es un modal: el fondo sigue usable | Al abrir la consola en el teléfono, ¿qué queda alcanzable del panel? |
| T-N12.9.4 Teclado, foco y anuncio | Todo se opera con teclado; el foco va a un lugar definido después de cada acción; lo que llega se anuncia por una región viva, el aviso que el lector de pantalla lee sin mover el foco (CI-4, `KAI-Chat:L331`; §3.4) · no es accesibilidad «al final» | ¿Cómo se entera alguien que no ve la pantalla de que llegó la respuesta? |
| T-N12.9.5 Lo que la consola no hace | No escribe: el destino abre la pantalla del producto y allí se aprueba (desacuerdo 1). No arma rutas: un enlace sale del catálogo (CI-3, `KAI-Chat:L330`; `KAI-Build:L273`, R5). No guarda texto en el almacenamiento del navegador (CI-6, L333). El historial de la persona no es la traza del operador (CI-7, L334) · no es «un chat con permisos de administrador» | ¿Qué control de la consola podría guardar o borrar un dato, y por qué no existe? |

**Metodología.** Con B, la historia «como inspector quiero preguntar desde cualquier pantalla del panel por el estado del tramo» (ILUSTRATIVO), con un criterio de aceptación por estado. Con C, la tabla de estados de T-N12.9.2 es parte de la spec, y cada fila es un criterio con su prueba de componente (`KAI-Chat:L309`). Primero la consola con respuestas fijas y sin modelo; después el adaptador de T-N12.3.4. **Guías:** ¿qué pieza dice sobre qué pantalla pregunto? (el chip de contexto); ¿qué dice la consola cuando no pudo?; ¿qué modelo malo pasaría si queda el texto provisional? Uno que inventa a mitad de la redacción (CI-8, `KAI-Chat:L335`). Cierre: ¿cuándo no conviene? Sin turnos no hay consola (`KAI-Chat:L189`).

**Borrador declarado.** `KAI-Chat` y `KAI-Build` conservan su aviso de borrador (L19-L22 de cada uno; `PLAN:L541`, 9.8). En la guía, el aviso se dice «criterio en borrador, sin aplicación en un segundo sistema», sin nombrar ni enlazar el conocimiento (`PROV:L40`). Las anclas `KAI-*` de los textos de esta enmienda son para `ART`, no para la guía.

### F-4 · Temas nuevos T-N12.3.4 y T-N12.3.5, y ejemplo EJ-N12.25: tres proveedores por configuración (AJ-10, AJ-4)

[E1: `grep -c` en `ART` da 0 para `T-N12.3.4`, `T-N12.3.5` y `EJ-N12.25`]. Van en U-N12.3, después de T-N12.3.3. La guía de T-N12.1.2, «¿qué cambia al cambiar de proveedor?», remite acá. La guía 4, que también corre con el servidor Ollama local, remite a T-N12.3.5.

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N12.3.4 Tres proveedores, tres adaptadores, un puerto | **Proveedor**: quien sirve el modelo (el servidor Ollama local, Gemini o Claude). **Modelo**: el que contesta. **Adaptador**: la implementación de `IChatClient` que traduce el pedido (`AIL:L1374`). Uno por proveedor: OllamaSharp, por la API nativa de Ollama, que lleva `num_ctx` (`AIX/02-Cambio-De-Adaptador/Program.cs:L3`; README L32); `Microsoft.Extensions.AI.OpenAI` contra el endpoint compatible de Gemini, que la página oficial ofrece «using the OpenAI libraries (Python and TypeScript / Javascript) along with the REST API» y cuyo soporte «is still in beta» (aistudio.google.com/docs/openai): el SDK .NET de OpenAI contra Gemini queda SIN VERIFICAR hasta la corrida de la mesa de escritura (K-N11.2); y `Anthropic`, el SDK oficial de C#, con `AsIChatClient` (desacuerdo 2). La capa compatible de Claude es para «test and compare» y queda como contraste en una línea. Endpoint, modelo y clave van por variable, y la raíz de composición es el único archivo que nombra los adaptadores (`AIX/02-Cambio-De-Adaptador/README.md:L14`). Lo que cambia entre proveedores se ve, no se esconde: campos que viajan o se descartan, salida estructurada, latencia y los parámetros que un proveedor rechaza (tabla de abajo) · no es «cualquier modelo da lo mismo», ni una clave en `appsettings.json` | ¿Qué tengo que cambiar para que el mismo caso de uso hable con otro proveedor, y qué no tengo que tocar? |
| T-N12.3.5 Montar el servidor Ollama local en un contenedor (A CONSTRUIR) | Cada pasante monta su servidor (`REV:L25`): imagen `ollama/ollama` con etiqueta fija `0.40.11`, la de referencia [E1: etiqueta presente en Docker Hub, 2026-12-08], volumen para los modelos, descarga de `qwen3.5:4b`, dirección por configuración (T-N12.1.3) y prueba de vida antes de correr un ejemplo. Recursos mínimos: SIN VERIFICAR; la única corrida medida por `/v1` en CPU no respondió en 600 s (`AIX/02-…/README.md:L42`), así que la guía mide y declara los suyos. Prerrequisito: U-N6.2 (contenedores) · no es exponer el servidor fuera de la máquina del pasante, ni usar un servicio ajeno | ¿Cómo sé que mi servidor Ollama local está listo antes de correr el ejemplo? |

**Configuración del ejemplo** (los nombres de clave son ILUSTRATIVOS y siguen «un solo nombre de clave por dato», `KAI-Build:L454-L458`):

| Clave | Servidor Ollama local | Gemini, nivel gratuito | Claude por API |
| --- | --- | --- | --- |
| `IA__Proveedor` (elige el adaptador) | `ollama` → OllamaSharp | `gemini` → `Microsoft.Extensions.AI.OpenAI` | `claude` → `Anthropic` |
| `IA__Endpoint` | la que configure el pasante; por omisión `http://localhost:11434` (`AIX/_Comun/…/AI/ConfiguracionDelModelo.cs:L28`) | `https://generativelanguage.googleapis.com/v1beta/openai/` (aistudio.google.com) | la del SDK por omisión, `https://api.anthropic.com` (platform.claude.com, SDK de C#) |
| `IA__Modelo` | `qwen3.5:4b`, el de referencia (`ART:L1071`) | por configuración; el nombre vigente se verifica al escribir: SIN VERIFICAR | por configuración; el nombre vigente se verifica al escribir: SIN VERIFICAR |
| `IA__Clave` | no se usa: la configuración de referencia no tiene clave (`ConfiguracionDelModelo.cs`) | clave de Gemini, sólo por variable de entorno o almacén de secretos | clave de API de Claude, sólo por variable de entorno o almacén de secretos |
| `IA__Temperatura` | la de la capa de opciones (`AIX/_Comun/…/AI/OpcionesDelProveedor.cs:L31`) | ídem | **sin valor**: en la capa compatible, «On Claude 4.7 and later models and Claude Mythos Preview, any value below 1 returns a 400 error»; `top_p` también da 400 salvo `0.99`, y `tool_choice` forzado da 400 en Opus 5.5 y Sonnet 5.5, entre otros (…/libraries/openai-sdk). Que la API nativa por `Anthropic` tenga la misma restricción: SIN VERIFICAR |

| Id | Tema | Tipo | Estado | Carpeta propuesta | Qué demuestra | Esc. |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N12.25 | T-N12.3.4, T-N12.3.5, T-N12.1.2, T-N12.7.2 | puntual | AC | `Ejemplos/06-Capa-IA/EJ-N12.25-Tres-Proveedores/` | La propuesta de T-N12.3.2 («Anotá un bache en el km 3,2 del tramo T-12», ILUSTRATIVO) contra los tres proveedores, cambiando sólo variables: sólo la raíz de composición nombra los tres adaptadores (`grep`); la regla del dominio rechaza lo inventado con los tres; tabla de «qué viaja por cada proveedor» como `AIX/02-…/README.md:L48-L55`, con `num_ctx`, temperatura, `top_p` y `tool_choice`. Corre con cliente guionado sin red; las pruebas contra Gemini o Claude llevan categoría. Datos inventados | E2 |

EJ-N12.2 sigue siendo existente y de lectura: lo existente «se cita con ruta y revisión, sin copiarlo» (`PLAN:L341`). Muestra dos vías contra el mismo servidor, y su raíz de composición lo dice: «No es un cambio de proveedor» (`AIX/02-Cambio-De-Adaptador/Program.cs:L3-L4`) [E2]. EJ-N12.25 lo cita como antecedente de dos adaptadores (propuesta 7, §4).

### F-5 · Aviso de datos en el nivel gratuito (AJ-10)

- **Dice hoy** T-N12.7.2 (`ART:L1061`): «Qué datos llegan a qué modelo y dónde corre […]; en la guía, sólo inventados».
- **Se agrega:** «En el nivel gratuito de Gemini, las condiciones dicen que Google “uses the content you submit to the Services and any generated responses to provide, improve, and develop” sus productos, que “human reviewers may read, annotate, and process your API input and output”, y piden “Do not submit sensitive, confidential, or personal information to the Unpaid Services” (aistudio.google.com/docs/terms, vigentes desde el 23/3/2026, leídas el 2026-12-08). Por eso a Gemini sólo van datos inventados, nunca de SigmaVial ni del organismo (`PROV:L38`). Las condiciones vigentes se vuelven a leer al escribir la guía (`PLAN:L344`)».
- El mismo aviso, en una línea, abre `README.md` de EJ-N12.25.

### F-6 · Catálogo y cuentas

- **§5.6.1, tabla de unidades:** fila U-N12.9 (F-3). U-N12.3 suma T-N12.3.4 y T-N12.3.5, U-N6.2 a sus prerrequisitos y EJ-N12.25 a sus ejemplos. U-N12.8 suma U-N12.9 a sus prerrequisitos, y su EJ-N12.I incluye la consola.
- **EJ-N12.26** (AC, nuevo): U-N12.9 · integración parcial · `Ejemplos/06-Capa-IA/EJ-N12.26-Consola-Panel/` · la consola en el panel de la guía 1 con V2: las seis piezas, una prueba de componente y una captura por estado a 1280 y 390 px (`KAI-Chat:L309`), la capa con el token de la unidad V2 de N4 y el destino «Revisar y registrar» que abre el alta. Sin modelo, con respuestas fijas; con modelo, el adaptador de EJ-N12.25 · E1, E2.
- **§6:** en `ART:L1204`, «**A CONSTRUIR** (80)» pasa a «(82)» y «EJ-N12.20 a 12.24 y EJ-N12.I» a «EJ-N12.20 a 12.26 y EJ-N12.I»; si otra enmienda de la tanda cambia la cifra, la suma final la da la integración. La fila N12 (`ART:L1202`) no cambia. N12 queda con 19 existentes y 8 A CONSTRUIR.
- **§4.1:** `ART:L340`, guía 6, «8» pasa a «9», y en el mermaid de `ART:L320`, «8 u.» pasa a «9 u.». El total de `ART:L305` suma 1 por ENM-F; la cifra final la da la integración, con las otras enmiendas de la tanda.
- **Guía 1 (N4) remite** (`REV:L29`): una línea en la unidad V2 de N4: «La consola conversacional dentro del panel, con este mismo sistema de diseño, es de la guía 6 (U-N12.9)».
- **Pedido a la unidad V2 de N4** (desacuerdo 3): un token por capa sobre la escala de facto de `V2:L232-L233`, con un lugar para la consola entre la barra superior (50) y los paneles de menú (200). Lo integra la presidencia con ENM-E.

### F-7 · Versiones

- `Microsoft.Extensions.AI.OpenAI` y `Microsoft.Extensions.AI`: referencia 10.11.0 (`AIX/Directory.Packages.props:L24`; `ART:L1071`), vigente 11.0.1 [E1: `api.nuget.org`].
- OllamaSharp: referencia 5.5.0 (`AIX/Directory.Packages.props:L32`), vigente 5.5.2 [E1: `api.nuget.org`, 2026-12-08].
- `Anthropic` (SDK oficial de C#, «As of version 10+»): vigente 13.18.0 [E1: `api.nuget.org`, 2026-12-08]; sin versión de referencia, entra con la corrida de la mesa de escritura.
- Servidor Ollama local: referencia 0.40.11, imagen `ollama/ollama:0.40.11`, vigente 0.40.21 [E1: `git ls-remote --tags`; Docker Hub].
- Gemini: endpoint `v1beta`, «Support for the OpenAI libraries is still in beta». La capa compatible de Claude, que queda como contraste, figura como `stable`.

Rige K-N11.2 (`ART:L928`): se fija la versión de referencia, y la vigente entra con una corrida.

## 4. Propuestas evaluadas

| # | Propuesta | Decisión | Motivo y ancla |
| --- | --- | --- | --- |
| 1 | La consola en la guía 6, N12, con V2 (`REV:L29`) | Adaptada | Como unidad propia, U-N12.9: cinco temas de superficie que U-N12.2 no cubre; `KAI-Chat:L24-L28` separa superficie de contenido |
| 2 | Fuentes `KAI-Chat`, `KAI-Build`, `KAI-Conv` (`REV:L29`) | Adoptada | Se trasladan con el caso vial, sin enlazarlas (`PLAN:L108`) y con el aviso de borrador (9.8) |
| 3 | La guía 1 (N4) remite a la consola (`REV:L29`) | Adoptada | F-6; dueño único (`PLAN:L228`) |
| 4 | «Servidor Ollama local», «a lo sumo, hogareño» (`REV:L25`) | Adoptada sin «hogareño» | Un solo término (V-NOV). «Hogareño» queda permitido, pero no se usa |
| 5 | Gemini por su endpoint compatible con OpenAI (`REV:L32`) | Adoptada | Decisión 9.13; F-4 |
| 6 | Claude por su API (`REV:L32`) | Adoptada | Es aplicación de AJ-10, decidido: SDK oficial `Anthropic` con `AsIChatClient`; la capa compatible, en una línea, como contraste (desacuerdo 2) |
| 7 | Que el ejemplo de AJ-10 sea EJ-N12.2 | Rechazada | Dos vías contra un servidor (`Program.cs:L3-L4`); lo existente «se cita con ruta y revisión, sin copiarlo» (`PLAN:L341`). Va EJ-N12.25, con tres adaptadores, que cita EJ-N12.2 como antecedente |
| 8 | «Las condiciones vigentes se verifican al escribir» (`REV:L32`; `PLAN:L344`) | Adoptada | Leídas hoy, con cita (F-5); se releen en la mesa de escritura |
| 9 | El gateway con clave de organización (`REV:L27`) | No entra | Es idea de quien pidió, sin evaluación (`PLAN:L103`) |

Nueve: seis adoptadas, una adaptada, una rechazada, una no entra.

## 5. Lo que no cambia y por qué

- **U-N12.1 a U-N12.8 y sus temas** conservan ids y contenido. Sólo crecen T-N12.1.3 (F-2) y T-N12.7.2 (F-5), y U-N12.3 suma dos temas (regla 6 de la carta).
- **Marca PPS de N12: sin fuente en el Plan,** también en U-N12.9, T-N12.3.4 y T-N12.3.5. El Plan no nombra la IA en la aplicación (N12 §1.1, [E1]). La marca «esencial» de AJ-9 es de su unidad y no se traslada.
- **Todo ejemplo corre sin modelo,** con cliente guionado (`ART:L1024`). Gemini y Claude son opcionales; el camino sin costo es el servidor Ollama local.
- **N11 no gana unidades:** la consola y los proveedores son de la aplicación, dueño N12 (`ART:L349`).
- **`ART:L970`** («la cadena SDD de la casa») está en §5.5, fuera del barrido: se señala a la presidencia.

## 6. Efecto sobre `Temas/` y sobre `PLAN`

- **`CT/ARTIFACTs/Temas/`:** no hay documento de N11 ni de N12 [E1: `ls`, 2026-12-08]. `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` no nombra la consola [E1: `grep -n -i 'chat\|conversacional'` da 0]. La línea de remisión de F-6 va donde la integración ubique la unidad V2 de N4. El dueño de ese documento es ENM-E, y esta comisión no lo ve.
- **`PLAN`:**
  - §4.1 (`PLAN:L200`): guía 6, sólo «8» unidades pasa a «9»; «Qué hace» ya nombra la consola (AJ-7) y los tres proveedores (AJ-10).
  - §4.2 (`PLAN:L228`) y §5.5 (`PLAN:L344-L345`): ya están bien.
  - §8: suma `Microsoft.Extensions.AI.OpenAI`, OllamaSharp, `Anthropic` y la imagen `ollama/ollama`, con la regla de F-7.
  - §7: dos ejemplos AC más en la guía 6.

## 7. Fuentes

Internas: las de la cabecera y las siglas, citadas por línea en el texto.

Externas, oficiales, leídas el 2026-12-08 (las citas literales están en el texto):
- Ollama: https://docs.ollama.com/api/openai-compatibility (la vía `/v1`, que el ejemplo ya no usa para el servidor Ollama local).
- Gemini, compatibilidad: https://aistudio.google.com/docs/openai (redirige desde ai.google.dev).
- Gemini, condiciones: https://aistudio.google.com/docs/terms («Effective March 23, 2026»).
- Claude, SDK de C#: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp.
- Claude, capa compatible: https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk (a ella redirige …/docs/en/api/openai-sdk).
- `Microsoft.Extensions.AI`: https://learn.microsoft.com/en-us/dotnet/ai/microsoft-extensions-ai (actualizada el 2026-09-15): «Any .NET library that provides an LLM client can implement the `IChatClient` interface».
- Registros [E1]: `api.nuget.org`, `git ls-remote` de github.com/ollama/ollama y Docker Hub (`ollama/ollama`, etiqueta 0.40.11).

Investigación propia: seis páginas abiertas, tres más que el tope de R1, porque las prescribe la carta (§4, «Fuentes») o las pidió la refutación (el SDK de C# de Claude). El nombre de modelo de Gemini de la página no se pudo contrastar: SIN VERIFICAR (F-4).

## 8. Lo que revisé y está bien

1. **La regla de configuración ya existe.** T-N12.1.3 (`ART:L1043`) ya pide endpoint y modelo por entorno y nada en el repo. AJ-10 sólo le suma el proveedor; no hace falta otra regla.
2. **AJ-10 no choca con el dueño único.** `PLAN:L228` ya da la consola a N12, y el grafo de `ART:L373` ya tiene N4 → N12. U-N12.9 no agrega flechas.

## 9. Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora ENM-F | La enmienda, puntos F-1 a F-7 |
| 1.1 | 2026-12-08 | aplicador ENM-F | Aplica la refutación (`ENM-F-Guias-4-Y-6-Consola-Y-Proveedores.refutacion.md`): tres adaptadores y SDK oficial `Anthropic` (desacuerdo 2, F-4, propuesta 6); tema T-N12.3.5 de montaje del servidor Ollama local; cita entera de Gemini; temperatura, `top_p` y `tool_choice` de Claude; token de capas como pedido a N4; aviso de borrador sin nombrar el conocimiento; cita literal de `PLAN:L341`; barrido por líneas con fila genérica; cuenta (82); anclas de V2; pregunta de T-N12.9.1. Detalle en `ENM-F-Guias-4-Y-6-Consola-Y-Proveedores.aplicacion.md` |

Sigue: integración de la versión 2.1 (fase 1134) · presidencia
