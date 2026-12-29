Método: oficio del compositor y aplicador (carta 040 §3.3 y §3.5; D41 con su ajuste, fase 1501) · 2026-12-12
Rutas: `LC/` = `CT/OUTPUTs/Laminas/LC-00-Conjunto/`; `COH/` = `CT/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/`; carta = `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/040-carta-lamina-conjunto.md`.
Convención: **Hecho** = lo que pasó en LC-00, con archivo:L. **Oficio** = lo que propongo para un pedido nuevo (descubre; no está probado fuera de LC-00).

# El oficio del compositor de láminas y pósteres

## 1. El estilo estético

**Hecho.**
- **Paleta** (`LC/LC-00.def.json` L35): fondo `#FAF7F0`, tinta `#1F2328`, secundario `#3B4150`, ciudad `#EDEBE6` con borde `#3A3A3A`, cartel de pregunta `#2D6A4F` con texto blanco, etiqueta 2.1 `#FFF4C7` con borde `#C99700`, parador `#1D3F6E`, IA `#009E73`; rutas RL-1 `#B03A2E`, RL-2 `#E3A33B`, RL-3 `#4A8FD6`, RL-6 `#6A3D9A`; capas del corte en cuatro grises. Una familia de color por significado, no por adorno.
- **Legible en gris:** en la 1.0, RL-1 y RL-3 daban casi el mismo gris (`LC/Revision.md` L31-33). Se aclaró RL-3 y se midió sobre el PNG: 133 contra 82 de RL-1 y 169 de RL-2 (`LC/Aplicacion.md` L19). Además cada ruta lleva un patrón de trazo de período corto (`LC/LC-00.def.json`, `trazos`): el color nunca es el único canal.
- **Tipografía:** DejaVu Sans; Condensed para el detalle denso; Mono sólo en nombres de código (`LC/conceptos/Veredicto-y-Especificacion.md` L36; `LC/Generadores/lc00.py` L40).
- **Tamaños:** niveles T0 200 px a T5 46 px (`LC/LC-00.def.json` L25-34). T5 = 11 pt a 300 ppp es el **mínimo absoluto** en impresión (Veredicto L38); en el PNG de 2400 px equivale a unos 15,7 px (46 × 2400/7016, cálculo mío). Las pizarras de guía piden 22 px en pantalla (`LG-05-Desarrollo-Con-SDD/LEEME.md` L56); la proyección, 40 px de cuerpo (`Presentacion-001/Laminas/Generadores/nuevas.py` L10-11).
- **Contraste:** el verificador exige WCAG ≥ 4,5:1 en cada texto contra su fondo, con la fórmula citada de W3C (`LC/LEEME.md` L61 y L84). Recalculado hoy con esa fórmula: blanco sobre cartel 6,39; blanco sobre parador 10,56; tinta sobre etiqueta 14,31; tinta sobre ciudad 13,26; tinta sobre RL-3 4,66 (coincide con `LC/Aplicacion.md` L19). Las líneas no son texto: la revisión pidió no bajar de 3:1 contra el fondo (`LC/Revision.md` L33); RL-3 da 3,17.
- **Aire:** el PO pidió «dar mas especio entre los bloques para que no queden tan apretados» (`LC/LEEME.md` L134). Se aplicó donde había: Z1 de 8 a 14 px entre bloques, 100 px de G8 a G7, 40 px de ID-2 al obrador (A34, L161; `COH/Lam4.lc00.md` L11). Antes ya había 60 px entre ciudades de la columna 3 y pasillos de 90 px (`LC/Aplicacion.md` L18 y L20). Z6 *perdió* aire (de 14 y 18 a 12 y 12 px) por un renglón nuevo, y se declaró.
- **Tono:** «artística y fiel a la vez […] No hay cifras inventadas» (carta L26). Ninguna cifra se copia: el control 12 las cuenta en el temario y el repo (`LC/LEEME.md` L28-34); así «Unos 170» pasó a «200 ejemplos; 117 con su salida».

