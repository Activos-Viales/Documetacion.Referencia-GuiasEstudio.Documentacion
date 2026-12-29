# Corridas 1398 · g7 (guía 7), 2026-12-10

| Fila | Estado | Turnos | rc y línea de salida |
| --- | --- | --- | --- |
| G7-2 | hecho | 1528, 1552 (reintento) | Imagen sin caché, `docker build` rc=0 (20 min 40 s). `ci-local.sh --hasta 4` desde la máquina: rc=1, «Access to the path '/nuget/packages' is denied.» (volumen nuevo de root); tras el chown, rc=1, «error NU1903: Advertencia como error» (e63fe48, SDK 10.0.400). `dotnet new` en dos llamadas: rc=103, «No se encontraron plantillas…»; en una sola, con `-v $PWD:/app -w /app`: rc=0. `guion.sh verificar` rc=0, «verificar: OK — dev/puente-1». |
| G7-9 | hecho | 1526, 1533 (reintento) | 1.ª corrida: verde rc=1 por NU1903 (main d4df442, sdk:10.0.403). 2.ª, con `NuGetAudit=false`: verde rc=0 (226/102/71, «base: origin/main:Demo»); rojo del contrato rc=1, «Failed ElCodigoCoincideConContratoJson»; con `contrato.json` regenerado rc=1, «Failed LaVersionSubeSegunLaClasificacionFrenteALaBase»; sin `CI` rc=0, «warning CS0219»; con `CI=true` rc=1. |

Cada fila tuvo una corrección y un reintento (G7-2: el dueño del volumen; G7-9: `NuGetAudit=false`). El verde de la compuerta desde la máquina (e63fe48) no se vio: después del reintento ya no quedaba otro.

## Archivos cambiados

RG/ (sólo secciones nuevas e índice; la corrida anterior queda como estaba):
- `Ejemplos/07-Movil/EJ-N13.10-Compuerta/SALIDA.md`: §7 (clon con base main) y §8 (desde la máquina).
- `Ejemplos/07-Movil/EJ-N13.1-Compilar/SALIDA.md`: §9 (imagen, `dotnet new` con `contenedor.sh`, guiones de la app).

Capítulos (`BR/Guias/07-Aplicaciones-Moviles-UICascaron/`):
- `U-N13.1.md` L371 (construcción de la imagen y volumen de root).
- `U-N13.4.md` L324 (H5: `dotnet new` con `contenedor.sh`, contradicho y corregido).
- `U-N13.5.md` L311 (`guion.sh` desde la máquina).
- `U-N13.7.md` L23, L68, L100, L198, L330.

## Para la presidencia

1. **La compuerta de la guía 7 hoy queda en rojo** en el paso 1 por NU1903 (`Microsoft.Extensions.Validation` 10.0.11 y `Microsoft.Bcl.Cryptography` 10.0.2, transitivos), en e63fe48 y en main. La corrida del 9/12 la registró en verde. Hay que decidir si el capítulo enseña `NuGetAudit=false` o espera a que UICascaron suba las dependencias: los dos son hallazgos para UICascaron.
2. **Hallazgo para UICascaron:** `contenedor.sh` crea `fc-nuget` con dueño root y corre con `-u uid:gid`, así que en una máquina limpia la primera compilación falla. `guion.sh` ya hace el chown para `fc-demo-keystore` (v0.1.3 L318).
3. **Hallazgo para UICascaron:** `contenedor.sh dotnet new install` no persiste (`--rm`, `HOME=/tmp/home`) y el guion trabaja en `Demo/`. EJ-N13.7 `SALIDA.md` §4 sigue recomendando ese camino: la corrida anterior queda como estaba, y la corrección está en EJ-N13.1 §9 y en U-N13.4.
4. `fc-demo-build` y `fc-nuget` no se tocaron. La caché de BuildKit de la construcción sin caché quedó en el host: borrarla con `builder prune` afectaría lo compartido.
5. Lo que sigue SIN VERIFICAR: `dotnet new install` con token dentro del contenedor (G7-1) y el APK desde la máquina.

## docker ps --filter name=guias- (al final)

`guias-1398-g58-ci-db-1 guias-ej-n6-6-d guias-id1-cero-integracion-run-2f7bda6081a0 guias-id1-cero-panel-1 guias-id1-cero-api-1 guias-id1-cero-db-1` (ninguno es de g7: imagen `guias-1398-g7-build`, volumen `guias-1398-g7-nuget` y el clon, borrados).
