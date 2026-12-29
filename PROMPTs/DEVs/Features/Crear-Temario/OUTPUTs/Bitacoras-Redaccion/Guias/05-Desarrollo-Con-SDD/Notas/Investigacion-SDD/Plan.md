# Plan de la investigación del SDD con evidencia (para que lo vea quien pidió antes de ejecutarlo)

Presidencia de la mesa de Activo-Viales, 9/12/2026. Lo pidió quien pidió a las 10:3x: «pasale todo esto a la mesa […] para que investigue y te devuelva su plan». **No se ejecuta hasta que lo vea.**

**De dónde parte.** La mesa 1237 investigó Spec Kit y el SDD en equipo con un alcance estrecho: dos investigadores, pocas consultas y ninguna registrada. Por eso dio por ausente algo que existe. Esta investigación corrige eso con método, y alimenta la guía 5 (ajuste antes de la 1153) y la guía de equipo (1239).

## 1. Las preguntas

1. **El «estándar»: la decisión de quien pidió, documentada.** Quien pidió decidió (10:3x): «Spec Kit lo creó y lo mantiene GitHub, ya tenemos un standar claro para poder referenciarnos».
   - La guía 5 y la de equipo se referencian en Spec Kit y en la documentación oficial de GitHub (Spec Kit, PR, Issues y Projects), y encaja con «basate en github no mas».
   - Kiro y BMAD quedan como variantes de contraste, no como referencia.
   - Lo que queda es dejarlo documentado con su fuente oficial: el anuncio del blog de GitHub, el repositorio `github/spec-kit` y su historia, y la documentación de Spec Kit. La guía lo dice en una línea: «estándar» quiere decir aquí la herramienta abierta que creó y mantiene GitHub, no una norma de un organismo.
2. **¿Cómo trabaja un equipo con SDD?**
   - (a) Cómo se coordinan y gestionan las tareas.
   - (b) Cómo se relevan los requerimientos.
   - (c) Cómo entra un requerimiento nuevo.
3. **El PR y la gestión de issues, sólo con GitHub.**
   - El PR: su tamaño, la plantilla, el vínculo con el issue y la spec, la revisión, las reglas de rama y los criterios para aprobar.
   - Los issues: los formularios y plantillas, las etiquetas, los sub-issues, Projects (tableros, campos e iteraciones), y la asignación a una persona o al agente de código de GitHub.
4. **La hipótesis de quien pidió: una spec, un issue, un desarrollador con su agente.** Qué fuentes la sostienen, la matizan o la contradicen, y con qué herramienta se hace en cada caso: las extensiones de Spec Kit para Issues, el reparto de specs en Kiro y la asignación de issues en GitHub.
5. **Qué cambia.** En la guía 5 (`TR5` 2.1 y LG-05E 1.1) y en la guía de equipo (la semilla de la 1239).

## 2. El método

- **Los ángulos de búsqueda,** cada uno con sus consultas en inglés y en castellano:
  - la herramienta: Spec Kit como referencia; Kiro, BMAD y Tessl sólo como contraste;
  - el equipo («spec-driven development team», «spec per developer», «spec division»);
  - GitHub (PR, Issues, Projects, el agente de código);
  - las empresas (experiencias publicadas);
  - lo académico (arXiv, Google Scholar, ACM e IEEE);
  - los analistas (Thoughtworks, martinfowler.com, InfoQ);
  - las críticas («spec-driven development criticism», «waterfall»).
- **Cada búsqueda se registra:** la consulta, el buscador, la fecha, los resultados que se miraron y cuáles se abrieron.
- **Las páginas se leen enteras.** Un resumen de búsqueda no es una fuente. El MCP de Chrome está permitido, cerrando la pestaña al terminar; hoy no conecta en la sesión de la mesa, así que sirve si se reconecta. Si no, las páginas se leen con el lector web, y los videos por su página.
- **Los tipos de fuente y su peso,** de mayor a menor:
  1. oficial primaria (la documentación y el repositorio de la herramienta, GitHub Docs);
  2. académica revisada por pares;
  3. preprint;
  4. experiencia publicada de una empresa, con sus datos;
  5. analista;
  6. blog del proveedor;
  7. promocional (Aviator, Augment…), que se rotula así.

  Cada afirmación lleva su cita literal, la URL y la fecha de lectura. Las fuentes de las 10:2x y 10:3x de Mi-Claudia entran como punto de partida y se verifican.
- **Las ausencias, con su evidencia** (carta 019 §6): qué se buscó, dónde y con qué términos. Nunca «no existe»: «en las fuentes leídas no aparece».
- **Los roles:**
  - cuatro investigadores, con Fable, cada uno desde dos ángulos por lo menos: uno para las preguntas 2a y 2b, otro para la 2c y la 4, otro para la 3 (GitHub), y otro para la 1 (la documentación oficial) y las críticas;
  - un **refutador** que busca la contraevidencia y revisa cada ausencia con búsquedas propias;
  - una **síntesis** que responde las cinco preguntas y separa lo que dicen las fuentes de la inferencia.

## 3. Los entregables

Todo en `BR/Guias/05-Desarrollo-Con-SDD/Notas/Investigacion-SDD/`:
- `Busquedas.md`: el registro de cada búsqueda;
- `Fuentes.md`: el catálogo, con el tipo, el peso, la fecha y si se leyó entera;
- una nota por investigador (`Inv-1.md` a `Inv-4.md`), con las preguntas que cubre;
- `Refutacion.md`;
- `Sintesis.md`, que trae lo que cambia en la guía 5 y la semilla nueva de la guía de equipo.

Después, en la fase de ajuste: `TR5` 2.2 y, si hace falta, la LG-05E 1.2, con las filas de la errata 2.1.3.

## 4. Fases, costo y cómputo (para INFRA)

| Fase | Qué | ktok | Reloj | Cómputo |
| --- | --- | --- | --- | --- |
| **I · Investigación** | 4 investigadores, refutador y síntesis | ≈ 340 (tope 425) | ≈ 1,25 h | Sin cómputo: lectura web |
| **II · Ajuste de la guía 5** | `TR5` 2.2 (qué es el «estándar»; lo que cambie), LG-05E si hace falta, y verificación | ≈ 100 (tope 125) | ≈ 45 min | Sin cómputo |

La guía de equipo (1239) parte de `Sintesis.md`: su parte de investigación se achica, y su estimado baja de 1.050 a ≈ 900.

## 5. Lo que toca de la 1153 y la 1239

- **La 1153** (escritura de la guía 5, hoy 19:00 a 19:30, con el OK de quien pidió antes de las 19:00) espera a la fase II. Si la I arranca cerca de las 12:00, la II cierra cerca de las 14:30, con tiempo para que quien pidió vea la estructura final antes de las 19:00.
- **La 1239** (guía de equipo, 18:56 a 22:11) parte de la síntesis, no de la semilla de la 1237.
- Si quien pidió cambia algo del plan, se ajusta antes de pedir fechas a INFRA.
