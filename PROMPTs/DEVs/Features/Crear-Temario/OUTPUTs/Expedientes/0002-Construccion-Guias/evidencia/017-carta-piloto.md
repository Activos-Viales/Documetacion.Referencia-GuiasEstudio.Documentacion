Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T20:45-03:00
Quién: presidencia de la mesa

# Carta — el piloto (fase 1141, etapa 1)

**Qué es.** El tema **T-N1.1.2 «Solución, proyecto, referencia»** (U-N1.1) recorre el flujo completo de una sección, con su ejemplo EJ-N1.1: escritura, revisión y aplicación (`ART` §3.3, etapa 1; `PLAN` §6.1). Lo que deja:
- **el molde real de una sección** y la plantilla corregida;
- **el costo medido de cada rol,** con el que la presidencia recalcula las etapas 2 a 6;
- **la propuesta de umbrales de G4;**
- **la decisión de partir o no la guía 1.**

También responde PP-2 y PP-4 (`ART` §10.1). La primera pregunta de PP-1 ya la respondió quien pidió (20:41): los pasantes son noveles, con C# básico, y probablemente no conocen la inyección de dependencias. Además corre dos sondas de versiones que quedaron abiertas.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3, **salvo la regla 5**: el ejecutor tiene cómputo, con turno. Además:
- `BR/` = `CT/OUTPUTs/Bitacoras-Redaccion/`;
- `PL` = `BR/00-Forma/Plantilla-Capitulo.md`;
- `TR-G1` = `BR/Guias/01-Arquitectura-NET-Clean/Trazado.md`;
- `PI/` = `BR/Piloto/`;
- `RG/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`, en la rama local `construccion/base-tecnica`.

`ART` es la **2.1.1**: si la fase 1186 todavía no cerró, leé igual la versión que haya.

## 1. Los roles

### 1.1 Ejecutor de EJ-N1.1 y de las sondas (cómputo)

**Autorización:** corrés **un** contenedor con `Gestion/herramientas/infra-db/correr-con-turno.sh`, con el perfil `prioritario`, 2 CPU, 4 GB y 0,5 h. Usás la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, con `--user $(id -u):$(id -g) -e HOME=/tmp`, y `RG/` montado en sólo lectura. Nada más: no instalás nada, no hacés push y no tocás el repo.

En ese único contenedor:
1. **Repetís EJ-N1.1 con el SDK fijado.** Es la solución con dos proyectos y una referencia: lo que muestran las capturas L02 y L03 de `LAB/capturas/` (`ART` §6), según U-N1.1 y T-N1.1.2. Lo armás en `/tmp`, con el `global.json` de `RG/`, y capturás:
   - `dotnet --version`;
   - `dotnet new sln`, `dotnet new classlib` y `dotnet new console`;
   - `dotnet sln add` y `dotnet add reference`;
   - el build;
   - la corrida;
   - **la falla provocada:** el `using` sin la referencia, que no compila.
2. **Sonda de P-ENM-D.1:** el restore de un proyecto con EF Core 10.0.12 y Npgsql 10.0.3, y otro con EF Core 10.0.16 y Npgsql 10.0.4, los dos con `.NetTopologySuite`.
3. **Sonda del NU1605:** el restore de `bunit` 2.15.2 con `Microsoft.AspNetCore.Components.WebAssembly` 10.0.11 y con 10.0.13.

Escribís `PI/EJ-N1.1-SALIDA.md`, con las órdenes y su salida completa, el SDK y el turno, y `PI/Sondas-Versiones.md`, con el resultado de cada sonda y una recomendación. Si el turno queda en cola más de 20 minutos, o algo falla, escribís «BLOQUEO» y seguís; el piloto cae a T-N7.3.3, como dice `ART` §3.3. Tu texto final tiene 3 líneas como máximo.

### 1.2 Mesa de escritura de la guía 1 (un agente, que despliega las voces)

Las voces son V-NET, V-ACA, V-EDM y V-NOV (`PLAN` §6.2). Leés:
- `PL`, entera;
- TR-G1: §1, §2, §3 (la fila de U-N1.1) y §7;
- `ART` §5.1.2: U-N1.1 y T-N1.1.2;
- el documento de detalle de N1 (`CT/ARTIFACTs/Temas/01-…`, la sección de U-N1.1);
- `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`;
- `PI/EJ-N1.1-SALIDA.md`, cuando exista. Si todavía no existe, escribís la parte 4 con las capturas L02 y L03 y dejás la marca «salida con el SDK fijado: pendiente».

Escribís `BR/Guias/01-Arquitectura-NET-Clean/Capitulos/U-N1.1/T-N1.1.2.md`: la sección completa, con las siete partes de `PL`, para el lector novato (C# básico). También la apertura del capítulo U-N1.1, de 800 a 1.500 caracteres, en `…/Capitulos/U-N1.1/00-Apertura.md`.

Escribís también `PI/Escritura.notas.md`, de 3.000 caracteres como máximo:
- lo que la plantilla no resolvió;
- lo que V-NOV marcó y cómo quedó;
- los caracteres de la sección, medidos con `wc -m`.

Tu texto final tiene 3 líneas como máximo.

### 1.3 Mesa de revisión (un agente)

Las voces son un revisor .NET que no escribió, V-EDL y V-NOV. Contrastás la sección con sus fuentes, con la salida de EJ-N1.1 y con el Profile (`IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`), y aplicás las compuertas G1 a G3 de `PL`.

**Para G4** (identificación por un lector humano novel, PP-2), proponés:
- la prueba de identificación de la sección: de 3 a 5 preguntas, con lo que tiene que responder un novato;
- un umbral, con su fundamento.

Lo marcás «PROPUESTA: se valida con un practicante». Un agente no reemplaza a G4.

Escribís `PI/Revision.md`, de 6.000 caracteres como máximo, con hasta 12 hallazgos (P0–P3, ancla y dirección), y la propuesta de G4. Tu texto final tiene 3 líneas como máximo.

### 1.4 Aplicador

Aplicás o rechazás cada hallazgo en la sección y en la apertura, con Edit, y escribís `PI/Aplicacion.md`, de 4.000 caracteres como máximo. Después escribís `PI/Molde.md`, de 4.000 caracteres como máximo: lo que la plantilla tiene que cambiar para el resto de la guía, como diferencias concretas contra `PL`, sin editar `PL`. Tu texto final tiene 3 líneas como máximo.

### 1.5 Analista de PP-4 (V-CAI, un agente, en paralelo)

Con `ART` §2.1, §5.6.1 y §10.1, el núcleo `CT/OUTPUTs/Bitacoras/Nucleos/12-…` (§1.3 y §7) y el trazado de la guía 6, respondés si hace falta el escenario **E8, «Consulta y registro conversacional del estado de un tramo»**, o si alcanza con E1 y E2. Va con evidencia y una recomendación, y sin crear el escenario.

Escribís `PI/PP-4.md`, de 3.000 caracteres como máximo. Sin cómputo. Tu texto final tiene 3 líneas como máximo.

## 2. Después del workflow (presidencia)

La presidencia:
- mide cada rol con `asentar-agentes`;
- recalcula las etapas 2 a 6 en `PI/Medida-Y-Recalculo.md`;
- decide si se parte la guía 1, a partir del largo medido por los 123 temas;
- le lleva todo a quien pidió con la 1142.
