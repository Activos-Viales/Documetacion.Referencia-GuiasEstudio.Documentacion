Método: revisor de costura, grupo G5-a (carta 039 §2.2; despacho 1328), sin cómputo · 2026-12-09T20:4x-03:00

# Costura G5-a (U-N8.0 a U-N8.3) · revisión

**Veredicto: CONFORME**, con tres correcciones de forma hechas acá.

## Correcciones (Edit, sólo esas líneas)

- U-N8.3 L540 y L584: «converge, la matriz y el cambio de E2, A CONSTRUIR» era una marca de otra fase, porque EJ-N8.9 ya los trae (`sesiones/SK-9-*`, `E2-*`, `SALIDA.md` §10). Ahora dice «en la misma carpeta, son de [U-N8.4](#u-n8-4)».
- U-N8.2 L272-273: el tramo de spec copiado cortaba la línea en otro lugar. Ahora corta igual que `EJ-N8.6/specs/001-alta-tramo/spec.md` L28-29.
- U-N8.1 L443 (ejercicio): `001-alta-de-tramo` → `001-alta-tramo`, la carpeta real, como el ejecutor dejó el mapa.

## Comprobaciones contra la lista y la nota del ejecutor

| Pendiente | Comprobado |
| --- | --- |
| Mapa §1-§4, §7 y guion | Corrí el guion de la `SALIDA.md` (igual al del ejecutor): «46 encontradas, 0 no encontradas». La salida coincide con la registrada |
| `cli.md`, líneas 21 a 31 | «Use the form exposed by your agent» está en la línea 31 de `v1.4.9`. El capítulo (L451 y Fuentes) y el mapa ([SK-CLI]) dicen lo mismo |
| EJ-N8.4, SALIDA (decisión 4) | `ls-tree 4510b22`: 10 archivos. Las 5 citas, en las líneas que dice la tabla. El «Dónde» de U-N8.1 remite a la SALIDA |
| `ej-n8-12.sh` aparte | Es igual al guion que tenía la SALIDA en `HEAD`. Sobre `b71537c` reproduce la salida registrada sin diferencias |
| Mermaid | SIN VERIFICAR hasta la 1165 (despacho) |
| Órdenes de commit (EJ-N8.7 §3) | Están, con los mensajes marcados ILUSTRATIVOS. El capítulo remite a §3 |
| SK-4 a SK-6 y clarify sin la instrucción | SIN VERIFICAR, porque piden un modelo. En U-N8.2 L233 y L393 el texto dice qué falta |
| 24 criterios (EJ-N8.8 §4) | Los reconté: 24, 24 y 80 |
| 19 llamadas (EJ-N8.9 §2) | En `SK-8-implement.txt` hay 23 órdenes con `dotnet`. Sin las 6 negadas quedan 17. L191 y L221 traen dos llamadas cada una, así que son 19: 4 build, 7 test, 3 de migración y 5 más |
| Decisión 1, 400 y 422 | U-N8.2 L485 dice la regla y remite a U-N5.3. Coincide con EJ-N8.8 `SALIDA.md` §1, L22-24 |
| Root en el contenedor de Spec Kit | Lo declara EJ-N8.5 `SALIDA.md` §1 |
| Remisiones `#t-n8-…` y `#u-n8-…` de los 4 capítulos | Todas existen en la pieza |
| `RG/` sin bitácora | Hice un `grep` en los 10 archivos de G5-a. Sólo aparecen «turnos N», que son de Claude Code (decisión 2) |

## Lo que queda, sin cambio

- Lo que el ejecutor no hizo: la revisión de `RG/` en el «Dónde» de EJ-N8.12. Sale del commit de cierre, y el motivo es válido.
- `Tradicional-Frente-A-SDD.md` L47 y U-N8.1 L149 tienen EJ-N8.10 «A CONSTRUIR». No es una marca vieja: `ID-2/Comparacion.md` no existe. Es de otra fase.
- SK-4 a SK-6 y clarify sin la instrucción van a `Cohesion/Corridas-Pendientes.md`, y eso lo hace el barrido.
- `docker ps --filter name=guias-`: encontré `guias-ci-db-1` encendido. Es de otro grupo, porque G5-a no levantó contenedores.
