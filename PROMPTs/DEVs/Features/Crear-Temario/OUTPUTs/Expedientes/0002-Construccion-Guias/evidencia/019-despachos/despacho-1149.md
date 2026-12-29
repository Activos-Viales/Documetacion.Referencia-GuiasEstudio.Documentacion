# Borrador del despacho de la fase 1149 (anexo de la carta 019) — G2-a, olas A y B de la guía 2

- Pieza: 02-Pruebas. TR = BR/Guias/02-Pruebas/Trazado.md (TR-G2, 1.3 · 2.1.1). Esta fase escribe U-N5.1 a U-N5.7 (22 temas). La ola C (U-N5.8, EJ-N5.12, EJ-N5.13 y la parte 4 de T-N5.4.2) es de la 1221 (G2-b; `Propuestas-Prerrequisitos.md` §1).
- Archivos: BR/Guias/02-Pruebas/U-N5.k.md, uno por unidad; notas en BR/Guias/02-Pruebas/Notas/. Plantilla: PL 0.4 (fase 1216), con la carta 019 §5. Las formas de TR §10 que PL 0.4 no traiga se siguen de TR §10 y se anotan.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Rigen sobre la carta 019 donde choquen y sobre el largo de TR §3 (SIN MEDIR). Cada pregunta guía lleva su pista (línea 10), y cada paso que se manda reproducir, su orden (línea 11).
- DET = CT/ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md; N = CT/OUTPUTs/Bitacoras/Nucleos/05-Testing-Variantes-Y-Criterios.md. El Plan se cita con el criterio de la carta 019 §5 (ya no rige la regla de TR §9 sobre lo privado); `KB-MESA` no se nombra.
- **Lo ya escrito que la fase usa** (`ls`, 9/12 10:3x):
  - guía 1, en BR/Guias/01-Arquitectura-NET-Clean/: U-N1.2 a U-N1.5, U-N1.9 (T-N1.9.2), U-N2.2 a U-N2.5, U-N3.1, U-N3.4, U-N3.6, U-N4.1 y U-N4.7; EJ-N1.13 y EJ-N1.17 con su `SALIDA.md`;
  - Entorno: U-N6.1 a U-N6.4. **U-N6.5 y EJ-N6.11 los cierra la 1148, en curso:** se lanza cuando cierre;
  - el caso: BR/01-Marco-De-Referencia/Caso-De-Estudio.md (CDE 0.2.0), con HC-2 (alta del tramo), HC-5 (bacheo) y HC-8 (fecha y autor). U-N5.6 los toma como dato; EJ-N7.7 y U-N7.3 (guía 3, sin escribir) se nombran por id (TR §1, prerrequisito invertido).
- **Orden** (TR §8), con `despuesDe` en el workflow:
  - ola A, en paralelo: U-N5.1, U-N5.2, U-N5.3, U-N5.5 y U-N5.6;
  - ola B: U-N5.4 empieza cuando terminó U-N5.3; U-N5.7, cuando terminó U-N5.6 (EJ-N5.10 usa la matriz de EJ-N5.9).
  - **Sonda, antes de la ola A** (≤ 0,3 h de turno; un solo medidor, el único que toca `RG/Directory.Packages.props`): versión y fecha en nuget.org de NUnit.Analyzers, coverlet.collector y Appium.WebDriver (a la tabla de versiones de la guía; al props sólo si un AC los usa), y `dotnet restore` con Microsoft.Playwright.NUnit 1.62.1: si existe, el props sube a 1.62.1; si no, EJ-N5.11 pasa a la 1221. NUnit 4.3.2 y Mvc.Testing 10.0.11 quedan: NUnit 5.0.0 y Mvc.Testing 11.0.0 no entran sin corrida (P-ENM-A.3). Deja Notas/Sonda-Versiones.md.
