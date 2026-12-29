| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N1 |
| Corrige | — |
| Secciones leídas | Carta 012 entera; `001` entero; `002` §1–§5; `003` entero; MAPA §0, §1, §2 (N1), §3, §4 (K1–K3, K14), §5; N1 entero; su refutación entera; N10 §3.2, §5.2, §5.4, §6.2 (L240); R6 §3; R2 §3 (fila «Plataforma .NET») |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | Cabecera (L1-L13); §3.2 (L265-L280); §3.3 (L282-L294) |
| Lo que cargué de ellas | Quien aplica verifica (§3.2); un `C` sólo funda una pregunta; la unidad de aplicación es el documento (§3.3); «Una prueba que no se vio fallar no cierra» es filtro de la mesa (L291) |

# Aplicación — N1 Arquitectura Clean en .NET y gestión de dependencias

Siglas como en N1 (su L12). `N1` = `CT/OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md`.

## Índice

1. [Hallazgos y decisiones](#1-hallazgos-y-decisiones)
2. [Comprobación posterior](#2-comprobación-posterior)

## 1. Hallazgos y decisiones

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N1.1 · P1 · E3 | `sed -n` sobre `P:05:L81`, `L83`, `P:01:L237`, `L339` y `P:02:L206`: coinciden literalmente («Tramo dado de alta desde QGIS sin ruta o sin código…», «parte de las reglas viven en la base», «según el diccionario», «diccionario v1»). `N10:L111` coincide | Aplicar | U-N1.4: objetivo, T-N1.4.2 (regla del diccionario, A CONSTRUIR; SigmaVial ILUSTRATIVO), nuevo T-N1.4.3 (qué regla vive en la base), rechazo pasa a T-N1.4.4; §3 pregunta 6 y mapa; EJ-N1.12; §6 (N7/T3, `S:`, N2, N9) | `grep -c 'no pueda existir con un código'` = 0; `grep -c 'código válido'` = 0 |
| H-N1.2 · P1 · E2 | R6 §3.3: «Application Core: Entities, Aggregates, Interfaces…»; R6 §3.5: `src/` con `ApplicationCore`; ARQ §8.3 (L2409-L2424) separa `Domain` y `Application` | Aplicar | T-N1.2.2: partición declarada como adaptación de ARQ y del Plan, con tabla Microsoft → eShopOnWeb → ARQ → Plan; K1 reescrita | «tal como la describe» queda una vez, en K1, y sólo en la negación («nunca … ni “tal como la describe”») |
| H-N1.3 · P1 · E2 | `MAPA:L94` = «.NET, C#, inyección de dependencias y ciclos de vida»; `N10:L209` (C# esencial) y `L213` («nunca va como opcional») coinciden; `TST` §2.2 = L25-L34 (`grep -n`) | Aplicar | Nueva U-N1.0 (inventario de `TST` §2.2, material A CONSTRUIR); §1.2; §2, desacuerdo 2; mapa; U-N1.1 y T-N1.1.3; K-N1.b resuelta en el núcleo; §8 | `grep -c 'ningún núcleo de MAPA'` = 0; `grep -c '^### U-N1'` = 9 |
| H-N1.4 · P2 · E2 | `P:00:L91`: «Sin personal del organismo en .NET y PostgreSQL…»; habla del organismo | Aplicar | §1.3, actores: lector anclado en `001:L15` y MAPA §1.3 | `grep -c 'MASTER-INDEX.md:L91\`, vía'` = 0 |
| H-N1.5 · P2 · E2 | `P:01:L178` no nombra `Contracts`, Hexagonal/Onion, Martin 2017 ni fábricas; `N10:L210` define «complementario» y N1 lo omitía; K14 en MAPA | Aplicar en parte | §4: escala de tres grados y nivel por tema; T-N1.2.3, salvedad de T-N1.5.2 y variante de T-N1.4.4 → opcional. T-N1.6.3 no se pasa a opcional: queda «sin fuente hasta K-N1.a» (`N10:L213`), porque si el panel consume la API es cliente remoto (ARQ L2420, L2448) | Tabla «Ficha de cada tema»: los cuatro temas con su nivel |
| H-N1.6 · P2 · E2 | `N10:L195` exige identificadora por concepto; la cadena tenía 11; preguntas 1 y 9 tenían la misma respuesta; U-N1.8 sin preguntas guía | Aplicar | §3: la pregunta 9 se rehace sobre la transitividad (ARQ L2407); tabla de conceptos de apoyo (LTS y `global.json`, Value Object, Business Rule, Invariant, Command frente a Query, `Contracts`, Clean/Hexagonal/Onion); U-N1.8 con preguntas guía (ARQ L2488). Lo que distingue Hexagonal de Onion queda SIN VERIFICAR | Cada fila con fuente de ARQ o R6 |
| H-N1.7 · P2 · E2 | `N10:L193-L197` pide contenidos, preguntas, metodología y ejemplos por tema; en N1 eran viñetas | Aplicar | §4: tabla «Ficha de cada tema», con remisiones por tema | 26 filas: una por tema (T-N1.0.1 y T-N1.0.2 juntos) y una para U-N1.8 |
| H-N1.8 · P2 · E2 | ARQ L2421 y L2424 («ningún cliente referencia `Infrastructure`») coinciden | Aplicar | EJ-N1.14 sin fijar quién compone; K-N1.a lo menciona | `grep -c 'Composition root del panel y de la API'` = 0 |
| H-N1.9 · P2 · E2 | `N10:L240` («NI decide qué ejemplos…»); filtro «Una prueba que no se vio fallar no cierra» en `Mesa` L291, de la mesa; DoD en `P:02:L239` | Aplicar | EJ-N1.16 = propuesta a NI (§5, §6, §8); U-N1.5 evaluada por la DoD; rojo antes del verde como criterio de la comisión (U-N1.5, EJ-N1.13) | `grep -c 'se vio fallar'` = 0 |
| H-N1.10 · P2 · E2 | R6 §3.2: «se cablean por inyección de dependencias en la composition root»; mecanismo, no condición | Aplicar | U-N1.3, nivel anclado en `P:01:L230` y ARQ L257 | `grep -c 'sin DI no hay'` = 0 |
| H-N1.11 · P3 · E1/E2 | (a) `grep -n` en `TAQ`: L126 «### 2.4», **L128 «Diferencia entre inversión…»**, L129 «Dependency Inversion Principle.»: la línea de N1 era correcta. (b) WebFetch de learn.microsoft.com, 2026-12-06: `canonicalUrl: …/dependency-injection/overview`, `ms.date: 2026-01-26`, la cita está | Aplicar en parte: (a) rechazado, la evidencia no se sostiene; (b) aplicado | T-N1.3.3 y §9 con la URL canónica; `TAQ` L128 sin cambio | `grep -cE 'extensions/dependency-injection[ ,)]'` = 0 |

## 2. Comprobación posterior

- Ningún hallazgo es de clase C, así que no hace falta una sección «Preguntas abiertas». La única conjetura del documento, la de Spec Kit en la metodología común, viene de la comisión y no cambió.
- El documento sigue autocontenido: se reescribieron todas las menciones de cada cambio (objetivo, temas, cadena, mapa, ejemplos, dependencias, contradicciones, insumos y fuentes), no sólo el punto citado.
- Rutas nuevas comprobadas con `ls`: `LAB/Variantes/FabricaYResultado` OK. No se ejecutó código.
- N1 tiene la sección 11 «Control de cambios» (1.0 comisión, 1.1 esta aplicación), y su última línea es `Sigue: integración (WF3) · presidencia`.
- Para la integración: K-N1.a sigue elevada y ahora fija también el nivel de T-N1.6.3; EJ-N1.16 espera a que NI decida.

Sigue: integración (WF3) · presidencia
