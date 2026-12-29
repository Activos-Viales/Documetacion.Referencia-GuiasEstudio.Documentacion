Método: mesa de revisión (carta 019 §2.4; despacho 1150; carta 026 §3), fase 1150 · Fecha: 2026-12-09 · Voces: revisor V-OPS que no escribió, V-EDL, V-NOV

# U-N6.6 · Revisión

**Contrastado con:** `TR` §3 (fila), §8, §9; `ART:L1310`; `PA:L239`, `L352`, `L466`; `SALIDA.md`, `ci.sh`, `ci.yml` y `README.md` de EJ-N6.15 (`ci.sh` y `ci.yml` del texto = `RG/`, `diff` vacío; extractos verde y rojo = `SALIDA.md` L116-L133, L203-L228, L684-L700); `LE@1f02f40` `ci.yml` (L12-L22, L35-L59, L160-L181, L178); `LD@19fa5b9`: `docs-guard.yml`, `…/Anexos/workflows/ci.yml` (L79-L92), `GHA` y `GHF` (citas coincidentes); `VIS` (LD y LE públicos); Profile. Abiertas hoy: martinfowler.com (CI), GitHub Docs (*workflow-syntax*, *github-hosted-runners*), `actions/runner-images` y `Ubuntu2604-Readme.md` (imagen 20261129.15.1, Docker 29.4.2, Compose 5.1.3: coincide).

**Sin P0:** ningún repo privado ni host nombrado (las etiquetas de runner propio no se transcriben); toda salida pegada está en `SALIDA.md`; EJ-N6.13, EJ-N6.14 y el contraste se declaran no corridos.

## Hallazgos

**H1 · P1 · G3 · L343-L345, L494-L495, L560; `ci.yml` L381-L400.** El capítulo recomienda a la vez el filtro `paths` en `pull_request` y exigir el check en la protección de `main` (L76-L78, lista L560). GitHub Docs (*workflow-syntax*, «Example: Including paths», 2026-12-09): «If a workflow is skipped due to path filtering, branch filtering, or a commit message, then checks associated with that workflow will remain in a "Pending" state. A pull request that requires those checks to be successful will be blocked from merging.» Con EJ-N6.15 tal cual, un PR que sólo cambia `Guias/` queda bloqueado. EJ-N6.13 lo evita: `paths-ignore` sólo en `push` y un `ci-ok` que siempre corre. **Dirección:** en el «qué no es» del bloque 2 de T-N6.6.2, la cita y la salida (o el filtro sólo en `push`, o un trabajo de resumen sin filtro como check obligatorio); corregir la casilla L560 y la pista de la pregunta L494. Cambiar `ci.yml` en `RG/` es de la presidencia; no pide corrida local (`ci.sh` no cambia).

**H2 · P2 · G3 · L60.** «Martin Fowler, que la definió»: la página abierta dice «Continuous Integration was developed as a practice by Kent Beck as part of Extreme Programming in the 1990s». **Dirección:** «Martin Fowler, en su artículo de referencia, …».

**H3 · P2 · G3 · L301.** Anexo: «`set -uo pipefail` … corta y falla» ante «una tubería que falla». Sin `-e`, `pipefail` sólo cambia el estado de la tubería; el guion sigue. **Dirección:** «`-u` corta ante una variable sin definir; `pipefail` hace que una tubería falle si falla cualquier tramo; sin `-e` no corta: por eso cada paso se mira a mano».

**H4 · P3 · G2 · L351.** «El 2026-12-09, `ubuntu-latest` es Ubuntu 26.04»: `runner-images` dice «The `-latest` migration process is gradual and happens over 1-2 months», y el aviso fija el cambio en noviembre de 2026. Un trabajo todavía puede caer en 24.04 (Compose 2.38.2, según la nota del ejecutor). **Dirección:** decirlo en una frase y extender el SIN VERIFICAR a las dos imágenes; el registro de la corrida dirá cuál fue.

**H5 · P3 · G2 · L357.** «fijarla por el SHA … como hace `docs-guard.yml` (`GHA:L743-L749`)»: esas líneas dicen que ninguno de sus doce workflows ancla por SHA. Lo que se afirma está en `docs-guard.yml:L68`, `L73` (`@11bd719… # v4.2.2`). **Dirección:** cambiar el ancla.

**H6 · P3 · G2 · L339.** «Un workflow tiene cinco piezas: `on`, `jobs`, `runs-on`, `steps`, `uses` (`GHA:L255-L268`)»: la fuente lista evento, workflow, job, step y action, y pone el runner «transversal». **Dirección:** seguir la fuente o quitar el ancla.

**H7 · P3 · G3 · L60, L72, L252.** `docs-guard.yml` no «corre en cada PR»: su `if` (L59) excluye los PR desde un fork; y no «cada paso» llama a `ci-local.sh` (dos son `actions/checkout`, uno es el agregador). **Dirección:** «en cada PR del propio repositorio» y «cada paso de verificación».

**H8 · P3 · 026 l. 11 · L211-L226, L250.** La falla provocada se manda reproducir sin orden: ni la rama, ni cómo comentar la línea, ni `git restore` con su ruta. **Dirección:** `git switch -c prueba/rojo`, la edición (o `git apply` del diff) y `git restore Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/src/…/AutorInterceptor.cs`.

**H9 · P3 · 026 l. 9 · L60, L84-L85, L363.** «el compromiso», C1 y C3 aparecen sin explicar la primera vez (la apertura sólo enlaza «contextos»). **Dirección:** en la apertura, «C3, el compromiso de 60 horas», como U-N6.5 L8, y C1 en una frase.

**H10 · P3 · G3 · L66; `ci.sh` L152, L156-L165.** «cada paso dice el suyo (2, 3, 4)»: los pasos 0 y 1 salen con el código de Docker (1 en general), y «no encuentro $PRUEBAS» sale con 2, igual que restaurar. **Dirección:** decirlo en el texto; un código propio para la ruta pide cambiar `ci.sh` y correrlo de nuevo: pendiente de corrida.

**H11 · P3 · G2 · L357, L411, L562.** `actions/checkout@v7` va sin fuente oficial ni fecha en «Fuentes»; la nota del ejecutor abrió `github.com/actions/checkout/releases` (v7.0.0). **Dirección:** sumarla con fecha.

**H12 · P3 · G1 · L353.** «¿Qué hace la máquina, paso por paso…?» identifica `steps` y trae «paso», que es su traducción y la palabra de la respuesta. **Dirección:** «¿Qué hace la máquina, en orden, y qué pasa cuando algo falla?».

## G4 (lectura crítica; PROPUESTA, no aprueba ni rechaza)

V-NOV identifica bien CI, código de salida y workflow con la pista; protección de rama y runner, también. Con H1, la pregunta 1 de T-N6.6.2 lleva a una respuesta incompleta. La comparación de los resúmenes (`success` contra `success|skipped`) es la mejor pieza didáctica del capítulo. Largo: 22.248 y 20.713, dentro de 11.000–26.000; cuatro definiciones por sección.
