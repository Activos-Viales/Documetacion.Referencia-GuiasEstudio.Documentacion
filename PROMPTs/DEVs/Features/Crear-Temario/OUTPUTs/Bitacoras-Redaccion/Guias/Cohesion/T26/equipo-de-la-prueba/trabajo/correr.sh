#!/bin/bash
# correr.sh <nombre> <orden...>: guarda orden, hora, últimas 40 líneas (sin valores de viales.env) y rc en notas/salidas/<nombre>.txt
N=$1; shift; S=/vm/wt/pdc9/notas/salidas/$N.txt; L=/vm/wt/pdc9/trabajo/$N.log
{ echo "\$ $*"; echo "inicio: $(date '+%F %T %z')"; } > "$S"
"$@" > "$L" 2>&1; rc=$?
PYTHONDONTWRITEBYTECODE=1 python3 -I - "$L" <<'PY'
import sys
vals=[]
for l in open('/vm/wt/pdc9/entrega/viales.env'):
    l=l.strip()
    if '=' in l and not l.startswith('#'):
        k,v=l.split('=',1)
        if len(v)>=2 and any(s in k for s in ('CLAVE','PASSWORD','USUARIO')): vals.append((k,v))
p=sys.argv[1]; t=open(p,errors='replace').read()
for k,v in sorted(vals,key=lambda x:-len(x[1])): t=t.replace(v,'<'+k+'>')
open(p,'w').write(t)
PY
{ echo "fin: $(date '+%F %T %z')"; echo "--- últimas 40 líneas ---"; tail -n 40 "$L"; echo "rc=$rc"; } >> "$S"
exit $rc
