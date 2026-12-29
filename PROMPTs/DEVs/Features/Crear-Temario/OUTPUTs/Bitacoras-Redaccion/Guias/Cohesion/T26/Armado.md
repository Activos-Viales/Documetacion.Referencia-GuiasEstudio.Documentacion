# PdC-9 · Armado (etiqueta armado)
2026-12-22 13:17. Al empezar: rama `construccion/2.9`, HEAD `00d90e9`; status: M CHANGELOG.md, M EJ-N7.14/README.md y TRASPASO.md, ?? PdC-9/. Sin commit.

## 1. Versión
- CHANGELOG: 0.7.1 · 2026-12-22 · temario 2.5, ancla cl-0-7-1 y apertura: ya estaban (informe).
- README L81: vigente 0.7.1 (cl-0-7-1), temario 2.5, guías sin cambio; la 0.7.0 pasa a «sumó». L92: el árbol decía «temario 2.4», queda 2.5.
- 00-Temario sigue en la 2.5. Fuentes del armado: el informe no dejó nada. PUBLICADOS sin tocar, como la 0.4.1 (las guías no cambian).

## 2. Armado
armar 0 (28 documentos, 0 sin destino, 0 ids repetidos); laminas_rg 0, sin BLOQUEO, 15 de 15 con generador_reproduce_svg true; temario 0 (102 unidades y 361 temas); prueba_identidad 0 (27, distintos 0); comprobar 1 por V1 = 7 en tres archivos que no cambian: viene de antes (igual que en T25).

## 3. Verificación
- correr_todo: V1 verde (0, 12 por excepción), V2 verde (0), V3, V4, V6 a V9 verdes. **V5 rojo 1.**
- probar.py: PASA; carpeta borrada.
- control-rg sobre la lista: RECUENTO {} (sin avisos).
- Valores del archivo de variables en lo cambiado: 0 en los 7 archivos y en lista.txt.
- armar.py otra vez: `git status` igual.

## 4. Parche
`git apply --check` de pieza/0001-….patch sobre `id1-i5` en worktree temporal: rc 0, 6 archivos. Worktree quitado y carpeta borrada.

## 5. Lista
T26/lista.txt: 7 archivos (CHANGELOG, README, EJ-N7.14 README y TRASPASO, PdC-9 README, SALIDA y el parche).

## Rojo
- **CHANGELOG.md:L11** (V5): cita `ec0b2e6` y `e06c32b` con la carpeta más cercana `Ejemplos/…/EJ-N7.14-Traspaso-Desde-I5` (última 6b3486c). Esas revisiones son de `Integracion/ID-1-Compromiso-Desde-Cero` (`e06c32b` = `id1-i5` = su última). Haría falta: nombrar o enlazar `Integracion/ID-1-Compromiso-Desde-Cero` antes de los hashes en esa viñeta, o sacar los hashes del CHANGELOG (ya están en el TRASPASO). Corrige el redactor; después, correr_todo de nuevo.

## Pendientes de texto (no rojos de control)
- Fuentes del armado que no suman PdC-9 (del informe): marco §6 «Son ocho» y tabla X; 02-Mapa README «PdC-1 a PdC-8»; lámina LC-00. Se pasan con armar.py y laminas_rg.py cuando las edite el redactor.
- README L119 («PdC-1 a PdC-6») y L140 no listan PdC-8 ni PdC-9 (lo de PdC-8 viene de antes).
