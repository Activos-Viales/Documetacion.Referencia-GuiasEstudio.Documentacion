# Borrador del despacho de la fase 1158 (anexo de la carta 019) — 4c, ID-2C, `B-Tradicional/`, `Comparacion.md` y PdC-6

- **Pieza:** `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/`: `B-Tradicional/`, `C-Con-SDD/` (ID-2C) y `Comparacion.md` (EJ-N8.10); y `RG/Integracion/Pruebas-De-Concepto/PdC-6-…/`. Todo nuevo: hoy `RG/Integracion/` sólo tiene ID-1 (`ls`, 12:3x). Notas en `BR/Integracion/ID-2/Notas/`. Sin `TR`: rigen `ART` §7, `NI` §5 y §6, `PLAN` §5.4 a §5.6 y `TR5` §3, §4 (fila «Caso»), §6 y §8, en la 2.2 de la 1251 (hoy, en verificación).
- **Va sobre la guía 5 rediseñada** (carta 028 §0; `RN8` §7 y §8; si `ART` difiere, manda `RN8`): Spec Kit 1.4.9, un desarrollador con su agente, por funcionalidad. De `ART` §7 y de `NI` **no valen** acá:
  - «el nivel de producto es el de B» y el I0 de C: C arranca de una funcionalidad, y E7 queda sólo en B;
  - «el mapa en dos niveles»: fue, con el puente a Scrum, a la guía de equipo (1239). **ID-2C no lo usa,** ni issues, ni un PR por spec;
  - «la memoria, las skills y los subagentes de la guía 4»: en C los trae Spec Kit (`TR5` §4).
- **«C» es la línea (SDD):** la «porción C» de `CDE` §2 es I4.
- **Lo que usa** (`ls` al lanzar; si falta o no compila, BLOQUEO, sin rehacerlo): de la 1153, `RG/Ejemplos/05-SDD/EJ-N8.5-…` a `EJ-N8.9-…` (hoy no existen); de la 1156, ID-1 en `id1-i1` e `id1-i2` (hoy `git tag -l 'id*'` no trae nada); de la 1151, EJ-N7.6 a EJ-N7.9 (`Ejemplos/03-Tradicional/`, hoy vacía); de la guía 1, EJ-N1.11 (esqueleto) y EJ-N3.6 (contrato); `CDE` 0.2.0.

## Orden y roles (`ART` §7; las voces, de `PLAN` §6.2)

1. **V-COO fija el alcance,** sin cómputo: `Notas/ID-2.alcance.md` (≤ 3.000): las funcionalidades de C y lo que cambia en `ART` §7 y `NI` §5, para la errata. Nadie construye antes.
2. **Escritor de B,** sin cómputo, en paralelo con el 3. **`B-Tradicional/` la construye esta fase** (revisión cruzada de la 1245): un `README.md` con los artefactos del método sobre E1, por id (EJ-N7.6, 7.7 y 7.9), y las etiquetas de ID-1 que existan. El código se enlaza, no se copia (`PLAN` §5.6).
3. **Constructor de C** (cómputo; V-SDD, V-AGT, V-NET), uno, en serie. Una carpeta `specs/NNN-…/` por funcionalidad; la constitución, una vez:
   - `id2c-i1`: el estado de EJ-N8.5 (EJ-N1.11 con `.specify/` y la constitución), como copia que crece, declarada; una solución propia (`PLAN` §5.5);
   - `id2c-i2`: `specs/001-…`, E1 (el alta del tramo, HC-2; el resto de I2 lo fija V-COO): el ciclo entero, de specify a converge, con las pruebas pedidas en SK-2 y la matriz criterio → prueba sin filas vacías;
   - `id2c-i3`: E2 (HC-5, HC-6), que entra por la spec (T-N8.0.3);
   - `id2c-i4` (HC-7, HC-8) e `id2c-i5` (HC-9): sólo si la presidencia los deja (punto 1); si no, A CONSTRUIR.

   Cada una deja `SALIDA.md` y `Notas/ID-2C.<NNN>.ejecucion.md` (≤ 3.000): tiempos, vueltas de converge y defectos. La que no cierra no se etiqueta.
4. **Constructor de PdC-6** (cómputo; V-QA), con `id1-i2` e `id2c-i2`.
5. **Escritor de la comparación** (V-COO, V-NOV): `Comparacion.md` y los `README.md` de C y de PdC-6.
6. **Revisión** (V-QA, V-SDD, V-NOV) y aplicador; G4, con el umbral PROPUESTA (PP-2).

Entre funcionalidades, el etiquetador de la 1157 (su decisión 3), con `Integracion/ID-2-Misma-Porcion-B-Y-C` e `id2c-i<n>` (punto 3).

