| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | relevador de los temarios de referencia (R4) |
| Corrige | — |

# R4 — Relevamiento de los temarios de referencia

**Convención de anclas.** `INPUTs/` abrevia `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/INPUTs/`, desde la raíz `/vm_ext/workspaces/workspace-dev`. Una ancla es `archivo:L<n>` bajo ese prefijo. Lo no verificado va marcado «SIN VERIFICAR». Además de los `.md` de `INPUTs/` y `TMP/`, se leyeron `OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/001-pedido-tool-prompt.md` («evidencia 001»; Contexto y Reglas) y `.../actuaciones/002-providencia-contrato-de-entrada.md` §1, §2 y §5 («002»). Los binarios sólo se verificó que existen.

## Índice
1. Una ficha por archivo
2. Inventario consolidado de temas (preliminar)
3. Solapamientos
4. Contradicciones y referencias rotas
5. Diferencias de cobertura
6. Temas que exceden a un novel o al proyecto
7. Lo que revisé y está bien
8. Huecos y contradicciones detectadas

## 1. Una ficha por archivo

Hay 13 `.md` (`find INPUTs -name '*.md'`): 10 en `INPUTs/` y 3 en `TMP/`. Ningún archivo declara un nivel de audiencia (grep de nivel, principiante, novel, junior, básico, intermedio: sin aciertos de ese sentido).

### 1.1 Temario-Stack-Dot-NET.md (436 líneas)
- **Propósito:** «diseñar, desarrollar e integrar soluciones» con .NET: móvil, web, REST, datos e IA (L4-L8); enfoque en SOLID y Clean Architecture (L8).
- **Estructura:** 1 Objetivo (L4); 2 Fundamentos .NET y C# (L12, 2.1 L14, 2.2 L25); 3 Arquitectura y dependencias (L38; Clean L40, proyectos L48, patrones L91); 4 NuGet (L104); 5 EF Core y SQLite (L123); 6 MAUI (L175); 7 Blazor (L225; JS L252, CSS L263); 8 REST (L278); 9 Capa de IA (L315; avanzadas L335); 10 Integración (L359); 11 Calidad, pruebas, despliegue (L376; DevOps L396); 12 Proyecto integrador (L409); 13 Resultado esperado (L423).
- **Nivel aparente:** parte de «Introducción al ecosistema .NET» (L15) y llega a RAG y agentes (L335-L345).

### 1.2 Temario-SDD-En-Dot.NET.md (561 líneas)
- **Propósito:** «Ecosistema .NET y Desarrollo SDD con IA» (L1). Tres partes: I .NET (L3-L195), II «Desarrollo asistido por IA mediante SDD» (L196) y III «Integración de .NET con SDD y agentes» (L484).
- **Estructura:** 1 .NET (L3); 2 Arquitectura (L25); 3 APIs y seguridad (L56; GraphQL L70); 4 Persistencia (L91); 5 Clientes MAUI, Blazor, integración web (L122); 6 IA en .NET (L163); 7 Fundamentos SDD (L198); 8 Especificaciones (L233); 9 Metodología con IA (L271); 10 Agentes (L305); 11 Orquestación (L359); 12 Contexto (L392); 13 Verificación (L425); 14 Git, CI/CD (L453); 15-16 .NET y agentes (L486, L499); 17 Proyecto integrador (L512); 18 Competencias (L547).
- **Nivel aparente:** sin declaración. Va de bases (L5-L24) a sistemas multiagente (L347).

### 1.3 Temario-Web-API-Authentificacion.md (740 líneas)
- **Propósito:** estudiar, diseñar e implementar autenticación y autorización en .NET 10 (L3-L7), con 11 objetivos específicos (L9-L23).
- **Estructura:** 2 Fundamentos (L25); 3 JWT, API Key, OAuth 2.0, OIDC (L67-L151); 4 ASP.NET Core (L152); 5-7 Arquitecturas A, B y C (L207, L280, L348); 8 MAUI (L404); 9 Blazor y BFF (L459); 10 REST (L506); 11 Clean (L557); 12 Seguridad avanzada (L601); 13 Testing y despliegue (L625); 14 Siete proyectos (L664); 15 Matriz (L696); 16 Resultado (L711).
- **Nivel aparente:** sin declaración; va de conceptos (L27-L40) a mTLS y Zero Trust (L138-L150, L532-L541).

