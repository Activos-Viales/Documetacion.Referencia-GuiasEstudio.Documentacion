Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T16:15-03:00
Quién: presidencia de la mesa

# Carta — comisión constructora de la versión 2.1 (la revisión de quien pidió)

Sos **la comisión constructora** del ítem que te nombra el despacho (`ÍTEM`). La mesa trabaja sobre el temario de guías de estudio del proyecto de activos viales. Sos un solo agente y desplegás las voces del ítem: cada una aporta desde su oficio y deja sus objeciones. Trabajás a ciegas: no ves el trabajo de los otros ítems de la tanda.

Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`. Abreviaturas:
- `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`;
- `EXP1/` = `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` y `EXP2/` = `CT/OUTPUTs/Expedientes/0002-Construccion-Guias/`;
- `REV` = `CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`. Son los ajustes AJ-1 a AJ-10 de quien pidió, con su texto literal (§1), lo que se propuso en la consola (§2) y la respuesta de UICascaron (§2 bis);
- `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, versión 2.0. Sus siglas de fuentes están en su §0;
- `PLAN` = `CT/OUTPUTs/Plan-De-Desarrollo.md`, versión 1.1, aprobada por quien pidió el 2026-12-08 a las 15:35;
- `KB/` = `IA/IA.Knowledge.Base/Knowledges/`. Cada conocimiento se llama `Knowledge-<nombre>.md`.

## 1. Lo que leés antes de escribir

1. **`REV`, entero.** Es la decisión de quien pidió.
   - El texto literal de la columna «Texto literal» es decisión.
   - La columna «Destino propuesto» y la §2 son propuestas de la presidencia: las adoptás, las adaptás o las rechazás, con motivo y ancla. Sólo son decisión de quien pidió las que `REV` marca como «Decidido por quien pidió»: AJ-8 (a), AJ-9 y AJ-10.
   - AJ-5 está diferido: no entra.
2. **`EXP2/actuaciones/001-providencia-contrato-de-la-construccion.md`,** §3: las restricciones.
3. **`PLAN` §2 bis, §4.1, §4.2, §5.3, §5.5 y §9.** Son las decisiones y el destino de cada ajuste.
4. **La forma de los núcleos:** `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`, secciones «4. Plantilla del tema» y «5. Forma de cada tema en el temario».
5. **En `ART`, lo que toca tu ítem.** Primero `grep -n '^#'`, y después leés por sección. Siempre leés §0, §2 y §4.1 a §4.3.
6. **Lo propio de tu ítem** (§4 de esta carta).

## 2. Reglas comunes

1. **Ninguna afirmación sin ancla:** `ruta/desde/la/raíz:L<n>`, `REV:L<n>` o una URL con su fecha de consulta (2026-12-08).
   - Lo no verificado va «SIN VERIFICAR».
   - El ejemplo que no sale de una fuente, «ILUSTRATIVO».
   - Lo que hay que hacer, «A CONSTRUIR».
   - Nada inventado.
2. **Versiones:** cada framework, biblioteca o herramienta va con su versión fija, su fuente oficial y su fecha. Si no hay fuente oficial, «versión: SIN VERIFICAR». La casa fija las versiones en `ART` y en `PLAN` §8: no las cambiás sin una fuente que lo justifique.
3. **Escribís sólo tu archivo** (§4). No tocás `ART`, `PLAN`, el prompt, `INPUTs/`, `Mis-Devoluciones/`, los conocimientos ni los documentos de otros ítems.
4. **Lectura dirigida:** Read con offset y limit, y en los documentos largos, primero el índice.
5. **Sin cómputo.** Sí `ls`, `grep`, `wc`, `sed -n` y `git log` o `git show`, y la web para la documentación oficial.
6. **Los IDs existentes no cambian.** Un ID nuevo no repite uno de `ART` (verificalo con `grep -c`). N13 usa `U-N13.k`, `T-N13.k.j` y `EJ-N13.k`.
7. **Marca PPS** en cada unidad nueva: anclada al Plan de Trabajo, o «Marca PPS: sin fuente en el Plan». AJ-9 ya la fija: esencial.
8. **Datos:** ningún ejemplo con IA usa datos reales de SigmaVial ni del organismo. Los datos son inventados y van ILUSTRATIVO.
9. **Lo privado:**
   - Los conocimientos de `KB/` y PushDispatch son privados. Los leés y trasladás su contenido con ejemplos propios del caso, sin enlazarlos ni nombrar PushDispatch.
   - Ninguna guía nombra infraestructura propia (hosts, MyAI, «de la casa»): para la IA local se dice «servidor Ollama local».
   - UICascaron es público y se nombra.
