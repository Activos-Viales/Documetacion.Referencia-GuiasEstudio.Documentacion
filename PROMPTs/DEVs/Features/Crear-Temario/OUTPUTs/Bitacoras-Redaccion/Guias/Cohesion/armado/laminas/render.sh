#!/usr/bin/env bash
# Renderiza los PNG de las láminas de LAM/ desde su SVG, con los anchos de cada
# LEEME («Cómo se genera»), en un solo núcleo y con tope de tiempo, como la 1325.
# Uso: render.sh [carpeta ...]   (sin argumentos, las doce)
set -u
export LC_NUMERIC=C
AQUI="$(cd "$(dirname "$0")" && pwd)"
LAM="$(cd "$AQUI/../../../../../Laminas" && pwd)"
declare -A ANCHOS=(
  [LC-00-Conjunto]="LC-00 2400 7016" [LG-01-Arquitectura-NET-Clean]="LG-01 2400 3600" [LG-01E-Mapeos-EF-Core]="LG-01E 2400 7016"
  [HC-01E-Fuera-De-Las-Tablas]="HC-01E 2400 4961"
  [LG-02-Pruebas]="LG-02 2400 3600" [LG-03-Desarrollo-Tradicional]="LG-03 2400 3600"
  [LG-04-Agentes]="LG-04 2400 3600" [LG-05-Desarrollo-Con-SDD]="LG-05 2400 3600"
  [LG-05E-SDD-Estandar]="LG-05E 3400 5100" [LG-06-Capa-IA]="LG-06 2400 3600"
  [LG-07-Aplicaciones-Moviles-UICascaron]="LG-07 2400 3600" [LG-08-SDD-En-Equipo]="LG-08 2400 3600"
  [LG-ENT-Entorno]="LG-ENT 2400 3600" [LG-MAP-Mapas-Y-GIS]="LG-MAP 2400 3600" )
carpetas=("$@"); [ ${#carpetas[@]} -eq 0 ] && carpetas=("${!ANCHOS[@]}")
rc=0
for c in "${carpetas[@]}"; do
  read -r id wp wi <<<"${ANCHOS[$c]}"
  cd "$LAM/$c" || exit 1
  for par in "pantalla:$wp" "impresion:$wi"; do
    tipo=${par%%:*}; w=${par##*:}
    [ "$tipo" = pantalla ] && out="$id-pantalla.png" || out="$id.png"
    t0=$(date +%s.%N)
    if ! timeout 180 taskset -c 23 inkscape "$id.svg" --export-type=png --export-filename="$out" --export-width="$w" >/dev/null 2>&1; then
      echo "BLOQUEO: render $c/$out"; rc=1; continue
    fi
    t1=$(date +%s.%N)
    echo "$c/$out $(python3 -c "from PIL import Image;Image.MAX_IMAGE_PIXELS=None;print('%d x %d'%Image.open('$out').size)") $(printf '%.1f' "$(echo "$t1 - $t0" | bc)") s"
  done
done
exit $rc