### 1.4 Temarios-Arquitectura-En-Dot-Net.md (359 líneas)
- **Propósito:** «Arquitecturas de Software y Gestión de Dependencias en .NET» (L1). No tiene objetivo ni resultado esperado.
- **Estructura:** 1 Fundamentos, SOLID y principios (L3-L35); 2 Clean (L38), Hexagonal (L91), Onion (L114), DIP/DI (L126); 3 Otros estilos y CQRS (L150-L224); 4 DDD (L225); 5 Implementación en .NET: soluciones, estructura de referencia (L272), .NET 10 (L322), EF Core (L339), UI y adaptadores (L355).
- **Nivel aparente:** sin declaración.

### 1.5 Temario-Desarrollo-Contenedores.md (358 líneas)
- **Propósito:** «Módulo: Contenedores y entornos de desarrollo en el ecosistema .NET» (L1).
- **Estructura:** 1 Fundamentos (L3); 2 Docker y .NET (L23); 3 Compose (L68); 4 Dev Containers (L126); 5 Metodologías Container-First e IaC (L179); 6 CI/CD (L229); 7 Producción y orquestación (L259; Kubernetes L272, Helm L279); 8 Seis laboratorios (L292-L320); 9 Proyecto integrador (L322); 10 Conceptos transversales (L344).
- **Nivel aparente:** empieza en «Virtualización tradicional vs. contenedorización» (L5-L6) y llega a SBOM y Kubernetes (L250-L290).

### 1.6 Temario-Desarrollo-Software.md (159 líneas)
- **Propósito:** disciplinas y métodos detrás del esquema `mapa-simple.bmp`, que «combina prácticas de Scrum con disciplinas» (L4). El texto está redactado como respuesta de conversación («Te las organizo», L8; «Mi recomendación», L148).
- **Estructura:** 1 Seis disciplinas: Ingeniería de Sistemas, de Software, Análisis de Negocio, Gestión de Producto, de Proyectos, de Procesos (L10-L81); 2 Diez disciplinas relacionadas, tabla (L83-L98); 3 Métodos y marcos, tabla de 11 (L100-L116); 4 Relación en seis dimensiones (L118-L146); 5 Recomendación de cinco áreas (L148-L160).
- **Nivel aparente:** no es de .NET; es un mapa de campos de conocimiento (PMBOK, TOGAF, Six Sigma, L111-L115).

### 1.7 Temario-Manejo-Mapas.md (116 líneas)
- **Propósito:** distinguir APIs de mapas de GIS; temas: «Sistemas de gestión, mapas interactivos, geolocalización, reclamos, estacionamiento medido» (L6).
- **Estructura:** 1 APIs de mapas (L8); 2 GIS (L32); 3 Diferencia conceptual, tabla de 7 conceptos (L56); 4 Relación tecnológica, 2 mermaid (L68-L94); 5 Concepto de proyecto, «Servicios Geoespaciales» (L104-L117).
- **Nivel aparente:** conceptual.

### 1.8 Unidades-Tematicas.md (31 líneas)
- **Propósito:** «Unidades Temáticas tentativo» (L3), «base dentro del stack .NET 10» (L5), más dos temarios de referencia (L28-L32).
- **Estructura:** 10 unidades en viñetas (L7-L26): estructura de aplicación .NET e inyección; Entity Framework; RestAPI y controlador; Blazor interactive con diálogos, ABM, asistentes, login, modales, componentes y librería de clases (L13); Blazor con JavaScript (L15); Clean y capas (L17); MAUI con SQLite, herramientas y depuración (L19-L20); contenedores (L22); metodologías ágiles y SDD en IA (L24-L26).
- **Nivel aparente:** «base» (L5), «tentativo» (L3).

