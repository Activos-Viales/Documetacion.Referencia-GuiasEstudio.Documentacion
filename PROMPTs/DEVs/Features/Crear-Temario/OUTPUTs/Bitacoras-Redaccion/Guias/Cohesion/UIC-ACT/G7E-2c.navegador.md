# G7E-2c · navegador (1997)

Sáb 19/12, 10:14 a 10:23. v0.5.2 (tag d81a017, commit 0d3c710), con `git archive`. Turno 2415 activo hasta las 12:12, comprobado a las 10:14; los 5 contenedores corrieron en él, con 2 CPU, 4 GB y etiquetas. Rama construccion/2.3. Ningún puerto publicado.

| Punto | rc y línea |
|---|---|
| 1 | publicar rc 0 «UICascaron.Content -> /trabajo/sl/»; recorrido rc 0 «179 comprobaciones OK, 0 fallas» (171 + 8 «Teléfono») |
| 2 | 34 con par, todas con otro hash. Reemplazadas 24 con su `.txt` (cabecera; también 04, 12 y 13). Sin reemplazar 10 (21, 23, 25, 26, 26a-d, 29, 30): son iguales a la vista, con el pie ≤1 px. Sin copiar: 44 y 45 (360×800) y 43. Hay 37 PNG, todas de 412×915 |
| 3 | `.mjs` rc 0 ««Detalle técnico», abierto: Esta versión de la app no trae «camera.capture»…»; la 14 se reemplazó |
| 4 | `medir.mjs` de la 1954 (sólo cambia la etiqueta 2.3.0) rc 0; todo en `G7E-2c.medidas/` |

## Criterios (cómo estaban en la 0.5.0 → ahora)
- C-2: 22,5 / 59,1 % → 16,5 % (60 + 72). **Cumple**.
- C-3: 3 destinos abajo, igual. Cumple.
- C-16: `campoVisible` true, igual. Cumple sólo simulado.
- C-17: 3 casillas de 13×13 → `chicos` 0 (48×48). **Cumple**.
- C-18: el renglón crece igual (18 → 38) y `main` ya no desborda. Pero `recortes` pasa de 0 y 1 a 2 al 100 % y 3 al 200 %: título y versión de la cabecera (al 200 % se ven 48 de 126 px) y el botón del estado; los chips se enciman. **No cumple (cabecera)**.
- C-20: mínimo 5,16, igual. Cumple.
- C-21: campos 4,04 e indicador 7,0, igual. El borde de la casilla está en `::before`, con el token del select. Cumple.
- C-23: sombra, peso 700 y `aria-current`, igual. Cumple por propiedades.
- C-24: región vacía desde el arranque, igual. Cumple.

## Versiones
fc-demo-build:f327f6144f9b (sin construir); Playwright v1.62.1-noble@sha256:dcc5531e…, playwright-core 1.62.1; puente 2.3.0. Sin feed (ProjectReference). El `app.css` de la wiki §0.5.2 llega solo: la medida lo confirma.

## RG cambiado
`EJ-N13.3/SALIDA.md`: §13 y su entrada en el índice. `capturas/`: 25 PNG con su `.txt`.

## README de EJ-N13.3
v0.5.2 con `git checkout -q v0.5.2`; 179/0; capturas con la cabecera de un renglón; la 41 no muestra el menú; la 44 y la 45 no están en `capturas/`.

## Para UICascaron
- Por debajo de 600 px, `.fc-cabecera{overflow:hidden}` recorta el menú ⋮. Sonda rc 0 «ancho 412: {"abierto":true,…,"diagnostico":[62,110],…,"enElPunto":"h1."}», y lo mismo a 360. La 41 sale sin menú y el recorrido da OK.
- C-18: el guion §5.2 cuenta 2 o 3 recortes en la cabecera; su CI mide sólo `main`.

## Docker
Filtro av-1997-navegador: antes = después, diferencia vacía. Borrados sin -f `-nuget` y `-home`. Los `av-1997-lector-*` son del otro grupo y no se tocaron. El scratchpad quedó vacío.
