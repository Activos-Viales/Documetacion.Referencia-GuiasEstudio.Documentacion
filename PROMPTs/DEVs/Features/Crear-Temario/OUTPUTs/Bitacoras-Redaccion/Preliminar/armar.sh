#!/usr/bin/env bash
# armar.sh — arma la versión preliminar de las guías 1 a 3 (fase 1161, rol 1: armador).
#
# Uso:  ./armar.sh                 arma los documentos y corre las comprobaciones
#       ./armar.sh --comprobar     sólo corre las comprobaciones sobre lo ya armado
#
# Se puede volver a correr: rehace Guia-n-Preliminar.md, Images/, Caso-De-Estudio.md y
# Plantilla-Historia-De-Usuario.md desde las fuentes. No toca LEEME.md, Prueba-Identificacion.md ni Entradas/ (son del
# redactor), ni ningún capítulo. Sólo bash, GNU awk (gawk), sed y coreutils. Sin red,
# sin contenedores, sin instalar nada.
#
# Cada documento:  la entrada del redactor (título, rótulo, «Cómo leer esta guía», «La
# lámina», «Índice de la guía») y, en el orden del índice, la apertura de cada capítulo
# (el bloque «## U-…» hasta el primer «###»), salvo el capítulo entero, que va completo
# en su lugar. H-1 y el anexo van con el título y una línea. El rótulo va en la primera
# línea de cada bloque de capítulo, debajo del título.
# Después: se quitan los comentarios HTML fuera del código, y cada enlace a un ancla que
# no entra en la preliminar pasa a texto: «T-… (en la guía completa)», o «(en la guía n)»
# si es de otra pieza (aplicación 1161).

set -euo pipefail
export LC_ALL=C.UTF-8

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BR="$(cd "$AQUI/.." && pwd)"                  # Bitacoras-Redaccion
GUIAS="$BR/Guias"
LAM="$(cd "$BR/../Laminas" && pwd)"
CASO="$BR/01-Marco-De-Referencia/Caso-De-Estudio.md"
PLANTILLA="$GUIAS/03-Desarrollo-Tradicional/Plantillas/Plantilla-Historia-De-Usuario.md"  # el anexo de U-N7.3
VISF="$GUIAS/Visibilidad-Fuentes.md"
OUT="${PRELIMINAR_OUT:-$AQUI}"   # PRELIMINAR_OUT: sólo para probar las comprobaciones sobre una copia

ROTULO='PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.'

command -v gawk >/dev/null || { echo "BLOQUEO: falta gawk" >&2; exit 2; }

# ---------------------------------------------------------------------------
# El orden de cada guía: archivo:bloque:modo
#   bloque = número del encabezado «##» del archivo (1 = el primero; 2 = el cierre o la
#            continuación de una unidad partida)
#   modo   = ap (apertura) · entero (capítulo completo) · tl (título y una línea)
# El orden es el del «Índice de la guía» de cada entrada (TR §2 y §3); la comprobación 7
# lo coteja contra el índice.
# ---------------------------------------------------------------------------
G1_DIR="$GUIAS/01-Arquitectura-NET-Clean"
G1_ORDEN=(
  U-N1.0:1:ap U-N1.9:1:ap U-N1.1:1:entero U-N1.10:1:ap U-N1.2:1:ap U-N1.3:1:ap
  U-N1.10:2:ap U-N1.4:1:ap U-N1.5:1:ap U-N1.9:2:ap U-N1.6:1:ap U-N1.7:1:ap U-N1.8:1:ap
  U-N2.1:1:ap U-N2.7:1:ap U-N2.1:2:ap U-N2.2:1:ap U-N2.7:2:ap U-N2.3:1:ap U-N2.8:1:ap
  U-N2.4:1:ap U-N2.5:1:ap U-N2.6:1:ap U-N2.9:1:ap Anexo-Mapeos:1:tl
  U-N3.1:1:ap U-N3.2:1:ap U-N4.1:1:ap U-N4.9:1:ap U-N3.3:1:ap U-N3.4:1:ap U-N3.5:1:ap
  U-N3.6:1:ap U-N3.7:1:ap U-N4.2:1:ap U-N4.3:1:ap U-N4.4:1:ap U-N4.5:1:ap U-N4.6:1:ap
  U-N4.10:1:ap U-N4.7:1:ap U-N4.8:1:ap H-1:1:tl
)
G2_DIR="$GUIAS/02-Pruebas"
G2_ORDEN=( U-N5.1:1:entero U-N5.2:1:ap U-N5.3:1:ap U-N5.4:1:ap U-N5.5:1:ap U-N5.6:1:ap
  U-N5.7:1:ap U-N5.8:1:ap )