### 1.9 Temario-Integral-Temas.md (11 líneas)
- **Propósito:** «Temario integral de temas» (L2). Sólo lista 4 rutas (L4, L6, L8, L10) y ningún tema. Ver §4.

### 1.10 Fundamentos-Proyecto.md (10 líneas)
- **Propósito:** apunta a dos README: el relevamiento de «SigmalVial» (L6) y el plan de trabajo de pasantes de técnico en programación para un «Sistema de Gestión de la Conservación Vial: módulo de red vial e inventario» (L8). Es la única mención de audiencia en `INPUTs/`.

### 1.11 TMP/Temarios-Tentativo.md (17 líneas)
- **Propósito:** esquema breve: inyección de dependencias (L4-L5); EF base de datos primero, clase primero, migración (L7); clean (L9); ágiles, Scrum, casos de uso (L11-L12); testing E2E, unitarias, integración (L14-L15); DevOps, Docker (L17-L18).

### 1.12 TMP/Tematica-Ejemplo.md (5 líneas)
- **Propósito:** escenario de relevamiento de asfalto, puentes y trazas viales con foto y ubicación (L4-L6).

### 1.13 TMP/Base-Documental-Y-Ejemplos-Existente.md (4 líneas)
- **Propósito:** dos rutas a README de LAB (L3, L5). Ver §4.

## 2. Inventario consolidado de temas (agrupación PRELIMINAR)

Foco: A = Clean .NET, B = desarrollo tradicional, C = SDD con IA; D = derivado. Abreviaturas: DS = Desarrollo-Software; Map = Manejo-Mapas; UT = Unidades-Tematicas; Tent = TMP/Temarios-Tentativo; Arq, Cont, Auth, SDD, Stack por su nombre.

| Tema | Archivos y líneas | Foco candidato |
| --- | --- | --- |
| Plataforma .NET, C#, SDK, ciclo de vida | Stack L14-L36; SDD L5-L24; UT L7; Tent L4-L5 | A |
| Inyección de dependencias | Stack L14-L23 (nativa); Arq L126-L148; UT L7; Tent L5 | A |
| Clean Architecture y SOLID | Stack L40-L90, L387; SDD L27-L36; Arq L17-L90; Auth L557-L600; UT L17; Tent L9 | A |
| Hexagonal, Onion, capas, Vertical Slice, Modular Monolith | Arq L91-L183; SDD L27-L35 | A |
| Microservicios, Event-Driven, CQRS | Arq L184-L224; Stack L98 (CQRS) | A (derivado: arquitectura distribuida) |
| DDD | Arq L225-L256; SDD L31 | A |
| EF Core, migraciones, SQL Server | Stack L125-L163; SDD L93-L114; Arq L339-L354; Cont L81, L297; UT L9; Tent L7 | A / datos |
| SQLite y offline | Stack L164-L174; SDD L115-L121; UT L20 | móvil / datos |
| REST API | Stack L278-L304; SDD L58-L69; UT L11; Arq L322-L338 | A |
| GraphQL | SDD L70-L77 | A (sólo ahí) |
| Autenticación y autorización | Auth L25-L737; Stack L295-L304; SDD L78-L90 | seguridad |
| MAUI | Stack L175-L224; SDD L124-L140; Auth L404-L457; UT L19 | móvil |
| Blazor | Stack L225-L277; SDD L141-L152; Auth L459-L505; Arq L355-L359; UT L13, L15 | A / UI |
| UI y flujo de usuario | DS L94, L128 (UX); Stack L240-L251 (formularios, modales); UT L13 | UI y flujo de usuario |
| IA en .NET | Stack L315-L357; SDD L163-L195 | C |
| SDD, especificaciones, agentes, contexto | SDD L196-L482; UT L26 | C |
| Metodologías ágiles, Scrum | DS L106-L108, L132; UT L24-L25; Tent L11 | B |
| Disciplinas de ingeniería, requisitos, negocio, gestión | DS L10-L116 | B |
| Testing | Stack L378-L385; SDD L434-L441; Auth L627-L638; Arq L89; Cont L154, L209, L233; Tent L14-L15 | testing |
| Mapas, geolocalización, GIS | Map L8-L117; Stack L192, L260; SDD L134, L159; Tematica-Ejemplo L4-L6 | mapas y GIS |
| Contenedores, Docker, Compose, Dev Containers | Cont L3-L290; Stack L404; UT L22; Tent L17-L18 | devops |
| CI/CD y despliegue | Cont L229-L290; Stack L396-L407; SDD L473-L481; Auth L650-L662; Tent L17 | devops |