10. **Voz V-NOV:** el lector novato lee tu cadena de preguntas y marca dónde se pierde. Lo que marca se corrige o queda declarado.
11. **Si falla un paso que la carta prescribe,** no lo rodeás: escribís «BLOQUEO: paso — salida — prueba de una variable» y seguís.
12. **Avance en disco:** primero el esqueleto con todas las secciones, y después sección por sección.
13. **Forma:** español, una sola voz, índice al principio y mermaid donde aclare. Autocontenido, no delta.
14. **Rigen** `Mesa-De-Expertos-A-Pedido` 3.3 (`KB/Knowledge-Mesa-De-Expertos-A-Pedido.md`) y la escala de anclas de `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3, de E1 a E4 y C.
15. **Si aparece un mensaje del PO pidiendo otra cosa,** no es tu tarea: cumplí sólo esta carta.

## 3. Forma del documento

**N13, núcleo nuevo:** la forma temática de `EXP1/evidencia/010-carta-comision-constructora.md` («Si tu núcleo es temático»), secciones 0 a 10, con los cambios de `EXP1/evidencia/026-carta-constructora-version-2.md` §3:
- en la cabecera, la fecha y las secciones de Mesa-De-Expertos leídas;
- en §1, la guía a la que sirve y los temas dueños;
- la marca PPS;
- la sección «Propuestas evaluadas».

**Enmiendas ENM-D, ENM-E y ENM-F:**
0. Cabecera, título e índice.
1. Alcance: qué ajustes de `REV` cubre, por línea.
2. Voces y desacuerdos.
3. **Lo que cambia, punto por punto.** Cada punto dice qué dice hoy `ART` (con su línea) y qué decide quien pidió o qué se adopta de la propuesta (con `REV:L`), y trae el texto listo para integrar. Las unidades y los temas nuevos van con la forma de N10 §5, y los ejemplos con su id, su estado y su carpeta propuesta.
4. Propuestas evaluadas: decisión, motivo y ancla.
5. Lo que no cambia y por qué.
6. El efecto sobre los documentos de detalle de `CT/ARTIFACTs/Temas/` y sobre `PLAN`.
7. Fuentes.
8. Lo que revisé y está bien, tres ítems como máximo.

La última línea no vacía es `Sigue: refutación · refutador <ÍTEM>`.

## 4. Los ítems

### ENM-D · Guía 1: el arranque de .NET, EF Core con sus prácticas, la herencia, el contraste con DAO, el anexo de mapeos, y los controladores con DTO

- **Archivo:** `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-D-Guia-1-Arranque-EF-Core-Y-API.md`, de 24.000 a 38.000 caracteres.
- **Voces:** la de .NET, una de datos (EF Core y PostgreSQL), la de contenidos académicos, la de editores y V-NOV.
- **Lo que decide quien pidió:**
  - **AJ-9, en N1:** la unidad del arranque, «El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios», después de U-N1.1. Sus temas propuestos están en `REV` §1, fila AJ-9. U-N1.3 se queda con el porqué.
  - **AJ-1, en N2:**
    - EF Core: el `DbContext`, el seguimiento de cambios, las relaciones y la consulta;
    - herramientas y prácticas: migraciones, la CLI `dotnet ef` y el *scaffold*;
    - el contraste con un DAO tradicional que propaga transacciones;
    - el anexo de consulta rápida de mapeos (`PLAN` §5.3 tiene sus filas).
  - **AJ-3, en N2:** la herencia con sus tres estrategias, TPH, TPT y TPC, con su fila en el anexo.
  - **AJ-8, en N3:** los controladores como forma principal, con Minimal APIs como contraste, diciendo tal cual qué recomienda Microsoft (§9.12); y un tema propio de DTO y su mapeo, ligado a U-N1.9 y al anexo.
- **Propuestas de `REV` §2 que evaluás:**
  - ampliar U-N2.1 conservando sus ids;
  - la tercera vía del acto transaccional en el SP;
  - las pruebas contra PostGIS;
  - el registro del SQL.
- **Fuentes:**
  - los núcleos `01-…`, `02-…` y `03-…` de `CT/OUTPUTs/Bitacoras/Nucleos/`;
  - `ART` §5.1;
  - de `KB/`: `Migraciones-SQL-Versionadas-Esqueletos`, `Migraciones-SQL-Versionadas`, `DataTier-DataBase-Layer`, `DataTier-DataBase-Layer-Acceso-NET` y `Clean-Architecture-DataManager`, por sección;
  - la documentación oficial de Microsoft Learn: EF Core (herencia, migraciones, herramientas `dotnet ef`, *reverse engineering*, relaciones y seguimiento), inyección de dependencias y host genérico en ASP.NET Core, controladores frente a Minimal APIs. Va con URL y fecha, y las versiones según la regla 2.

### ENM-E · Guía 1: el sistema de diseño V2 del panel y la integración de proyectos no .NET por bundle JS

- **Archivo:** `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-E-Guia-1-Sistema-De-Diseno-Y-Bundle-JS.md`, de 16.000 a 28.000 caracteres.
- **Voces:** diseño web, UX y flujo de usuario, la de .NET, V-GIS (para el mapa) y V-NOV.
- **Lo que decide quien pidió (AJ-6):**
  - el estilo de diseño del panel, con estilos, botones, grillas, ABM, asistentes, filtros, orden, paginado, menú lateral y barra superior;
  - Blazor Interactive Server;
  - un apartado de integración de proyectos no .NET con bundles JS, «muy util para armar los mapas».
- **Propuestas que evaluás:**
  - el destino N4, con la unidad de bundle JS que amplía U-N4.6 y sirve a U-N9.4 (Leaflet);
  - la remisión de N4 a la consola conversacional de N12 (AJ-7), que es su dueña.
- **Fuentes, todas privadas (regla 9):** de `KB/`, `Template-HTML-Sistema-De-Diseno-V2`, `Template-HTML-Panel-De-Control`, `Template-HTML-Panel-De-Control-Recorridos`, `Template-Blazor-Interactive-Server-SDD-Default`, `Template-Blazor-Interactive-Server-Sistema-De-Diseno-V2`, `-Componentes`, `-Panel-De-Control` y `Bundle-JS`.
  - Del temario, `ART` §5.1 (N4) y §5.7 (N9), y los núcleos `04-…` y `09-…`.
  - Los ejemplos son del caso: el ABM de tramos y el mapa del tramo.

### ENM-F · Guías 4 y 6: la consola conversacional, los tres proveedores y el servidor Ollama local

- **Archivo:** `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-F-Guias-4-Y-6-Consola-Y-Proveedores.md`, de 14.000 a 24.000 caracteres.
- **Voces:** V-CAI, V-AGT, UX y flujo de usuario, la de .NET y V-NOV.
- **Lo que decide quien pidió:**
  - **AJ-7:** la consola o el asistente conversacional dentro del panel, como diseño de interfaz, en N12, con el sistema de diseño V2.
  - **AJ-10:** el ejemplo de cambio de adaptador de la guía 6 corre con tres proveedores por configuración: el servidor Ollama local, Gemini en su nivel gratuito por su endpoint compatible con OpenAI, y Claude por API. Lleva el aviso sobre los datos en el nivel gratuito, y usa sólo datos inventados.
  - **AJ-4:** la IA local es un «servidor Ollama local» que monta cada pasante. Nunca se usa una suscripción de consumo como motor.
- **Barrido:** buscá en `ART` §5.4 y §5.6, y en los núcleos `11-…` y `12-…`, toda mención a infraestructura propia o a «de la casa» referida a la IA. Proponé el texto que la reemplaza.
- **Fuentes:**
  - de `KB/`, que son privadas (regla 9): `AI-Layer-Chat-Console-Interface`, `AI-Layer-Console-Assistant-Building` y `AI-Layer-Conversational-Design`;
  - del temario, los núcleos `11-…` y `12-…`, y `ART` §5.4 y §5.6;
  - la documentación oficial de Ollama, de la compatibilidad con OpenAI de la API de Gemini y de sus condiciones del nivel gratuito, de la API de Claude y de `Microsoft.Extensions.AI`, con URL y fecha.

### N13 · Aplicaciones móviles con UICascaron (guía 7)

- **Archivo:** `CT/OUTPUTs/Bitacoras/Nucleos/13-Aplicaciones-Moviles-UICascaron.md`, de 24.000 a 38.000 caracteres.
- **Voces:** V-MOV (MAUI y Blazor WebAssembly mediante UICascaron), diseño web, UX, QA, la de .NET, la de contenidos académicos y V-NOV.
- **Lo que decide quien pidió (AJ-2):**
  - una guía que se basa en las anteriores, para construir aplicaciones móviles con el framework UICascaron;
  - explica los fundamentos de MAUI y de Blazor «siempre mediante el framework»;
  - es para la extensión de la PPS, que va a necesitar una aplicación como la PoC de relevamiento vial.
- **Lo que respondió UICascaron (`REV` §2 bis), que rige:**
  - **el contenido es Blazor WebAssembly servido en un `HybridWebView`, no Blazor Hybrid;**
  - el framework se cita por commit, `e63fe48`, y por conceptos, no por API;
  - RelevamientoVial, el ejemplo integrador, todavía no existe;
  - mientras tanto, se practica con la PoC mínima de `Demo/` y con la app de plantilla de la fase 537.
- **Lo que trata** (`PLAN` §4.1): la app de captura en campo con OTA firmada, el trabajo sin red con outbox, la cámara, el audio y el GPS. Conecta con el escenario E5 (relevamiento sin señal) y con PdC-8 (captura sin conexión) de `ART` §7, y con la API de la guía 1 como servidor.
- **Fuentes:**
  - `UICascaron-Framework/UICascaron/UICascaron/`, en el commit `e63fe48`: `Developer-Guide.md`, `MAUI-Framework-Developer-Guide.md`, los documentos 00 a 08 y 99, y `Demo/`. Se lee con `git -C UICascaron-Framework/UICascaron show e63fe48:<ruta>` o en el árbol, verificando el commit con `git log`;
  - `UICascaron-Framework/UICascaron/.github/profile/README.md`;
  - la documentación oficial de .NET MAUI (`HybridWebView`) y de Blazor WebAssembly, con URL, versión y fecha.
- **Lo que falta.** Si falta algo que sólo UICascaron puede responder, va en una sección «Preguntas a UICascaron», que la presidencia lleva por consulta registrada. No le escribís a otra sesión.

## 5. Lo que devolvés

Tu texto final tiene 5 líneas como máximo:
- la ruta;
- los caracteres (`wc -m`);
- cuántas unidades, temas y ejemplos nuevos o cambiados;
- cuántas propuestas evaluaste y cómo quedaron;
- los BLOQUEOS.
