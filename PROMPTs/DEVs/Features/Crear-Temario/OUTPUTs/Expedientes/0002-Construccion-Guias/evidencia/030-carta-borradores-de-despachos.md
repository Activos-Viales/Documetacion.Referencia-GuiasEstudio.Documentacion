Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T10:2x-03:00
Quién: presidencia de la mesa

# Carta — los borradores de los despachos de la tarde (fase 1245)

**Qué es.** Cada fase de escritura se lanza con su despacho: el anexo de la carta 019 que dice qué capítulos, qué ejemplos, quién los construye, con qué imágenes y qué decisiones valen. Antes de lanzar, el despacho se coteja contra el trazado (`TR` §3 y §8: cada capítulo, cada ejemplo y quién lo construye). Esta mesa escribe los **borradores** de doce despachos. La presidencia los revisa y los firma antes de lanzar cada fase. **Nadie lanza nada.**

## 1. Lo que leés (todos los redactores)

- **Los modelos**, en `EXP2/evidencia/019-despachos/`. Copiá su forma y su nivel de detalle:
  - `despacho-1146.md` (escritura de capítulos con cadena de código);
  - `despacho-1148.md` (compose con un turno);
  - `despacho-1152.md` (guía partida, imágenes con digest, orden entre ejecutores);
  - `despacho-1214.md` (subcadena y orden);
  - `despacho-1219.md` (indicaciones de quien pidió y recursos);
  - `despacho-1220.md` (fase con modelo).
- **Las cartas:** la 019 (los roles y las reglas comunes; §1, §2 y §5), la 021 §2.2 (la cadena de la guía 1) y la 026 (la regla del largo: §3, sus 13 líneas, que todo despacho cita).
- **Los prerrequisitos:** `CT/OUTPUTs/Bitacoras/Integracion-2/Prerrequisitos-Escritura.md` y `Propuestas-Prerrequisitos.md` (§2, las líneas de cada fase), con sus anexos A, B y C, y `Errata-2-1-3.md`.
- **El trazado de tu pieza** (`BR/Guias/<pieza>/Trazado.md`), entero, con §1, §2, §3, §8, §9 y §10.
- **El nombre y las notas de tu fase en la base,** con `Infra/Infra/herramientas/infra-db/infra-db.sh -c "select nombre, notas, ktok_est from infra.tarea_fase where id=<fase>"`. Es sólo lectura: no escribís en la base.

## 2. Lo que todo despacho trae

1. La pieza, el `TR`, los capítulos y el orden de escritura (`TR` §8), con lo que ya está escrito y la fase usa (rutas reales; mirá que existan con `ls`).
2. Por capítulo, los ejemplos con su estado (E, E\*, AC), su carpeta y **quién los construye**, y lo que la fase deja para otra.
3. Las imágenes y los paquetes. Las que hay en i9dev: `mcr.microsoft.com/dotnet/sdk:10.0.403`, `mcr.microsoft.com/dotnet/aspnet:10.0.14`, `postgis/postgis:18-3.7` (volumen en `/var/lib/postgresql`), `node:22-alpine`, `node:26.14.0-slim`, `python:3.13.18-slim`, `ollama/ollama:0.40.11` y `nginx:1.27.5-alpine` (en el compose de la G6-0), y `mcr.microsoft.com/playwright:v1.62.1-noble`, la única de navegador.
   - **Si la fase pide otra,** escribila en la sección «Para la presidencia» con su etiqueta exacta. Si es un runtime oficial de versión fija, la trae la presidencia con turno; si es software de terceros, es una pregunta a quien pidió.
4. El cómputo:
   - todo `docker run` con `Gestion/herramientas/infra-db/correr-con-turno.sh`;
   - un compose, con un solo turno (`pedir_turno_perfil` y `cerrar_turno`);
   - los nombres con el prefijo `guias-`;
   - nunca un contenedor ajeno;
   - **«al terminar no queda nada encendido»**, con su línea.
