| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N1 |
| Corrige | — |
| Secciones leídas | Carta 011 entera; `001` entero; `002` §1–§6; `003` entero; MAPA §0, §1, §2 (N1), §3, §4 (K1–K3), §5; N10 §3.2, §3.4, §3.5, §4, §5, §6; R1 §3; R6 §3; Plan y ARQ por línea |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | Cabecera (L1-L13); §3.2 (L265-L280); §3.3 (L282-L294). `Escalas-De-Juicio` §3.3 (índice) |
| Lo que cargué de ellas | Refutador último y a ciegas; todo hallazgo con clase de ancla; un `C` sólo funda una pregunta; filtro «Comportamiento no es restricción» (§3.3) |

# Refutación — N1 Arquitectura Clean en .NET y gestión de dependencias

Mismas siglas que el documento atacado (su L12). `N1` = `CT/OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md`; `P:` = `ia-db/indexes/` del Plan.

## Índice

1. [Hallazgos](#1-hallazgos)
2. [Anclas verificadas](#2-anclas-verificadas)
3. [Lo que revisé y está bien](#3-lo-que-revisé-y-está-bien)

## 1. Hallazgos

**H-N1.1 · P1 · E3.** La invariante del caso conducido contradice el Plan.
- **Ancla.** N1 L157 pide un `Tramo` que «no pueda existir con un código inválido», con la regla tomada de SigmaVial (L163). El Plan da el contraejemplo:
  - «Tramo dado de alta desde QGIS sin ruta o sin código; la base lo marca así hasta que se completa» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L83`);
  - la cuenta de técnico de QGIS escribe directo en la base (L81);
  - «parte de las reglas viven en la base» (`P:01_PLAN-CUERPO.md:L237`);
  - los datos se rechazan «según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`), y ese diccionario lo escriben los practicantes en la T3 (`P:01_PLAN-CUERPO.md:L339`).
- **Por qué cuenta.** El formato de 10 caracteres es comportamiento del sistema de referencia, no un requisito: es el filtro «Comportamiento no es restricción» (`Mesa` §3.3). Además, N10 deja el contenido de «tramo» a N2 y N9 (`N10:L111`).
- **Impacto.** El novel aprende que `Domain` es el único guardián de la regla. N2 y N9 van a enseñar lo contrario.
- **Dirección.** Que la regla de `Domain` salga del diccionario (A CONSTRUIR en T2/T3) o quede como ILUSTRATIVA. Enseñar qué regla vive en la base y por qué (QGIS), con un vínculo a N2.

**H-N1.2 · P1 · E2.** N1 dice «tal como la describe» Microsoft, pero enseña otra partición.
- **Ancla.** N1 L132 y L263: «la arquitectura Clean tal como la describe la guía de Microsoft». La guía de Microsoft tiene un solo *Application Core*, con «Entities, Aggregates, Interfaces…» (R6 §3.3), y eShopOnWeb, un proyecto `ApplicationCore` (R6 §3.5). N1 enseña `Domain` y `Application` separados (ARQ §8.3, L2413-L2421; EJ-N1.11).
- **Impacto.** El novel que abre la referencia [7] o eShopOnWeb no encuentra las capas del temario, y los autores leen el «estándar» de dos maneras.
- **Dirección.** Tabla de correspondencia Microsoft → ARQ → Plan (la T3 pide «dominio, aplicación», L339). Declarar la partición como adaptación de ARQ y del Plan.

**H-N1.3 · P1 · E2.** El C# que exige el Plan queda sin dueño.
- **Ancla.** K-N1.b (N1 L271) dice «ningún núcleo de MAPA §2 lo tiene asignado», pero MAPA lo asigna a N1: «.NET, C#, inyección de dependencias y ciclos de vida» (`00-Nucleos-Y-Cohesion.md:L94`). N10 lo declara esencial y agrega que «un fundamento que el Plan exige nunca va como opcional» (`N10:L209`, `L213`).
- **Impacto.** Un tema esencial (R1 §3, ítem 1) sale de su núcleo y se eleva a la integración. Para F2 es un hueco P1.
- **Dirección.** Una unidad de C# en N1, con su inventario (`TST` §2.2, L25-L36) y el material marcado A CONSTRUIR. No elevarla.

**H-N1.4 · P2 · E2.** El ancla del lector no dice lo que N1 afirma.
- **Ancla.** N1 L48 dice «practicante sin experiencia en .NET (`P:00_MASTER-INDEX.md:L91`)». L91 dice otra cosa: «Sin personal del organismo en .NET y PostgreSQL: la base técnica la arman los practicantes con guía». Habla del organismo, no del practicante.
- **Impacto.** Es una afirmación sostenida por un ancla que no la sostiene (`002` §5.1). El contenido sí lo cubre F2.
- **Dirección.** Anclar el nivel en `001:L15` (F2) y en MAPA §1.3.

**H-N1.5 · P2 · E2.** Nivel de noveles: hay temas que desbordan y no están marcados.
- **Ancla.** Unidades esenciales con temas que el compromiso de 60 h no nombra (`P:01_PLAN-CUERPO.md:L178`):
  - T-N1.6.3, `Contracts` y cliente remoto: ARQ lo liga al cliente remoto E-B (L2420) y lo móvil va al final (K14);
  - T-N1.2.3, Hexagonal, Onion y N capas;
  - T-N1.5.2, la salvedad Martin 2017;
  - T-N1.4.3, la variante de fábrica.
- **Además.** N1 L102 reduce la escala de N10 a esencial u opcional. Falta «complementario» (`N10:L210`).
- **Impacto.** Más carga de la que el compromiso pide, sin indicar qué se puede saltear (riesgo 7 de MAPA).
- **Dirección.** Nivel por tema, no sólo por unidad. Pasar esos temas a complementario u opcional.

**H-N1.6 · P2 · E2.** Hay preguntas identificadoras incompletas y una repetida (F7).
- **Ancla.** N10 pide, por tema, «la identificadora de cada concepto y al menos dos guías» (`N10:L195`).
  - La cadena de N1 (L86-L98) cubre 11 conceptos. Quedan sin pregunta Value Object, invariante, Business Rule, command frente a query, `Contracts`, LTS y `global.json`, y Hexagonal frente a Onion.
  - U-N1.8 no tiene preguntas guía (L213-L223).
  - Las preguntas 1 y 9 tienen la misma respuesta, la referencia entre proyectos. Por eso la 9 no discrimina (`N10:L89`, condición 2).
- **Impacto.** Hay conceptos que el lector no puede identificar con el método pedido.
- **Dirección.** Una pregunta identificadora con su «qué no es» por concepto. Rehacer la 9 en torno a la transitividad o a las carpetas (ARQ §8.2).

**H-N1.7 · P2 · E2.** Los temas no tienen la ficha de N10 §5.2.
- **Ancla.** Cada tema `T-…` debe sumar contenidos, preguntas, metodología y ejemplos (`N10:L191-L197`). En N1 los temas son viñetas sin esos campos: la metodología es un solo párrafo común (L104) y los ejemplos están en otra tabla (§5).
- **Impacto.** La segunda instancia tiene que reconstruir los campos y puede reconstruirlos de maneras distintas.
- **Dirección.** Que cada tema tenga sus campos o una remisión explícita: EJ-…, la pregunta y C1 con B y C.

**H-N1.8 · P2 · E2.** EJ-N1.14 da por resuelta la cuestión que K-N1.a eleva.
- **Ancla.** EJ-N1.14 dice «Composition root del panel y de la API» (L244). Un panel con su propio composition root nombra `Infrastructure`, y ARQ lo prohíbe al cliente del mismo proceso: «`Infrastructure`, `Domain` por fuera de `Application`» (L2421; L2424, «ningún cliente referencia `Infrastructure`»).
- **Impacto.** El ejemplo anticipa una decisión que N1 eleva y la toma contra su propia guía.
- **Dirección.** Describir EJ-N1.14 sin fijar quién compone, hasta que la integración decida.

**H-N1.9 · P2 · E2.** Hay agregados que nadie pidió.
- **Ancla.**
  - EJ-N1.16 fija en N1 la prueba de concepto de B y C, pero la integración es de NI y «NI decide qué ejemplos del caso de estudio se construyen» (`N10:L240`).
  - U-N1.5 evalúa con «una que se vio fallar (`Mesa` §3.3)» (L175). Ese filtro es de la mesa para cerrar defectos, no de la evaluación del novel; la DoD pide «regla en la capa de aplicación con pruebas unitarias» (`P:02_PLAN-ANEXOS.md:L239`).
- **Impacto.** Una decisión de NI tomada en un núcleo, y un criterio trasladado de otro caso sin medir.
- **Dirección.** Que EJ-N1.16 sea una propuesta a NI. Que la evaluación se ancle en la DoD; el rojo y verde, si queda, como criterio de la comisión.

**H-N1.10 · P2 · E2.** Un nivel justificado con un ancla que no lo dice.
- **Ancla.** U-N1.3 dice «sin DI no hay arquitectura limpia en ASP.NET Core: R6 §3.2» (L144). R6 §3.2 dice que las implementaciones «se cablean por inyección de dependencias en la *composition root*». Es un mecanismo, no una condición necesaria.
- **Impacto.** Una afirmación más fuerte que su fuente (`002` §5.1).
- **Dirección.** Anclar el nivel esencial en `P:01_PLAN-CUERPO.md:L230` y en ARQ L257.

**H-N1.11 · P3 · E1/E2.** Dos anclas corridas.
- **Ancla.**
  - `TAQ` L128 es «Dependency Inversion Principle»; la «Diferencia entre inversión… e inyección» está en L127 (`sed -n 125,130p`).
  - La URL de DI se publica hoy con la canónica `…/dependency-injection/overview` (WebFetch, 2026-12-06, metadato `canonicalUrl`). La cita y el `ms.date` 2026-01-26 coinciden.
- **Impacto.** Poco: tiempo de verificación.
- **Dirección.** Corregir la línea y citar la URL canónica.

## 2. Anclas verificadas

`ls` de todas las rutas «existentes» de §5 y de U-N1.4, U-N1.7 y U-N1.8 [E1]. Dieron OK 22 de 24: capturas L02, L03, L04, L09, L10, L11, L12, L23 y L24; `Conceptos-DI/Paso0-2`; `MyProject/.../Program.cs`; `.../Infrastructure/DependencyInjection.cs`; `MyProject/tests/Backend`; `Variantes/FabricaYResultado`; `LE/src/MovilidadUrbana.Web/Application/DependencyInjection.cs`; `ADR-plantilla-entorno.md`; `Microservicios-Guide.md`; los tres archivos de OEP. Dieron NO 2, tal como N1 declara: `ArquitecturaTests.cs` y `docs/adr/0003-capas.md` no están en el árbol local de LE (`59399ba`), pero `git ls-tree -r 1f02f40` los lista.

| Ancla de N1 | Resultado |
| --- | --- |
| ARQ L255-L258 (regla, inversión, DI, Seemann) | Coincide |
| ARQ L2405 «Solo las referencias entre proyectos…» | Coincide |
| ARQ L2424 nota ² (cliente único en el mismo proceso) | Coincide |
| ARQ L2722-L2724 (MediatR, AutoMapper, «agencias de gobierno») | Coincide |
| ARQ L13 SDK 10.0.400; L55 C# básico; L299 «Compilado sin captura» | Coincide |
| ARQ L467 (handler con `DbContext` no Singleton) | Coincide en paráfrasis |
| `P:01_PLAN-CUERPO.md:L229`, `L230`, `L237`, `L338`, `L339`, `L341` | Coinciden; L237 trae además «parte de las reglas viven en la base» (H-N1.1) |
| `P:02_PLAN-ANEXOS.md:L239` (DoD), `L386` (32 h) | Coinciden |
| `P:05_GLOSARIO-Y-REFERENCIAS.md:L65` (ADR), `L198` ([7]) | Coinciden |
| `P:00_MASTER-INDEX.md:L91` | **No sostiene** (H-N1.4) |
| `S:03_DOMINIO.md:L52`, `L57` | Coinciden con la fuente; su uso como regla, en H-N1.1 |
| `OEP/30-Organizacion-Interna/README.md:L28`; `OEP/99-Anexos/Referencias.md:L41`; `OEP/README.md:L93` | Coinciden |
| `LE/docs/adr/0003-capas.md:L16` en `1f02f40` (`git show`) | Coincide |
| `TAQ` L128 | Corrida una línea (H-N1.11) |
| R6 §3.2 «sin DI no hay…» | **No lo dice** (H-N1.10) |
| dotnet-core support policy (WebFetch, 2026-12-06) | Coincide: «.NET 10 \| November 11, 2025 \| … \| LTS \| Active \| November 14, 2028»; .NET 8 y 9, fin el 10-11-2026 |
| DI de learn.microsoft.com (WebFetch, 2026-12-06) | Coincide: «Scoped services aren't injected into singletons.»; `ms.date` 2026-01-26 |

## 3. Lo que revisé y está bien

1. Las cifras externas de K3 y de T-N1.1.1 (fechas de soporte de .NET 8, 9 y 10) coinciden con la página oficial abierta hoy y con ARQ L2717.
2. Las rutas de ejemplos existentes están, y EJ-N1.8 declara bien que existe sólo en el remoto: `git ls-tree` lo confirma.
3. K1 queda bien resuelta en su núcleo: tres anclas a la misma URL (`P:05:L198`, `OEP/99-Anexos/Referencias.md:L41`, R6 §3.1), y OEP L28 sostiene «describe sin prescribir». Lo que falta es la correspondencia de capas (H-N1.2).

Sigue: aplicación · aplicador N1
