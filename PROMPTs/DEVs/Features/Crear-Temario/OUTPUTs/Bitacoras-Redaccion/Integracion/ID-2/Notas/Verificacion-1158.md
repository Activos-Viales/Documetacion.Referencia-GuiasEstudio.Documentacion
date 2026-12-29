# Verificación final de la fase 1158

2026-12-09 23:10 · verificador, sin cómputo (sólo `git`, `find`, `grep`, `docker ps` y `docker volume ls`) · no corrige

## 1. Etiquetas `id2c-i*`: OBSERVADA

- Hay `id2c-i1` (13ee442, 75 archivos), `i2` (af27cb3, 90), `i3` (45bbf05, 59) e `i5` (025baa0, 26). `git show --name-only` de cada una da 0 rutas fuera de `Integracion/ID-2-Misma-Porcion-B-Y-C/`. No hay `i4`, como corresponde.
- **`id2c-i5` sobra:** su commit sólo suma `sesiones/002-alta-bacheo/`, que es de la spec 002, y el `i5` de la decisión 1 (HC-9) quedó A CONSTRUIR (`ID-2C.004`). Choca con «la que no cierra no se etiqueta». A `id2c-i3` le faltan esas sesiones, que citan `SALIDA-I3` y el README de C. Coincide con `ID-2.revision.md` P1-1 («mover `id2c-i3` a `025baa0` y borrar `id2c-i5`»), que el aplicador dejó a la presidencia.

## 2. `SALIDA` de cada incremento y de PdC-6: CONFORME, con dos avisos

- `SALIDA-I1`, `-I2` y `-I3` están en el árbol de sus etiquetas (`git ls-tree`). La nomenclatura es por incremento, no `SALIDA.md`.
- `PdC-6-Dos-Metodos/SALIDA.md` existe (66.885 B; corrida del 9/12, de 22:48 a 22:49, con los digests de las imágenes).
- PdC-1 no tiene `SALIDA.md` y dice «pendiente de corrida… nada… se presenta como ejecutado». `Comparacion.md` sólo da cifras corridas de PdC-6.
- Avisos para la presidencia: `SALIDA-I3.md` y `B-Tradicional/README.md` tienen cambios sin commitear después de la etiqueta, y `PdC-6/`, `Comparacion.md` y `C-Con-SDD/README.md` están sin seguimiento (`git status`). Les falta el commit de cierre.

## 3. `Comparacion.md`: CONFORME

- La asimetría está declarada: L7 («las dos líneas no se midieron igual»), L51 (B, «No se midió para comparar»), L58 («no salen del mismo instrumento») y L110.
- No concluye: L110, «Lo que esta comparación no puede decir — Cuál es más rápido», con agentes y no practicantes. El orden queda para el piloto (L111).

## 4. Ni `.git` ni bitácora, secretos, `.env` ni host: CONFORME

- `find -name .git` en ID-2 y en PdC-6: 0. `.env` y `*.env`: 0.
- `grep -rIi` de nombres de host, IP privadas, `/vm`, `/home/`, scratchpad, Bitacoras, bitácora, Expedientes, Notas, turnos, `workspace-dev`, `ghp_`, `github_pat` y `sk-ant`, también en `.specify/` y `.claude/`: nada.
- Sólo quedan contraseñas ILUSTRATIVAS de desarrollo (`Password=tramos`, `pdc6-postgres-solo-prueba`). En `SK-8` el agente enmascaró la cadena con `sed`.

## 5. Nada encendido y repo de trabajo borrado: CONFORME

- `docker ps -a --filter name=guias-id2` y `docker volume ls --filter name=guias-id2` dan sólo los encabezados. `docker image ls | grep guias-id2` no trae nada.
- El repo de trabajo `scratchpad/id2c-1158/` no existe (`ls`: «No existe el fichero o el directorio»).
- Quedan, fuera de la decisión 5 y sin `.git`: `id2c-1158-aux` (12 MB, registros), `id2c-1158-consignas`, `id2c-i2-scripts` y `pdc6`. Es para que la presidencia decida si se borran.

**Resultado:** cuatro CONFORME y una OBSERVADA (punto 1, la etiqueta `id2c-i5`).
