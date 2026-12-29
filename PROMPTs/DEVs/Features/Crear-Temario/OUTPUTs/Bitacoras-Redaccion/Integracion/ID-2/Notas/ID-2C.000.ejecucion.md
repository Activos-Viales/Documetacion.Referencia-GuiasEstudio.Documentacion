# ID-2C · 000 (id2c-i1) · Ejecución (constructor de C, 1158, punto 3)

9/12 20:31 a 20:50. Nombre `000`: i1 no tiene spec, es la constitución, que va antes de la 001.

## Qué se hizo

- **Repo de trabajo (d. 5):** `scratchpad/id2c-1158/`, `git init -b main`. Copia de `RG@a9d26fc:Ejemplos/05-SDD/EJ-N8.5-Constitucion` con `git archive` (LF). Se quitaron `README.md` y `SALIDA.md` de EJ-N8.5. Commit `4d642c3`, autor Claude.
- **Solución propia (`PLAN` §5.5):** `ID-2C-Con-SDD.slnx`, con los 10 proyectos y la constitución y la configuración de Spec Kit como archivos. **Decisión técnica, aviso:** los proyectos se quedan como `EJ-N1.11.*` y `EJ-N1.11-Esqueleto.slnx` queda, porque el plan de la spec 001 de EJ-N8.9 los nombra (`plan.md`: «`dotnet test EJ-N1.11-Esqueleto.slnx`»; árbol en L126 a L143). Renombrarlos rompe la copia declarada de i2. Choca con «cada proyecto lleva el id del ejemplo» (`PLAN` §5.5): propongo dejarlo así hasta i3 y, si la presidencia quiere `ID-2C.*`, renombrar al cerrar C, código y specs juntos.
- **Copia en `RG/`:** `Integracion/ID-2-Misma-Porcion-B-Y-C/C-Con-SDD/`, 73 archivos de `git archive HEAD`, sin `.git` (`diff -rq`: igual). Más `SALIDA-I1.md`. Lo llamé `SALIDA-I1.md` y no `SALIDA.md`, como ID-1, para que la carpeta crezca sin pisarlo.
- **Cotejo con el origen:** `diff -rq --strip-trailing-cr`: igual, salvo lo quitado y lo sumado. Sin la opción salen 4 archivos de `src/EJ-N1.11.Tramos.WebAPI/`: CRLF en el árbol de trabajo de `RG` y LF en el índice (`git ls-files --eol`: `i/lf w/crlf`), por `* text=auto`.
- **Secretos, hosts, rutas:** `grep` en `.specify/` y `.claude/` de token, secret, password, apikey, `ghp_`, `sk-`, `github_pat_`, nombres de host, IP y `/vm_ext` o `/home`: nada.

## Corrida

- **Turno 1453** (prioritario, 2 CPU, 4 GB, i9dev). Pedido a las 20:31 y **en cola 9 min**, con la carga de i9dev en 24,81 de 24 hilos. Se activó a las 20:40 y cerró `terminado` a las 20:41. Espera con `until … sleep 30` (§7).
- `mcr.microsoft.com/dotnet/sdk:10.0.403` (`sha256:212fe4cb…`): `sln list` da 10 proyectos; build Release con 0 avisos y 0 errores, en 27 s; **5 pruebas en verde**; el panel sólo referencia Contracts.
- Sin Spec Kit ni agente (copia declarada) y sin compose (el esqueleto no lo trae).

## Tiempos, vueltas y defectos

- Reloj de la construcción: ~19 min, 9 de ellos en cola. Converge: no aplica. **Defectos: 0.**
- Para la comparación: la medida de SK-0 y SK-1 es la de EJ-N8.5 (`Cadena-1`), no ésta.

## Al terminar

- `docker ps -a --filter name=guias-id2` y `docker volume ls --filter name=guias-id2`: vacíos.
- `git clean -xfd` en el repo de trabajo: sin `bin/` ni `obj/`. Borré los guiones y el registro de `scratchpad/id2c-1158-scripts/`.
- **El repo de trabajo queda:** i2 e i3 crecen sobre él. La decisión 5 lo borra al cerrar la fase, y eso rige sobre «borra el repo» del despacho. Lo borra el último constructor de C.
- No hice commit ni etiqueta en `RG/`: `id2c-i1` es del etiquetador.
