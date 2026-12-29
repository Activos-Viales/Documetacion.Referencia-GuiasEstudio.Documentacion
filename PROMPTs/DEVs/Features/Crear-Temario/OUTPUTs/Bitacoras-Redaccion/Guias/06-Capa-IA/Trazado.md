| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | G6 · Guía 6 · Capa de IA y aplicaciones conversacionales (N12, `ART` §5.6); fase 1138, etapa 0; carta `EXP2/evidencia/012-carta-trazado-de-las-guias.md` |
| Secciones de `ART` 2.1 leídas | §0; §2.1 a §2.3; §3.1; §3.3; §4.1 a §4.3 (§4.3.3 en lo que toca a N12); §5.6.1 entera; de §5.4.1, las filas de N11 y su metodología (por las remisiones); §6 (fila N12, lista A CONSTRUIR, carpetas); §7, «La IA en el caso»; §10 y §10.1 |
| Otras lecturas | `PLAN` §4, §5 y §6; `MR` y `PL` 0.2 enteros; `N12` 1.1 §0 a §9; `ENM-F` 1.1 §2 a §7; `REV` AJ-4, AJ-7 y AJ-10. ENM-A a ENM-E: sólo ENM-C (forma) y ENM-E (E7, la remisión de N4) tocan la guía 6 [E1: `grep -c 'N12\|guía 6'`]. `CT/ARTIFACTs/Temas/` no tiene documento de N12 [E1: `ls`]. `LD01` y su `.def.json` (nombres de zonas y partes); índices de `CDF` Anexo A (L3792) y `AIL` Anexo A (L3883) |

# Trazado de la guía 6 · Capa de IA y aplicaciones conversacionales

Siglas: las de `ART` §0 y las de la carta 012 (`BR/`, `MR`, `PL`). `LD/` está en `19fa5b9` [E1: `git log --oneline -1`, 2026-12-08], la revisión con que se citan `AIX/`, `DEMO`, `AIL`, `CDF` y `LD01`. Los `KAI-…` y `V2` son privados: los lee quien escribe; la guía traslada su contenido con ejemplos propios, sin nombrarlos ni enlazarlos (`ART` §0, «Lo privado»).

**Voces.** V-CAI (voz técnica), V-EDM, V-ACA, UX (lámina) y V-NOV. Desacuerdo resuelto: UX pidió la consola (U-N12.9) después de U-N12.3, para no anticipar el adaptador; V-CAI y V-EDM la dejan después de U-N12.2, como fija `ART` (`ENM-F` F-3), porque la consola se construye primero con respuestas fijas y sin modelo (`ART` §5.6.1, «U-N12.9»): el adaptador entra después, y eso no es prerrequisito. Las remisiones hacia adelante quedan declaradas (§2). V-NOV marcó lo que recoge §9.