5. La regla del largo (carta 026 §3) y la regla de que en `RG/` no va nada de la bitácora.
6. Las decisiones de quien pidió que tocan la pieza. Las preguntas abiertas a las 10:2x:
   - aprobada: P-1 (el servidor Ollama local);
   - sin respuesta: P-2 (QGIS), P-3 (ryuk de Testcontainers), P-4 (claves de Gemini y Claude), P-5 (pasantes para G4), P-6 (Open WebUI) y P-7 (`Guides/RestAPI` de Lab-Documentos).

   El despacho trae las dos ramas, con y sin respuesta (el plan B de `Propuestas-Prerrequisitos.md`).
7. La revisión, con G4 como lectura crítica (PP-2).
8. **El cotejo, al final:** ejemplos por capítulo contra `TR` §3, y lo que faltaba y se sumó.

**Lo propio de algunas fases:**
- **1153 (guía 5):** va sobre el `TR` nuevo, la versión 2.1 de la fase 1237 (carta 028), y la lámina LG-05E. Espera el OK de quien pidió (espera 1240).
- **1154 (guía 6):** completa U-N12.3 sin reescribir T-N12.3.5 ni T-N12.3.6. Lleva `BR/Guias/06-Capa-IA/Notas/Pendientes-Presidencia-G6.md`, y el volumen `guias-ia-modelos` se borra al cerrar la fase.
- **1155 (guía 7):** sigue la receta de UICascaron (`BR/Guias/07-…/Insumos-UICascaron.md` e `Insumos-Emulador-UICascaron.md`), con la plantilla 0.1.3. El emulador corre en hpdev, con turno kvm (carta 023).
- **1156, 1157 y 1159 (etapa 4):** son integraciones, no capítulos. El borrador propone los roles (constructor del incremento con cómputo, revisor, quien escribe la parte del caso) desde `ART` §7, `NI` y el plan (`CT/OUTPUTs/Plan-De-Desarrollo.md`). Reusan el código de la guía 1 y EJ-N6.11 de la 1148, sin copiarlos.
- **1160 y 1161:** sus piezas salen del plan (`PLAN` §5 y §6).

## 3. Los roles

1. **Redactor de cada fase** (uno por fase). Escribe:
   - `EXP2/evidencia/019-despachos/borrador-<fase>.md`, de 9.000 caracteres como máximo, que termina con una sección **«Para la presidencia»**: lo que tiene que traer, decidir o preguntar antes de lanzar;
   - la fila de su cotejo en `CT/OUTPUTs/Bitacoras/Integracion-2/cotejos/<fase>.md`, con la forma de las filas de `Cotejo-Despachos.md`.

   No toca otros archivos. Su texto final tiene 3 líneas como máximo.
2. **Revisor cruzado** (después de todos). Lee los doce borradores y comprueba que no choquen entre sí:
   - nombres de contenedor, volumen y puerto;
   - el orden y las dependencias, contra `infra.tarea_dependencia`;
   - la misma imagen con dos etiquetas;
   - que cada uno traiga los puntos 1 a 8 de §2 y no contradiga ninguna decisión de quien pidió.

   Corrige lo que sea de forma. Escribe `EXP2/evidencia/019-despachos/Revision-Borradores.md`, de 5.000 caracteres como máximo, con una línea por borrador (LISTO u OBSERVADO, y por qué). Su texto final tiene 3 líneas como máximo.

## 4. Las afirmaciones de ausencia (quien pidió, 9/12 10:3x; asentada a las 10:26)

Una afirmación de ausencia («no hay fuentes», «nadie lo dice», «no existe», «no trae») es una afirmación más, y lleva su evidencia (`Redaccion-Guias-Y-Ejemplos.md`:L142: «Toda afirmación debe estar respaldada por evidencia verificable»):
- qué se buscó, dónde y con qué términos;
- qué se abrió y se leyó: un resumen de búsqueda no alcanza.

Si la búsqueda fue estrecha, se dice así y no se generaliza: «en las fuentes leídas (…) no aparece», nunca «no existe». Antes de afirmar una ausencia que importa, se busca desde varios ángulos.
