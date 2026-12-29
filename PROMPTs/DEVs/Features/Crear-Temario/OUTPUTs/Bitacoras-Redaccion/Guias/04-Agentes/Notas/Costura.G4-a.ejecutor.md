# Costura G4-a · ejecutor (fase 1328)

2026-12-09. Carta 039 §2.1 y despacho 1328. Capítulos U-N11.1 a U-N11.4. Lista: `Pendientes-Presidencia-G4.md` (1152 y 1220, «Para la 1328») más los «pendiente de corrida» de las `*.aplicacion.md`. Todas las imágenes, en i9dev.

| Pendiente | Estado | Qué quedó |
| --- | --- | --- |
| U-N11.1 H1 (P1): `SALIDA.md` de EJ-N12.8 en `RG/` | Hecho | `RG/Ejemplos/04-Agentes/08-Lab-Documentos/` con `README.md` (procedencia: LD público @ `19fa5b9`) y `EJ-N12.8/SALIDA.md`. «Dónde» y Fuentes remiten a esa ruta. Sale el comentario `etapa 6` de L453, que era para la presidencia |
| U-N11.1 H11: la orden publicada | Hecho, confirma | Orden del texto tal cual (`-v "$PWD":/src`, escribe en la carpeta), sobre `git archive 19fa5b9` en una copia. Turno 1435: 65/65 y consola idéntica a la del capítulo (`diff` vacío). Solo cambia «Duration: 10 s» → «24 s», y lo pegué |
| U-N11.2 H3: EJ-N12.11 y EJ-N12.12 con `--fake` y `sdk:10.0.403` | Hecho, confirma | Turnos 1444 (13/13, rc 0) y 1464 (27/27, rc 0). EJ-N12.11: `diff` vacío con el bloque del capítulo. EJ-N12.12: todas las líneas del tramo están en la salida. Una frase con la ruta en cada uno. `SALIDA.md` completos en `08-Lab-Documentos/EJ-N12.11/` y `EJ-N12.12/` |
| U-N11.3 H4: segunda falla de EJ-N11.8, o `skills-ref` | Hecho (segunda falla) | `falla/yaml-sin-comillas/SKILL.md`, con `description: …caso: rol…`. Turno 1467 (`python:3.13.18-slim` @ `168d3a5d…`): el verificador la aprueba, 0 errores, rc 0. Sincronicé el capítulo (árbol de la carpeta y «Lo que no se comprobó») con `README.md` y `SALIDA.md` (sección «La segunda falla»). Sin `skills-ref`: el despacho no trae paquetes |
| U-N11.4 H1: comentario del registrador en `asistente.py` | Hecho, sin corrida | Copié L72-L74 del capítulo. `diff` del bloque contra `RG/`: vacío |
| U-N11.4 H11: «# … (PyPI, 2026-12-08)» | Hecho, sin corrida | Primera línea de los dos `requirements.txt` igual a la del capítulo. `diff`: vacío en los dos |
| U-N11.4 H4 (opcional): registro crudo si se repiten las corridas | No hecho | No se repitieron porque piden modelo, y `guias-ia-modelos` no existe (carta 039) |
| U-N11.2 H12 | No es de este rol | «Para la presidencia» |

**Avisos.**
- El README de EJ-N11.8 conserva el SIN VERIFICAR del bloque de varias líneas (`|`, `>`). No está en la lista y no lo corrí.
- «En YAML un valor sin comillas no puede llevar «: »» sigue apoyado en la medida con PyYAML de la revisión de U-N11.3 (H4), no en esta corrida.
- En `RG/Ejemplos/04-Agentes/` hay cambios de G4-b que no toqué: `06-Agent-Skills/SALIDA.md` y `Comparacion.md`.
- No toqué el `README.md` general de `Ejemplos/`, que tenía cambios de otros. El índice de `08-Lab-Documentos/` puede sumarlo la presidencia o la cohesión.
- Los `SALIDA.md` nuevos no nombran fases ni la bitácora. `grep` de `fase 1…`, `Notas/`, `presidencia` y `BR/` en lo que escribí: 0.

**Caracteres (`wc -m`) al cerrar:** U-N11.1 47.325 (+55) · U-N11.2 57.791 (+461) · U-N11.3 68.569 (+291) · U-N11.4 sin cambios.

**Al terminar:** `docker ps --filter name=guias-1328-ej` vacío. Los cuatro contenedores corrieron con `--rm`, no creé volúmenes y borré la copia de trabajo. Los demás `guias-*` encendidos son de otros grupos.