- **Quién construye qué** (carpeta EJ02/ = RG/Ejemplos/02-Pruebas/, TR T-5):
  - U-N5.1: nada. Anuncia EJ-N5.1 y EJ-N5.7 sin código; T-N5.1.4 usa EJ-N1.13 y EJ-N1.17 por sus `SALIDA.md`.
  - U-N5.2: el ejecutor construye **EJ-N5.7** (AC, EJ-N5.7-Tramo-Incompleto/): la unitaria de la regla del tramo incompleto, vista en rojo, contra el Domain de la cadena por ruta relativa (P-CENT.2), sin copiar. EJ-N5.1 y EJ-N5.5 (E, `LE@59399ba`) se citan con su revisión.
  - U-N5.3: no construye. EJ-N5.2 (E, `LE@59399ba`, SQLite como mecanismo) se cita; los 201 y 400 y la matriz 200 y 403 se muestran con las pruebas en proceso ya corridas de la cadena (`ApiConBase` de EJ-N3.16 y `MatrizNivelPorOperacionTests` de EJ-N3.15), por id y su `SALIDA.md`.
  - U-N5.4: el ejecutor construye **EJ-N5.8** (AC, EJ-N5.8-PostGIS-Cuenta-App/): fecha, autor y suplantación con la cuenta `tramos_app`, `[Category("Base")]` y su variable (carta 021 §2.2). La base de ID-1 sale de EJ-N3.16 y **no tiene las columnas de fecha y autor** (`db/esquema.sql`, tabla `Tramos`): EJ-N5.8 usa el servicio `db` de ID-1 por ruta, con un archivo de compose propio que monta el esquema de EJ-N3.15, sin editar ID-1 (ver «Para la presidencia», 1). T-N5.4.3 lleva la variante Testcontainers compilada y declarada sin corrida. T-N5.4.2 deja el hueco de EJ-N5.13 (ficha de PL 0.4), con los criterios de `ART` §5.8.2 y N9 §6 (TR §4).
  - U-N5.5: el ejecutor corre y captura **EJ-N5.4** (Er, `LE@1f02f40`, `tests/MovilidadUrbana.UnitTests/Componentes/`) en una copia sacada con `git archive 1f02f40`, sin tocar el clon; y construye **EJ-N5.11** (AC, opcional, EJ-N5.11-E2E-Alta-Tramo/) sobre el flujo de EJ-N4.10, con `mcr.microsoft.com/playwright:v1.62.1-noble` como servidor del navegador, como en EJ-N3.9 (§8 de su `SALIDA.md`). EJ-N5.3 (E) se cita.
  - U-N5.6: el ejecutor construye **EJ-N5.9** (AC, EJ-N5.9-Matriz-Y-Aceptacion/): la matriz criterio → caso de HC-2 y HC-5, la definición de terminado y el informe de aceptación (formato A CONSTRUIR, TR §9). EJ-N5.6 (E, `TPL` y `TCS`) se cita.
  - U-N5.7: el ejecutor construye **EJ-N5.10** (AC, EJ-N5.10-Usabilidad-Defectos/), con datos ILUSTRATIVOS, sobre los criterios de U-N4.7 y EJ-N4.14; y corre y captura **EJ-N5.14** (Er, `ArquitecturaTests.cs` en `1f02f40`), como EJ-N5.4.
  - Las plantillas `Plantilla-Caso-De-Prueba.md` (T-N5.6.1) y `Plantilla-Plan-De-Pruebas.md` (T-N5.7.1, decisión P2) las escriben esas mesas, con los campos de TR §5.
  - Cada ejemplo entra en `Ejemplos/Ejemplos.sln` y `Ejemplos/README.md`. Si el ejemplo del que partís no está o no compila, BLOQUEO, sin rehacerlo.
