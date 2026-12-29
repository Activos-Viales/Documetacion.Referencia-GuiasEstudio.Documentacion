#!/bin/bash
# PdC-9 · órdenes preparadas para el turno 2660. NO CORRIDAS. Sin set -x; el archivo de variables no se imprime.
set -u
E=/vm/wt/pdc9/entrega; V=$E/viales.env; L="-f $E/limites.yaml"; LI="-f $E/limites-integracion.yaml"
# 0. turno: tiene que dar «activo»; si no, BLOQUEO
[ "$(/vm_ext/workspaces/workspace-dev/Infra/Infra/herramientas/infra-db/infra-db.sh -At -c "select estado from infra.turno where id=2660")" = activo ] || { echo BLOQUEO; exit 3; }
# 1. sin imagen previa con ETIQUETA_ID1 (sin mostrar el valor)
( set -a; . $V; docker image ls -q "tramos-*:$ETIQUETA_ID1" | wc -l )   # tiene que dar 0
# A. PdC-1 (firma ítem 1): clona del clon propio, proyecto guias-id1-cero
cd /vm/wt/pdc9/repo/Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero
INTEGRACION_EXTRA="$LI" bash pruebas/desde-cero.sh /vm/wt/pdc9/repo id1-i5 /vm/wt/pdc9/cero $V $L; echo "rc=$?"   # 0 esperado
# B. Ruta manual (INSTALACION §8), proyecto guias-pdc9, después de A
cd /vm/wt/pdc9/repo/Integracion/ID-1-Compromiso-Desde-Cero
export COMPOSE_PROJECT_NAME=guias-pdc9
C="-p guias-pdc9 --env-file $V -f compose.yaml -f pruebas/cuentas-de-prueba.yaml $L"
docker volume ls --filter name=guias-pdc9 -q | wc -l          # 0
docker compose $C build --no-cache
docker compose $C up -d --wait || docker compose $C up -d --wait   # 2.º si la base queda unhealthy
( set -a; . $V; bash pruebas/probar.sh "$API_PUERTO" "$PANEL_PUERTO" $V ); echo "rc=$?"   # 96 bien, 0 mal
docker compose $C down -v
docker compose $C up -d --wait || docker compose $C up -d --wait
mkdir -p /vm/wt/pdc9/informe
UID_GID="$(id -u):$(id -g)" docker compose $C -f pruebas/integracion.yaml $LI run --rm -v /vm/wt/pdc9/informe:/salida integracion \
  bash /repo/Integracion/ID-1-Compromiso-Desde-Cero/pruebas/aceptacion.sh; echo "rc=$?"   # 1: HC-7.3, HC-8.3, HC-9.1, RNF-M.1; 0 en rojo
docker compose $C down -v
( set -a; . $V; docker image rm "tramos-api:$ETIQUETA_ID1" "tramos-panel:$ETIQUETA_ID1" )   # sin -f
