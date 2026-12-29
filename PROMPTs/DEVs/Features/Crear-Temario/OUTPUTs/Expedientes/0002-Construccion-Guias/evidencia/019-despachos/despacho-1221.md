# Borrador del despacho de la fase 1221 (anexo de la carta 019) — G2-b, la ola C de la guía 2

- Pieza: 02-Pruebas. TR = BR/Guias/02-Pruebas/Trazado.md (TR-G2, 1.3). Es la ola C (TR §8) y sale de partir la 1149 (`Propuestas-Prerrequisitos-A.md`, fila 10 y «G2-b»). La 1149 (G2-a) escribe U-N5.1 a U-N5.7, con T-N5.4.2 y un hueco para EJ-N5.13.
- **Lo que tiene que estar escrito antes, y se lee antes de construir** (al 9/12 10:2x no existe nada de esto; se comprueba con `ls` al lanzar):
  - de la 1149: BR/Guias/02-Pruebas/U-N5.4.md (T-N5.4.1 a T-N5.4.3, y el hueco de EJ-N5.13 en la parte 4 de T-N5.4.2), con EJ-N5.8 en RG/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/ y su `SALIDA.md`, y EJ-N5.7 en EJ-N5.7-Tramo-Incompleto/;
  - de la 1150: BR/Guias/Complemento-Entorno/U-N6.6.md, con EJ-N6.15 (`ci.yml` y `ci.sh`, un verde y un rojo provocado) en RG/Ejemplos/Complementos/Entorno/EJ-N6.15/, y BR/Guias/Complemento-Mapas-Y-GIS/U-N9.3.md, con EJ-N9.5 (la capa publicada y la regla en la base) en RG/Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada/.
- Plantilla: PL 0.4 (fase 1216), con las reglas de la carta 019 §5 y la marca partida de TR §10.2. Notas en BR/Guias/02-Pruebas/Notas/.
- **Lo que hace esta fase, en dos unidades:**
  1. **«U-N5.8» entera** (apertura, T-N5.8.1 y T-N5.8.2), en BR/Guias/02-Pruebas/U-N5.8.md, con EJ-N5.12 en su parte de CI. La marca es partida (K-I.4): la parte de CI, opcional condicionada, como U-N6.6; la de la spec, sin fuente en el Plan, se aplica en la guía 5 (U-N8.4). «spec» se glosa en una línea y remite a la guía 5 (TR §2, V-NOV).
  2. **«EJ-N5.13 y la parte 4 de T-N5.4.2»:** el ejecutor construye EJ-N5.13, y la mesa reemplaza sólo el bloque del hueco en U-N5.4.md, con Edit, sin tocar el resto. Excepción a la regla 2 de la carta 019, como en la 1220.

  Las dos unidades corren en paralelo: no comparten archivo ni contenedor.
- **EJ-N5.12 (AC, integración parcial; T-N5.8.1 y T-N5.8.2):** RG/Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/.
  - La guía 2 decide qué corre y cómo se separa; el pipeline es de U-N6.6 (`ART` §5.2.1, «U-N5.8 en la guía 2»). EJ-N5.12 llama al mismo `ci.sh` de EJ-N6.15 (`Propuestas-Prerrequisitos-A.md`, fila 12; T-2): no escribe un pipeline propio.
  - Las suites, por categoría: las unitarias de EJ-N5.7 sin categoría; la de EJ-N5.8 con `[Category("Base")]` y su propia variable (carta 021 §2.2), con PostGIS. La E2E (navegador) lleva su categoría y queda fuera del paso que se corre aquí: la línea lo dice.
  - Los proyectos, por ruta relativa, sin copiar código (P-CENT.2).
  - `SALIDA.md`: un verde y un rojo provocado (una unitaria rota a propósito, que deja el paso en rojo). La corrida en GitHub «se captura con la publicación» (1165), como EJ-N6.3 (carta 019 §4). Sin `act`.
  - **T-N5.8.2** (sin pregunta propia: comparte la de T-N5.8.1) enseña la regla «una prueba generada con IA no se acepta sin verla fallar» con el rojo provocado de EJ-N5.12, como **criterio de esta guía**: no cita `KB-MESA` (privado; TR §9). No se corre ningún modelo. La 1153 (tanda 3) necesita esta sección escrita.
  - **La parte de la matriz** (criterio → prueba de la spec, compartida con EJ-N8.9) es de la 1153, tanda 3. Aquí queda en la línea de estado del ejemplo: «A CONSTRUIR: se completa en la guía 5».