**Oficio.** Paleta chica, nombrada por significado en la definición. Cada par de colores que distingue algo tiene que separarse en gris medido sobre el PNG, o llevar un segundo canal (patrón, forma, rótulo); en LC-00, una diferencia de 19 niveles no alcanzó y una de 51, sí. Fijá el mínimo en px del formato y que el verificador lo controle. El aire se mide y se reparte; si un bloque lo pierde, se escribe. Toda cifra sale de una cuenta que el verificador repite.

## 2. Los formatos

**Hecho.**
- **Póster (lámina del conjunto):** A2 apaisado, 7016 × 4961 px a 300 ppp, margen 60, PNG de impresión de 7016 y de pantalla de 2400 (`LC/LC-00.def.json` L15). Una red de zonas para leer todo de un vistazo.
- **Lámina de una guía (pizarra):** vertical y larga, todos los capítulos y temas con el lenguaje del mapa-simple; pantalla de 2400 px de ancho e impresión de 3600 (`LG-05-Desarrollo-Con-SDD/LEEME.md` L21-22). LG-01 llega a 3600 × 36.726 y pasa el alto máximo de `magick` (32.000): no se puede recortar (`LG-01-Arquitectura-NET-Clean/LEEME.md` L25). LD-01 es A3 apaisado (`.../Laminas/LEEME.md` de LD-01, L27).
- **Proyección:** 1920 × 1080, fondo blanco, cajas grises, cuerpo ≥ 40 px (`nuevas.py` L2, L9-11). Ese generador usa PIL (`nuevas.py` L31), no sólo la biblioteca estándar.

**Oficio.** Póster cuando el pedido es «una idea global» o «todo el conjunto» y va a una pared o a una pantalla con zoom. Pizarra cuando hay que recorrer en orden una sola guía. Proyección cuando se habla delante de otros: poco texto, letra grande, una idea por hoja. Antes de componer, comprobá que el tamaño resultante se pueda renderizar y recortar con las herramientas disponibles.

## 3. El método técnico

**Hecho.**
- **Fuente única:** `LC/LC-00.def.json` (lienzo, niveles, paleta, tipos, trazos, zonas, conexiones, cadenas). Los nodos se apilan, van en fila, en grilla o en rectángulo fijo con expresiones (`"G5.y0+200"`); las conexiones usan expresiones sobre los rectángulos y siguen a las cajas (`LC/LEEME.md` L47-49).
- **Generador:** `LC/Generadores/lc00.py` sólo con la biblioteca estándar (L4, L12-17). Parte renglones con una tabla de anchos por glifo leída de los TTF, más 3 % (L25-38). «El SVG nunca se edita a mano» (L5).
- **Render:** `timeout 60 taskset -c 23 inkscape …` (carta L33); si pasa de 60 s, «BLOQUEO: render» y no se repite. 0,8 s y 2,6 s en la 2.2 (`LC/LEEME.md` L82).
- **Verificador:** `verificar_lc00.py` importa la misma maquetación: «lo que se dibuja es lo que se verifica» (`lc00.py` L9-10). Trece controles (`verificar_lc00.py` L1-27): inventario, texto en su caja, superposiciones, conexiones, contraste, mínimo de 46 px, líneas sobre texto, `sobre`, puertos, decoraciones, guía 5, cifras, satélite; más lo privado, con los términos en `LC00_PRIVADOS`, fuera del archivo porque va a un repo público (`LC/LEEME.md` L68); con la lista vacía da rojo (L82).
- **Rojo plantado:** la 1.1 corrió los controles nuevos contra la 1.0 y dieron rojo donde la revisión vio el defecto (`LC/Aplicacion.md` L9); la 2.1, cuatro fallas en copias (`LC/LEEME.md` L78); la 2.2, tres copias con una falla cada una, salida 1 (L82).
- **Versiones:** al cambiar una aprobada se guardó la anterior entera en `version-1.1/`, `version-2.0/`, `version-2.1/` (L3, L5); la entrega de D39 se guardó aparte antes de dibujar la satélite (L134; `COH/Lam4.lc00.md` L5).