G3_DIR="$GUIAS/03-Desarrollo-Tradicional"
G3_ORDEN=( U-N7.1:1:ap U-N7.2:1:ap U-N7.3:1:entero U-N7.4:1:ap U-N7.5:1:ap U-N7.7:1:ap
  U-N7.6:1:ap G3-Pruebas:1:ap )

# ---------------------------------------------------------------------------
# awk común: el seguimiento de los bloques de código («```» o «~~~», con su largo)
# ---------------------------------------------------------------------------
read -r -d '' AWK_FENCE <<'EOF' || true
function es_fence(line,   m, run) {
  # devuelve 1 si la línea abre o cierra un bloque de código, y actualiza infence
  if (match(line, /^[ \t]*(`{3,}|~{3,})/, m)) {
    run = m[1]
    if (!infence) { infence = 1; fch = substr(run, 1, 1); flen = length(run); return 1 }
    if (substr(run, 1, 1) == fch && length(run) >= flen && line ~ /^[ \t]*(`+|~+)[ \t]*$/) { infence = 0; return 1 }
  }
  return 0
}
function tildes_antes(s,   n) { n = gsub(/`/, "`", s); return n }
EOF

# Extrae un bloque de un capítulo. -v K=n -v MODO=ap|entero|tl -v ROT=rótulo
read -r -d '' AWK_BLOQUE <<'EOF' || true
{
  L[NR] = $0
  f = es_fence($0)
  code[NR] = (f || infence) ? 1 : 0
  lev[NR] = 0
  if (!code[NR] && match($0, /^(#{2,3}) /, m)) lev[NR] = length(m[1])
}
function inicio(i) { return (i > 1 && L[i-1] ~ /^<a id="/) ? i - 1 : i }
END {
  h = 0; n = 0
  for (i = 1; i <= NR; i++) {
    if (MODO == "tl" && (lev[i] == 2 || lev[i] == 3)) { h = i; break }
    if (MODO != "tl" && lev[i] == 2 && ++n == K) { h = i; break }
  }
  if (!h) { print "BLOQUEO: no está el encabezado " K " en " FILENAME > "/dev/stderr"; exit 3 }
  s = inicio(h)
  if (MODO == "tl") {
    if (s < h) print L[s]
    t = L[h]; sub(/^### /, "## ", t); print t; print ""
    for (i = h + 1; i <= NR; i++) if (L[i] ~ /^\*\*Qué /) { print L[i]; exit }
    for (i = h + 1; i <= NR; i++) if (L[i] !~ /^[ \t]*$/ && L[i] !~ /^Marca PPS/) { print L[i]; exit }
    exit
  }
  e = NR
  for (i = h + 1; i <= NR; i++) {
    if (MODO == "entero" && lev[i] == 2) { e = inicio(i) - 1; break }
    if (MODO == "ap" && (lev[i] == 2 || lev[i] == 3)) { e = inicio(i) - 1; break }
  }
  while (e > h && L[e] ~ /^[ \t]*$/) e--
  for (i = s; i <= h; i++) print L[i]
  print ""; print ROT
  for (i = h + 1; i <= e; i++) print L[i]
}
EOF

# Quita los comentarios HTML fuera de los bloques y del código en línea.
read -r -d '' AWK_COMENT <<'EOF' || true
{
  if (es_fence($0) || infence) { print; next }
  rest = $0; out = ""; tocado = 0
  if (encom) {
    p = index(rest, "-->")
    if (!p) next
    rest = substr(rest, p + 3); encom = 0; tocado = 1
  }
  while ((p = index(rest, "<!--")) > 0) {
    pre = substr(rest, 1, p - 1)
    if (tildes_antes(out pre) % 2 == 1) { out = out pre "<!--"; rest = substr(rest, p + 4); continue }
    resto = substr(rest, p + 4); q = index(resto, "-->"); tocado = 1
    if (q) { out = out pre; rest = substr(resto, q + 3) }
    else { out = out pre; rest = ""; encom = 1 }
  }
  out = out rest
  if (tocado && out ~ /^[ \t]*$/) next
  print out
}
EOF

# Junta las anclas <a id> fuera del código: «doc<TAB>id»
read -r -d '' AWK_ANCLAS <<'EOF' || true
FNR == 1 { infence = 0; n = split(FILENAME, pp, "/"); doc = pp[n] }
{
  if (es_fence($0) || infence) next
  s = $0
  while (match(s, /<a id="([^"]+)"/, m)) { print doc "\t" m[1]; s = substr(s, RSTART + RLENGTH) }
}
EOF

# Reescribe los enlaces. -v DOC=nombre -v ANCLAS=archivo
read -r -d '' AWK_ENLACES <<'EOF' || true
BEGIN {
  while ((getline ln < ANCLAS) > 0) { split(ln, a, "\t"); esta[a[1] SUBSEP a[2]] = 1; if (!(a[2] in donde) || a[1] == DOC) donde[a[2]] = a[1] }
}
function idde(an, tx,   m, r) {
  if (match(an, /^([tu])-n([0-9]+)-([0-9-]+[0-9])(-([a-z]+))?$/, m)) {
    r = m[3]; gsub(/-/, ".", r)
    r = toupper(m[1]) "-N" m[2] "." r
    if (m[5] != "") r = r " (" m[5] ")"
    return r
  }
  if (match(an, /^g3-pruebas-([0-9]+)$/, m)) return "8." m[1]
  if (an ~ /^h-1$/) return "H-1"
  return tx
}
# La pieza que trae el ancla (aplicación 1161, hallazgo 5 de la revisión): si es la
# misma guía del documento, «en la guía completa»; si no, «en la guía n» o «en el
# complemento de …». Núcleos: N1-N4 guía 1, N5 guía 2, N7 guía 3, N11 guía 4, N8 guía 5,
# N12 guía 6, N13 guía 7, N6 complemento de Entorno, N9 complemento de Mapas.
function pieza(an,   m, n, g, mia) {
  g = ""
  if (match(an, /^[tu]-n([0-9]+)-/, m)) {
    n = m[1] + 0
    if (n >= 1 && n <= 4) g = "1"; else if (n == 5) g = "2"; else if (n == 7) g = "3"
    else if (n == 11) g = "4"; else if (n == 8) g = "5"; else if (n == 12) g = "6"; else if (n == 13) g = "7"
    else if (n == 6) g = "E"; else if (n == 9) g = "M"
  } else if (an ~ /^h-1$/) g = "1"
  else if (an ~ /^g3-pruebas-/) g = "3"
  mia = (match(DOC, /^Guia-([0-9])-/, m)) ? m[1] : ""
  if (g == "" || g == mia) return "en la guía completa"
  if (g == "E") return "en el complemento de Entorno"
  if (g == "M") return "en el complemento de Mapas"
  return "en la guía " g
}
# entre  = el enlace es todo el contenido de un paréntesis: «([T-…](#…))»
# dentro = el enlace está dentro de un paréntesis abierto: la nota va entre corchetes
# sigue  = lo que viene después del enlace
function a_texto(tx, an, entre, ctx, dentro, sigue,   limpio, id, lugar, cab) {
  limpio = tx; gsub(/`/, "", limpio)
  # el marco de referencia no entra en la preliminar y no es parte de una guía
  # si el texto o lo que lo precede ya nombra el marco, queda el texto solo
  if (an ~ /^mr-/) {
    if (tolower(tx " " ctx) ~ /marco/) return tx
    return (dentro && sigue !~ /^\(/) ? tx " [en el marco de referencia]" : tx " (en el marco de referencia)"
  }
  id = idde(an, limpio); lugar = pieza(an)
  # «T-N7.1.3 (en la guía completa)», sin repetir el id; el texto que empieza por el id, igual
  if (limpio == id || index(limpio, id) == 1) cab = tx
  else { cab = tx; lugar = id ", " lugar }
  if (entre) return cab ", " lugar                              # «(T-N4.9.2, en la guía completa)»
  if (dentro && sigue !~ /^\(/) return cab " [" lugar "]"        # dentro de un paréntesis: corchetes
  if (sigue ~ /^\(/) return cab ", " lugar
  return cab " (" lugar ")"
}
# paréntesis abiertos en lo ya escrito del renglón, sin contar el código en línea
function abiertos(s,   a, c) { gsub(/`[^`]*`/, "", s); a = gsub(/\(/, "(", s); c = gsub(/\)/, ")", s); return a - c }
{
  if (es_fence($0) || infence) { print; next }
  s = $0; out = ""
  # el texto del enlace puede traer código en línea con corchetes: [`[Authorize]`, roles](#t-…)
  while (match(s, /(!?)\[(([^]`]|`[^`]*`)*)\]\(([^)[:space:]]*)\)/, m)) {
    pre = substr(s, 1, RSTART - 1); tot = substr(s, RSTART, RLENGTH); s = substr(s, RSTART + RLENGTH)
    if (tildes_antes(out pre) % 2 == 1 || m[1] == "!") { out = out pre tot; continue }
    tx = m[2]; tg = m[4]
    if (tg ~ /^(https?:|mailto:)/) { out = out pre tot; continue }
    an = tg; ruta = ""
    if (index(tg, "#")) { ruta = substr(tg, 1, index(tg, "#") - 1); an = substr(tg, index(tg, "#") + 1) } else { an = "" ; ruta = tg }
    nr = split(ruta, rr, "/"); base = rr[nr]
    if (an != "" && (ruta == "" || base ~ /^U-N|^H-1|^Anexo-Mapeos|^G3-Pruebas|^Caso-De-Estudio/)) {
      if ((DOC SUBSEP an) in esta) { out = out pre "[" tx "](#" an ")"; nuevo["mismo"]++; continue }
      if (an in donde) { out = out pre "[" tx "](" donde[an] "#" an ")"; nuevo["otro"]++; continue }
    }
    if (an == "" && base == "Caso-De-Estudio.md") { out = out pre "[" tx "](Caso-De-Estudio.md)"; continue }
    out = out pre a_texto(tx, (an != "" ? an : base), (pre ~ /\($/ && s ~ /^\)/), substr(out pre, length(out pre) - 80), (abiertos(out pre) > 0), s); nuevo["texto"]++
    print DOC "\t" tg > "/dev/stderr"
  }
  print out s
}
EOF

# ---------------------------------------------------------------------------
armar() {
  local tmp; tmp="$(mktemp -d "$OUT/.armado.XXXXXX")"
  trap 'rm -rf "$tmp"' RETURN

  local n dir item arch k modo
  for n in 1 2 3; do
    eval "dir=\$G${n}_DIR"; eval "local orden=(\"\${G${n}_ORDEN[@]}\")"
    {
      cat "$OUT/Entradas/Guia-$n-Entrada.md"
      for item in "${orden[@]}"; do
        IFS=: read -r arch k modo <<<"$item"
        echo
        gawk -v K="$k" -v MODO="$modo" -v ROT="$ROTULO" "$AWK_FENCE"$'\n'"$AWK_BLOQUE" "$dir/$arch.md"
      done
    } > "$tmp/crudo-$n.md"
    gawk "$AWK_FENCE"$'\n'"$AWK_COMENT" "$tmp/crudo-$n.md" > "$tmp/Guia-$n-Preliminar.md"
  done

  cp "$CASO" "$tmp/Caso-De-Estudio.md"
  gawk "$AWK_FENCE"$'\n'"$AWK_ANCLAS" "$tmp"/Guia-?-Preliminar.md "$tmp/Caso-De-Estudio.md" > "$tmp/anclas.tsv"

  : > "$tmp/a-texto.tsv"
  for n in 1 2 3; do
    gawk -v DOC="Guia-$n-Preliminar.md" -v ANCLAS="$tmp/anclas.tsv" "$AWK_FENCE"$'\n'"$AWK_ENLACES" \
      "$tmp/Guia-$n-Preliminar.md" > "$OUT/Guia-$n-Preliminar.md" 2>>"$tmp/a-texto.tsv"
  done
  # el caso va sin cambios, salvo sus enlaces al marco de referencia, que no viaja
  gawk -v DOC="Caso-De-Estudio.md" -v ANCLAS="$tmp/anclas.tsv" "$AWK_FENCE"$'\n'"$AWK_ENLACES" \
    "$tmp/Caso-De-Estudio.md" > "$OUT/Caso-De-Estudio.md" 2>>"$tmp/a-texto.tsv"
  # la plantilla de historia de usuario, que U-N7.3 usa como anexo: copia sin cambios
  cp "$PLANTILLA" "$OUT/Plantilla-Historia-De-Usuario.md"
  mkdir -p "$OUT/Images" "$OUT/Notas"
  cp "$LAM/LG-01-Arquitectura-NET-Clean/LG-01-pantalla.png" \
     "$LAM/LG-02-Pruebas/LG-02-pantalla.png" \
     "$LAM/LG-03-Desarrollo-Tradicional/LG-03-pantalla.png" "$OUT/Images/"
  echo "== enlaces pasados a texto: $(wc -l < "$tmp/a-texto.tsv") (por documento)"
  cut -f1 "$tmp/a-texto.tsv" | sort | uniq -c
  echo "-- por tipo de ancla:"
  cut -f2 "$tmp/a-texto.tsv" | sed -E 's/^[^#]*#//; s/^([a-z0-9]+)-.*/\1-/' | sort | uniq -c | sort -rn | tr '\n' ' '; echo
}

# ---------------------------------------------------------------------------
# Las comprobaciones (despacho 1161, rol 1)
# ---------------------------------------------------------------------------
# Texto fuera de los bloques de código y del código en línea
fuera_de_codigo() {
  gawk "$AWK_FENCE"$'\n''{ if (es_fence($0) || infence) next; s = $0; gsub(/`[^`]*`/, "", s); print FILENAME ":" FNR ": " s }' "$@"
}

# Texto fuera de los bloques de código, con el código en línea (para 4b)
fuera_de_bloques() {
  gawk "$AWK_FENCE"$'\n''FNR==1{infence=0} { if (es_fence($0) || infence) next; print FILENAME ":" FNR ": " $0 }' "$@"
}

comprobar() {
  cd "$OUT"
  local docs=(Guia-1-Preliminar.md Guia-2-Preliminar.md Guia-3-Preliminar.md)
  local todos=("${docs[@]}" LEEME.md Prueba-Identificacion.md Caso-De-Estudio.md Plantilla-Historia-De-Usuario.md)
  local f

  echo "== 1. caracteres (wc -m)"
  wc -m "${todos[@]}"

  echo "== 2. rótulo (grep -c; esperado: bloques de capítulo + 1)"
  local n esp dir
  for n in 1 2 3; do
    eval "esp=\$(printf '%s\n' \"\${G${n}_ORDEN[@]}\" | grep -vc ':tl\$')"
    echo "Guia-$n: $(grep -cF "$ROTULO" "Guia-$n-Preliminar.md") (esperado $((esp + 1)))"
  done

  echo "== 3. enlaces rotos (fuera del código)"
  local anc; anc="$(mktemp "$OUT/.anclas.XXXXXX")"; trap 'rm -f "$anc"' RETURN
  gawk "$AWK_FENCE"$'\n'"$AWK_ANCLAS" "${todos[@]}" > "$anc"
  local rotos=0 doc tg ruta an
  while IFS=$'\t' read -r doc tg; do
    ruta="${tg%%#*}"; an=""; [[ "$tg" == *"#"* ]] && an="${tg#*#}"
    [[ "$tg" =~ ^(https?:|mailto:) ]] && continue
    [[ -z "$ruta" ]] && ruta="$doc"
    if [[ ! -e "$ruta" ]]; then echo "ROTO $doc -> $tg (no existe el archivo)"; rotos=$((rotos+1)); continue; fi
    if [[ -n "$an" ]] && ! grep -qxF "$(basename "$ruta")"$'\t'"$an" "$anc"; then
      echo "ROTO $doc -> $tg (no está el ancla)"; rotos=$((rotos+1)); fi
  done < <(gawk "$AWK_FENCE"$'\n''FNR==1{infence=0} { if (es_fence($0) || infence) next; s=$0; gsub(/`[^`]*`/, "", s); while (match(s, /\]\(([^)[:space:]]+)\)/, m)) { print FILENAME "\t" m[1]; s = substr(s, RSTART + RLENGTH) } }' "${todos[@]}")
  echo "rotos: $rotos"
  echo "anclas repetidas: $(cut -f1,2 "$anc" | sort | uniq -d | wc -l)"

  echo "== 4. anclas de la bitácora fuera del código (PC:L, ART L, K-, P-, PN-, AJ-, fase)"
  fuera_de_codigo "${todos[@]}" \
    | grep -E '(PC|PA|PM|PG|FPT|DEV|ART|TR[A-Z0-9-]*) ?:? ?L[0-9]|\bK-[A-Z0-9]|\bP-[0-9A-Z]|\bPN-|\bAJ-|\b(fase|fases) 1[0-9]{3}\b|\bla 1[1-3][0-9]{2}\b|<!--|-->' \
    | cut -c1-160 || echo "ninguna"
  # 4b (aplicación 1161, hallazgo 6 de la revisión): fuera de los bloques, también dentro del
  # código en línea, la forma SIGLA:L (`ARQ:L55`), el temario citado como `ART` § y las
  # marcas de trabajo «deuda del temario». Se informan para la 1163; no se corrigen aquí.
  echo "-- 4b. SIGLA:L, \`ART\` § y «deuda del temario», fuera de los bloques (con el código en línea)"
  local h4; h4="$(fuera_de_bloques "${todos[@]}" | grep -E '\b[A-Z][A-Z0-9-]*:L[0-9]|`ART` ?§|\bART §|deuda del temario' || true)"
  if [[ -z "$h4" ]]; then echo "ninguna"; else
    printf '%s\n' "$h4" | cut -d: -f1 | sort | uniq -c | sed 's/^ */renglones: /'
    printf '%s\n' "$h4" | grep -oE '\b[A-Z][A-Z0-9-]*:L[0-9]+|`ART` ?§|\bART §|deuda del temario' | sed 's/:L[0-9]*$/:L/' | sort | uniq -c | sed 's/^ */  /' | tr '\n' ' '; echo
    printf '%s\n' "$h4" | grep -E '\b[A-Z][A-Z0-9-]*:L[0-9]' | cut -c1-160
  fi

  echo "== 5. hosts propios (regla 10) y repos privados de VIS"
  grep -niE 'i9dev|hpdev|i7infra|m4dev|infravm|ci-hdcm|self-hosted' "${todos[@]}" | cut -c1-160 || echo "hosts por nombre: ninguno"
  grep -noE '\b(192\.168\.[0-9]{1,3}|172\.(1[6-9]|2[0-9]|3[01])\.[0-9]{1,3}|10\.[0-9]{1,3}\.[0-9]{1,3})\.[0-9]{1,3}\b' "${todos[@]}" | grep -v ':10\.0\.' || echo "IP privadas: ninguna (fuera de versiones 10.0.x)"
  grep -nE 'Lab-Ideas|Ideas\.Iniciales|IA\.Knowledge\.Base|Knowledge\.Base|\bIDEA\b|\bKB/|\bKB-[A-Z0-9]' "${todos[@]}" | cut -c1-160 || echo "privados (IDEA, KB): ninguno"
  echo "-- el Plan de Trabajo (se cita, carta 019 §5):"
  grep -cE 'PlanDeTrabajo|Institucional-PlanDeTrabajo' "${todos[@]}" || true

  echo "== 6. comentarios HTML fuera del código"
  fuera_de_codigo "${todos[@]}" | grep -c -- '<!--' || true

  echo "== 7. orden de los capítulos contra el índice de la entrada"
  for n in 1 2 3; do
    diff <(sed -n '/^## Índice de la guía/,$p' "Entradas/Guia-$n-Entrada.md" | grep -oE '^[0-9]+\. (U-N[0-9.]+|Las pruebas)' | sed -E 's/^[0-9]+\. //') \
         <(fuera_de_codigo "Guia-$n-Preliminar.md" | sed -E 's/^[^:]*:[0-9]+: //' | grep -E '^## (U-N[0-9.]+|Las pruebas)' | grep -oE '^## (U-N[0-9.]+|Las pruebas)' | sed 's/^## //') \
      > /dev/null && echo "Guia-$n: igual" || echo "Guia-$n: DISTINTO"
  done

  echo "-- los temas «###»: sólo los del capítulo entero, todos y en orden"
  local ent
  for n in 1 2 3; do
    eval "dir=\$G${n}_DIR"; eval "ent=\$(printf '%s\n' \"\${G${n}_ORDEN[@]}\" | grep ':entero\$' | cut -d: -f1)"
    diff <(fuera_de_codigo "$dir/$ent.md" | sed -E 's/^[^:]*:[0-9]+: //' | grep -E '^### ' | cut -d' ' -f2) \
         <(fuera_de_codigo "Guia-$n-Preliminar.md" | sed -E 's/^[^:]*:[0-9]+: //' | grep -E '^### ' | cut -d' ' -f2) \
      > /dev/null && echo "Guia-$n ($ent): igual" || echo "Guia-$n ($ent): DISTINTO"
  done

  echo "== 8. láminas"
  for f in Images/LG-0{1,2,3}-pantalla.png; do
    printf '%s %s\n' "$(cmp -s "$f" "$LAM"/LG-0"${f:11:1}"-*/"$(basename "$f")" && echo igual-a-Laminas || echo DISTINTA)" "$f"
  done

  echo "-- la plantilla: $(cmp -s Plantilla-Historia-De-Usuario.md "$PLANTILLA" && echo igual-a-la-de-la-guia-3 || echo DISTINTA)"

  echo "== 9. secciones de más de 30.000 caracteres (capítulos enteros)"
  for f in "$G1_DIR/U-N1.1.md" "$G2_DIR/U-N5.1.md" "$G3_DIR/U-N7.3.md"; do
    gawk "$AWK_FENCE"$'\n''{ c = (es_fence($0) || infence) } !c && /^### /{ id=$2 } id { n[id] += length($0) + 1; if (!(id in o)) o[id] = ++k; ord[o[id]] = id } END { for (i = 1; i <= k; i++) printf "%s %d%s\n", ord[i], n[ord[i]], (n[ord[i]] > 30000 ? " (>30.000)" : "") }' "$f"
  done

  echo "== 10. nada encendido"
  # esta fase no levanta nada; los guias- que haya son de otras fases (se listan, no se tocan)
  echo "contenedores guias- de la 1161: $(docker ps --filter name=guias- --format '{{.Names}}' 2>/dev/null | grep -c 1161 || true)" \
       "(de otras fases: $(docker ps --filter name=guias- --format '{{.Names}}' 2>/dev/null | grep -v 1161 | tr '\n' ' '))"
  echo "volúmenes guias- de la 1161: $(docker volume ls --filter name=guias- -q 2>/dev/null | grep -c 1161 || true)"
}

case "${1:-}" in
  --comprobar) comprobar ;;
  "") armar; comprobar ;;
  *) echo "uso: $0 [--comprobar]" >&2; exit 64 ;;
esac
