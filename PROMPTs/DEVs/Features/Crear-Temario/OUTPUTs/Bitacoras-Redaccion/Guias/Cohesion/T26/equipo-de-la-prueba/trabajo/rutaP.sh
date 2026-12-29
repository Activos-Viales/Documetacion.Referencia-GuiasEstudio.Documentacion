#!/bin/bash
# Ruta manual (INSTALACION §8) con proyecto guias-pdc9 y límites del equipo. Uso: rutaB.sh <paso>
set -u
E=/vm/wt/pdc9/entrega; V=$E/viales.env
cd /vm/wt/pdc9/repo/Integracion/ID-1-Compromiso-Desde-Cero || exit 3
export COMPOSE_PROJECT_NAME=guias-pdc9
C=(-p guias-pdc9 --env-file "$V" -f compose.yaml -f pruebas/cuentas-de-prueba.yaml -f "$E/limites.yaml")
case $1 in
 previo) echo "volumenes guias-pdc9: $(docker volume ls -q --filter name=guias-pdc9 | wc -l)"; git status --short --ignored | wc -l ;;
 build) docker compose "${C[@]}" build --no-cache ;;
 up) docker compose "${C[@]}" up -d --wait || { echo "2.º up -d --wait"; docker compose "${C[@]}" up -d --wait; } ;;
 probar) API=$(grep '^API_PUERTO=' "$V" | cut -d= -f2-); PAN=$(grep '^PANEL_PUERTO=' "$V" | cut -d= -f2-)
         bash pruebas/probar.sh "$API" "$PAN" "$V" ;;
 downv) docker compose "${C[@]}" down -v ;;
 aceptacion) mkdir -p /vm/wt/pdc9/informe-pieza
   UID_GID="$(id -u):$(id -g)" docker compose "${C[@]}" -f pruebas/integracion.yaml -f "$E/limites-integracion.yaml" \
     run --rm -v /vm/wt/pdc9/informe-pieza:/salida integracion bash /repo/Integracion/ID-1-Compromiso-Desde-Cero/pruebas/aceptacion.sh ;;
 etiquetas) docker ps -a --filter label=com.docker.compose.project=guias-pdc9 --format '{{.Names}} {{.Label "infra.tarea"}} {{.Label "infra.dueno"}}'
   for c in $(docker ps -q --filter label=com.docker.compose.project=guias-pdc9); do docker inspect -f '{{.Name}} cpus={{.HostConfig.NanoCpus}} mem={{.HostConfig.Memory}} gpu={{.HostConfig.DeviceRequests}}' $c; done ;;
 pieza) UID_GID="$(id -u):$(id -g)" docker compose "${C[@]}" -f pruebas/integracion.yaml -f "$E/limites-integracion.yaml" run --rm -v /vm/wt/pdc9/trabajo/pieza-prueba.sh:/pieza.sh:ro integracion bash /pieza.sh ;;
 integracion) UID_GID="$(id -u):$(id -g)" docker compose "${C[@]}" -f pruebas/integracion.yaml -f "$E/limites-integracion.yaml" run --rm integracion ;;
esac
