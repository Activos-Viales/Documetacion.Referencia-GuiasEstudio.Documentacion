Método: barrido, sin cómputo (carta 039 §3; despacho 1328), 6 capítulos y el frontmatter · 2026-12-09 21:2x

# Costura · barrido del complemento de Entorno

**Veredicto: CONFORME, con filas para la presidencia.** Las remisiones y el frontmatter están bien. Una sección pasa de 30.000. Siguen abiertas, con su motivo, ocho filas de U-N6.5 sobre ID-1. No edité nada.

## 1. Remisiones por id

Lo hice con un script que respeta los cercos ``` y ~~~. No queda ningún cerco abierto.
- Hay 27 anclas `<a id>` y ninguna está repetida: las 6 `## U-`, los 20 `### T-` y H-2.
- Hay 330 enlaces `](#…)` y ninguno está roto. Los 80 que salen de la pieza llevan `<!-- etapa 6 -->`:
  - los que van a la guía 1, a las guías 2, 4, 5, 6 y 7 y a Mapas apuntan a anclas que existen en esas piezas;
  - `mr-*` apunta a `01-Marco-De-Referencia/Marco-De-Referencia.md`;
  - `cde-historias` apunta a `Caso-De-Estudio.md`.
- En la prosa aparecen 86 ids distintos (`U-`, `T-`, `EJ-` y `H-`). Todo `U-`, `T-` y `H-` existe como encabezado en esta pieza o en otra.
- De los ejemplos, EJ-N6.3, .6, .10, .12 y .15 tienen carpeta en `RG/…/Entorno/`, y EJ-N6.11 es ID-1. Los demás son E (en el texto) o, en el caso de EJ-N6.9, de lectura. Están en `ART` §5.8.1 o en `Trazado.md` L101 y L129.
- No hay remisiones a la guía 8. ERR §4 pide la de T-N6.1.2 a U-N14.6 y la de U-N6.6 a T-N14.6.4, pero U-N14.6 todavía no está escrita, así que queda para la pasada propia de la guía 8 (carta 037, decisión 4).

## 2. Frontmatter

`00-Frontmatter.md` existe. Sus `traces` coinciden con lo escrito:
- U-N6.1 a U-N6.6;
- los 20 T;
- H-2;
- 16 EJ, que son los 16 que nombra el texto.

EJ-N6.2 no está porque salió en la 1143: `PV/` es privado (`U-N6.1.ejecucion.md` L11). `ART` §5.8.1 todavía lo nombra (ver §5). `related` y `prerequisites` (U-N5.4, E-CENT.1) están de acuerdo con el texto.

## 3. Alarma de largo (carta 026, L13)

Medí 21 secciones con caracteres, fuera de código, desde `##`/`###` hasta el siguiente. Las cifras coinciden con las notas (35.747; 27.782).
- **Más de 30.000:** T-N6.5.1, con 35.747. Va a la cohesión.
- **26.000 a 30.000:** T-N6.4.1, con 27.782. Subió desde 27.072 por la §7 de EJ-N6.10.
- **Las demás** van de 7.583 a 23.602. Por debajo de 11.000 hay seis: T-N6.1.3 10.834, T-N6.3.4 8.765, T-N6.2.4 7.963, T-N6.3.3 7.735 y T-N6.3.1 7.583, y además H-2 con 2.617, que es corta por diseño.

## 4. Lo que queda en el texto (presidencia)

- **U-N6.5 L23:** dice «(etapa I5) queda A CONSTRUIR», pero la etiqueta `id1-i5` existe desde las 21:15 (`1ccaf82`). No la corregí: va junto con el enlace de `id1-i3` a `id1-i5` que pone la presidencia al cerrar la 1157 y la 1158 (despacho).
- **U-N6.5 L1314**, «A CONSTRUIR» en H-2, es el hueco del manual técnico. Es legítimo.
- **Ocho filas de U-N6.5 sobre `RG/Integracion/ID-1`** (H1, H2, H4, H5b, H6, H7, H9 y H10) no se hicieron, porque son de INT y el despacho no las trae (`Costura.ENT-a.*`). Hay que decidir qué revisión transcribe U-N6.5: `95c5fdd` o `HEAD`.
- **La decisión sobre `ci.yml`** (H1 de U-N6.6, filtrar sólo en `push`) es de la presidencia. Si cambia, desmiente T-N6.6.2 parte 2, la pregunta de la parte 5 y U-N5.8 L244.
- **No quedan** «pendiente de corrida», `<rev>` ni comentarios a la presidencia. Hay 21 líneas con SIN VERIFICAR en el texto, todos con su motivo. Lo que pide una corrida está en `COH/Corridas-Pendientes.md`.

## 5. A la cohesión

- **Paráfrasis entre capítulos.** Lo busqué con tejas de 10 palabras sobre la prosa:
  - el bloque «Entorno de las salidas de este capítulo» se repite en U-N6.5 L28 y U-N6.6 L24 (26 tejas). Conviene una sola vez con remisión;
  - la definición de Compose está dos veces: U-N6.2 L597 y U-N6.5 L54;
  - lo demás son las líneas de encabezado (Estado, Dónde, Precondiciones), que tienen la misma forma a propósito.
- **Un solo cambio:**
  - U-N6.6 L209, «menos de un minuto», vale sólo para la corrida de §1. Con el host al 96 %, la repetición pasó el minuto (ENT-b). Hay que decir que depende de la carga o quitarlo;
  - «Estado: A CONSTRUIR, construido…» aparece en el L3 de 13 README de RG (Entorno, Mapas y EJ-N5.12). Se decide para todos juntos.
- **Erratas a la 2.1.3** (`Trazado.md` §9 y §10). ERR recoge sólo E-CENT.1. Faltan:
  - E-CENT.2: el «N6» de U-N2.6 (`ART:L717`) es U-N6.2;
  - E-CENT.3: el dueño de `PA:L228` es EJ-N2.12;
  - EJ-N6.2, que sigue en `ART` §5.8.1 y salió (`PV/` privado);
  - los ajustes 1 a 5 a `PL` de §10: `guia` en los complementos, `sdk_validado` con motor y Compose, el nombre de archivo sin `nn`, el ejemplo que sirve a dos secciones y la marca «opcional (condicionado…)»;
  - subdividir T-N6.5.1.
- **Propuestas de G4:**
  - U-N6.4 H10 y U-N6.5 H11 ya están aplicadas;
  - en U-N6.6, la pregunta 1 de T-N6.6.2 queda incompleta mientras no se decida H1 (`U-N6.6.revision.md` §G4);
  - `Trazado.md` §9 pide medir el umbral de G4 en los temas de comando.