## `Comparacion.md` (EJ-N8.10 · AC, ILUSTRATIVO) y PdC-6

- **Dos tablas** (`RN8` §7): E1 con B y con C (artefactos, tiempos declarados y defectos; `NI` §5.3 y §5.4), y «C a mano» (guía 4) frente a «C con Spec Kit», como correspondencia, sin otra aplicación. Son contraste: ninguna fila baja una línea a la otra.
- **PdC-6: qué comparación mala la pasaría** (`NI` §6), y con qué se combina:
  - *la que sólo mide tiempo:* va con los defectos y el orden declarado (B primero: C ya conoce el dominio). Los tiempos son de agentes, no de pasantes: la tabla lo dice y no concluye cuál es más rápido (PP-3, al piloto);
  - *la que cuenta defectos con una vara por lado:* las mismas pruebas de caja negra contra las dos API: las del contrato (EJ-N3.6) y `pruebas/probar.sh` de ID-1. B se levanta de `git archive id1-i2`, fuera de `RG/`;
  - *la que da los ejes por fijos sin mirarlos:* cotejo corrido del esqueleto (`diff` de `id2c-i1` contra EJ-N1.11) y del contrato (el OpenAPI de C contra el de EJ-N3.6). Se ve en rojo una vez, con una ruta cambiada en una copia en `/tmp`;
  - *la C que leyó a B:* la compuerta que sigue.

## Las sesiones con el agente

Con **la compuerta del despacho de la 1153,** como quede firmado (hoy sólo hay `borrador-1153.md`): las corre un agente aparte del workflow, y `SALIDA.md` registra herramienta, modelo, versión y fecha. La frase de cada spec y las respuestas de clarify **se escriben antes,** en un archivo ILUSTRATIVO; quien escribe **copia la sesión, no la redacta.** El agente recibe sólo el repo de trabajo, el comando y la consigna: **no lee ID-1 ni `Ejemplos/01-Clean/`,** y el revisor lo mira en la sesión. El agente con suscripción es una herramienta del pasante, nunca el motor (AJ-4). Nada corre con `RG/` como raíz git: el repo de trabajo va afuera (`git init`), y cada funcionalidad cerrada se copia a `C-Con-SDD/` sin `.git`.

## Imágenes, cómputo y cierre

- Imágenes, todas en i9dev (`docker image ls`): `python:3.13.18-slim` (uv y specify), `mcr.microsoft.com/dotnet/sdk:10.0.403`, `mcr.microsoft.com/dotnet/aspnet:10.0.14` y `postgis/postgis:18-3.7` (volumen en `/var/lib/postgresql`). No se trae otra. Paquetes: `RG/Directory.Packages.props`.
- Cada compose, con un solo turno: `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '60 minutes','1158 ID-2C <NNN>')`, `docker compose -p guias-id2c up -d --build`, pruebas y captura, `docker compose -p guias-id2c down -v` e `infra.cerrar_turno(<id>)`. Puertos por variable: 8380 y 8381. En PdC-6, B va con `-p guias-id2-b`, `ETIQUETA_ID1=pdc6`, 8382 y 8383. Las imágenes de C son `guias-id2c-api` y `guias-id2c-panel`, nunca `tramos-api`.
- `docker run` y `docker build` sueltos, con `Gestion/herramientas/infra-db/correr-con-turno.sh`. Nombres con `guias-`; nunca un contenedor ajeno. ~3 CPU-h. **Turno en cola:** carta 019 §7 (20 minutos como máximo; después, BLOQUEO con su número).
- **Al terminar no queda nada encendido.** Cada ejecutor corre `docker ps --filter name=guias-id2` y `docker volume ls --filter name=guias-id2`, y frena y borra lo suyo y el repo de trabajo. Su nota lo dice.

## Reglas de texto

- **La regla del largo:** las 13 líneas de la carta 026 §3. Las ausencias, con su evidencia (carta 019 §6).
- En `RG/` no va nada de la bitácora. Ningún secreto (se revisan `.specify/` y los archivos del agente), fuente privada ni host. Datos ILUSTRATIVOS. Ninguna PdC va como ejecutada sin su `SALIDA.md`. Sin commit ni push, salvo el etiquetador.

## Decisiones de quien pidió

- Carta 028 §0 y las de hoy: el estándar es Spec Kit, de GitHub; la guía 5, sin puente; PR e issues, sólo con GitHub y en la guía de equipo.
- P-1, P-2, P-6 y P-7 no tocan la pieza. En las dos ramas: P-3, sin Testcontainers; P-4, sin claves; P-5, G4 con el umbral PROPUESTA.

## Cotejo (no hay `TR`: contra `NI` §5.4 y §6 y `RN8` §7)

