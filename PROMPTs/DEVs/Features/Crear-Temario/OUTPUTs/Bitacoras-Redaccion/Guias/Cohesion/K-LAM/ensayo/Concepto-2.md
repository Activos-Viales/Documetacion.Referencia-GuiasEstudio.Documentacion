# Concepto 2: la biblioteca en corte

2026-12-12 · `Laminas-Poster-Con-Metafora` 1.0 (§1, §3.1 a §3.4, §5.3) · ángulo 2, «la obra»

## 1. Metáfora y por qué

Lo lee un desarrollador o un agente. Para los dos, «biblioteca» es una palabra de su oficio (la del código) y un
edificio que conocen: catálogo, signatura, estantes, ventanilla (recurso 1). La ley del corte coincide con la de la
fuente. Las salas de arriba **se apoyan** en el cimiento y el cimiento se sostiene solo: «se adopta sin ningún
framework». Las ventanillas no guardan libros: «no es contenido». Un volumen se pide **por signatura** (`Alias §N`)
en el **catálogo** (el índice). Malentendido previsible: «cada piso es una carpeta». Lleva aviso (§8).

## 2. Composición

Póster A2 apaisado, de territorio; la carga y el aporte, como recorridos.

- **A, el edificio en corte** (60 % del ancho, la silueta mayor): subsuelo con el depósito sobre la losa, planta
  baja con el vestíbulo y las ventanillas a la calle, piso alto con las salas.
- **B, el volumen abierto** (arriba a la derecha): la viñeta de «cómo se carga una».
- **C, tu espacio** (abajo a la derecha): un edificio chico. Lo une a la base una calle de doble mano: la ida
  (adoptar) y la vuelta (aportar), que sube por el borde.
- **D, el fichero** (al pie): lo que no tiene cuerpo.

Jerarquía: 1) capas y título; 2) el volumen y su carga; 3) ida y vuelta; 4) fichas. Reservas: R1, estantes libres;
R2, una sala libre; R3, un quiosco en la vereda; un renglón de leyenda; bloque reubicable, la ficha de comandos.
Tamaños [sin medir]: los fija el compositor.

## 3. Correspondencias

| Tipo | Figura | Forma mínima |
| --- | --- | --- |
| Núcleo neutral | Subsuelo-depósito sobre la **losa** «forma común: cabecera · `Alias §N` · «Dependencias» · «Origen»» | banda rayada con nombre |
| Perfil | Sala del piso alto, apoyada en la losa | placa con nombre y cuenta |
| Adaptador | Ventanilla en la fachada, alimentada desde el depósito por un montacargas («generados desde el núcleo») | marco con el canal |
| `Knowledge-` | Volumen de lomo verde | lomo con alias |
| `Rule-` | Reglamento: lomo bordó con banda | ídem |
| `Rule-Set-`, `Tool-Prompt-` | Estante a trazos: un estuche de remisiones y una papeleta de parámetros | el rótulo |
| Índice | Catálogo con el sello «generado · no se edita a mano» | — |
| `Alias §N` | Signatura en cada lomo | — |
| «Dependencias» | Remisión «véase»: `obligatoria` en trazo lleno, `consulta` punteada | — |
| `Condicion-de-carga: —` | Faja «actúa fuera: sólo por alias» | — |
| Copia fiel | Facsímil en vitrina, con precinto de huella | vitrina con cuenta |
| `Expedientes/` | Archivo gris, «no se carga» | — |
| `tools/`, compuerta | Sala de máquinas; control del muelle | — |
| Previsto (MCP, vectorial) | Quiosco a trazos fuera del edificio | — |

Lo que no entraba. La cantidad de `Knowledge-` no está en el inventario: los lomos van sin cifra.
`Guides/Harness-Concepts.md` no está en la raíz: es una remisión dentro de una ficha. `SDD-B` no tiene sala: lleva
una placa con «en su destino» (recurso 17).

## 4. Ubicación del inventario

Todo va literal, salvo lo marcado.

| Elemento | Zona y figura |
| --- | --- |
| Qué es (los dos primeros párrafos del README) | título y bajada, recortado |
| Tres capas | A, pisos |
| `Knowledges/`, y `Rules/` con las seis por su descripción | A, depósito |
| `IA.SDD` (61 copias), `IA.Prompts` (11) | A, salas con vitrina |
| Skill `cargar-conocimiento`, plugin, `AGENTS.md` | A, dos ventanillas; el cartel del plugin, en la del skill |
| `.claude-plugin/`, `.githooks/`, `.github/workflows/` | A, máquinas y muelle |
| README, CONTRIBUTING, CHANGELOG | A, folletos del vestíbulo |
| Los once campos de la cabecera, en orden; `Consumidor`; `Condicion-de-carga` | B, portada |
| Cargar sin skill, con skill y en un subagente | recorrido de A a B (§5) |
| Adoptar en 7 pasos; `copiar.py`; `BASE-FIJADA.md` con «No viajaron» | ida: placas y un recibo con huella |
| Sumar, especializar, sustituir | C: volumen nuevo, tomo derivado, viejo en gris con flecha al nuevo |
| Aporte en 6 pasos; mantenedor; sin DCO | vuelta: placas hasta el muelle |
| Compuerta (11 verificaciones, 2 perfiles); revisión en 3 pasos; transición en 6 | D |
| API pública y versiones; límites de confianza; «Qué NO hace» | D, y el reglamento en cada entrada |
| «Uso interno, sin licencia» | placa de la fachada |
| La organización del repositorio y los nombres de secretos | ninguna: van a la lista privada, marcados «‹org›» |

