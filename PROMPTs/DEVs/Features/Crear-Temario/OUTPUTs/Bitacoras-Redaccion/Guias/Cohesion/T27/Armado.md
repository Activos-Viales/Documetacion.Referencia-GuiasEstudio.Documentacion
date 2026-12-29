# T27 · Armado y verificación (armado) — HECHO, 0 rojos

**Repo al empezar (2026-12-24 11:21):** `construccion/2.10`, `35fbbdb`; ` M CHANGELOG.md`, ` M …/Presentacion-001/Guion.md`, ` M README.md`, `?? …/Presentacion-002/`. Sin commit.

## Versión
- CHANGELOG: «0.7.2 · 2026-12-24 · temario 2.5», ancla `cl-0-7-2`, frase de apertura y tres viñetas (guion, láminas, README). Ya estaba escrito por ajustes; lo revisé y no lo toqué.
- README L81: vigente 0.7.2 con la misma forma que tenía la 0.7.1; la 0.7.1 pasa a pasado. Árbol L121-122: `Presentacion-002/` bajo `Presentacion-001/`. La fila de la guía 3 dice U-N7.1 a U-N7.8 (8): comprobé 8 anclas `u-n7-1` a `u-n7-8`. El README no nombra la 001 en otro lugar.
- 001/Guion.md: cambia sólo L287 (el enlace a la 002).

## Verificación
- `armar.py`: rc 0; 28 documentos, 0 remisiones sin destino. `git status` y el hash del diff más la 002 no cambian, ni en la primera ni en la segunda corrida.
- `correr_todo.py`: V1 a V9 VERDE; V1 0 (12 por excepción, D87), V2 0.
- `probar.py …/t27-tmp/probar`: PASA. Carpeta borrada.
- Verificador de láminas de la 001 (`verificar.py --pizarras OUTPUTs/Laminas --prohibidos`): ok. El de la 002 (`laminas.py verificar --prohibidos`): ok.
- Enlaces relativos de la 002, la 001/Guion, el README y el CHANGELOG: 270, 0 rotos (V4: 0 rotos en todo el repo).
- Rutas `/vm/`, `/home/`, `/vm_ext/` en lo cambiado: 0. Jerga (fase, turno, sesión, carta, presidencia, costos) en los .md de la 002: 0.
- `control-rg.py` sobre `lista.txt` (21 archivos): 29 avisos de la clase «bitácora». Los 29 son coordenadas de píxel (x = 1292, 1306, 1332, 1412, 1426) en los .def.json, los .mapa.json y los .svg de las láminas 31 y 32: falsos positivos. Clases privadas: 0.
- `status --porcelain Presentacion-001`: sólo `Guion.md`. El `__pycache__/` ignorado de los generadores de la 001 es del 2026-12-09, anterior a este trabajo.
- Guion de la 002: no dice «ustedes tres» ni da por hecho el sprint 1; tiene los bloques 1 a 5 de la 001, 6 «Lo que reciben» y 7 «El tablero que heredan».

## Respaldo
- `armado/salida` y `verificar/salida`, con cp -n, en `t27-respaldo/armado/`.

## Lista
`T27/lista.txt`.
