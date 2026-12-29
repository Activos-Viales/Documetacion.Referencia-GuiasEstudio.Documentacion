Método: ejecutor de la cadena SDD, tramo 1 (despacho 1153)
Fecha-hora: 2026-12-09T15:48-03:00

# Cadena 1: EJ-N8.5 a EJ-N8.7

| Ej. | Estado | SALIDA | Reloj | Turno |
| --- | --- | --- | --- | --- |
| EJ-N8.5 | corrido | `RG/Ejemplos/05-SDD/EJ-N8.5-Constitucion/SALIDA.md` | SK-0 49 s; SK-1 65 s | 1324, terminado (SK-0) |
| EJ-N8.6 | corrido + versión mala | `…/EJ-N8.6-Spec-E1/SALIDA.md` | 88 s (mala, 78 s, en paralelo) | — (agente en el host) |
| EJ-N8.7 | corrido | `…/EJ-N8.7-Clarify-E1/SALIDA.md` | 142 s | — |

**Corrida.** La imagen no trae git: `apt-get install git` 2.47.3 en el contenedor (d. 4). Corrió como root (apt), con `chown` al final. uv 0.13.13 (PyPI, 4/12). `specify version`: 1.4.9, commit `37ab63b4bd30`. `init` llevó `--ignore-agent-tools` (sin Claude Code en el contenedor); `SALIDA.md` lo aclara.

**Agente (d. 13).** `claude -p --setting-sources project,local --strict-mcp-config --permission-mode acceptEdits --allowedTools <guiones de .specify y lecturas> --output-format stream-json --verbose "$(cat consigna)"`, desde la raíz del repo; entró así. Modelo `claude-opus-5-5`, 2.1.310. El permiso negó algunos `grep`, `sed` y `python3`. Las respuestas de clarify se fecharon a las 15:40:42, antes de SK-2.

**Decisión 11.** Los 21 archivos de `.specify/` son los 21 del árbol de la LG-05E 1.3 (`comm`, igual); las 9 skills, en un nodo. No difiere: nada a `Pendientes-Presidencia-G5.md`. Cierra la nota 3 de `Verificacion-4.md`. Aparte (SK-8): la lámina dice `Tramos.slnx`/`src/Tramos.*`; la copia, `EJ-N1.11-Esqueleto.slnx`/`src/EJ-N1.11.Tramos.*`.

**Hallazgo.** Spec Kit 1.4.9 no abrió ninguna rama. La abre el gancho `before_specify` de la extensión `git`, que no se instaló (`speckit-specify/SKILL.md:282`): todo en `main`.

**Para ID-2 (d. 15).** Defectos (contra `Caso-De-Estudio.md`, no con una prueba):
- SK-2 inventó 4 reglas: código de hasta 20 caracteres, ruta como texto, 5 superficies y prohibición de superponer tramos. Su checklist aprobó 16 de 16.
- SK-3 corrigió las cuatro y sumó 403/401 y 201/400/422, pero dejó 3 pendientes (400 o 422 para un código mal formado o una superficie fuera de catálogo; los motivos mixtos; la consulta por ruta), una diferencia (CA-3.1 frente a la respuesta 10) y la respuesta 11 sin cargar. Checklist: 16 → 13.
- Converge: no aplica en este tramo.

**Para el tramo 2.**
- Repo: `scratchpad/sdd-1153/`, HEAD `3b49ffd` (un commit por paso). `.specify/feature.json` apunta a `specs/001-alta-tramo`. Consignas y sesiones: `sdd-1153-consignas/`, `sdd-1153-aux/`. **No lo borré:** lo usa el tramo 2; lo borra el último
- Antes de `/speckit-plan`, la presidencia decide sobre los pendientes. Propongo otra vuelta de clarify con respuestas escritas antes. La hoja ya responde superficie → 400 (contrato) y regla → 422.
- Historia P1 para EJ-N8.17: US1 «Dar de alta un tramo válido» (US2, rechazos, también es P1).

**Al cerrar.** `docker ps --filter name=guias-`: sólo `guias-1156-pdc4`, ajeno. El mío salió con `--rm`.