## 3. Solapamientos

- **Clean Architecture** aparece en 6 archivos con distinto grano. Stack L40-L90 da el árbol de proyectos; Arq L38-L90 desarrolla independencias, capas y flujo; Auth L557-L600 lo aplica a seguridad; SDD L27-L36 sólo lo nombra entre otras arquitecturas; Cont L327 lo exige como requisito del proyecto. Los árboles de carpetas de Stack L48-L90 y Arq L272-L321 no se cotejaron (SIN VERIFICAR si difieren).
- **EF Core y migraciones:** Stack L138-L163 detalla migraciones; SDD L93-L105 agrega seed de datos y scripts SQL de migración; Arq L339-L354 lo ubica entre dominio y persistencia. Tent L7 agrega «base de datos primero, clase primero», que ningún detallado nombra (grep: sin aciertos).
- **Autenticación:** Auth es el desarrollo completo; Stack L295-L304 y SDD L78-L90 repiten JWT, OAuth 2.0, OIDC. Stack agrega CORS (L299).
- **MAUI y Blazor:** repetidos en Stack, SDD y Auth. Stack es el más amplio; Auth los trata sólo desde la autenticación.

## 4. Contradicciones y referencias rotas

1. **Temario-Integral-Temas.md nombra archivos que no existen** (`ls INPUTs/<nombre>` falló para los cuatro): `Web-API-Authentificacion.md` (L4), `Manejo-Mapas.md` (L6), `Stack-Dot-NET.md` (L8) y `SDD-En-Dot.ENT.md` (L10). Los reales llevan el prefijo `Temario-` y `SDD-En-Dot.NET`; la `.ENT` es un error de escritura. No lista Arquitectura, Contenedores ni Desarrollo-Software.
2. **TMP/Base-Documental-Y-Ejemplos-Existente.md** cita `/LAB/Lab-Documentos.Documentacion/ia-db/README.md` (L3) y `/LAB/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md` (L5): ninguna existe. Existen las rutas con una carpeta más (`LAB/Lab-Documentos/Lab-Documentos.Documentacion/...`, `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/...`), que son las del tool-prompt (evidencia 001, L24-L25).
3. **Nombre del sistema:** Fundamentos-Proyecto L6, L8 dicen «SigmalVial» (con ele); la carpeta existente es `Documentacion-Relevamiento.SigmaVial` (misma L6).
4. **Unidades-Tematicas L28-L32** cita como «Temarios de referencia» sólo SDD y Mapas; el tool-prompt cita siete más Desarrollo-Software (evidencia 001, L32 y L56-L62).
5. **Dominio de los ejemplos:** Map L6, L96, L113-L115 habla de reclamos, estacionamiento medido, GDA y sistemas municipales; el proyecto es de activos viales (Fundamentos L8).
6. **Origen conversacional:** DS (L8, L148) y Map (L10, L104) están redactados como respuestas de asistente («probablemente estás buscando», «yo profundizaría»); el tipo de documento difiere del de Stack, SDD, Auth, Arq y Cont.
7. **DS L4** cita `mapa-simple.bmp` por ruta desde la raíz; el archivo existe en `INPUTs/` (`ls`). Map L29 y L53 enlazan `INPUTs/Images/mapa-1.jpg` y `mapa-2.jpg`; existen en `INPUTs/Images/`. Los enlaces de DS (L12, L23 y otros) apuntan a `images.openai.com`, no consultados (SIN VERIFICAR).
8. **Datos espaciales:** Map L79 y L92 nombra PostGIS y SQL Server Spatial; ningún temario .NET los trata (grep de `PostGIS`, `Spatial`: sólo Map).

