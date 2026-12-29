Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T10:1x-03:00
Quién: presidencia de la mesa

# Carta — la vuelta corta de la LG-05E y del trazado de la guía 5 (fase 1244)

**Qué es.** La mesa 1237 dejó la lámina LG-05E y el trazado nuevo de la guía 5 (`TR5`). Su verificación salió OBSERVADA, por tres diferencias de contenido entre la lámina y el temario (`Notas/Rediseno/Verificacion.md`). Además, quien pidió mandó a las 09:5x un esquema de equivalencias entre el ciclo clásico (SDLC) y el SDD moderno, que llegó cuando la lámina ya estaba hecha. Esta fase corrige y suma; no rediseña. Quien pidió ya vio la lámina: lo que se corrige tiene que quedar claro en el control de cambios.

Las rutas y siglas son las de la carta 028 §2. `NR` = `BR/Guias/05-Desarrollo-Con-SDD/Notas/Rediseno/`. `LAM` = `OUTPUTs/Laminas/LG-05E-SDD-Estandar/`.

## 1. Lo que se corrige y se suma

1. **Las tres observaciones** (`NR/Verificacion.md`):
   - **converge no corre pruebas:** contrasta el código con la spec, el plan y las tareas, y agrega tareas (`templates/commands/converge.md` de Spec Kit v1.4.9). La lámina no puede decir que «verifica contra la spec» como si probara;
   - **las partes se cortan donde las corta el temario** (`TR5` §2: la parte 2 empieza en U-N8.4, con converge);
   - **la versión fijada:** la orden que fija la versión es la de `docs/installation.md:31` de Spec Kit (`--from git+…@v1.4.9`), no `uv tool install specify-cli` a secas.
2. **Los ids de tema:** cada concepto de la lámina lleva su `T-N8.k.j` de `TR5` §2 y §6 (pendiente del constructor, `NR/Lamina-LG-05E.construccion.md`).
3. **El esquema SDLC ↔ SDD de quien pidió:**
   - la imagen está en `CT/INPUTs/Equivalencia-Tracicional-Medologia-Tradicional-Vs-SDD.bmp`; mirala con Read. `INPUTs/` es de quien pidió: se lee y no se toca;
   - la fuente es el video https://www.youtube.com/watch?v=5HaOxAAA5qI. Abrí su página (WebFetch) para tomar el título, el canal, el autor y la fecha;
   - el MCP de Chrome no conecta en esta sesión: no lo uses. Lo que no puedas verificar queda SIN VERIFICAR.

   Lo que dice el esquema (lectura de Mi-Claudia, a confirmar con la imagen):
   - planificación y estándares ↔ constitución;
   - análisis de requisitos ↔ especificación;
   - diseño ↔ plan técnico;
   - desglose de trabajo ↔ tareas;
   - implementación ↔ implementación con IA y revisión;
   - pruebas y QA ↔ validación contra la spec;
   - mantenimiento ↔ cambios iniciados en la spec.

   Es material de un tercero: la guía arma su propia tabla y lo cita; no reproduce la imagen. **Si una fila del esquema choca con Spec Kit** (por ejemplo, «validación contra la spec» frente a converge), la tabla lo dice y manda Spec Kit.

## 2. Los roles

1. **Constructor de la lámina** (en paralelo con el 2). Corrige §1.1 y §1.2 en `LAM/LG-05E.def.json` y suma una zona chica con la tabla SDLC ↔ SDD (§1.3), en el estilo de la hoja. Regenera con su generador, corre el verificador y actualiza `LEEME.md` y el control de cambios (1.0 → 1.1), diciendo qué se corrigió. No toca la LG-05. Escribe `NR/Lamina-LG-05E.v1-1.md`, de 2.500 caracteres como máximo.
2. **Ajustador del trazado** (en paralelo con el 1). En `TR5`:
   - suma la tabla SDLC ↔ SDD donde está la tabla B ↔ C, como contraste, con su fuente y las diferencias con Spec Kit;
   - alinea con §1.1 lo que diga de converge, de las partes y de la versión;
   - suma la fila al control de cambios.

   Escribe `NR/Trazado.v2-1.md`, de 2.000 caracteres como máximo.
3. **Verificador (al final).** Comprueba §1 en la lámina (SVG y PNG) y en `TR5`, que los ids de la lámina existan en `TR5` §2, y que la fuente del esquema esté citada con lo que se pudo verificar. Escribe `NR/Verificacion-2.md`, de 2.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

Cada rol termina con un texto de 3 líneas como máximo.
