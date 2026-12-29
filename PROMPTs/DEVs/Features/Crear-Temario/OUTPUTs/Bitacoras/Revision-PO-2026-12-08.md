| Fila | Valor |
| --- | --- |
| Tipo | registro |
| Fecha | 2026-12-08 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Ajustes de quien pidió en su revisión de la versión 2.0 (insumo de la ronda 2.1)

## Índice

1. [Ajustes, con su texto literal](#1-ajustes-con-su-texto-literal)
2. [Lo que se propuso en la consola](#2-lo-que-se-propuso-en-la-consola)
3. [Estado](#3-estado)

## 1. Ajustes, con su texto literal

Son mensajes de quien pidió en la consola de workspace-dev-9d, el mar 2026-12-08. Las horas son las del transcripto, en −03:00.

| Id | Hora | Texto literal | Destino propuesto |
| --- | --- | --- | --- |
| AJ-1 | 14:26 | «vos sabes que estaria bueno agregar dos secciones sobre entityframework , la segunda de este referidos a herramientas y practicas de implemetnación como migración , una tercera sección de constraste implementando dao tradicional con propaga transacciones. y no estaria mal sumar anexos con tablas de consulta rapida para mapeos de entityframework, con eso cuando un desarrollador tiene que hacer un mapeo onetone o un onetomay estc, mira esa tabla. que opinas de incluir estos tema en la guia de arquitectura .net con arquitectura de dependencias clean, creo que se complementaria muy bien en esa guia» | Guía 1, N2: tres unidades (EF Core; herramientas y prácticas; contraste DAO con transacción propagada) y un anexo de mapeos |
| AJ-2 | 14:31 | «que opinas de incluir una guía adicional , que se base en las anteriores para lo que se esta haciendo en UICascaron - sabes porque los pibes de la practica supervisada , por lo menos en una extensión de ese proyecto van a necesitar hacer una aplicación tipo como la de la PoC de relevamiento vial - esa PoC la pense en función de este trabajo que tienen que hacer los muchos y por eso la elegi como tematica para desgranar ejemplos en esa tematica- esta guia deberia tratar la construcción de aplicaciones moviles en función de este framework - explicando fundamentos de maui y blazor hibrido, pero siempre mediante el framework - si queres coordinar con UICascaron para ver que podes tomar del trabajo que esta haciendo, o que va a hacer , asi cuando lo termine vos te nutris de ahí» | Guía 7, núcleo nuevo N13: aplicaciones móviles con UICascaron. Consulta 40 a UICascaron |
| AJ-3 | 14:33 | «trata tambien herencia en el mapeo con entitframework - las tres estrategias que hay» | Guía 1, N2: un tema con las tres estrategias de herencia de EF Core (una tabla por jerarquía, por tipo y por tipo concreto), además de su fila en el anexo de mapeos |
| AJ-4 | 14:4x | «no estoy muy seguro si abrir myai para que ellos tengan acceso a mi red - o pedirles que monten ellos un esquema similar, posiblemente les pida que los pibes se monten ellos su propio servicio local […] por ahora que quede como si ellos tuviesen un esquema similar al nuestro de servicios sin develar las cuestiones privadas nuestras `servidor local ollama ` si `de la casa` queda raro, como mucho se dice `servidor ollama hogareño` o homemade tambien» | Guías 4 y 6, y todo ejemplo con modelo local. MyAI no se expone. Cada pasante monta su propio servidor Ollama local. En las guías se dice «servidor Ollama local» (a lo sumo, «hogareño»), nunca MyAI, i9dev ni «de la casa». La dirección sale de la configuración |
| AJ-5 | 14:4x | «podriamos armar una guia adicional de infraestructura que incluya una red tailscale y el montaje de las apis de ia - pero eso lo vamos dejar para despues» | **Diferido** por quien pidió. No entra en la 2.1: queda como idea registrada |
| — | 14:4x | Sobre el gateway: «queda descartado si lo prohibe ellos, - pero para, porque prohibe claude code que es exactamente…» | Aclaración pedida, respondida en la consola. Lo prohibido es usar la suscripción como motor para otros. Un gateway con clave de API de organización está permitido. **Es sólo una idea para el material** (quien pidió, 14:5x: «esto ahora es solo una idea… que no la evalue [INFRA], estamos pensando nosotros en función del material teorico y practico que tenemos que crear»). No se le pasa a INFRA ni se evalúa como servicio |
| AJ-6 | 15:0x | «me queda un tema, y es sobre blazor interactive server , y me gustaria que el estilo que uses de diseño sea el mismo que el de pushdispatch […] estilos, botones, grillas, abms, asistentes, filtros, ordenamiento, paginados, menu laterales, menu o barra superior, tenemos conocimientos sobre eso […] incluso tendrias que tener un apartado sobre la integración de proyectos no .net con el uso de bundles js , que eso puede ser muy util para armar los mapas» | Guía 1, N4: la interfaz con el sistema de diseño V2 y el panel de control (`Template-HTML-Sistema-De-Diseno-V2`, `Template-HTML-Panel-De-Control` con Recorridos, `Template-Blazor-Interactive-Server-SDD-Default`, `-Sistema-De-Diseno-V2`, `-Componentes` y `-Panel-De-Control`). Una unidad de integración con proyectos no .NET por bundle JS (`Bundle-JS` 2.0), que amplía U-N4.6 y sirve al mapa de N9 (U-N9.4, Leaflet). Cuidado: `hdcm-dev/IA.Knowledge.Base` da 404 sin sesión (medido a las 15:0x), así que las guías públicas trasladan el contenido con ejemplos propios, sin enlazar los conocimientos. Esos conocimientos ya vienen ofuscados respecto de los productos de origen (`Bundle-JS`, «Verificación de ofuscación») |
| AJ-7 | 15:0x | «tendrias que incluir la experiencia de integración conversacional en el diseño de interfaz usuario que hicimos en pushdispatch, y creo que hay conocimiento sobre eso» | Guía 6 (N12), como diseño de interfaz: la consola o el asistente conversacional dentro del panel, con el mismo sistema de diseño V2. Fuentes: `AI-Layer-Chat-Console-Interface`, `AI-Layer-Console-Assistant-Building` y `AI-Layer-Conversational-Design` (N12 ya cita los dos primeros como borrador, PN-2). La guía 1 (N4) remite a esa sección, que es la dueña. Rige el mismo cuidado de AJ-6: el contenido se traslada, sin enlazar repos privados |
| AJ-8 | 15:1x | «sesiones de blazor interactive server y respati (usando controladores segun los standares .net con dto mapeo) ? eso esta incluido como sesiones de la guia de arquitectura .net?» | Ya están: Blazor Interactive Server en N4 (8 unidades) y REST en N3 (7 unidades, 24 temas), los dos en la guía 1. Faltan dos cosas: (a) los controladores como realización principal, porque hoy el temario sigue a Microsoft («Minimal APIs para proyectos nuevos», `MS-APIS`, T-N3.1.2) y deja los controladores como alternativa; la decisión es de quien pidió, y se recomienda controladores como principal con Minimal APIs como contraste; (b) un tema propio de DTO y su mapeo (dónde vive cada modelo, mapeo a mano o con generador, errores típicos), ligado a U-N1.9 y al anexo de mapeos de AJ-1. **(a) decidido por quien pidió (15:1x: «si me parece bien»):** controladores como realización principal en la guía 1, y Minimal APIs como contraste en un tema, con la recomendación de Microsoft dicha tal cual |
| AJ-9 | 15:1x | «pone una sesión en la guia de arquitectura .net - fundamentos de registro de servicios, inyección de dependecias, mas que anada analiza lo relacionado a la estructura el Program.cs como registran los servicios . es muy de netcore el concepto - eso es fundamental en .net para alguien que viene desde otros entornos» | Guía 1, N1: una unidad nueva, «El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios», temprano en la ruta (después de U-N1.1). U-N1.3 se queda con el porqué (inversión, composition root, ciclos de vida); la unidad nueva da el cómo de .NET. Temas propuestos: el host y `WebApplication.CreateBuilder`; las dos mitades de `Program.cs` (servicios y pipeline, donde el orden importa); registrar (por tipo, fábrica o instancia, `TryAdd`, servicios con clave, los `Add…` del framework); organizar por capa (`AddApplication` y `AddInfrastructure`, EJ-N1.7); resolver (constructor, `@inject`, `[FromServices]`, ámbitos en segundo plano; el service locator como antipatrón); configuración y opciones (enlace con U-N3.5); diagnóstico (`ValidateScopes` y `ValidateOnBuild`, errores provocados); y un contraste para quien viene de otros entornos, con sus fuentes oficiales. Marca PPS: esencial. Ejemplos: EJ-N1.3 existente, más el `Program.cs` comentado del caso, el mismo arranque en tres versiones y los errores provocados con su salida (A CONSTRUIR). Decidido por quien pidió |
| AJ-10 | 15:1x | Ante «¿sumo Gemini, con su nivel gratuito, como tercer proveedor del ejemplo de cambio de adaptador de la guía 6, junto al servidor Ollama local y a Claude?», quien pidió responde «si» | Guía 6 (N12): el ejemplo de cambio de adaptador corre con tres proveedores por configuración: el servidor Ollama local, Gemini con su nivel gratuito (por su endpoint compatible con OpenAI) y Claude por su API. Se avisa que en el nivel gratuito Google puede usar los datos para mejorar sus productos: se usan sólo datos inventados, y las condiciones vigentes se verifican al escribir. Decidido por quien pidió |

## 2. Lo que se propuso en la consola

**AJ-1 y AJ-3, para N2 en la guía 1:**
- **EF Core:** el `DbContext`, el seguimiento de cambios, las relaciones, la herencia con sus tres estrategias (AJ-3) y la consulta. Amplía U-N2.1 y conserva sus identificadores.
- **Herramientas y prácticas:** migraciones (U-N2.3), la CLI `dotnet ef`, el *scaffold* desde la base, el registro del SQL y las pruebas contra PostGIS.
- **Contraste:** DAO con transacción propagada sobre Npgsql, frente a la unidad de trabajo de EF. Como tercera vía de referencia, el acto transaccional en el SP de `DataTier-DataBase-Layer-Acceso-NET` («Acto transaccional en el SP; 0 transacciones en .NET»).
- **Anexo de consulta rápida:** la tabla de mapeos de EF Core, en la carpeta de la guía 1.

Las versiones se verifican en la documentación oficial, con su fecha.

**AJ-2, la guía 7:**
- Es un núcleo nuevo, N13, sobre el framework UICascaron. Su material existe y está en borrador: `UICascaron-Framework/UICascaron/UICascaron/`, con 00 a 08, 99, `Developer-Guide.md`, `MAUI-Framework-Developer-Guide.md` y `Demo/`.
- El ejemplo RelevamientoVial «todavía no existe» y arranca después de la encuesta (`UICascaron-Framework/UICascaron/.github/profile/README.md:L28`, L38).
- Va como la última guía de la construcción, con una dependencia de la entrega de UICascaron registrada en la base de INFRA.

## 2 bis. Respuesta de UICascaron (consulta 40, 14:34)

Es lo que respondió la sesión UICascaron. Las fases las verificó la presidencia en `infra.tarea_fase` a las 14:34: 536, 537, 538 y 594 están pendientes, y la 540 en curso, todas de la tarea 81.

- **Lo que se puede citar hoy son los conceptos; la API, todavía no.**
  - La arquitectura está decidida: contenedor nativo MAUI estable, contenido Blazor WebAssembly aparte, firmado y actualizado por OTA con vuelta atrás, el puente de capacidades y el trabajo sin red con base local y outbox. Está en ADR-0001, Developer-Guide §4 y los capítulos 1 a 6 de `MAUI-Framework-Developer-Guide`.
  - Los documentos 00 a 08 y 99 están en borrador y no hay paquetes publicados. Se cita por commit: el framework está hoy en `e63fe48`.
- **Corrección de concepto para AJ-2.** El contenido **no es Blazor Hybrid** (`BlazorWebView`). Es Blazor WebAssembly publicado aparte y servido en un `HybridWebView` (02 §2; Developer-Guide §5.1). La app de captura se construye con UICascaron y no con Blazor Hybrid, por decisión del PO del 3/12, según UICascaron.
  - La guía 7 enseña lo que el framework usa: el contenedor MAUI, `HybridWebView` y Blazor WebAssembly. Blazor Hybrid entra como contraste en una línea.
  - Es una corrección técnica de la presidencia, que se le avisa a quien pidió.
- **Fundamentos que hacen falta, y dónde están.** Hoy no se enseñan en ningún lado: la guía del desarrollador sólo pide C#, .NET básico y git (Developer-Guide §2.2). Son ocho:
  1. MAUI, el contenedor: proyecto, `MauiProgram`, inyección de dependencias, ciclo de vida y permisos (cap. 4; 02);
  2. `HybridWebView` (02 §2);
  3. Blazor: componentes, ruteo, inyección de dependencias y publicación WebAssembly (Developer-Guide §5.2; ejercicio 8);
  4. el puente de capacidades (02; cap. 4);
  5. la OTA firmada (01; cap. 3; ejercicios 6 y 9);
  6. el trabajo sin red (cap. 5; Developer-Guide §5.4);
  7. la red y la sesión (07; cap. 6; ejercicio 10);
  8. las pruebas (04; Developer-Guide §7; ejercicios 2 a 4).
  En IA.Knowledge.Base no hay ningún conocimiento de MAUI/XAML ni de Blazor WebAssembly. Si los fundamentos de la guía 7 sirven de semilla para esos conocimientos, lo decide quien pidió.
- **RelevamientoVial:**
  - toma el mismo dominio de la PoC de Lab-Ideas y queda como ejemplo integrador, citado por commit;
  - es el paso 6 del plan de UICascaron y todavía no tiene repos ni fases;
  - mientras tanto, para los pasantes: la PoC mínima de `Demo/` hoy, la app externa de plantilla de la fase 537 y, cuando exista, EncuestaMovilidadUrbana;
  - que su servidor sea la API de la guía 1 no lo compromete UICascaron: lo fija el normalizado de su Fase Previa. Lo lleva como insumo, con la propuesta citada.
- **Canal opcional:** las fricciones de los pasantes con el framework pueden ir como reportes de consumidor a `UICascaron.Documentacion/Reportes/`. Lo decide quien pidió.
- **Dependencias en la base de INFRA** (se cargan cuando exista la fase de escritura de la guía 7):
  - de la fase 537 (T1-7: CI, paquetes 0.1.0, plantilla y app externa);
  - de la 594 (T1-12: tokens y guía de estilo), si la guía cubre estilo;
  - del cierre de RelevamientoVial, cuando INFRA dé de alta sus fases.

## 3. Estado

- **Consulta 40** (`infra.consulta`), abierta a las 14:32 a UICascaron y respondida a las 14:34 (§2 bis). Cerrada a las 15:43: quien pidió aprobó el Plan con la guía 7.
- **El OK** (2026-12-08 15:35, literal): «aprobado, no se si vos vas a ejecutar al prompt o le vas a dejar como tarea con sus fases para que INFRA te planifique la ejeución de sus fases - revisalo con INFRA y decime como lo van agestionar, por es muchisimo trabajo y tal vez lleve una, dos o tres semanas».
- **La ronda 2.1** es la primera fase de la construcción: la 1133 de la tarea 189 de INFRA (`Integracion-2/Fases-Construccion.md`). La dependencia de la guía 7 con la fase 537 de UICascaron ya está cargada.

Sigue: el plan de INFRA con fechas, y la ronda 2.1 (fase 1133) · presidencia
