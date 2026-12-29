Método: constructor de PdC (despacho 1156, orden 4; NI §6), fase 1156
Fecha-hora: 2026-12-09T15:50-03:00
Quién: constructor de PdC-4 (V-QA)

# PdC-4 · ejecución

**Estado: corrido, rc 0.** Carpeta `RG/Integracion/Pruebas-De-Concepto/PdC-4-Direccion-De-Dependencias/`: `.slnx` (EJ-N1.11 por ruta, sin copiar), `tests/PdC-4.Tramos.Panel.Tests/`, `pruebas/probar.sh`, `README.md`, `SALIDA.md`. Sobre `id1-i1` = EJ-N1.11 (`ID-1.D8.md`).

| Turno | Qué | Resultado |
| --- | --- | --- |
| 1327 | `probar.sh` (1.ª) | cancelado: mi recorrido del `.deps.json` falló (`Single`: dos entradas por proyecto) |
| 1330 | sonda: `cat` del `.deps.json` | cada proyecto va como `project` (con dependencias) y `.Reference` (sin); corregido |
| 1331 | `probar.sh` (2.ª) | terminado, 15:46-15:47; 5 pasos, todos lo esperado |

Todos `prioritario` 2/4, sdk 10.0.403, `--user`, repo `:ro`; las referencias prohibidas, en `/tmp` del contenedor.

**Resultado (medido).** Verde 7/7 → panel→Application usada: las 2 del panel en rojo → la misma sin usar: rojo sólo la del grafo → Contracts→Application sin usar: rojo sólo la del grafo → verde 7/7. Los 3 builds rojos dan 0 avisos y 0 errores.

**R2 (qué la pasaría).** La prueba de lo compilado (`GetReferencedAssemblies`, el método de EJ-N1.11) pasa una referencia agregada sin usar: medido en el paso 3 y, para la de Contracts de EJ-N1.11, en el paso 4 (su sonda 9 ya lo mostraba con Domain). Por eso sumé la del grafo (`.deps.json`), con un control para que un recorrido roto no pase: tiene que ver `Tramos.Contracts`. Sin búsqueda web: el método no se tomó de una fuente; se midió en 1331 (R4). Lo que ninguna de las dos ve (carga por ruta, código copiado, paquetes) va en `README` y `SALIDA` §4.

**Decisiones técnicas (se avisan).**
1. La prueba del panel no va en la solución de ID-1: va en la carpeta de la PdC, con su `.slnx`. La de ID-1 es del constructor de I1.
2. Tres rojos, no uno: el 3 y el 4 son los que separan las dos pruebas.
3. La prueba apunta al panel de EJ-N1.11. En I2 el panel es EJ-N4.20: hay que cambiar la `ProjectReference` y volver a correr (lo dice `SALIDA` §4).

**Para la presidencia.**
- El etiquetador sólo agrega `Integracion/ID-1-…`: `Pruebas-De-Concepto/` queda sin commit (`git status`: `??`). La 1157 parte de esta forma (carpeta `PdC-<n>-…`, `.slnx` propio, `pruebas/probar.sh`).
- Para el escritor de U-N1.6 o T-N5.7.3 (no lo toco): las pruebas de capa de EJ-N1.11 no ven una referencia sin usar; la del grafo sí.

**Encendido:** `docker ps -a --filter name=guias-1156-pdc4` da 0; sin volúmenes; sin `bin/` ni `obj/` en la carpeta.