- **EJ-N5.13 (AC, complementario; T-N5.4.2):** RG/Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/. Los casos de los Bloques 1 y 2 (N5 §7, fila de EJ-N5.13; `FPT:L754-L756`):
  - la cuenta de consulta no escribe;
  - los límites de la cuenta de técnico;
  - QGIS y la aplicación conviven: la escritura de QGIS se simula con la cuenta de técnico por SQL, y se declara así;
  - la geometría fuera de la provincia, rechazada por la regla en la base;
  - la capa publicada sin bajas;
  - el código repetido.

  Corre sobre el esquema y el SQL de EJ-N9.5, que copia o aplica por ruta relativa sin editar su carpeta. EJ-N9.5 no repite estas pruebas (TR-MAP §4; Coordinación R5). Cada caso se ve en rojo antes de darse por bueno (U-N5.2). Pruebas con `[Category("Base")]` y su variable. Si EJ-N9.5 no está o no corre, el ejecutor escribe BLOQUEO y no lo rehace.
- **La parte 4 de T-N5.4.2:** presenta EJ-N5.13 con su línea de estado, y nombra EJ-N9.5 y U-N9.3 por id, con el enlace marcado para la etapa 6 (carta 019 §5). Los criterios salen ya de la sección escrita, no de `ART` §5.8.2 (TR §4).
- **Imágenes** (todas ya están en i9dev): `mcr.microsoft.com/dotnet/sdk:10.0.403` y `postgis/postgis:18-3.7`, con el volumen en /var/lib/postgresql y nunca en …/data. No se trae ninguna otra (ver la P-3). El ejecutor anota el digest que usó. Paquetes: los de RG/Directory.Packages.props; si falta uno, la versión estable vigente de nuget.org con su fecha, en la raíz.
- **El cómputo** (i9dev, ~0,3 CPU-h):
  - un `docker run` suelto va con Gestion/herramientas/infra-db/correr-con-turno.sh;
  - las dos piezas con base (dotnet y PostGIS en una red) van como compose, con un solo turno por unidad: `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '45 minutes','1221 G2-b <unidad>')`, después `docker compose -p guias-g2b-ci up` (unidad 1) o `-p guias-g2b-bloques` (unidad 2), al final `down -v` e `infra.cerrar_turno(<id>)`;
  - nombres de contenedor, red y volumen con el prefijo `guias-g2b-`; sin puertos publicados; ningún contenedor ajeno, ni los de la 1149 y la 1150.

  **Al terminar no queda nada encendido:** cada ejecutor corre `docker ps --filter name=guias-` y frena lo suyo. Los volúmenes de esta fase se borran: ninguna fase posterior los usa.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Cada pregunta guía lleva su pista (línea 10), y cada paso que se manda reproducir, su orden (línea 11). La parte 4 de T-N5.4.2 respeta el largo de la sección que escribió la 1149.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-). En SALIDA.md, la orden se escribe como la correría el lector, y el turno va en las notas. Ningún secreto en RG/: las claves de las cuentas de base van en un `.env` fuera del repo, con `.env.example`.
- DET = CT/ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md; N = CT/OUTPUTs/Bitacoras/Nucleos/05-Testing-Variantes-Y-Criterios.md. Fuentes de U-N5.8: su fila de TR §3; de EJ-N6.13 (`LE/`, público) no se transcriben las líneas del runner propio.
- **Decisiones de quien pidió, con sus dos ramas:**
  - P-3 (ryuk de Testcontainers, vence 11:30). Con respuesta afirmativa, la presidencia trae `testcontainers/ryuk` por digest y la variante de T-N5.4.3 corre en esta fase, en la unidad 2, con el socket de Docker que habilite INFRA, y su línea se reemplaza con Edit. Sin respuesta, queda compilada y sin corrida, como la dejó la 1149, y se repregunta antes de la 1163.
  - P-2 (QGIS). Con o sin respuesta, EJ-N5.13 usa sólo SQL: el caso de QGIS se simula con la cuenta de técnico. Si la 1150 corrió QGIS, la parte 4 remite a su captura.
  - P-1 (aprobada), P-4, P-5, P-6 y P-7 no tocan esta fase.
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza.
- Cotejo con TR §3 y §8 (redactor, 9/12 10:3x):
  - U-N5.8: EJ-N5.12 (AC, la parte de CI en esta fase y la de la matriz en la 1153);
  - U-N5.4, T-N5.4.2: EJ-N5.13 (AC, complementario, esta fase; TR §3 lo pone en la fila de U-N5.4);
  - TR §8: la ola C espera a U-N5.4 (1149) y a U-N6.6 (1150). Dependencias en la base: 1221 ← 1149 y 1150; 1153 ← 1221 (T-N5.8.2); 1161 ← 1221.