## Índice
1. [La ficha de la guía](#1-la-ficha-de-la-guía)
2. [El índice de la guía](#2-el-índice-de-la-guía)
3. [La tabla de capítulos](#3-la-tabla-de-capítulos)
4. [Las remisiones](#4-las-remisiones)
5. [Las plantillas y los anexos](#5-las-plantillas-y-los-anexos)
6. [El concepto de la lámina](#6-el-concepto-de-la-lámina)
7. [El documento](#7-el-documento)
8. [El orden de escritura](#8-el-orden-de-escritura)
9. [Lo pendiente](#9-lo-pendiente)
10. [El ajuste de `MR` y de `PL`](#10-el-ajuste-de-mr-y-de-pl)
11. [Control de cambios](#11-control-de-cambios)

## 1. La ficha de la guía

**Para quién.** El practicante (perfiles A, B y C) del grupo que integra IA en la aplicación: la ruta «1, 2, 4 y 6» (`DEV:L256`) y el «segundo grupo que necesite desarrollar integración con IA» (`DEV:L83`) (`ART` §5.6.1). Ya construyó, o leyó, la aplicación de la guía 1. En los ejemplos, el usuario es el **inspector**, de consulta (nivel 1) o de carga (nivel 2); el nombre es ILUSTRATIVO (`ART` §2.3).

**Qué deja.** El lector suma a la aplicación de la guía 1 un asistente conversacional que se puede defender pieza por pieza: decide si hace falta un modelo; lo ubica detrás de un puerto propio; diseña la conversación antes del código; monta la consola en el panel, con sus estados; cambia de proveedor sólo por configuración; elige qué sabe el modelo y qué puede hacer, con aprobación y autor desde la identidad; prueba sin modelo y mide la conducta con el modelo; asegura, opera y deja decisiones escritas. Artefactos: el mapa conversacional, la tabla de estados de la consola, la batería firmada, la ficha de riesgo, los ADR y la tabla de delta; el ejemplo integrador es EJ-N12.I (`ART` §5.6.1).

**Qué hay que saber antes, por guía** (`ART` §4.1.1 y §4.2; `ENM-F` §2, «Declarado»):
- **guía 1:** U-N1.2 a U-N1.5, U-N1.7 y U-N1.10 (`Program.cs`, para T-N12.3.4: «Todas las guías con código», `PLAN` §4.2, AJ-9); U-N2.1; U-N3.4 a U-N3.6; U-N4.1, U-N4.2, U-N4.4, U-N4.7 y U-N4.9 (con T-N4.4.4);
- **guía 2:** U-N5.2 y U-N5.3;
- **guía 3:** U-N7.3, antes de U-N12.2;
- **guía 4:** U-N11.1, U-N11.2, T-N11.3.3 y el ejemplo común (T-N11.6.1);
- **complemento de Entorno:** U-N6.2, para T-N12.3.5;
- **de lectura:** U-N6.5 y U-N8.4 (`ART` §4.2: «de lectura N6b y N8»); U-N8.4 sólo en la línea C.

**Por unidad** (columna «Prerreq.» de `ART` §5.6.1): U-N12.1 ← U-N1.2, U-N1.3, U-N1.5 y el modelo y el contexto de N11 · U-N12.2 ← U-N12.1, U-N4.2, U-N7.3 · U-N12.9 ← U-N12.2, U-N4.1, U-N4.4, U-N4.7, U-N4.9 · U-N12.3 ← U-N12.1, U-N1.4, U-N6.2 · U-N12.4 ← U-N12.3, U-N2.1 · U-N12.5 ← U-N12.3, U-N12.4, U-N11.1, U-N11.2, U-N3.4, U-N3.6 · U-N12.6 ← U-N5.2, U-N5.3, U-N12.2 · U-N12.7 ← U-N12.5, U-N3.5, U-N1.7 · U-N12.8 ← U-N12.1 a U-N12.7, U-N12.9 y T-N11.6.1.

**Rutas de lectura** (`ART` §4.3.2). **RL-3** la recorre entera. **RL-5** entra por pregunta a una sección. **RL-1 y RL-2** sólo llegan a T-N12.3.5, por la remisión de la guía 4 (`ENM-F` F-4). **RL-4** no la usa: N12 va «sin fuente en el Plan» (`ART` §4.3.3), y **RL-6** tampoco.

**Escenarios y contextos.** E1, la consulta, ahora por el asistente; E2, el registro con aprobación; E4, sólo en U-N12.7 (`ART` §2.1). Contextos C1, C2 y CTX-EXISTENTE en todas las unidades (`ART` §2.2). E3 y E5 a E7 no aplican. El escenario conversacional propio (E8) no se adoptó: es PP-4 (`ART` §10.1). **Marca PPS:** sin fuente en el Plan en las nueve unidades y en todos los temas; la guía va completa (`ART` §3.1 y §5.6.1).

## 2. El índice de la guía

Así lo ve el lector. El orden es el de `ART` §5.6.1, con U-N12.9 después de U-N12.2 (`ART` §4.3.1). Debajo de cada capítulo va la pregunta que responde, tomada de la cadena de `N12` §3.

**Apertura de la guía:** qué es, para quién, la lámina LG-06 con su explicación, y cómo se lee (todo ejemplo corre sin modelo; los datos son inventados). Una línea para el lector: los números son ids, no el orden (U-N12.9 va después del capítulo 2; U-N12.5 empieza en .2 porque el resto está en la guía 4). Debajo de cada sección va su pregunta identificadora (`ART` §5.6.1).

**U-N12.1 ¿Hace falta un modelo, y dónde vive la capa de IA?** · ¿Qué gana el usuario con un modelo, y dónde vive la llamada sin que el dominio dependa de él?
- T-N12.1.1 ¿Hace falta un modelo?
- T-N12.1.2 Puerto propio e `IChatClient`
- T-N12.1.3 Configuración por variable

**U-N12.2 Diseño conversacional: frontera, vocabulario y forma** · ¿Qué va a preguntar el inspector, con qué palabras, y qué queda afuera?
- T-N12.2.1 Flujo de las etapas 0 a 7 del CDF
- T-N12.2.2 Anillos de competencia
- T-N12.2.3 Vocabulario y destinos
- T-N12.2.4 El código elige, el modelo redacta

**U-N12.9 La consola conversacional en el panel: superficie, estados y operación** · ¿Dónde conversa la persona dentro del panel, y qué ve en cada estado?
- T-N12.9.1 Anatomía y rótulo de origen
- T-N12.9.2 Estados visibles
- T-N12.9.3 Superficies y capas sobre V2
- T-N12.9.4 Teclado, foco y anuncio
- T-N12.9.5 Lo que la consola no hace

**U-N12.3 Hablar con el modelo desde .NET** · ¿Cómo le hablo al modelo, qué hago con lo que contesta y cómo cambio de proveedor?
- T-N12.3.1 `IChatClient`
- T-N12.3.2 Salida estructurada
- T-N12.3.3 La salida es una propuesta
- T-N12.3.4 Tres proveedores, tres adaptadores, un puerto
- T-N12.3.5 Montar tu ecosistema de IA local con Compose
- T-N12.3.6 Conectar el editor a tu servidor local (opcional)

**U-N12.4 ¿Qué sabe el modelo? La escalera de conocimiento** · ¿La respuesta es un dato exacto o un conocimiento que hay que recuperar?
- T-N12.4.1 El dato exacto se consulta
- T-N12.4.2 Contexto fijo y prefijo
- T-N12.4.3 RAG con citas

**U-N12.5 ¿Qué puede hacer el modelo? Herramientas, aprobación y agencia** · ¿El modelo sólo redacta o actúa, con qué caso de uso, y qué ve la persona antes de que se guarde?
- T-N12.5.2 Caso de uso como herramienta
- T-N12.5.3 Aprobación humana

**U-N12.6 Probar y medir una capa de IA** · ¿Lo que afirmo es una garantía del código o una conducta del modelo?
- T-N12.6.1 Garantía y conducta
- T-N12.6.2 Cliente guionado y contrato
- T-N12.6.3 Batería, oro y aceptación
- T-N12.6.4 Pares a ciegas y juez

**U-N12.7 Asegurar, operar y decidir** · ¿Qué puede romper un texto que no escribió la aplicación, y qué decisión dejo escrita?
- T-N12.7.1 Inyección y agencia excesiva
- T-N12.7.2 Datos hacia el modelo
- T-N12.7.3 Telemetría y costo
- T-N12.7.4 Decisiones de la capa

**U-N12.8 Integración: el asistente de inspección dentro de la aplicación vial** · ¿Qué se suma al asistente de la guía 4 cuando vive en la aplicación?
- T-N12.8.1 Tabla de delta
- T-N12.8.2 De la guía 4 a la 6

**Ids retirados y alias.** T-N12.5.1 y T-N12.5.4 no existen: su contenido es de U-N11.2 y T-N11.3.3, y U-N12.5 remite (`ART` §5.6.1). EJ-N11.3 a EJ-N11.7 son alias retirados de EJ-N12.8 y EJ-N12.11 a EJ-N12.14 (`ART` §6). Ninguno aparece como sección.

**Remisiones hacia adelante, declaradas.** (1) T-N12.9.5 nombra la aprobación de T-N12.5.3: la consola sólo abre el alta con los argumentos que armó el código, y cómo se arman se enseña en U-N12.5. (2) EJ-N12.26 corre «con modelo» con el adaptador de EJ-N12.25 (U-N12.3), y antes, sin modelo. (3) El estado «redactando (sólo con streaming)» de T-N12.9.2: el streaming es de T-N12.3.1; una línea dice qué es y remite. Ninguna es prerrequisito.

```mermaid
flowchart LR
  U1[U-N12.1] --> U2[U-N12.2] --> U9[U-N12.9]
  U1 --> U3[U-N12.3] --> U4[U-N12.4] --> U5[U-N12.5] --> U7[U-N12.7]
  U2 --> U6[U-N12.6]
  U7 & U6 & U9 --> U8[U-N12.8]
  U9 -. anticipa .-> U3
```

## 3. La tabla de capítulos

Marca PPS: «sin fuente en el Plan» en todas las filas (`ART` §5.6.1). Carpeta de ejemplos: `Ejemplos/06-Capa-IA/` (`ART` §6). Las carpetas de EJ-N12.25 y EJ-N12.26 las da `ART`; las de EJ-N12.20 a EJ-N12.24 y EJ-N12.I son PROPUESTA DE ESTE TRAZADO. Los existentes se citan en `LD/` @ `19fa5b9`, sin copiarlos. Cada ejemplo tiene una ficha, en el capítulo que se indica; en los demás capítulos se nombra «de lectura». Largo: unos 6.000 caracteres por sección (rango de 4.000 a 8.000) más 1.500 de apertura, SIN MEDIR hasta el piloto.

| Capítulo | Secciones | Esc. | Ejemplos (id, estado, carpeta) | Fuentes de quien escribe | Largo |
| --- | --- | --- | --- | --- | --- |
| U-N12.1 | T-N12.1.1, T-N12.1.2, T-N12.1.3 | E1, E2 | EJ-N12.2 E `AIX/02-Cambio-De-Adaptador/` (T-N12.1.2); EJ-N12.18 E `GIA/Demos/MovilidadUrbana.Asistente/` (T-N12.1.2); EJ-N12.20 AC `EJ-N12.20-Puerto-Extractor/` (T-N12.1.2; sigue en T-N12.3.2) | `AIL` §1.2 (P-1, P-2, L198-L200), §3.4–§3.5 (L436-L479), §5.3–§5.4 (L1019-L1159), §6.5 (L1339), OA-O2 (L98), L787; `CDF` §8.4 (L1883); `N12` §4, U-N12.1; `ENM-F` F-2; `KAI-Spec` §0 (privada, metodología C) | 19.500 |
| U-N12.2 | T-N12.2.1, T-N12.2.2, T-N12.2.3, T-N12.2.4 | E1, E2 | EJ-N12.19 Er `LE@1f02f40`: `src/MovilidadUrbana.Web/Application/Asistente/` (T-N12.2.2 a T-N12.2.4; vuelve en U-N12.6); EJ-N12.21 AC, sin código, `EJ-N12.21-Diseno-Conversacional/` (T-N12.2.2, T-N12.2.3) | `CDF` §3.1 (L790-L826), §4 (L964), §5 (L1130), §6 (L1285), §7.1–§7.2 (L1596-L1640), §11–§12 (L2279-L2436), Anexo A.1 a A.4 (L3815-L3899); `LE14` §2.1 (L35-L46), L12-L18; `KAI-Conv` §0 (privada) | 25.500 |
| U-N12.9 | T-N12.9.1, T-N12.9.2, T-N12.9.3, T-N12.9.4, T-N12.9.5 | E1, E2 · C2, CTX-EXISTENTE | EJ-N12.26 AC `EJ-N12.26-Consola-Panel/`, integración parcial (todas); de lectura, EJ-N12.18 y EJ-N12.19 | `ENM-F` F-3 y §2 (desacuerdos 1 y 3); `ART` T-N4.4.4; `KAI-Chat` L189, L234-L248, L296-L309, L328-L335, §3.4; `KAI-Build` L234, L273, L459-L475; `KAI-Conv` L279, L284; `V2` L227-L235 (todas privadas). Ancla pública: el `SALIDA.md` de EJ-N12.26 (`ART` §0, «Lo privado») | 31.500 |
| U-N12.3 | T-N12.3.1, T-N12.3.2, T-N12.3.3, T-N12.3.4, T-N12.3.5 | E2 | EJ-N12.1 E `AIX/01-Chat-Y-Streaming/` (T-N12.3.1); EJ-N12.3 E `AIX/03-Salida-Estructurada/` (T-N12.3.2); EJ-N12.4 E `AIX/04-Normalizacion-Contra-Catalogo/` (T-N12.3.3); EJ-N12.25 AC `EJ-N12.25-Tres-Proveedores/` (T-N12.3.4, T-N12.3.5); de lectura, EJ-N12.20 y EJ-N12.2 (antecedente) | `AIL` §6.1–§6.3 (L1244-L1262), L1374, P-8 (L212), OA-D2 (L82); `AIX/02-…/README.md` L14, L32, L42, L48-L55; `Program.cs` L3-L4; `AIX/_Comun/…/AI/ConfiguracionDelModelo.cs` L28 y `OpcionesDelProveedor.cs` L31; `ART` §5.6.1, «Tres proveedores» y «Versiones»; `ENM-F` F-4, F-7 y §7 (URL oficiales de Ollama, Gemini, Claude y `Microsoft.Extensions.AI`, y Docker Hub, leídas el 2026-12-08) | 31.500 |
| U-N12.4 | T-N12.4.1, T-N12.4.2, T-N12.4.3 | E1 | EJ-N12.5 E `AIX/05-Contexto-Completo-Con-Prefijo/` (T-N12.4.2); EJ-N12.6 E `AIX/06-Embeddings-Y-Busqueda-Semantica/` y EJ-N12.7 E `AIX/07-RAG-Con-Citas/` (T-N12.4.3); T-N12.4.1: «Ejemplos: ninguno», su parte 4 usa la consulta del tramo T-12 (T-N11.6.1, ILUSTRATIVO) | `AIL` P-4 (L204), P-5 (L206), §4.2 (L790-L843), §7.1–§7.3 (L1479-L1541), L1519, §8.1 (L1670), §8.4 (L1714) | 19.500 |
| U-N12.5 | T-N12.5.2, T-N12.5.3 | E1, E2 | EJ-N12.9 E `AIX/09-Caso-De-Uso-Como-Herramienta/` (T-N12.5.2, T-N12.5.3); EJ-N12.10 E `AIX/10-Workflow-Y-Contraejemplo/` (parte 4 de T-N12.5.2: el escalón aplicado; el contraste workflow frente a agente remite a U-N11.2); EJ-N12.22 AC `EJ-N12.22-Herramientas-Con-Aprobacion/` (las dos); de lectura, dueño N11: EJ-N12.8 `AIX/08-…` (T-N11.1.2), EJ-N12.11 `AIX/11-…` (T-N11.2.1, T-N11.3.2), EJ-N12.12 `AIX/12-…` (T-N11.2.3), EJ-N12.13 `AIX/13-…` (T-N11.3.3), EJ-N12.14 `AIX/14-…` (T-N11.4.3, sólo quien migra); EJ-N12.18 | `AIL` P-6 (L208), OA-D5 (L85), OA-S4 (L104), §9.3–§9.5 (L1875-L1895); `PA:L239` (DoD 5); `LE14:L16`; `DEMO:L24`; `DEV:L210-L212`; K-N12.3 | 13.500 |
| U-N12.6 | T-N12.6.1, T-N12.6.2, T-N12.6.3, T-N12.6.4 | E1, E2 | EJ-N12.15 E `AIX/15-Pruebas-Y-Evaluacion/` (T-N12.6.2, T-N12.6.3); EJ-N12.23 AC `EJ-N12.23-Bateria-Vial/` (T-N12.6.3, T-N12.6.4); de lectura, EJ-N12.19 | `AIL` P-10 (L216), §11.1–§11.4 (L2374-L2404), §11.6 (L2434), §11.7 (L2447), Anexo A.10 (L3975); `CDF` §13.1 (L2568-L2581), Anexo A.5 a A.7; `LE15` §4.1 (L205-L214); `KAI-Test` §0, `KAI-Verif` L181, L220, L224 (privadas); K-N12.5 | 25.500 |
| U-N12.7 | T-N12.7.1, T-N12.7.2, T-N12.7.3, T-N12.7.4 | E1, E2, E4 | EJ-N12.16 E `AIX/16-Inyeccion-Indirecta/` (T-N12.7.1); EJ-N12.17 E `AIX/17-Observabilidad-Y-Pipeline/` (T-N12.7.3, E4); EJ-N12.24 AC, sin código, `EJ-N12.24-Riesgo-Y-ADR/` (T-N12.7.1, T-N12.7.4); de lectura, el aviso de EJ-N12.25 (T-N12.7.2) | `AIL` P-3, P-9 (L214), OA-S1 (L101), OA-A1 (L90), §12.2–§12.4 (L2585-L2610), §12.7 (L2658), §13.1–§13.3 (L2740-L2782), §14 (L2944-L3135), Anexo A.11 (L3999) y A.13 (L4037); https://genai.owasp.org/llm-top-10/ y https://aistudio.google.com/docs/terms (2026-12-08; se releen al escribir) | 25.500 |
| U-N12.8 | T-N12.8.1, T-N12.8.2 | E1, E2 | EJ-N12.I AC `EJ-N12.I-Asistente-Inspeccion/`, integración parcial, con la consola (las dos); de lectura, EJ-N12.18 (T-N12.8.1) | `AIL` OA-A6 (L95), §14.13 (L3100), §15.1 (L3143); `DEMO:L183`; T-N11.6.1; `N12` §4, U-N12.8; `ART` §7, «La IA en el caso», y la etiqueta de ID-1 de la que parte | 13.500 |

**Ancla pública de lo que tiene fuente privada** (`PLAN` §5.5, «El ancla pública», rige desde la etapa 0). U-N12.9: el `SALIDA.md` de EJ-N12.26, salvo la hoja inferior entre 561 y 991 px de T-N12.9.3, que sus capturas a 1280 y 390 px no muestran: va como criterio del material, SIN VERIFICAR, o el expediente 0002 suma por errata un tercer ancho a EJ-N12.26 (§9). T-N12.6.3: el umbral «≥ 90 %» va como criterio del material, y el `SALIDA.md` de EJ-N12.23 muestra cómo se aplica. En U-N12.1, U-N12.2 y U-N12.6 el ancla es `AIL` o `CDF`; lo que sólo diga el privado va como criterio.

**EJ-N12.I.** Parte de una etiqueta de ID-1 (la que ya tenga el panel V2 y el ABM de tramos, EJ-N4.19 y EJ-N4.20), que enlaza sin copiar la aplicación (`PLAN` §5.6, «sin copias»); en su carpeta va sólo lo que suma, con la tabla de delta. La IA queda fuera de I0–I7 (`ART` §7, «La IA en el caso»). La carpeta (`Ejemplos/` según `ART` §6, `Integracion/` según `PLAN` §5.5) queda para V-COO (§9).

**Cobertura.** 9 unidades; 35 temas (3 + 4 + 5 + 6 + 5 + 2 + 4 + 4 + 2): los 32 de la §2 más los tres que suma el capítulo, T-N12.3.6, T-N12.4.4 y T-N12.4.5, que la §2 no lista; 28 ejemplos, EJ-N12.1 a EJ-N12.27 y EJ-N12.I: 18 E, 1 Er y 9 AC (`ART` §6). **Total** (el de la §2, sin los tres temas sumados): 205.500 caracteres de capítulos, más unos 5.000 de apertura, lámina y frontmatter: ≈ 210.000, con un rango de 146.000 a 274.000, SIN MEDIR.

## 4. Las remisiones

**Lo que la guía 6 toma, y lo resume en una o dos líneas** (`ART` §4.1.1; `PLAN` §5.1):

| De | Qué | Dónde lo usa |
| --- | --- | --- |
| Guía 1 | Regla de dependencia (U-N1.2) e inyección con raíz de composición (U-N1.3); el registro en `Program.cs` es de U-N1.10 | T-N12.1.2, T-N12.3.4 |
| Guía 1 | El alta que abre la consola es el ABM del panel (EJ-N4.20), con su endpoint y su DTO (U-N3.1, AJ-8): de lectura, sin explicarlo. EF Core (U-N2.7) no se usa: la guía 6 llega a los datos por el repositorio del caso de uso (U-N2.1); el «Guías 5, 6 y 7» de `PLAN` §4.2 queda para V-COO (§9) | T-N12.9.5, U-N12.8 |
| Guía 1 | Reglas del dominio (U-N1.4), caso de uso (U-N1.5), ADR y `Plantilla-ADR.md` (U-N1.7) | T-N12.3.3, T-N12.5.2, T-N12.7.4 |
| Guía 1 | Repositorio y consulta (U-N2.1); niveles (U-N3.4); secretos (U-N3.5); autor desde la identidad (U-N3.6) | T-N12.4.1, U-N12.5, T-N12.1.3, U-N12.7 |
| Guía 1 | Página (U-N4.1), estados (U-N4.2), diálogos (U-N4.4), accesibilidad (U-N4.7), cascarón V2 (U-N4.9) y token de capas (T-N4.4.4) | U-N12.2, U-N12.9 |
| Guía 2 | Dobles (U-N5.2: el cliente guionado es uno), integración en proceso (U-N5.3), del criterio al caso (U-N5.6, línea B) | U-N12.6 |
| Guía 3 | Historias y criterios (U-N7.3) | U-N12.2, metodología B |
| Guía 4 | Modelo, contexto y herramienta (U-N11.1); agente, escalera de agencia y orquestación (U-N11.2); MCP (T-N11.3.3); el enunciado común (T-N11.6.1); la regla de versiones K-N11.2 | U-N12.1, U-N12.5, U-N12.8 |
| Guía 5 | Matriz criterio → prueba (U-N8.4), de lectura | U-N12.6, línea C |
| Entorno | Contenedores (U-N6.2); Compose (U-N6.5), de lectura | T-N12.3.5, EJ-N12.I |

**Lo que otras guías toman de la 6:**
- **Guía 4:** T-N12.3.5, el servidor Ollama local; T-N12.3.4, los tres proveedores por configuración (apertura de U-N11.4); T-N12.5.2, la herramienta como caso de uso de la aplicación (T-N11.3.3) (G4 §4; Coordinación R7); y los ejemplos EJ-N12.8 y EJ-N12.11 a EJ-N12.14, con id de N12 y tema dueño en N11 (`ART` §4.1.1 y §6).
- **Guía 1 (N4):** una línea en U-N4.9 que remite a U-N12.9 (`ENM-E` E7; `ART` §4.1.1).
- **Piezas transversales (etapa 5):** el glosario lleva «asistente» y «asistente conversacional» (K-N12.6), y la lámina del conjunto resume la guía 6 y remite.

## 5. Las plantillas y los anexos

`PLAN` §5.3 no tiene fila para la guía 6, pero `ART` §3.1 pide que la parte 7 de cada tema comente «la plantilla del artefacto, que es un archivo de su guía». Se proponen tres archivos, como PROPUESTA DE ESTE TRAZADO, que salen de los anexos de las guías de referencia; los aprueba quien pidió con el trazado (§9):

| Archivo | Campos | Se presenta en | Fuente |
| --- | --- | --- | --- |
| `Plantilla-Mapa-Conversacional.md` | Inventario de tareas y pantallas; anillos (pregunta, anillo, contesta, deriva o rechaza); glosario (palabra del inspector, término del sistema, sinónimos); catálogo de destinos (id, pantalla o herramienta, argumentos que arma el código) | T-N12.2.2 (anillos) y T-N12.2.3 (vocabulario y destinos) | `CDF` Anexo A.1 a A.4 |
| `Plantilla-Bateria-De-Aceptacion.md` | Pregunta, anillo, respuesta esperada y formas aceptadas, no respondible (sí o no), origen del valor; criterio firmado antes de correr (umbral, quién firma, fecha); rótulo de la corrida (modelo, servidor, fecha); resultado «k de M» por corrida, ×3 | T-N12.6.3 | `CDF` Anexo A.5 y A.6; `AIL` Anexo A.10 |
| `Plantilla-Ficha-De-Riesgo.md` | Escenario y capacidad; riesgo OWASP; entrada no confiable; efecto; control en código; prueba sin modelo; medición; lo que no cubre; quién decide | T-N12.7.1 | `AIL` Anexo A.11 |

**Sin archivo propio,** comentados en la parte 7 de su tema: la tabla de estados de la consola (estado, qué ve la persona, qué puede hacer, adónde va el foco, qué se anuncia y la prueba de componente; T-N12.9.2), la tabla de configuración de los tres proveedores (T-N12.3.4) y la tabla de delta (pieza, capa, agregada o modificada, motivo y prueba que sigue verde; T-N12.8.1). El ADR usa `Plantilla-ADR.md` de la guía 1 (T-N12.7.4). La guía 6 no tiene anexo.

## 6. El concepto de la lámina

**LG-06 · La IA dentro de la aplicación vial.** Parte de la LD-01, con sus ocho zonas, de Usuario a Gobierno transversal, y su turno de punta a punta (`LD01:L5-L29`; `PLAN` §5.2). Le suma tres cosas de la guía 6 (`N12` §8): **el puerto** en Application, **los casos de uso** de la guía 1 como herramientas y **los anillos**. A diferencia de la LD-01, que no nombra productos (`LD01`, «Alcance»), la LG-06 nombra los tres proveedores que decidió quien pidió (AJ-10).

**La pregunta que abre el recorrido:** «¿Hace falta un modelo?», con su rama «no»: una pantalla o una función sin modelo.

**Las preguntas, en orden, con su artefacto:**
1. ¿Hace falta un modelo? → la decisión, con el error tolerable (U-N12.1).
2. ¿Dónde vive la llamada? → el diagrama de capas con el puerto (U-N12.1).
3. ¿Qué pregunta el inspector, con qué palabras? → el mapa conversacional (U-N12.2).
4. ¿Qué ve en el panel en cada estado? → la tabla de estados de la consola (U-N12.9).
5. ¿Cómo hablo con el modelo, y cómo lo cambio? → el adaptador y la configuración de tres proveedores (U-N12.3).
6. ¿Qué sabe? → la ficha del escalón: dato, contexto, prefijo o RAG (U-N12.4).
7. ¿Qué puede hacer? → la herramienta con aprobación (U-N12.5).
8. ¿Garantía o conducta? → la batería firmada (U-N12.6).
9. ¿Qué puede romperlo y qué decido? → la ficha de riesgo y el ADR (U-N12.7).
10. ¿Qué cambió en la aplicación? → la tabla de delta (U-N12.8).

**Qué se ve primero:** al centro, el puerto en Application, entre el dominio de la guía 1 y los tres adaptadores, con la flecha de dependencia hacia adentro. Alrededor, el turno: inspector → consola → anillos → caso de uso o redacción → respuesta con rótulo de origen.

**Las hermanas.** La LD-01 es la base del dibujo, como pide `PLAN` §5.2. Que las capas usen el dibujo de la LG-01 y el vocabulario de la LG-04 queda como propuesta para V-COO (§9), no como pedido.

**Elementos, con su texto exacto** (18). Son las diez preguntas con su artefacto, en el orden del recorrido, y lo que las une:
1. «Guía 6 · La IA dentro de la aplicación vial»
2. «Inspector (consulta o carga)»
3. «1 ¿Hace falta un modelo? → la decisión, con el error tolerable · No: una pantalla o una función sin modelo»
4. «2 ¿Dónde vive la llamada? → puerto propio en Application»
5. «3 ¿Qué pregunta el inspector, con qué palabras? → mapa conversacional: anillos (contesta · deriva · rechaza) y palabras → pantallas»
6. «El código elige; el modelo redacta»
7. «4 ¿Qué ve en el panel en cada estado? → tabla de estados de la consola V2»
8. «Respuesta fija | Redactado con IA: verificá»
9. «5 ¿Cómo hablo con el modelo, y cómo lo cambio? → IChatClient: un contrato, tres adaptadores»
10. «Servidor Ollama local · Gemini (nivel gratuito) · Claude (API), por configuración»
11. «6 ¿Qué sabe? → dato consultado, contexto fijo, prefijo o RAG con citas»
12. «7 ¿Qué puede hacer? → caso de uso como herramienta; escribir pide aprobación»
13. «El autor sale de la identidad, nunca del modelo»
14. «8 ¿Garantía o conducta? → batería firmada: prueba sin modelo en cada build · k de M, con su rótulo»
15. «9 ¿Qué puede romperlo y qué decido? → ficha de riesgo (inyección, agencia excesiva) y ADR»
16. «Telemetría sin el texto de la persona»
17. «10 ¿Qué cambió en la aplicación? → tabla de delta del asistente de inspección»
18. «Datos inventados · todo corre también sin modelo»

**Boceto** (el recorrido baja de 1 a 10; las capas de la guía 1 quedan al centro):

```text
+----------------------------------------------------------------------------+
| (1) Guía 6 · La IA dentro de la aplicación vial      (2) Inspector         |
| (3) 1 ¿Hace falta un modelo? --no--> pantalla o función sin modelo         |
|        | sí                                                                |
| (5) 3 mapa conversacional --> (6) el código elige                          |
| (7) 4 tabla de estados de la consola V2 --> (8) rótulo de origen           |
|   +---------------- aplicación de la guía 1 (capas) ------------------+    |
|   | Domain <-- Application [(4) 2 puerto] <-- Infrastructure/AI       |    |
|   |  (12) 7 caso de uso como herramienta    (9) 5 IChatClient         |    |
|   |  (13) autor desde la identidad          (10) Ollama|Gemini|Claude |    |
|   +-------------------------------------------------------------------+    |
| (11) 6 ¿Qué sabe?            | (14) 8 batería firmada                      |
| (15) 9 ficha de riesgo y ADR | (16) telemetría                             |
| (17) 10 tabla de delta: el asistente dentro de la aplicación               |
| (18) datos inventados · todo corre sin modelo                              |
+----------------------------------------------------------------------------+
```

## 7. El documento

**Dónde va:** `RG/Guias/06-Capa-IA/Capa-IA.md`, PROPUESTA DE ESTE TRAZADO, con el mismo nombre corto que `BR/Guias/06-Capa-IA/` y `Ejemplos/06-Capa-IA/` (MAX_PATH, `ART` §6). La lámina va al lado, en PNG con su fuente editable, y las imágenes en `Images/` (`ART` §3.1).

**Frontmatter** (campos de `PL` §3):

```yaml
---
doc_id: guia-06-capa-ia            # propuesta; V-COO unifica la forma entre guías
doc_type: study-guide
title: Capa de IA y aplicaciones conversacionales
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: alta en lo capturado en SALIDA.md; media en lo rotulado «criterio de esta guía» y en las conductas medidas con un solo modelo
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [practicante que va a sumar un asistente conversacional a una aplicación .NET que ya existe]
prerequisites: ["guía 1: capas, caso de uso, identidad y panel V2", "guía 2: dobles e integración", "guía 3: historias (U-N7.3)", "guía 4: modelo, herramienta y agente", "complemento de Entorno: contenedores (U-N6.2)"]
sdk_validado: ".NET SDK 10.0.403 (global.json); corridas con modelo: servidor Ollama local 0.40.11 con qwen3.5:4b; Gemini y Claude, con modelo y fecha en el rótulo de cada corrida"
traces: [U-N12.1 … U-N12.9, los 32 T-N12 de §2, EJ-N12.1 … EJ-N12.26, EJ-N12.I]
related: [guía 1, guía 2, guía 4, Complemento de Entorno, Ejemplos/06-Capa-IA/]
guia: 6
nucleos: [N12]
escenarios: [E1, E2, E4]
---
```

`traces` se escribe con los ids completos, sin rangos; aquí se abrevia. Las versiones son las de referencia de `ART` §5.6.1, «Versiones»; las vigentes entran con la corrida de la mesa de escritura (K-N11.2).

**¿Partirlo?** No se propone. Es un documento largo, pero la regla de partición es de la guía 1 (`ART` §3.1). Si el piloto mide un largo por sección que lleve la guía 6 por encima de cada parte de la guía 1, el corte natural es en dos: «Diseñar y construir» (U-N12.1, U-N12.2, U-N12.9, U-N12.3, U-N12.4 y U-N12.5) y «Medir, operar e integrar» (U-N12.6, U-N12.7 y U-N12.8). **Largo total estimado:** ≈ 210.000 caracteres (146.000 a 274.000), SIN MEDIR.

## 8. El orden de escritura

La guía 6 espera la 3 y la 4 (`PLAN` §6.3, actualización de las 18:1x). Dentro de la guía, los capítulos van en paralelo y cada revisión sigue a su escritura (`PLAN` §6.3); lo que fija el orden son los ejemplos A CONSTRUIR que se apoyan en otros.

**Escrito antes, de otras guías:** guía 1, U-N1.2 a U-N1.5, U-N1.7 (con `Plantilla-ADR.md`), U-N1.10, U-N2.1, U-N3.4 a U-N3.6, U-N4.1, U-N4.2, U-N4.4, U-N4.7, U-N4.9 y T-N4.4.4, con EJ-N4.19 (cascarón) y EJ-N4.20 (ABM de tramos); guía 2, U-N5.2 y U-N5.3; guía 3, U-N7.3; guía 4, U-N11.1, U-N11.2, T-N11.3.3 y U-N11.6, con EJ-N11.9 (`00-Comun/`); Entorno, U-N6.2.

| Tanda | Qué | Espera a |
| --- | --- | --- |
| 0, adelantada | T-N12.3.5 y el montaje del servidor dentro de EJ-N12.25 | U-N6.2. Va con la mesa de la guía 4 o antes, porque la guía 4 remite a ella (§9) |
| 1, en paralelo | U-N12.1 (EJ-N12.20); U-N12.2 (EJ-N12.21); U-N12.4 (sólo existentes); T-N12.7.3 | Lo de arriba |
| 2, en paralelo | U-N12.3 (EJ-N12.25); U-N12.9 (EJ-N12.26 sin modelo); U-N12.5 (EJ-N12.22); U-N12.6 (EJ-N12.23 sin modelo) | EJ-N12.20 (puerto) para EJ-N12.25 y EJ-N12.22; EJ-N12.21 (destinos y anillos) para EJ-N12.26 y EJ-N12.23; EJ-N4.19 y T-N4.4.4 para EJ-N12.26 |
| 3 | T-N12.7.1 y T-N12.7.4 (EJ-N12.24, con `Plantilla-Ficha-De-Riesgo.md`); T-N12.7.2; EJ-N12.26 y EJ-N12.23 con modelo | EJ-N12.22 (la ficha de riesgo es de la herramienta de escritura); EJ-N12.25 (su aviso, para T-N12.7.2, y sus adaptadores, para las corridas con modelo) |
| 4 | U-N12.8 (EJ-N12.I) | Todo lo anterior |

## 9. Lo pendiente

**SIN VERIFICAR** (de `ART` §5.6.1 y `ENM-F`): el SDK .NET de OpenAI contra el endpoint compatible de Gemini; los nombres vigentes de modelo de Gemini y de Claude; que la API nativa de `Anthropic` rechace la temperatura como su capa compatible; la versión de referencia de `Anthropic` (candidata 13.18.0); los recursos mínimos del servidor Ollama local (la única corrida en CPU por `/v1` no respondió en 600 s); el valor del token de capa de la consola (ILUSTRATIVO, A CONSTRUIR); las carpetas propuestas, el `doc_id` y la ruta del documento; el largo.

**Preguntas abiertas de `ART` §10 que tocan la pieza:**
- **PP-4** (E8, escenario conversacional): la responde el piloto; si se adopta, cambian la línea de cabecera de U-N12.8 y la lámina.
- **PN-2**: el asistente vial como segundo sistema de los conocimientos en borrador; en la guía, «criterio en borrador, sin aplicación en un segundo sistema» (`ART` §5.6.1).
- **K-N12.4**: el salto mayor de `Microsoft.Extensions.AI` a 11.0.1 lo decide la corrida de la mesa de escritura (K-N11.2).

**Hallazgos de este trazado, para V-COO y quien pidió:**
1. **Remisión hacia adelante entre guías:** la guía 4 corre con el servidor Ollama local y remite a T-N12.3.5, que está en una guía posterior; RL-2 no pasa por la 6. Propuesta: la tanda 0 de §8, y una sección que se lea sola, con U-N6.2 como único prerrequisito.
2. **Dueño sin tema:** T-N11.3.3 dice que «cómo lo expone una aplicación .NET es de N12» (`ART:L1048`), pero U-N12.5 deja MCP en U-N11.2 y T-N11.3.3 (`ART:L1171`) y ningún tema de N12 lo nombra. Es una contradicción de `ART`, y la 2.1 es fija: va errata al expediente 0002 para elegir el dueño. Hasta entonces T-N12.5.2 queda como en `ART`, sin MCP.
3. **Plantillas:** `PLAN` §5.3 no tiene fila para la guía 6; las tres de §5 esperan la aprobación de quien pidió.
4. **Hoja inferior de la consola:** errata al expediente 0002 para sumar un tercer ancho (entre 561 y 991 px) a EJ-N12.26, o queda como criterio del material, SIN VERIFICAR (§3).
5. **Para V-COO:** la carpeta de EJ-N12.I, cerrada: va en `Ejemplos/06-Capa-IA/`, porque rige `ART` §6 (L1436) sobre `PLAN` §5.5 (Coordinación, «Carpetas»); queda su etiqueta de ID-1; la guía 6 como usuaria de EF Core (`PLAN` §4.2), que este trazado descarta (§4); y la propuesta de que la LG-06 comparta el dibujo de capas de la LG-01 y el vocabulario de la LG-04, que `PLAN` §5.2 no pide.

**V-NOV marcó, en el índice:** «CDF» en el título de T-N12.2.1 (se desarrolla en su primer uso; el título es el de `ART`); `IChatClient` en dos títulos (se define en T-N12.1.2); «RAG», «oro», «V2» y «k de M» (se definen en su primer uso, `N12` §2); «Anillos de competencia», «Contexto fijo y prefijo» y «Pares a ciegas y juez» (los explica la pregunta identificadora); la numeración (línea de lectura, §2); el salto de U-N12.2 a la consola sin haber visto un modelo (queda declarado en §2: la consola empieza sin modelo).

**Lo que el piloto tiene que medir:** el largo real por sección; si el novato se pierde con U-N12.9 antes de U-N12.3 (si se pierde, U-N12.9 pasa a leerse después de U-N12.5, sin cambiar ids); el tiempo de una corrida con el servidor Ollama local en CPU; el costo de la batería ×3 por proveedor.

## 10. El ajuste de `MR` y de `PL`

**`MR`** (sin editarlo):
1. §3, fila CTX-EXISTENTE: «en sus ocho unidades» pasa a «en sus nueve unidades» (`ART` §2.2 y §5.6.1, U-N12.9).
2. §2: E4 también lo usa la guía 6 en U-N12.7 (`ART` §2.1). La tabla de escenarios no nombra guías; basta con la columna «Núcleos» de `ART` §2.1 en la sección 8.
3. §8: RL-6 ya no es «propuesta»: `ART` §4.3.2 la adopta, con el complemento de Entorno; la fila de la guía 7 deja «se define en el temario 2.1».
4. §1, «La IA en el caso»: sumar que el modelo se elige por configuración (servidor Ollama local, Gemini o Claude) y que todo ejemplo corre sin modelo (`ART` §5.6.1).

**`PL`** (sin editarlo):
1. §1: `ART` es la 2.1, no la 2.0.
2. §2: los archivos de trabajo van en `BR/Guias/<nn>-<Guia>/`, la carpeta del trazado, y no en `BR/<nn>-<Guia>/`.
3. §3, `sdk_validado`: sumar «y, en la guía 6, el servidor Ollama local y el modelo de cada corrida», porque una conducta se informa «con el rótulo de la corrida (modelo, servidor, fecha)» (`ART` T-N12.6.1).
4. §5.2, parte 3: permitir una fila única «E3, E5, E6 y E7: no aplican», con su motivo, cuando la guía no los toca. En la guía 6 se repetirían cuatro filas vacías en 32 secciones.
5. §8: «a lo sumo, “hogareño”» se quita: `ENM-F` §4, propuesta 4, adopta un solo término, «servidor Ollama local».
6. §5.2, parte 7: los temas cuyo artefacto no tiene archivo propio (§5 de este trazado) comentan su tabla en la misma parte 7.

## 11. Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | trazador G6 (carta 012, §3.1) | Trazado inicial |
| 1.1 | 2026-12-08 | aplicador G6 (carta 012, §3.3) | Refutación `Trazado.refutacion.md`: H-1 a H-9 aplicados; H-8, en parte; H-10, pasado a §9. Detalle en `Trazado.aplicacion.md` |
| 1.2 | 2026-12-08 | Aplicador de los cruces (carta `EXP2/evidencia/015`) | Aplica los cruces de `Coordinacion-Trazados.md` §2: R7 (§4: la guía 4 toma también T-N12.3.4 y T-N12.5.2); carpeta de EJ-N12.I cerrada en `Ejemplos/06-Capa-IA/` (§9). Detalle en `../Aplicacion-Cruces.md` || 1.3 · 2.1.3 | 2026-12-10 | Aplicador de la errata (carta `EXP2/evidencia/037` §3.4; fase 1163) | §2: T-N12.3.5 con su título nuevo y T-N12.3.6, alineados con U-N12.3 y la LG-06 2.1 (`CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §2). Detalle en `../Cohesion/Aplicacion-Errata-2-1-3.md` |

Sigue: coordinación · V-COO