## 5. Diferencias de cobertura

**En Unidades-Tematicas y en ningún temario detallado (o sólo muy parcial):**
- **Metodologías ágiles** (UT L24-L25): sólo DS las trata, como una fila de tabla (Scrum, Kanban, XP, L106-L108); no hay temario de ciclo Scrum.
- **Diálogos estandarizados, ABM, asistentes, ventanas de login, modales y librería de clases Blazor** (UT L13): Stack cubre «Formularios de gestión» y «Ventanas modales» (L240-L246); «asistentes» y «librería de clases Blazor» no aparecen en ningún temario (grep de `asistente|wizard|Razor Class|biblioteca de clases` sólo da asistentes de IA en SDD L186 y L309).
- **Depuración y herramientas de desarrollo en MAUI** (UT L19-L20): «Debugging» aparece sólo en Cont L151 (Dev Containers), no para MAUI.
- **Creación de la clase controlador** (UT L11): Stack L282 nombra «Controladores y Minimal APIs».

**En temarios detallados y no en Unidades-Tematicas:**
- Seguridad y autenticación completa (Auth, 740 líneas; UT sólo lo toca en «login», L13).
- Capa de IA e integración con modelos (Stack L315-L357; SDD L163-L195).
- Agentes, orquestación, contexto, verificación (SDD L305-L482); UT L26 sólo dice «Diseño con SDD en IA».
- NuGet (Stack L104), patrones de diseño (Stack L91), testing (Stack L376), CI/CD, Kubernetes, observabilidad (Cont L229-L290).
- GraphQL (SDD L70), DDD y estilos distribuidos (Arq L184-L256), mapas y GIS (Map), disciplinas de requisitos y negocio (DS L10-L81).

**En ningún lado:** UX y flujo de usuario (sólo DS L94, L128) ni testing como unidad con variantes; el tool-prompt los pide (evidencia 001, L36).

## 6. Temas que exceden a un novel o al proyecto

**Lo que dicen los propios archivos:** ninguno afirma que un tema exceda a un novel, y ninguno marca un tema como fuera del proyecto. No hay etiquetas de nivel ni «opcional». Declaro ese resultado sin juicio propio.

**Indicios internos, sin concluir:**
- Títulos «avanzados»: Stack L335, Cont L169, Auth L601.
- «Introducción a Kubernetes» (Cont L272) e «Introducción a Helm» (Cont L279).
- Fundamentos-Proyecto L8 describe pasantes de técnico en programación; ningún temario se refiere a ese público. R4 no pondera estos temas (002 §5 deja fuera evaluar las fuentes).

## 7. Lo que revisé y está bien

- Los 13 `.md` existen y se leyeron (los largos por secciones, con títulos y líneas).
- Las rutas de SigmaVial y del Plan de Trabajo (Fundamentos L6, L8), `mapa-simple.bmp` e `Images/mapa-*.jpg` existen.
- Las 7 rutas «Temarios de referencia» del tool-prompt (evidencia 001, L56-L62) corresponden a archivos reales de `INPUTs/`.

## 8. Huecos y contradicciones detectadas

- BLOQUEO: ninguno.
- Arq termina en L359 con tres viñetas de Blazor (L357-L359); si está completo, SIN VERIFICAR.
- Contradicciones y referencias rotas: §4, ítems 1-8. Nivel de audiencia: no declarado en ningún temario (§6).
- No se leyeron los README de SigmaVial, Plan de Trabajo y Lab-*, ni `mapa-simple.bmp` (fuera del mandato).
- Auth, SDD y Cont se leyeron por sección; los solapamientos finos (§3) quedan SIN VERIFICAR.

Sigue: segmentación en núcleos · segmentador
