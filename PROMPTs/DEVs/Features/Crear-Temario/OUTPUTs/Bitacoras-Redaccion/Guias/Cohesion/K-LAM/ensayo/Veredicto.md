# Veredicto: póster de la base de conocimientos

Fecha: 2026-12-12 · Pieza: `Laminas-Poster-Con-Metafora` 1.0 (§2.4, §2.5, §3.3, §5.4) · Jurado

Criterios: los ocho de §2.4, fijados en el Despacho; el 4 mide la forma propia del contenido (índice → cabecera →
§0 → §N; adoptar en 7 pasos; aportar en 6). Cada celda se cotejó con el inventario.

## 1. Puntajes

| Criterio | C1 grafo de paquetes | C2 biblioteca en corte | C3 ida y vuelta |
| --- | --- | --- | --- |
| 1 Cobertura | 4 · modos mal ubicados | 4 · faltan formas de cita | 5 · nada sin ubicar |
| 2 30 segundos | 3 · grafo sin referentes | 4 · pisos = capas | 3 · capas en tercero |
| 3 Legible | 3 · cinco aristas, Z5 | 4 · depósito denso | 4 · formas bien separadas |
| 4 Forma propia | 4 · pasos, modos corridos | 4 · carga en viñeta | 5 · es su forma |
| 5 Valor artístico | 4 · idioma exacto, diagrama | 5 · doble sentido, ley | 3 · idioma prestado, no oficio |
| 6 SVG por código | 5 · polígonos y aristas | 4 · lomos y escalera | 5 · primitivas simples |
| 7 Nada privado | 5 · organización y secreto | 5 · ‹org› y secretos | 5 · `<org>` y secreto |
| 8 Extensibilidad | 5 · tres reservas, gramática | 5 · R1 R2 R3, escala | 4 · sin reserva de clase |
| **Total** | **33** | **35** | **34** |

Razones que pesan:

- **C1, criterio 1 y 4.** Ubica sumar, especializar y sustituir sólo en la vuelta (Z6), cuando CONTRIBUTING §2 los
  da para «Enriquecer la base en tu espacio»; la vuelta los usa como paso 2, no como su lugar.
- **C1, criterio 2.** El grafo de `<Alias A>`…`<Alias D>` está declarado (recurso 17), pero en 30 segundos es un
  esquema sin referentes, y las capas quedan repartidas.
- **C3, criterio 5.** La metáfora sale de dos palabras de la fuente («No viajaron», «Vía de vuelta»), no del oficio
  de quien lee (recurso 1).
- **C3, criterio 2.** Lo primero que se lee es la bajada; las capas, segundas en el pedido, quedan terceras.
- **C2, criterio 5.** «Biblioteca» es palabra del oficio y edificio conocido, y su ley es la de la fuente: el cimiento
  se sostiene solo («se adopta sin ningún framework»); las ventanillas no guardan libros («No es contenido»).

## 2. Elección

**C2, la biblioteca en corte**, por los criterios que no se injertan: 5 + 2 + 8 = 14, contra 12 de C1 y 10 de C3.

## 3. Injertos

| Pieza | De | Criterio | Como |
| --- | --- | --- | --- |
| Las tres formas de citar (alias primero, archivo, ruta) como tres papeletas en la viñeta B; los cinco pasos de CONTRIBUTING §2 en la zona C | C3 | 1 | zona (B, C) |
| La bajada numerada en B: catálogo ① → portada ② → §0 ③ → §N ④, con el aviso *adaptado*: «Este es el orden en que un agente carga una pieza, no el de este README» | C3 | 4 | zona (B) y regla |
| La caseta del muelle con la llave colgada de la rama base: «quien aporta no controla el control» (literal) | C3 | 4 | regla (ley física) |
| Las clases se distinguen por la silueta del lomo, además del color, en forma mínima de primitivas | C3 | 3 y 6 | regla |
| El recibo `BASE-FIJADA.md` con sus columnas literales (alias, clase, versión, SHA-256, commit, `pedida`/`obligatoria`/`consulta`) y la sección «No viajaron»; el atado de la ida como cierre transitivo | C1 | 4 | regla (en C y en la calle) |

