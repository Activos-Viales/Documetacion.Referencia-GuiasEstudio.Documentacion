# Compuerta EJ-N13.10 con base fija (2026-12-18 15:36 inicio)

Al empezar: rama construccion/2.2 · HEAD 2a2d099 · status --porcelain vacío.

Base sin FC_BASE_REF: origin/main = v0.3.0 = ec645ce (git rev-parse en el clon); v0.2.0 = 252f9ca. No se corrió ese rojo.

Orden (clon en v0.2.0, Demo/): `FC_BASE_REF=v0.2.0 bash scripts/ci-local.sh --hasta 4`, con FC_NUGET/FC_HOME guias-pre22-compuerta-*, turno 2332, 2 CPU/4 GB.
- Caso 1 verde: rc=0, 10 s; Core 267/267, Update 112/112, Gate 100/100; 26 pares; «base: v0.2.0:Demo».
- Caso 2 contrato (documents.get id string→int): rc=1, 10 s; Gate 99/100, ElCodigoCoincideConContratoJson, puente 2.0.0, una diferencia [Mayor].
- Una corrección: el primer intento (18:36:58) usó un sed sin límite (4 métodos, 4 [Mayor]); se repitió con sed limitado a documents.get. Anotado en §11.4.

Sección nueva: SALIDA.md «## 11. Con la base fija: `FC_BASE_REF=v0.2.0`, la compuerta en verde y el rojo del contrato (2026-12-18)» (L1702) + entrada 11 en el índice; sólo agregados. Marcador `<corrida>` declarado. Control V2: 0 coincidencias.

Limpieza: volúmenes guias-pre22-compuerta-* y clon borrados; diff docker antes/después (contenedores, volúmenes, imágenes) vacío; turno 2332 terminado.
