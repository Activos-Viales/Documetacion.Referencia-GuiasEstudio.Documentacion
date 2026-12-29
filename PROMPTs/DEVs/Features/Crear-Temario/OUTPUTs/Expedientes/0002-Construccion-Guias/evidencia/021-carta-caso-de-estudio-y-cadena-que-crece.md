Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T01:40-03:00
Quién: presidencia de la mesa

# Carta — el caso de estudio dado y la cadena de código que crece (antes de la guía 1)

**Qué es.** La revisión de la cadena de código de la fase 1202 (`BR/Guias/01-Arquitectura-NET-Clean/Notas/Cadena.revision.md`) deja dos cosas que hay que resolver antes de escribir la guía 1:
1. **Falta el caso de estudio dado** (hallazgo 5). `ART` §4.3.1 y el marco (`MR` §8) dicen que la guía 1 usa como dato las historias, el diccionario y la matriz del caso, «dados en `01-Marco-De-Referencia/Caso-De-Estudio.md` (A CONSTRUIR)», y `TR-G1` §8 lo pide «antes de empezar». No se construyó en la etapa 0.
2. **La cadena no crece sobre el esqueleto** (hallazgo 2, P1). Ningún eslabón parte de EJ-N1.11, y la API final junta 11 proyectos de cinco carpetas, cuando U-N1.6 enseña un proyecto por capa. La causa es esta misma presidencia: la carta 019 §2.6 decía «no lo copiás». Esta carta la corrige.

Las rutas, abreviaturas y reglas son las de la carta 019 (§1 a §5); la autorización de cómputo es la de su §2.2. Además, `CAD/` = `BR/Guias/01-Arquitectura-NET-Clean/Notas/` (`Cadena.1.md` a `Cadena.5.md` y `Cadena.revision.md`), y `CDE` = `BR/01-Marco-De-Referencia/Caso-De-Estudio.md`.

## 1. El caso de estudio dado (fase del caso)

### 1.1 Qué lleva

`CDE` es el archivo de trabajo. La etapa 6 lo lleva a `RG/01-Marco-De-Referencia/Caso-De-Estudio.md`. Lleva:
- **El problema y los actores del caso:** se remite al marco (`MR`) por id y no se redefinen.
- **Los incrementos I0 a I7 como etapas del caso,** sin horas (`ART` L1510, ajuste 2).
- **Las historias del caso,** con sus criterios de aceptación: las que usan las guías 1 y 2 y la integración ID-1. Van «dadas»: la guía 3 enseña a producirlas (`ART` §4.3.1).
- **El diccionario de datos v1** de zona, ruta, tramo, activo y lo que usen los ejemplos de la guía 1, con:
  - nombre;
  - tipo;
  - largo o precisión;
  - formato, con un ejemplo válido y uno inválido;
  - obligatoriedad;
  - regla.

  **Se congela con los formatos que ya usa el código** (`CAD/Cadena.2.md` a `Cadena.5.md`: `RN99990020`, los prefijos RN, RH y RI, la precisión 9,3…), para que el código no cambie. Los valores que el caso no tiene de una fuente del organismo van ILUSTRATIVOS, y así se rotulan.
- **El catálogo v1 de tipos de activo:** los seis que fija el Plan de Trabajo de la PPS, en su orden y con el bacheo primero, frente a los 17 del sistema de referencia (`MR` §9, «Activo»).
- **La matriz nivel × operación,** de usuario por operación, que usa la guía 1 en U-N3.4.

Cada pieza dice qué guía la enseña a producir y cuál la usa como dato.

### 1.2 Fuentes

- `ART` §1.2, §2, §3.1 (el ejemplo trabajado), §4.3.1 y §5: U-N2.1 (diccionario), U-N3.4 (matriz) y N7 (historias).
- `NI` §1 y §3.
- `MR` §8 y §9.
- `CAD/`.
- El Plan de Trabajo de la PPS, según la carta 019 §5: su contenido se traslada sin anclas ni rutas, y las anclas van a las notas.

### 1.3 Roles

- **Constructora** (un agente; voces V-ACA, V-EDM, V-NOV y V-DOM, la del dominio vial). Escribe `CDE` y `BR/01-Marco-De-Referencia/Notas/Caso.construccion.md`, de 3.000 caracteres como máximo, con las anclas de cada pieza.
- **Refutador a ciegas** (un agente). Contrasta `CDE` con las fuentes y con el código de `RG/Ejemplos/01-Clean/`: cada formato del diccionario tiene que coincidir con lo que valida el código. Escribe `Notas/Caso.refutacion.md`, de 5.000 caracteres como máximo, con hasta 12 hallazgos (P0 a P3).
- **Aplicador.** Aplica o rechaza cada hallazgo, con el motivo, y escribe `Notas/Caso.aplicacion.md`, de 3.000 caracteres como máximo.

## 2. La cadena que crece (fase de retrabajo de la 1202)