- **B:** EJ-N7.6, 7.7 y 7.9 (AC, 1151, enlazados); EJ-N6.3 (el PR, con la publicación); `id1-i1` e `id1-i2`.
- **C:** EJ-N8.5; EJ-N8.6 a 8.9 (citados); `id2c-i1` a `id2c-i3`.
- **Común:** EJ-N1.11 y EJ-N3.6; EJ-N1.16, EJ-N8.10 y PdC-6 (AC, esta fase).
- **Deja:** a la 1163, los enlaces de U-N8.1 a EJ-N8.10, de U-N1.5 a EJ-N1.16 y de B a `id1-i3` a `id1-i5`, y la errata de `ART` §7.

## Para la presidencia

1. **El alcance de C.** `ART` §7 y `PLAN` §5.6 dicen «I0 a I5»; la comparación sólo pide E1, con E2 como cambio (`NI` §5.1). El ciclo es serial y la ventana, de 16:40 a 18:25. Propongo: obligatorio hasta `id2c-i3`; `i4` e `i5`, si entran, o A CONSTRUIR, y a la errata.
2. **¿C repite E1?** La 1153 ya lo corre (EJ-N8.6 a 8.9). (a) Lo escrito: ID-2C lo corre de nuevo y mide acá; quedan dos specs de E1, que pueden diferir. (b) Parte de EJ-N8.9 y suma desde E2: más barato, y la medida de C sale de notas ajenas. En las dos, **la medida de B sale de la 1156, que no se instrumentó para comparar:** la presidencia pasa sus tiempos de I2, y la tabla declara la asimetría.
3. **El etiquetador choca con la 1157:** corren a la vez sobre el mismo `RG/`, y el control `git status --short` da BLOQUEO en las dos. Propongo controlar lo preparado: tras `git add -- <carpeta>`, `git diff --cached --name-only` sólo trae rutas de esa carpeta. La de PdC-6 se suma.
4. **«Un compromiso estable»** (`NI` §6): la 1158 no espera a la 1157; B enlaza `id1-i1` e `id1-i2`. Con 1158 ← 1157 iría de 18:25 a 20:10, pegada a la 1163.
5. **La 1153, firmada y cerrada:** fija la herramienta y la versión del agente, cómo entra git al contenedor de uv y dónde va el repo de trabajo.
6. **Cuatro fases a la vez** de 16:40 a 18:25 (1157, 1158, 1239, y la 1154 o la 1160): es de INFRA. Los 1.970 ktok son anteriores al rediseño: SIN MEDIR.

## Decisiones de la presidencia (9/12 12:4x), que rigen sobre lo de arriba

1. **El alcance de C:** obligatorio hasta `id2c-i3`. `id2c-i4` e `id2c-i5` entran sólo si caben en la ventana de la base, sin ampliar el tope. Si no, quedan A CONSTRUIR, con su fila en `ERR` §2.
2. **C no repite E1: rige (b).** `id2c-i2` es el estado de EJ-N8.9 con la spec 001 convergida: se copia y se declara. C suma desde E2 (`id2c-i3`).
   - La medida de E1 en C sale de las notas de la cadena de la 1153, que registran tiempos, vueltas de converge y defectos (despacho de la 1153, decisión 15).
   - La de B sale de las notas de la 1156.
   - Las dos salen de notas, y B no se instrumentó para comparar: `Comparacion.md` lo declara y no concluye cuál es más rápido.
3. **El etiquetador** (choque con la 1157). El control pasa a ser `git diff --cached --name-only` después de `git add -- <carpeta>`, y tiene que traer sólo rutas de esa carpeta. Además, `add`, `commit` y `tag` corren juntos bajo `flock` sobre `RG/.git/guias-commit.lock`. Esa misma traba la usan la 1157 y la presidencia al commitear.
4. **La 1158 no espera a la 1157:** B enlaza `id1-i1` e `id1-i2`.
5. **La 1153 está firmada.** Rigen sus decisiones 4 (git en el contenedor), 13 (cómo se corre el agente, compuerta R2) y 5, con un repo de trabajo propio: `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/id2c-1158/`, que se borra al cerrar. `TR5` 2.2 está CONFORME (`Verificacion-4.md`).
6. **Las horas y las fases simultáneas:** rige la ventana de la base (hoy, de 17:15 a 19:00). El reparto de la ventana es de INFRA.
7. **Lo que deja la fase** (choque C de la revisión cruzada):
   - las filas que cambian `ART` §7 y `NI` §5 las suma esta fase a `ERR` §2, además de dejarlas en `Notas/ID-2.alcance.md`;
   - el enlace de B con `id1-i3` a `id1-i5` es de la 1328;
   - los enlaces de U-N8.1 a EJ-N8.10 y de U-N1.5 a EJ-N1.16 son de la 1163.
