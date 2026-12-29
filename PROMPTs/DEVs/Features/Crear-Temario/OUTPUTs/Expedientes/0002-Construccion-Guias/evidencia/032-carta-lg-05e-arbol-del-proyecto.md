Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T10:3x-03:00
Quién: presidencia de la mesa

# Carta — la LG-05E 1.2: el árbol completo del proyecto (fase 1246)

**Qué es.** Quien pidió vio la LG-05E 1.1 y le gustó. Pide sumar una columna con la estructura completa del proyecto, como mapa conceptual. Literal (9/12 10:3x, por Mi-Claudia):
- «a la dercha o la izqueirda agregaria un imagen que muestre la estructura toda junta de como quedaria el proyecto con sus carpetas, y ficheros, a modo de mapa concpetual - quedaria de tal manera que lo miro y puedo reconocer el proyecto entero»;
- «con sus ficheros y partes».

`LAM` = `OUTPUTs/Laminas/LG-05E-SDD-Estandar/`; `NR` = `BR/Guias/05-Desarrollo-Con-SDD/Notas/Rediseno/`. Rigen la carta 028 §2 y la regla de las ausencias (carta 019 §6).

## 1. La columna

- **El árbol de un proyecto con Spec Kit, de punta a punta:**
  - `.specify/` (`memory/constitution.md`, las plantillas y los scripts);
  - la carpeta de comandos o skills del agente;
  - `specs/NNN-funcionalidad/` (`spec.md`, `plan.md`, `tasks.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md` y `checklists/`);
  - el código por capas de Clean, como el esqueleto de la guía 1 (EJ-N1.11 y su cadena: Domain, Application, Infrastructure, Contracts, Api y Panel);
  - las pruebas.
- **Cada archivo con sus partes adentro:** las secciones que trae su plantilla. Por ejemplo:
  - `spec.md`: User Scenarios & Testing, Requirements, Success Criteria, Assumptions…;
  - `plan.md`: Summary, Technical Context, Constitution Check, Project Structure…;
  - `tasks.md`: las fases y las tareas;
  - `constitution.md`: Core Principles y Governance.
- **Cada carpeta, archivo o parte lleva una etiqueta chica con el paso que lo produce** (SK-0 a SK-9), para unir el árbol con el ciclo.
- **La fuente:** el repositorio de Spec Kit en la etiqueta `v1.4.9` (clonado de nuevo en tu scratchpad si hace falta: `git clone --depth 1 --branch v1.4.9 https://github.com/github/spec-kit`). Las plantillas (`templates/`) y la estructura que crean `specify init` y cada comando. **Nada de memoria:** cada nombre de carpeta, archivo y sección sale de un archivo que abriste, y la nota dice cuál. El nombre de la funcionalidad del caso vial y lo propio de la guía 1 van ILUSTRATIVO.
- **Dónde va:** a la derecha o a la izquierda del ciclo, en el estilo de la hoja, legible en la pantalla. Si no entra en el ancho, decidilo y decilo en el LEEME.

## 2. Los roles

1. **Constructor** (con el generador de `LAM`). Agrega la columna a `LAM/LG-05E.def.json`, regenera, suma controles al verificador (el árbol coincide con la nota de fuentes) y lo corre. Actualiza `LEEME.md` y el control de cambios (1.1 → 1.2). Escribe `NR/Lamina-LG-05E.v1-2.md`, de 2.500 caracteres como máximo, con cada parte del árbol y su archivo de origen en v1.4.9.
2. **Verificador.** Contrasta el árbol con el clon de `v1.4.9`, nombre por nombre, y las etiquetas SK con `TR5` §6. Mira que no se nombre infraestructura propia. Escribe `NR/Verificacion-3.md`, de 2.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

Cada rol termina con un texto de 3 líneas como máximo. La LG-05 no se toca.
