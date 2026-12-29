Método: ejecutor único de las corridas locales (despacho 1350 §2; carta 019 §2.2)
Fecha-hora: 2026-12-09T20:45-03:00

# Corridas locales: EJ-N14.1, EJ-N14.4 y EJ-N14.6 (b)

| Ej. | Estado | SALIDA | Turno |
| --- | --- | --- | --- |
| EJ-N14.1 | **corrido** | `RG/Ejemplos/08-SDD-En-Equipo/EJ-N14.1-Lo-Que-Spec-Kit-No-Trae/SALIDA.md` | — (`git grep`, sin contenedor) |
| EJ-N14.4 | **BLOQUEO: no corrió** | no hay | 1457 y 1462, cancelados |
| EJ-N14.6 (b) | **BLOQUEO: no corrió** | no hay | los mismos |

**BLOQUEO (turnos 1457 y 1462).** El perfil `liviano` asigna primero i7infra (preferencia 1; i9dev, 2), y ahí no se puede correr:
- 1457: el repo de trabajo no existe en ese host. Con `--mount`, que no crea carpetas, no corrió nada.
- 1462: rehíce el contenedor sin montajes y con `--pull never`: «No such image: python:3.13.18-slim». No se trajo nada.

No pedí `prioritario` (la carta 019 §2.2 lo nombra; el despacho §3 fija `liviano`, e i9dev tenía cola) ni corrí guiones de Spec Kit en el host. **La presidencia elige:** (a) la imagen en i7infra, o (b) `prioritario 2 4` en i9dev. Con cualquiera: `sdd-1350/aux/lanzar.sh <perfil> <cpus> <ram>`, y después las sesiones con `aux/sesion.sh` y las consignas de `consignas/` (escritas 20:38). Sin probar: sólo `bash -n`.

**EJ-N14.1, para la mesa de U-N14.1** (clon `v1.4.9`, `37ab63b`; término de control «spec-driven»: 39 archivos):
- «sprint», «scrum» y «product owner»: 0 archivos `.md` (sin `tests/`). «backlog»: 2. Coinciden con R-B17.
- **«assign» no da 9:** en el alcance de I3-L3 son 10 archivos y 15 líneas (9 son `.md`; el décimo, un `.ps1`). En todos los `.md`: 14 archivos y 22 líneas. Ninguna asigna una spec o un issue a una persona; seis nombran Team Assign y Agent Assign, comunitarias.
- **R-B17 dice «elicit: 2 (la extensión `assess` y un boletín)»; medido, son dos boletines.** `assess` trae «interview».
- «one spec»: 1, falso positivo («al*one spec*ifies»).
- **Fuera de los `.md`:** «sprint» y «scrum» están en `catalog.community.json` (`retro`, `jira-mirror`), que trae `team-assign` («Assign tasks.md items to human engineers…») y `agent-assign`; sus 212 entradas, con `verified: false`. La ausencia de T-N14.1.1 lleva su alcance.

**Decisiones mías, que se avisan:**
- La idea dudosa de EJ-N14.4: un puntaje automático de prioridad por tramo (priorizar queda fuera del caso). `research`, sin acceso a la web.
- **Leído, no corrido** (para U-N14.5): `branch_numbering`, en `git-config.yml`, numera la rama; la carpeta de la spec sigue a `feature_numbering`, de `init-options.json` (`speckit-specify/SKILL.md:87-94`). `prep.sh` arma tres modos: secuencial, `timestamp` en la rama, y en los dos.

**Al cerrar.** No se creó repo de trabajo; en `scratchpad/sdd-1350/` quedan sólo los guiones y las consignas de la corrida pendiente, que se borran al cerrarla. Ningún contenedor mío arrancó.

`docker ps --filter name=guias-`: `guias-g2c-n59-pruebas-run-802973a5a557` y `guias-g2c-n59-db-1`, ajenos; ninguno `guias-g8-`.