### 2.1 La forma

**Cada carpeta de ejemplo de la cadena es la solución completa en ese paso:** una copia del paso anterior más lo que el tema agrega («copia que crece»).
- La base es el esqueleto EJ-N1.11: un proyecto por capa (Domain, Application, Infrastructure, Contracts y Api, según K-I.1), con sus pruebas por capa.
- EJ-N1.12 es EJ-N1.11 más la entidad `Tramo`.
- EJ-N1.13 suma el alta.
- EJ-N2.7 suma Zona y Ruta en Domain, y su configuración en Infrastructure; su segunda parte suma la migración.
- EJ-N2.14 suma las relaciones.
- EJ-N3.3 suma los controladores.
- EJ-N3.16 suma los DTO.
- **EJ-N2.15**, el anexo de mapeos, sigue siendo independiente: es un catálogo de filas compiladas, no un paso de la solución.

**Los nombres:** cada proyecto lleva el prefijo del ejemplo (`EJ-N1.12.Tramos.Domain`), para que todos convivan en `Ejemplos.sln`. El espacio de nombres es el mismo en todos los pasos (`Tramos.Domain`, `Tramos.Application`…), con `RootNamespace`, así el lector ve el mismo código crecer. Cada carpeta trae su `.slnx`.

La primera forma de la cadena quedó en el commit `f741df5` de la rama `construccion/escritura`. El código ya escrito se reutiliza: se lo lleva a su capa y no se reescribe. Cada eslabón:
- compila;
- corre sus pruebas;
- vuelve a capturar su `SALIDA.md` completa, con turno, porque cambian las rutas y los proyectos.

`CAD/Cadena.<n>.md` se reescribe con la forma nueva.

### 2.2 Las decisiones de la presidencia sobre los hallazgos de la revisión

- **H1:** la `SALIDA.md` de EJ-N2.14 se vuelve a capturar con la forma nueva.
- **H3:** las pruebas que piden base llevan `[Category("Base")]` y leen una variable propia, `ConnectionStrings__TramosPruebas`, nunca la de la API.
- **H4:** el alta pregunta, por un puerto de Application, si la ruta existe. Si no existe, responde 422, igual que el código repetido. El 23503 queda como defensa de la base. La carrera que da 23505 se enseña como límite, sin predecir su respuesta.
- **H7:** confirma el caso de uso, con `IUnidadDeTrabajo`, y no el controlador, como en el laboratorio. Las guías 1 y 2 explican ese mismo lugar.
- **H8:** la prueba del contrato compara los nombres de los campos y también su tipo JSON.
- **H9:** van a la raíz:
  - `Microsoft.NET.Test.Sdk`, `NUnit3TestAdapter` y `Microsoft.EntityFrameworkCore.Relational` 10.0.12 se fijan en `RG/Directory.Packages.props`, con la versión de nuget.org y la fecha;
  - el manifiesto de `dotnet-ef` 10.0.12 va una sola vez, en `RG/.config/dotnet-tools.json`.

  No quedan `Directory.Packages.props` anidados.
- **H10:** cada ejemplo entra en `Ejemplos/Ejemplos.sln` y en `Ejemplos/README.md`.
- **H11:** en `RG/` no va nada de la bitácora: fases, turnos, sesiones ni ids de decisión (K-…, P-…). En `SALIDA.md`, la línea de la orden se escribe como la correría el lector (`docker run …`), y la salida no se toca. El turno va en las notas.

  Esto vale también para los ejemplos de Entorno (EJ-N6.3 y EJ-N6.6): el revisor los barre.
- **H12:** el conversor de `Codigo` que vuelve a validar al leer se enseña como límite en la 1145. Aquí no se cambia.
- **El diccionario:** los formatos son los de `CDE` v1, que congela los del código. Si `CDE` ya existe cuando corre un eslabón, el eslabón lo lee y lo cumple.

### 2.3 Roles

- **Constructor de cada eslabón (1 a 5),** como en la carta 019 §2.6, pero copiando el eslabón anterior (§2.1). El eslabón 1 revisa EJ-N1.11, construye EJ-N1.12 y EJ-N1.13 como copias que crecen, y arma la raíz (H9).
- **Revisor de la cadena,** como en la carta 019 §2.7, más:
  - la forma de §2.1;
  - las decisiones de §2.2;
  - la coincidencia del diccionario de `CDE` con el código, si `CDE` existe;
  - el barrido de H11 sobre todo `Ejemplos/`.

  Escribe `CAD/Cadena.revision-2.md`.

## 3. Después (presidencia)

La presidencia:
- mide las dos fases;
- hace el commit de `RG/` en la rama local `construccion/escritura`, sin push;
- avisa a Mi-Claudia de las decisiones (regla 9; las cinco condiciones de la excepción se cumplen);
- lanza la 1144 a la 1146 con estos ejemplos y con `CDE` en su despacho.
