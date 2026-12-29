#!/bin/bash
set -u
V=/vm/wt/pdc9/entrega/viales.env
bash /vm/wt/pdc9/trabajo/rutaP.sh downv; echo "down -v rc=$?"
T=$(grep '^ETIQUETA_ID1=' "$V" | cut -d= -f2-)
docker rmi "tramos-api:$T" "tramos-panel:$T"; echo "rmi rc=$?"
echo "imagenes tramos-api/panel con la etiqueta: $(docker images -q "tramos-api:$T" | wc -l) $(docker images -q "tramos-panel:$T" | wc -l)"
echo "contenedores guias-pdc9: $(docker ps -aq --filter label=com.docker.compose.project=guias-pdc9 | wc -l)"
echo "volumenes guias-pdc9: $(docker volume ls -q --filter label=com.docker.compose.project=guias-pdc9 | wc -l) / por nombre: $(docker volume ls -q --filter name=guias-pdc9 | wc -l)"
echo "redes guias-pdc9: $(docker network ls -q --filter label=com.docker.compose.project=guias-pdc9 | wc -l) / por nombre: $(docker network ls -q --filter name=guias-pdc9 | wc -l)"
echo "contenedores turno-2660: $(docker ps -aq --filter label=infra.tarea=turno-2660 | wc -l)"
