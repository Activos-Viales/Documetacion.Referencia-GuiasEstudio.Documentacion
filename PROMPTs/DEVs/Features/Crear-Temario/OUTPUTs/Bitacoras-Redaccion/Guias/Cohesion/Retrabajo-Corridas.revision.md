# Retrabajo de las corridas · revisión (1400, 2026-12-10) · CONFORME

Sin cómputo ni turno: git, grep, Python y consultas.

| Control | Resultado |
| --- | --- |
| Puntos (D31 y su ajuste, D32 a D34) | Todos hechos, ninguno en BLOQUEO. Turnos 1734 a 1738, prioritarios en i9dev (`infra.turno`). G2-15 y G1-C2: «hecho, 1400» |
| Pruebas | EJ-N4.20: sólo `Lista()` espera al renderer, con las mismas afirmaciones (R2 en rojo). G2-15: sólo `if (_base is not null)` en el `TearDown`, y la prueba igual |
| `/tmp` | `mktemp -d` con `trap` en los dos guiones. El `/tmp` de L95 es del contenedor. Los `echo` no cambian, salvo `<sesion-$cuenta.txt>` |
| Copias | Iguales a `RG/` (salvo `…` y el rótulo): U-N4.3 L2702, U-N2.9 L947, U-N9.3 L571, U-N9.5 L620/L752/L820. U-N5.4 L1623 es un fragmento sin el `TearDown`. U-N6.5 L98/L618/L1056 son iguales a `95c5fdd`, completas, también en `RG/Guias` |
| `RG/` | Sin bitácora ni secretos (grep vacío). HEAD sigue en `f8544cf`, sin commits nuevos y en la misma rama. 43 modificados, 0 sin seguimiento |
| V1 a V9 | Verdes. Después del commit, V5 da rojo en EJ-N4.20, N5.8, N9.4, N9.8 y N9.9: es del armador |
| Docker | Los cinco filtros dan vacío. No queda `tramos-*:rc-int`. 111/4/22/83 (imágenes únicas), como en el «antes». Ningún `clon-rc-*` |

Rutas de `RG/` para el commit: `01-Marco-De-Referencia/{Marco-De-Referencia,Caso-De-Estudio}.md`; `02-Mapa-Conceptual/README.md`; `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/{SALIDA.md,tests/…/PanelConApiTests.cs}`; `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/{SALIDA-Testcontainers.md,tests/…/BaseDeUnSoloUsoTests.cs}`; `Ejemplos/Complementos/Mapas/{EJ-N9.4…/src/editar-como-tecnico.py,EJ-N9.8…/src/teselas/generar.py,EJ-N9.9…/src/capas.sql,EJ-N9.9…/SALIDA.md}`; `Integracion/ID-1-Compromiso-Desde-Cero/{compose.yaml,INSTALACION.md,SALIDA-I5.md,pruebas/probar.sh}`; `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/{README.md,SALIDA.md,pruebas/desde-cero.sh}`; `tools/laminas/{LG-03/lg03.py,LG-ENT/lgent.py}`; 23 de `Guias/` (6 `.md` y las láminas LG-03, 05, 06, 08 y ENT).
Carpetas para `armar.py` y V5 después del commit: `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos`, `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App`, `Ejemplos/Complementos/Mapas/{EJ-N9.4-QGIS-Dos-Cuentas,EJ-N9.8-Mapa-Sin-Conexion,EJ-N9.9-Agrupar-Por-Radio}`, `Integracion/ID-1-Compromiso-Desde-Cero`, `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero`.

Después del commit, la presidencia comprueba que `git rev-parse HEAD:Integracion/ID-1-Compromiso-Desde-Cero` dé el árbol que cita PdC-1 en su SALIDA §8 (`8ef89ea`). Lo calculé desde el árbol con `git hash-object`, sin escribir objetos, y da `8ef89ea0d32b…`; el cálculo da lo mismo que HEAD en ID-2. Cambiaron ID-1 y PdC-1, así que `id1-i5` se mueve, y con ella la presidencia actualiza `Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/README.md` L60, «| `id1-i5` | `00047e9` | El cierre del compromiso…», con el commit nuevo.