**Oficio.** Definición → generador → verificador → render → mirar → corregir en la definición. El verificador no se da por bueno hasta verlo en rojo con una falla plantada por control. Cada control nuevo nace de un defecto que el anterior no vio. Antes de tocar una versión aprobada, se copia entera.

## 4. De la especificación a la lámina

**Hecho, lo que decidí yo** (`LC/LEEME.md` L98-117):
- A1: con T5 = 46 px las columnas de Z2 pedían de 17 % a 27 % más de alto; comprimí Z0, Z3 y Z5 sin cambiar el orden.
- A2: columnas de alto automático; el panel, a todo el ancho.
- A4 y A5: barrios en bandas y temas en párrafo con « · ».
- A7: el rombo de 70 px no contenía «2.1».
- A17: medí el ancho de los glifos en vez de usar los factores [SIN MEDIR] de la especificación, que hacían perder un 15 % de ancho útil (L86-94).

**Hecho, mirando el PNG:** los recortes `r1` a `r5` son lo que se miró al componer (L5), pero el LEEME no anota qué corrección salió de cada uno: no lo afirmo. Lo que sí quedó escrito vino de la revisión: en 30 s «no se entiende que hay rutas de lectura» (`LC/Revision.md` L12); tramos invisibles (H1), insignias que pisaban títulos (H3), franja sobre «I0–I7» (H4), y un verificador verde y ciego a los tres (H13, L75-80).

**Hecho, en la aplicación:** se aplicaron los 14 hallazgos y ninguno se rechazó (`LC/Aplicacion.md` L33); H3 se amplió porque el control nuevo encontró también G2 (L20); H14 se apartó con motivo medido (A22, `LC/LEEME.md` L143).

**Oficio.** La especificación del jurado es una hipótesis de medidas: se mide con el maquetado y cada apartamiento va a una tabla con especificación, qué se hizo y motivo. Mirar el PNG en recortes y hacer la prueba de 30 s («qué entiendo primero») antes de entregar. El verde del verificador no reemplaza la mirada (R2).

## 5. Dejar lugar para crecer

**Hecho.** En la 2.1 la guía 8 no entraba: la G8 mínima, a 1080 px, medía 687 más 60 de separación, y en Z2 sobraban unos 126 px repartidos; toda ubicación movía ciudades o zonas (`COH/Laminas-D37.lc00.md` L26). La presidencia, con el PO, fijó «ciudad satélite» (`COH/Decisiones-Presidencia.md` L131) y dos enmiendas midieron qué entraba (L143, L157). La 2.2 (vigente, `LC/LEEME.md` L3) movió ID-2 —un bloque no atado a la red— arriba del obrador, lo que dejó 258 px entre G5 y G7 (A32, L159); dibujó G8 en su forma mínima, de un renglón y 122 px, a 36 px de G5, con el camino C14 e insignia N6 adentro, y dejó cartel y temas a LG-08 (A33, L160; `LC/LC-00.def.json` L1900-1903, L4462). La leyenda sumó el signo y la frase de la ruta (L3758). G1 a G7 no se movieron; el control 13 lo protege y, si G8 falta, exige que la leyenda lo diga (`LC/LEEME.md` L80). Recorte `LC/recortes/a22-satelite-y-camino.png`: se lee como una franja colgada de la 5.

**Oficio (regla de extensión).**
1. La metáfora prevé tipos de pieza, no sólo piezas: principal, transversal y especialización. Si el dominio puede sumar un tipo, la metáfora ya tiene su figura (aquí, la satélite: cuerpo propio, vive de otra).
2. El lienzo aprobado guarda holgura medida (alto natural contra alto asignado, por columna) y al menos un bloque reubicable que no sea de la metáfora, como fue ID-2.
3. Cada figura tiene una forma mínima que delega el detalle a su propia lámina.
4. Antes de prometer un agregado, se mide con el maquetado; si no entra, BLOQUEO con opciones, no un rehacer silencioso.
5. El tipo nuevo entra con su control y su signo en la leyenda; la versión aprobada se guarda antes.