## 4. Decisiones abiertas

- **Comandos del plugin:** se omiten; la ventanilla del skill lleva «también como plugin de Claude Code
  (`ia-knowledge-base`)» y «El plugin no es la base» (literales). Un comando con un marcador no se puede correr, y
  el README es la lectura siguiente.
- **«Todavía no hay etiquetas»:** va literal en la ficha de versiones.
- **Nombres de perfil** (`IA.SDD`, `IA.Prompts`, `SDD-B`): literales; el README los da como API pública
  («los nombres del registro de perfiles»). Si la lista privada los marca, se reemplazan por «perfil A/B» marcado.

## 5. Rechazos

- **Salas de perfiles en un piso alto sobre la planta de las ventanillas** (C2): la posición afirma que los
  perfiles se apoyan en los adaptadores, y la fuente sólo dice que los dos van sobre el núcleo («sobre el núcleo»,
  «generados desde el núcleo»). Van lado a lado, los dos sobre la losa.
- **Mínimo de 11 pt / 46 px «calculado para el A2»** (C2): coincide con el caso y no mira el PNG de pantalla. Se
  recalcula en §6.
- **Sumar, especializar y sustituir en la vuelta** (C1): contradice CONTRIBUTING §2.
- **Circuito que cierra solo en la base** (C3): sugiere un aporte automático; la vuelta termina en el muelle y el
  mantenedor «lo fusiona o lo devuelve con el motivo por escrito».
- **Grafo de ejemplo** (C1): no se injerta; «Dependencias» se muestra como forma (la tabla en la portada de B y el
  patrón en el atado), nunca como remisión entre volúmenes con alias real.

Injertos contra el inventario: los cinco se citan del README o de CONTRIBUTING §2; ninguno asigna un lugar que la
fuente no da.

## 6. Especificación para el compositor

Hipótesis de medidas (§2.6): ±10 % en los rectángulos; nunca bajo el mínimo ni en otro orden de zonas;
apartamientos al `LEEME`.

**Lienzo.** Póster A2 apaisado, 7016 × 4961 px a 300 ppp, margen 60, fondo `#FAF7F0`; PNG de impresión de 7016 y de
pantalla de 2400 px de ancho. Comprobar antes que render y recorte aceptan el tamaño.

**Escala.** DejaVu Sans, Sans Condensed (detalle denso) y Sans Mono (archivos, alias, comandos). T0 200 · T1 120 ·
T2 90 · T3 70 · T4 58 · **T5 48 px, mínimo absoluto**. Base del cálculo: quien lee lo mira sobre todo en pantalla;
48 px en el lienzo dan 16,4 px en el PNG de 2400 (11,5 pt en papel). Los 16 px son criterio del jurado, sin fuente
externa: el compositor los valida con la prueba de 30 segundos sobre el PNG de pantalla. Anchos de glifo: sin
medir; los mide el compositor.

**Paleta** (contraste calculado sobre los hexadecimales con la fórmula de W3C; el gris se vuelve a medir sobre el PNG):

| Significado | Color | Segundo canal | Contraste / gris |
| --- | --- | --- | --- |
| Tinta / secundario | `#1F2328` / `#3B4150` | — | 14,77 / 9,54 sobre fondo |
| Núcleo y losa | relleno `#E4E1DA`, borde `#8A8478` | rayado diagonal | borde 3,47 |
| Perfil (sala) | `#F3E2C0`, borde `#9A6A12` | zócalo grueso | tinta 12,38 |
| Adaptador (ventanilla) | `#DCE8F5`, borde `#1D3F6E` | marco doble | tinta 12,72 |
| `Knowledge-` | `#2D6A4F`, texto blanco | lomo liso, el más ancho | 6,39; gris 85 |
| `Rule-` | `#7B2335`, texto blanco | lomo con dos bandas | 9,84; gris 63 |
| `Rule-Set-` / `Tool-Prompt-` | sin relleno, `#3B4150` | estuche a trazos / papeleta con pestaña a trazos | — |
| Carga | `#1D3F6E` lleno, con punta | trazo 10 px | 9,87 |
| Ida | `#B03A2E` rayado | carril superior, punta → | 5,62; gris 92 |
| Vuelta | `#6A3D9A` punteado | carril inferior, punta ← | 7,15; gris 85 |
| Archivo `Expedientes/` | `#8A8478` | rótulo «no es contenido que se cargue» | — |