- **Imágenes** (todas en i9dev): `mcr.microsoft.com/dotnet/sdk:10.0.403`, `postgis/postgis:18-3.7` (volumen en /var/lib/postgresql, nunca en …/data), `mcr.microsoft.com/dotnet/aspnet:10.0.14` (si se levantan `api` o `panel`) y `mcr.microsoft.com/playwright:v1.62.1-noble`, la única de navegador. Ninguna otra; el ejecutor anota el digest que usó. Paquetes: los del props; si falta uno, la estable vigente de nuget.org con su fecha (sólo el medidor lo suma).
- **El cómputo** (i9dev, ~1,5 CPU-h):
  - todo `docker run` suelto, con Gestion/herramientas/infra-db/correr-con-turno.sh;
  - lo que vive junto (base y dotnet en EJ-N5.8; base, API, panel y navegador en EJ-N5.11) va como compose, con un solo turno: `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '45 minutes','1149 <ejemplo>')`, `docker compose -p guias-g2a-n58` (o `-p guias-g2a-n511`) `up`, las pruebas, `down -v` e `infra.cerrar_turno(<id>)`;
  - nombres con el prefijo `guias-g2a-`; sin puertos publicados (el navegador entra por la red); ningún contenedor ajeno, ni los de `guias-id1` (1148).

  **Al terminar no queda nada encendido.** Cada ejecutor corre `docker ps --filter name=guias-` y frena lo suyo; su nota lo dice en una línea. Los volúmenes `guias-g2a-*` se borran: la 1221 levanta la base de nuevo desde EJ-N5.8.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-). En `SALIDA.md`, la orden como la correría el lector; el turno, en las notas. Ningún secreto: las claves de las cuentas, en un `.env` fuera del repo, con `.env.example`.
- **Decisiones de quien pidió, con sus dos ramas:**
  - P-3 (ryuk, vence 11:30): con «sí», la variante de T-N5.4.3 corre en la 1221 (su borrador), y aquí queda compilada; sin respuesta, compilada, SIN VERIFICAR, y se repregunta antes de la 1163. En los dos casos, esta fase no la corre.
  - P-1 (aprobada), P-2, P-4, P-6 y P-7 no tocan la fase. P-5 sólo toca la revisión: el umbral de G4 sigue PROPUESTA con o sin pasantes.
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza.
- Cotejo con TR §3 y §8 (redactor, 9/12 10:3x): los 13 ejemplos con sede en U-N5.1 a U-N5.7 tienen su línea arriba, con quién los construye; EJ-N5.13 y EJ-N5.12 son de la 1221; EJ-N5.11, aquí o en la 1221 según la sonda. Faltaba y se sumó: la base de EJ-N5.8 sin fecha ni autor, quién captura los Er, las pruebas en proceso de la cadena en U-N5.3 y la ruta de las plantillas.

## Decisiones de la presidencia (9/12 10:3x), que rigen sobre lo de arriba

1. **EJ-N5.8 no depende de ID-1.** Lleva su propio compose, en su carpeta: un servicio `db` con `postgis/postgis:18-3.7` y el esquema que generan las migraciones de una copia de EJ-N3.15 (la subcadena que ya tiene fecha y autor), más el servicio de las pruebas. No usa ni edita `RG/Integracion/ID-1-…`. El texto dice en una línea que ID-1 suma esas columnas en su incremento de identidad (etapa 4).
2. **Los Er (EJ-N5.4 y EJ-N5.14) se corren y se capturan**: son «Er», existentes sólo en el remoto (`ART` §0), y sin `SALIDA.md` no pasan G2 (M5). Cada uno lleva su carpeta en `RG/Ejemplos/02-Pruebas/<EJ-…>/`, con sólo un `README.md` (de dónde sale: `LE@1f02f40`, con la orden `git archive`) y su `SALIDA.md`. **No se copia el código.**
3. **Las dos plantillas** van en `BR/Guias/02-Pruebas/Plantillas/` hasta la cohesión, que las lleva a `RG/Guias/02-Pruebas/`, como fija el árbol de `PLAN` §5.4.
4. **El compose con turno está respondido** (INFRA, anoche): un solo turno con `pedir_turno_perfil` y `cerrar_turno` para todo el compose. EJ-N5.11 se queda en esta fase. Pasa a la 1221 sólo si la sonda no encuentra `Microsoft.Playwright.NUnit` 1.62.1; en ese caso el ejecutor lo anota y la presidencia avisa a INFRA.
5. **La 1148 tiene que estar cerrada:** `puede_lanzar` lo controla.
6. **La sonda la hace el ejecutor de U-N5.1** (capítulo conceptual, sin ejemplos AC), antes que nada. El workflow hace que los ejecutores de U-N5.2, U-N5.3, U-N5.5 y U-N5.6 empiecen cuando él terminó; U-N5.4 espera a U-N5.3, y U-N5.7 a U-N5.6.
