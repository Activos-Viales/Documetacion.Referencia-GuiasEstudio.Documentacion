# Verificación final de la fase 1154 (G6), 2026-12-09 ~20:05, sin cómputo

**1. Capítulos, notas, apertura y frontmatter: CONFORME.**
- Están los nueve `U-N12.1.md` a `U-N12.9.md`, cada uno con su `##` de apertura en la línea 2 (el `## Contexto` y el `## Decisión` de U-N12.7 están dentro de un bloque ```markdown, el ADR). Hay 33 secciones `###` (32 temas más T-N12.3.6).
- Cada capítulo tiene su `Notas/U-N12.k.aplicacion.md`, y U-N12.3 además `aplicacion.1154.md`: las diez notas miden de 2.510 a 2.998 caracteres.
- `00-Como-Leer.md` (la apertura de la guía, 20.833 bytes) y `00-Frontmatter.md` (4.199 bytes) están.
- Medí con python, por `###` y fuera de los bloques de código. Pasan de 30.000: T-N12.1.1 y .1.2; T-N12.3.4 y .3.5; T-N12.5.2 y .5.3; T-N12.6.3 y .6.4; T-N12.8.1 y .8.2; T-N12.9.1, .9.2, .9.3 y .9.5. Las catorce están señaladas como «Alarma (026 l. 13 / §3.13)»:
  - en la escritura o la aplicación de U-N12.1, .3 (1154), .5, .6, .8 y .9;
  - T-N12.3.5 (34.466), avisada en el despacho.

**2. Lo nuevo en `RG/Ejemplos/06-Capa-IA/`: CONFORME.**
- Son 266 archivos sin versionar en 8 carpetas EJ, más el `servidor-local/SALIDA.md` modificado (+153 líneas).
- No encontré:
  - claves: ni `AIza…`, ni `sk-ant…`, ni `API_KEY=`, ni JWT, ni `ia-proveedores.env`;
  - un `.env` real: el único ignorado es `EJ-N12.I/base/`, la copia de `git archive`;
  - hosts ni IP privadas;
  - `KAI-` ni `V2`;
  - fases, turnos de cómputo, `correr-con-turno`, presidencia, ids K-/P-/PN-/AJ-, ni rutas `/vm_ext` o `/home`.
- Lo que coincidió y no es de la bitácora:
  - `chromium-1234`, la build de Playwright;
  - «turno» como turno de conversación;
  - H-01 a H-04 como ids de casos de la batería;
  - el `"token_type":"Bearer"` de H1, que no trae valor.

**3. Contenedores y compose: CONFORME.**
- `docker ps -a --filter label=com.docker.compose.project=guias-ia` sale vacío, y no queda ninguna red `guias-ia*`: el compose guias-ia está abajo. `guias-g6-id1` tampoco tiene contenedores.
- `docker ps --filter name=guias-` muestra sólo `guias-id1-4b-{db,api,panel}`. Ese proyecto se levantó a las 20:03 y su compose es la carpeta viva de ID-1: es la 1156, no esta fase.
- Quedan los volúmenes `guias-ia-modelos` y `guias-g6-id1_datos`, que borra la presidencia. No los toqué.

**4. EJ-N12.I y la carpeta viva de ID-1: CONFORME.**
- `git status` muestra 52 entradas en `Integracion/ID-1-Compromiso-Desde-Cero/` (M y ??), con mtime de 19:43 a 20:01: es el trabajo de la 1156 (guias-id1-4b), que corre ahora. En ese diff y en los archivos nuevos no aparece `guias-g6`, 8180/8181, `EJ-N12`, `Consola`, `Asistente`, `Ollama` ni `Extensions.AI`.
- EJ-N12.I parte de la revisión fijada, no de la carpeta viva:
  - `preparar-base.sh` usa `git archive` con `REV=${1:-95c5fdd}` hacia `base/`, que está ignorada;
  - `pruebas/integracion.sh` y `compose.ia.yaml` usan `base/Integracion/…`;
  - así lo dice `U-N12.8.ejecucion.md`.

**Presidencia:** al cerrar, borrar `guias-ia-modelos` y `guias-g6-id1_datos`.
