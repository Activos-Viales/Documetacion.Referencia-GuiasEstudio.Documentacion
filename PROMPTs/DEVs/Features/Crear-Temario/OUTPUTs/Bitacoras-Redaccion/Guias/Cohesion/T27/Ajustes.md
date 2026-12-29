# T27 · Ajustes (ajustes)

**Repo al empezar (2026-12-24 11:18):** `construccion/2.10`, `35fbbdb`; ` M CHANGELOG.md`, ` M …/Presentacion-001/Guion.md`, `?? …/Presentacion-002/`. Sin commit. La 001 sigue cambiando sólo en L287.

## Aplicados
1. **P1 README:** vigente 0.7.2 (`#cl-0-7-2`), la 0.7.1 en pasado, `Presentacion-002/` en el árbol.
2. **P1 traspaso fuera de `id1-i5`:** se quita el `git switch` (PdC-1 clona la etiqueta sola, `desde-cero.sh` L39); el clon sigue en la rama; dónde vive el traspaso (bloque 6) y por qué el propio va en la etiqueta (bloque 7); `INSTALACION.md` por `cero/` o `git show id1-i5:`.
3. **P1 condiciones:** «Antes de la reunión» con `cero` inexistente, sin volumen ni imagen de `ETIQUETA_ID1`, el paso 8 no borra el directorio, `cero.env` = `.env.example` (8 variables, en `id1-i5`) + `ETIQUETA_ID1` (README de PdC-1). Los cuatro argumentos (el clon local sirve, como en la SALIDA de PdC-9, L26) y «si dice ALTO» (salida 3, L28).
4. **P2 aceptación:** guion y lámina 31: «con PdC-1» separado de «aparte, `aceptacion.sh`: 304 · 5 · 0, sale con 1, declarado» (INSTALACION §8 en la etiqueta). Igual en el CHANGELOG.
5. **P2 E7, E9, E10 (lo apliqué distinto):** van al backlog, no a hecho. Según el CSV, E7 es «documentación, traspaso y defensa», con cierre en el encuentro 4: el traspaso y la defensa son del grupo que recibe (D112). Paso 6 del guion y lámina 32.
6. **P2 ID-3:** nombrado con su ruta y enlace.
7. **P2 README guía 3:** U-N7.1 a U-N7.8 (8). Viñeta en el CHANGELOG.

## No aplicados
- **P2 7, RL-8 (EJ-N7.11 → EJ-N7.14):** `Rutas-De-Lectura.md` está en `02-Mapa-Conceptual/`, que no se toca.
- **P3 8 y 9:** fuera del alcance.

## Láminas
Regeneré 31 y 32 con `Generadores/laminas.py generar`. El verificador con `--prohibidos` y la lista leída en memoria por una FIFO (`isfile` parchado al llamar): **RESULTADO: ok**, %EH mínimo 2,04 %. Guion, README y LEEME: 0 términos privados y 0 de jerga.
