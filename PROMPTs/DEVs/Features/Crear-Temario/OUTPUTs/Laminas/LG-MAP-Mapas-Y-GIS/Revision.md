# LG-MAP 2.0 · Revisión de la pizarra (carta 018 §3)

Fecha: 2026-12-08 · Revisor (carta 018 §3) · Revisión 1.1 en `version-1.1/Revision.md`.

**Qué corrí.** `python3 -I Generadores/verificar_lgmap.py` con `LGMAP_PRIVADOS` de 9 términos: **VERDE, 11 controles** (5 unidades y 23 temas de la §2 del trazado; los 15 elementos de la §6). Miré `LG-MAP-pantalla.png` (2.400 × 6.037) entera y en 10 recortes de 1.200 × 1.240 (`recortes-revision/`). Comparé con `ART` §2.1 y §5.8.2 (L1340-L1385), el trazado §1 a §6 y el mapa-simple.

**Estado general.** Es una pizarra: arco arriba, descenso de 5 pasos con su pregunta, temas con id e «qué es · qué no es», eje de artefactos con flechas y 5 ramas, ejemplos a la derecha, 10 notas, 4 malo/bueno y remisiones. Todo es legible al 100 %. No hay nada privado. Las cifras y el tramo van ILUSTRATIVO; las líneas de los temas coinciden con `ART`. Lo que falla: falta parte de `ART` §5.8.2 (evaluación y metodología), hay jerga que un novato no puede resolver y dos marcas de estado perdidas.

## Hallazgos

**H1 · Falta · alta.** Sólo los pasos 2 y 5 traen «Lo que se evalúa». `ART` §5.8.2 da la evaluación de los cinco: U-N9.1 «DoD 1», U-N9.3 «pruebas 4, 5, 6, 9, 11 del Anexo B», U-N9.4 «pruebas 7 y 3 del Anexo B» (L1346, L1348, L1349). *Propuesta:* una línea «Se evalúa:» en la cabecera de cada paso (junto a PPS y escenarios), o la caja final del eje en los cinco.

**H2 · Falta · alta.** No está la metodología de N9 (`ART` L1378): «las pruebas del Anexo B como criterios de aceptación (B) o como criterios de la spec (C)», ni su remisión (trazado §4, fila «Historia y spec»: guía 3, U-N7.3; guía 5, N8). `grep` en la definición: 0 «guía 5», 0 «N8», 0 «Anexo B». *Propuesta:* nota al pie o banda «Cómo se trabaja» con esa línea y dos etiquetas: «→ guía 3, U-N7.3» y «→ guía 5, N8».

**H3 · Falta · media.** De `ART` L1378 faltan la compuerta del fondo («entra con la compuerta de §5.1.5 (U-N4.10) y queda A MEDIR en el piloto») y las preguntas guía «¿cuándo no vale la pena aislar?» y «¿qué capa necesita el mapa y qué no debe tocar el componente?». El `LEEME.md` (D1) dice que «A MEDIR en el piloto (el fondo)» va como nota, pero no está (`grep`: 0). *Propuesta:* sumarlo a la nota «Leaflet y el fondo OSM» o a la de la costura, y corregir D1.

**H4 · Sin verificar perdido · media.** T-N9.5.1 dice «Política de OSM citada por la idea»; `ART` L1374 sigue: «la página no la abrió la comisión». Sin eso se lee como verificado. *Propuesta:* «Política de OSM citada por la idea, SIN VERIFICAR · no es el GPS…».

**H5 · Propuesta sin marca · media.** La «Ficha de capa» (pasos 2 y 3) es PROPUESTA DEL TRAZADO que quien pidió aprueba con el trazado (§5), y la lámina no lo dice. Además la rotula «(EJ-N9.2)» y «(EJ-N9.5)», que son los ejemplos «Largo-En-Metros» y «Capa-Publicada» (§3), no la plantilla. *Propuesta:* «Ficha de capa (plantilla PROPUESTA)» y, si va un id, «se llena en T-N9.2.1 / se completa en T-N9.3.3».

**H6 · Novato · media.** Hay términos que el lector no puede resolver en la lámina: «estudio de factibilidad» (artefacto de los pasos 3 y 4, nunca presentado), «MIT» (T-N9.5.2: es la licencia), «citada por la idea», «en lo conceptual (T3)», «Etapa 2», «bundle JS», «costura», «EJ-N9.I». *Propuesta:* sumar a «Siglas» estudio de factibilidad (el documento del proyecto que decide con registros A y C), MIT (licencia libre), T1–T3 y Etapa 2, bundle JS y costura; «la idea» → «el documento de la idea».

**H7 · Molde · baja.** La primera caja del eje repite la pregunta del recuadro de apertura, y en el paso 1 la columna derecha queda vacía en su mitad baja, mientras el mapa-simple usa ese lugar para el contenido del artefacto. *Propuesta:* en la caja, sólo el artefacto («API de mapas: muestra · GIS: gestiona y analiza»), con la pregunta arriba.

**H8 · Remisiones · baja.** La carta pide etiquetas «sin explicarlas»; la mayoría trae una glosa (« : cuentas por vía», « : la usan»). Además «→ guía 3, T-N7.3.2» está dos veces (pasos 1 y 2). *Propuesta:* dejar la glosa sólo donde distingue dos remisiones a la misma unidad, y quitar la repetida del paso 2.

## Lo que revisé y está bien

- **Realimentación (D1):** coincido. Ni `ART` §5.8.2 ni el trazado describen un ciclo en N9. Dibujarlo sería inventar.
- **Ejemplos:** los que tienen «fuente: ART, T-…» citan la pregunta identificadora literal (L1354, L1355, L1359, L1365, L1368). El 0,02, km 12,3–18,7 = 6.400 m y el km 15 son coherentes y van ILUSTRATIVO.
- **Escenarios y lectores:** coinciden con `ART` §2.1 (L163-L168) y con la errata E1 (las guías 3 y 5 no usan E3).

## ¿Un novato entiende la guía entera recorriéndola de arriba abajo?

**Sí, en lo grueso:** el arco, los cinco pasos y la cadena progresiva → geometría → SRC → KMZ → PostGIS → QGIS → capa publicada → panel → teléfono se siguen sin ayuda. Lo que no entiende es **cómo se lo evalúa ni cómo se trabaja cada capítulo** (H1, H2), y se traba con los términos de H6. Con H1 a H6 aplicados, la respuesta es sí sin reservas.