## 5. Lenguaje gráfico

Color con significado y segundo canal: núcleo gris piedra y rayado; perfiles ocre con zócalo; adaptadores azul
con marco; `Knowledge-` verde; `Rule-` bordó con banda; lo que no existe, a trazos.

Recorridos: carga continua con punta, ida rayada, vuelta punteada; ningún texto cruza una línea. El mínimo de letra es 11 pt a 300 ppp, unos 46 px, calculado para el A2; en el PNG de pantalla está [sin
medir]. Las signaturas van en monoespaciada y horizontales, sin texto girado. Los íconos se arman con rectángulos y
trazados.

La carga son **dos caminos que llegan al mismo volumen**:

- **Con skill:** ventanilla → catálogo → portada → §0 → §N.
- **Sin skill:** `AGENTS.md` → catálogo → escalera al estante.
- **En un subagente:** la papeleta de pedido, literal: «Antes de empezar, cargá con el skill cargar-conocimiento el
  alias Cadena-De-Consecuencias, secciones §0 y §2.»

## 6. Preguntas que aparecen

Los carteles de zona llevan las preguntas del pedido, con la marca [del pedido]. El muelle lleva la única pregunta
literal de la fuente: «¿le pide al agente algo fuera de su tarea, o amplía herramientas o permisos?».

Para el jurado:

- ¿Los comandos del plugin van con «‹org›» o se omiten? Propongo «‹org›».
- ¿Se rotula «Todavía no hay etiquetas»? Propongo que sí.

## 7. Boceto

```text
+-----------------------------------------------------------+---------------------+
| IA.KNOWLEDGE.BASE · una biblioteca en corte               | B VOLUMEN ABIERTO   |
| PISO ALTO  [IA.SDD 61▣] [IA.Prompts 11▣] [R2]  SDD-B→dest. | lomo: Alias §N      |
| ======== se apoya ========================================| portada: 11 campos  |
| PLANTA BAJA [catálogo] folletos       ventanilla[skill]===| §0 ▸ §N · faja «—»  |
|  máquinas: tools/ compuerta · muelle◄··  ventanilla[AGENTS]+---------------------+
| SUBSUELO |K|K|K| |R|R|R|R|R|R| ┆RS┆ ┆TP┆ [R1]  Expedientes | C TU ESPACIO        |
| //// LOSA: forma común · cabecera · Alias §N · Dependencias | sumar·especializar  |
| vereda: [R3 quiosco MCP, a trazos]                        | ·sustituir          |
| calle ══ ida: copiar.py 1..7 ─ ─ ─► BASE-FIJADA.md        | ◄·· vuelta PR 1..6  |
+-----------------------------------------------------------+---------------------+
| D FICHERO: compuerta 11 · revisión 3 · transición 6 · API · límites · NO hace   |
+---------------------------------------------------------------------------------+
```

## 8. Riesgos de legibilidad

- **«Piso = carpeta».** El aviso cita la fuente: «Las carpetas son almacenamiento» (recurso 19).
- **«Plugin = base».** La ventanilla lleva el literal «El plugin no es la base».
- **La calle puede leerse como dos métodos.** Cada mano lleva su rótulo y su sentido opuesto.
- **Depósito atiborrado.** Lomos genéricos; el detalle, al fichero.
- **Verde y bordó en gris.** Los separa la banda; gris medido sobre el PNG.
- **Costo de la escena.** Sólo rectángulos, sin personas ni vehículos.

## 9. Cómo se extiende

Escala: volumen < tomo derivado < estante (clase) < sala (perfil) < piso (capa).

| Llega | Entra como |
| --- | --- |
| Una clase nueva | Un estante en R1. Si es `Rule-Set-` o `Tool-Prompt-`, su estante pasa a trazo lleno |
| Un perfil nuevo | Una sala en R2 |
| Un canal nuevo | Una ventanilla; un servidor va en el quiosco R3, porque «vive fuera de este repositorio» |
| Un transversal nuevo | Un sello en cada lomo o en cada entrada |
| Una pieza `Superado` | En gris, con una flecha a su reemplazo |

Lo aprobado no se mueve; el agregado trae su control y su signo en la leyenda.

## Recursos usados

| Recurso | Dónde |
| --- | --- |
| 1 El idioma del lector | biblioteca de código y biblioteca edificio |
| 2 Una figura por tipo | la tabla de §3 |
| 4 Ley física | las salas se apoyan; el montacargas lleva a las ventanillas |
| 5 Dos caminos | carga con skill y sin skill |
| 7 Recorrido trazado | carga, ida y vuelta |
| 9 La pregunta | carteles de zona y el muelle |
| 11 Ciclo por el borde | la vuelta del aporte |
| 12 El corte | el edificio |
| 13 Transversal | la signatura en cada lomo; el reglamento en cada entrada |
| 14 Señalización | límites como reglamento |
| 15 Gris | sustituir; `Superado` |
| 16 La obra | estantes RS/TP; quiosco |
| 17 Ausente | `SDD-B`; lomos sin cifra |
| 18 Viñeta | zona B |
| 19 Aviso | §8 |
| 20 Nombre real | rótulos de archivo |
| 21 Fichas abajo | zona D |
| 22 Procedencia | [del pedido], «‹org›», [sin medir] |
| 23 Segundo canal | rayado, banda, trazos, recorridos |