## Decisiones de la presidencia (9/12 11:4x), que rigen sobre lo de arriba

1. **Lo que pide antes de lanzar** lo controla `puede_lanzar`: la 1221 depende de la 1149 y la 1150. Al arrancar, el ejecutor hace el `ls`; si falta algo, BLOQUEO y no lo rehace. EJ-N5.12 llama al `ci.sh` de EJ-N6.15 (1150) y no escribe uno propio.
2. **EJ-N5.8:** la forma de conexión es la que quedó en su `SALIDA.md` (1149): base propia desde EJ-N3.15, con compose y un turno. Se copia de ahí.
3. **EJ-N5.11:** si la sonda de la 1149 lo pasó a esta fase, la presidencia lo suma como tercera unidad antes de lanzar y avisa a INFRA. Si no, no va.
4. **P-3 aprobada** (quien pidió, 9/12 10:55), con sus condiciones: sólo para esa corrida, con turno y desmontado al terminar.
   - **La imagen de ryuk es la que pide Testcontainers 4.17.0,** leída del propio paquete (`Testcontainers.dll`): `testcontainers/ryuk:0.14.0`, `sha256:7c1a8a9a47c780ed0f983770a662f80deb115d95cce3e2daa3d12115b8cd28f0`. La trajo la presidencia con turno.
   - **El socket de Docker** (`/var/run/docker.sock`) se monta sólo en el contenedor de esa corrida de pruebas (la variante de T-N5.4.3), con `correr-con-turno.sh`, y se desmonta al terminar: el contenedor sale con `--rm`.
   - **Al terminar,** `docker ps -a --filter label=org.testcontainers` tiene que quedar vacío. Si quedó algo, se frena y se borra, y la nota lo dice.
5. **T-N5.8.2 va sin modelo,** con el rojo provocado, como propone el borrador. Una prueba generada con el servidor Ollama local sería alcance nuevo: no va.
6. **T-5:** los ejemplos van en `Ejemplos/02-Pruebas/`, como dice `TR`.
7. **El estimado** sube a 215 (tope 269) por la corrida con ryuk. Lo carga la presidencia.

## Decisión de la presidencia (9/12 12:4x), que rige sobre lo de arriba

8. **EJ-N5.11 es la tercera unidad** (decisión 3). La sonda de la 1149 no encontró `Microsoft.Playwright.NUnit` 1.62.1, y EJ-N5.11 pasó a esta fase (`02-Pruebas/Notas/Sonda-Versiones.md` §2; `U-N5.5.aplicacion.md`, H-6).
   - **El ejecutor** construye EJ-N5.11 (AC; T-N5.5.1 y T-N5.5.4) como dice `TR`, en `Ejemplos/02-Pruebas/`:
     - el cliente `Microsoft.Playwright` es el del props (1.62.0) y el navegador, la imagen `mcr.microsoft.com/playwright:v1.62.1-noble`, ya en i9dev;
     - la búsqueda por rol (`GetByRole`, «Guardar»);
     - un verde y **un E2E en rojo provocado**: cierra el «verlo fallar» de U-N5.5, hoy SIN VERIFICAR;
     - compose con un solo turno, `-p guias-ej-n5-11`, `down -v` al terminar, y nada encendido.
   - **La mesa** reemplaza con Edit, en `U-N5.5.md`, sólo los bloques que anuncian EJ-N5.11 como A CONSTRUIR, y la marca SIN VERIFICAR de «verlo fallar» si el rojo se vio. Es la misma excepción a la regla 2 que la unidad 2.
   - Las tres unidades corren en paralelo, con proyectos de compose distintos.
   - **El estimado** sube de 215 a 395 (tope 494). Lo carga la presidencia y se le avisa a INFRA.
9. **El frontmatter de la guía 2.** Ésta es la última fase de escritura de la pieza (carta 019; carta 037, decisión 5). Al final, un redactor escribe `BR/Guias/02-Pruebas/00-Frontmatter.md` con el §7 de `TR` y los capítulos U-N5.1 a U-N5.8 tal como quedaron.