Los rellenos (gris 225, 227, 230) se separan por rayado, zócalo, marco y rótulo; ida y vuelta (92 y 85), por
carril, patrón y sentido.

**Zonas** (x, y, ancho, alto):

| Zona | Rect. | Contenido y jerarquía |
| --- | --- | --- |
| Z0 Título | 60, 60, 6896, 360 | `IA.Knowledge.Base` (T0) y la bajada literal de la primera oración del README (T2) · 1.º |
| A Edificio | 60, 460, 4140, 2980 | Ala de salas (izq.) y vestíbulo con fachada (der.), los dos sobre la losa; losa rayada; subsuelo · 1.º |
| B Volumen abierto | 4300, 460, 2656, 1560 | Portada de once renglones; bajada ①–④; tres papeletas; tres accesos · 2.º |
| C Tu espacio | 4300, 2080, 2656, 1360 | Edificio chico; tres modos; recibo; cinco pasos · 3.º |
| Calle | 60, 3480, 6896, 300 | Ida (7 placas, atado) y vuelta (6 placas, caseta del muelle) · 3.º |
| D Fichero | 60, 3840, 6896, 1060 | Compuerta, revisión, transición, versiones, límites, «Qué NO hace», licencia, comandos · 4.º |

**Reserva:** R1, estante libre al extremo derecho del subsuelo; R2, sala libre en el ala de perfiles; R3, quiosco a
trazos en la vereda junto a la fachada (MCP y búsqueda vectorial: «vive fuera de este repositorio»); un renglón libre
en la leyenda; bloque reubicable: la ficha de comandos. Tamaños: los mide el compositor (§3.3).

**Elementos** (literal salvo marca): carteles de zona con las preguntas del pedido, marcados *del pedido*; las tres
capas con sus definiciones del README; los seis reglamentos por su descripción, alias sólo en
`Rule-Forma-De-Conocimiento`, `Rule-Perfiles-Y-Extension` y `Rule-Expediente`; `IA.SDD` con 61 facsímiles e
`IA.Prompts` con 11, en vitrina con precinto de huella; `SDD-B`, placa «En su destino: la base sólo registra el
nombre»; dos ventanillas (skill `cargar-conocimiento` y `AGENTS.md`); sello del catálogo «generado, no se edita a
mano» con `Knowledges/Index-Knowledge.md`; faja `Condicion-de-carga: —` «actúa fuera»; la papeleta del subagente
literal («Antes de empezar, cargá con el skill cargar-conocimiento el alias Cadena-De-Consecuencias, secciones §0 y
§2.»); la pregunta fija literal en la caseta; aviso «Las carpetas son almacenamiento» (literal) junto al corte. El
compositor arma la tabla completa antes de fijar altos.

**Conexiones:** montacargas subsuelo → ventanillas («generados desde el núcleo»); carga desde cada ventanilla al
catálogo y a B; ida desde la fachada a C; vuelta desde C a la caseta del muelle. Ningún texto cruza una línea;
ninguna línea une dos volúmenes con alias real.

**Leyenda y rótulo:** clases, recorridos y a trazos («sin carpeta todavía», «previsto»); fecha, versión, «uso
interno, sin licencia».

**Controles del verificador**, además de los de la carta: cuentas repetidas en la fuente (11 campos, 3 capas,
7 pasos, 6 pasos, 3 modos, 5 pasos de §2, 11 verificaciones, 2 perfiles de compuerta, 3 de revisión, 6 de
transición, 6 reglas, 4 + 2 clases, 61 y 11 copias); salas y ventanillas con su base sobre la losa y sin solaparse
entre sí; R1, R2 y R3 presentes y vacías; ninguna cifra sobre los lomos `Knowledge-`; la pregunta fija idéntica a la
fuente; ningún conector entre volúmenes; lista privada fuera del archivo, roja con la lista vacía; T5 y contraste
de cada texto.
