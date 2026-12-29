#!/bin/bash
# Corre dentro del contenedor integracion: copia como integracion.sh (l.12-25) y sólo la prueba de la pieza.
set -uo pipefail
sed -n 12,25p /repo/Integracion/ID-1-Compromiso-Desde-Cero/pruebas/integracion.sh > /tmp/copia.sh
source /tmp/copia.sh
echo "\$ dotnet test tests/ID-1.Tramos.WebAPI.Tests --filter FullyQualifiedName~CapaDelCompromiso"
dotnet test tests/ID-1.Tramos.WebAPI.Tests -nologo --filter "FullyQualifiedName~CapaDelCompromiso" --logger "console;verbosity=normal" 2>&1 \
  | grep -E 'error|Passed |Failed |Skipped |Total|Passed!|Failed!|Expected|But was|Assert|falta|capa|aviso' | head -40
exit ${PIPESTATUS[0]}
