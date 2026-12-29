# Concepto 1: el grafo de paquetes

Fecha: 2026-12-12 · Pieza: `Laminas-Poster-Con-Metafora` 1.0 (§1, §3.1 a §3.4, §5.3) · Ángulo 1, el mundo de quien lee

## 1. Metáfora y por qué

**Quién lee:** un desarrollador o un agente que adopta la base; conoce de memoria un gestor de paquetes (manifiesto, dependencias, cierre transitivo, lockfile, import de un submódulo, CI, PR upstream). **Rectora de territorio** (§3.1.2): un registro como red horizontal; carga y aporte, adentro, como recorridos.

**Prueba de estructura.** Pieza = paquete; cabecera = manifiesto; «Dependencias» = aristas; `Hereda-de` y `Sustituye` = *extends* y *replace*; `copiar.py` = instalador; `BASE-FIJADA.md` = lockfile. Cada relación se cita del README, pasos 2 y 4.

**Malentendido previsible:** un registro en línea que se actualiza solo. Aviso (19), *adaptado* de «Qué NO hace»: «No es un registro en línea: son archivos que se copian. Nada se actualiza solo».

## 2. Composición

Póster apaisado; formato y letra mínima, del jurado y el compositor, sin trasladar el caso.

| Zona | Lugar | Qué tiene |
| --- | --- | --- |
| Z0 Título | franja alta | «IA.Knowledge.Base. Base de conocimientos para agentes de código» (literal) + aviso |
| Z1 Perfiles | banda sobre Z2 | Tres *scopes* `@perfil` + reserva P |
| Z2 El registro (núcleo) | centro izquierda, la mayor | Grafo de ejemplo, fila de clases, reserva C |
| Z3 Distribución (adaptadores) | borde derecho de Z2 | Cajas `dist/` generadas + reserva A |
| Z4 Instalar | flecha Z2 → Z5 | Comando literal y halo de cierre |
| Z5 Tu espacio | derecha | Carpeta destino, lockfile y viñeta «importar una sección» |
| Z6 Vuelta upstream | borde inferior, de Z5 a Z2 | Seis mojones del PR y compuerta |
| Z7 Fichas | pie | Versiones, límites, compuerta, qué NO hace, raíz, licencia |

**Jerarquía:** 1.º el registro y sus aristas; 2.º la instalación hacia «tu espacio» y el lockfile; 3.º la vuelta por el borde; después, las fichas.

## 3. Tabla de correspondencias

Forma mínima de toda figura: su silueta con el nombre real; el detalle queda al README.

| Tipo de pieza | Figura (paquete) |
| --- | --- |
| `Knowledge-` (residual) | Caja rectangular, la mayor |
| `Rule-` (hoy seis) | Hexágono |
| `Rule-Set-` (sin carpeta) | Metapaquete: caja vacía que sólo apunta, a trazos |
| `Tool-Prompt-` (sin carpeta) | Caja con pestaña ▶ *bin*, a trazos |
| Cabecera de once campos | Manifiesto desplegado |
| `obligatoria` / `consulta` | Arista llena gruesa / a trazos fina |
| `Hereda-de` | Doble línea, punta hueca, `extends` |
| `Sustituye` | Línea ⇄ con `<alias>@<versión>` |
| `Condicion-de-carga: —` | ⚠ «actúa fuera» (efecto lateral); no entra al import |
| Perfil | *Scope* `@nombre` con `Copias/` y candado de huella |
| Adaptador | Caja `dist/` fuera del borde, flecha «generado» |
| Índice | Tabla con `Clase`, `Líneas`, `SHA-256` |
| `BASE-FIJADA.md` | Lockfile: hoja mono con hashes |
| Compuerta | Semáforo de CI con «11» |
| Expediente | Carpeta fechada junto al mantenedor, «no se carga» |

**Lo transversal (recurso 13):** la norma de forma no es nodo: cada caja lleva una insignia ◆ «forma» y el manifiesto la cita.

**Lo que no entraba:** el README no da aristas entre piezas nombradas: el grafo usa `<Alias A>`…`<Alias D>` rotulado «grafo de ejemplo, no el de la base» (17, 22). De las seis reglas, sólo tres tienen alias en el inventario (`Rule-Forma-De-Conocimiento`, `Rule-Perfiles-Y-Extension`, `Rule-Expediente`); las otras van sin rótulo, al jurado.

## 4. Ubicación del inventario

Todo literal salvo donde se marca *abreviado*.

| Elemento | Zona y cómo |
| --- | --- |
| Qué es; carga por alias y sección | Z0 título; Z2 caja grande |
| Tres capas | Z1 banda, Z2 registro, Z3 `dist/` |
| Forma común (cabecera, `Alias §N`, Dependencias, Origen) | Z2 manifiesto desplegado |
| Estructura de la raíz | Z7 árbol en mono |
| Cuatro clases con carpeta, dos sin; el prefijo da la clase | Z2 fila de clases |
| Citar por alias, archivo o ruta | Z5 viñeta |
| Adoptar, pasos 1 a 7; `copiar.py`, `--check`, «No viajaron» | Z4 mojones (*abreviado*), Z5 lockfile |
| Sumar · especializar · sustituir | Z6, como tres aristas |
| Cargar sin skill, con skill, en subagente | Z5 viñeta |
| Perfiles IA.SDD 61, IA.Prompts 11, SDD-B sólo nombre | Z1 *scopes* |
| Skill, plugin, `AGENTS.md`; MCP y vectorial previstos | Z3, previstos a trazos |
| Dos espacios de versión; aún sin etiquetas | Z7 ficha |
| Límites de confianza, regla de falla | Z5 barandas; Z7 ficha |
| Compuerta: 11 verificaciones, dos perfiles, pre-push, CI | Z6 semáforo; Z7 ficha |
| Revisión de un cambio; transición de estructura | Z6 último mojón; Z7 ficha (*abreviado*) |
| Qué NO hace; uso interno sin licencia; sin DCO | Z7 fichas |
| CONTRIBUTING §1 a §3: rama, modo, forma, pre-push, PR, expediente, mantenedor | Z6 seis mojones |

**Afuera, dicho:** la organización del repositorio y los nombres del secreto y de la variable privada van a la lista fuera del archivo; los comandos del plugin se reducen a «también como plugin».

## 5. Lenguaje gráfico

Fondo claro, tinta oscura. Aristas con patrón además de color (23): `obligatoria` llena; `consulta` gris a trazos; `extends` azul doble; `replace` ocre ⇄; «generado» verde punteado. Clases por forma, no por color. Halo de cierre: tinte claro, borde a trazos largos. Mono para comandos y alias (20). Texto ≥ 4,5:1, aristas ≥ 3:1 (pieza §9). Sólo rectángulos, polígonos y trazados.

## 6. Preguntas que aparecen

Carteles *del pedido*: «¿Qué es?» (Z0), «¿Cómo se arma?» (Z1-Z3), «¿Qué clases tiene?» (Z2), «¿Cómo se carga una?» (Z5), «¿Cómo se le aporta?» (Z6). Literal de la fuente, en Z6: «¿le pide al agente algo fuera de su tarea, o amplía herramientas o permisos?».

## 7. Boceto

```text
+------------------------------------------------------------------------------+
| IA.Knowledge.Base. Base de conocimientos para agentes de código   [AVISO]    |
+--------------------------------------------+---------------------------------+
| Z1 @IA.SDD(61)  @IA.Prompts(11)  @SDD-B [P]| Z5 TU ESPACIO  ¿Cómo se carga?  |
+--------------------------------------+-----+ Knowledges/ Rules/ AGENTS.md    |
| Z2 REGISTRO (núcleo)   ¿Qué clases?  | Z3  | Index ──> cabecera ─> §0 ─> §N  |
|  [A]==obl==>[ KNOWLEDGE GRANDE ]     |dist/|  sin skill ═╗                  |
|   :  consulta   manifiesto 11 ◆      |skill|  con skill ═╩═> import §N       |
|  {B}<-extends-[C]  [D]⇄replace@v     |AGENTS  BASE-FIJADA.md (lock)       |
|  [Knowledge][Rule⬡][Rule-Set┄][Tool▶┄]  [C]|  alias clase ver SHA commit   |
|  (grafo de ejemplo)       [reserva C]|[A]  |  «No viajaron»   --check        |
+--------- Z4 copiar.py ... --destino  ===halo cierre====>  ①②③④⑤⑥⑦ ---------+
| Z6 <== rama · modo · forma · pre-push · PR · expediente (mantenedor) [CI 11] |
+------------------------------------------------------------------------------+
| Z7 fichas: versiones | límites | compuerta | qué NO hace | raíz | licencia   |
+------------------------------------------------------------------------------+
```

## 8. Riesgos de legibilidad

- El grafo de ejemplo leído como real: rótulo fijo, nodos `<Alias>`.
- Cinco aristas en gris: patrón y rótulo cada una, leyenda junto al grafo.
- Z5 recargada: si no entra, el lockfile baja a ficha.
- Siete mojones chicos: número y verbo.
- Nombres de perfil quizá privados: decide el jurado con la lista.

## 9. Cómo se extiende

Gramática: arista < paquete < *scope* < registro; lo generado, fuera del borde. `Rule-Set-` o `Tool-Prompt-` al nacer pasan de trazos a lleno en su lugar. Una clase nueva, otro polígono en la reserva C; un perfil, *scope* en P; un canal (el MCP previsto), `dist/` en A; un uso nuevo de dependencia, arista punto-raya y renglón libre en la leyenda; una verificación más, la cifra recontada del semáforo. Las reservas son rectángulos nombrados; su tamaño lo mide el compositor (§3.3).

## Recursos creativos usados

- 1 idioma del lector: paquetes, lockfile, CI (todo)
- 2 una figura por tipo: §3
- 3 tamaño y peso: `Knowledge-`, residual, caja mayor (Z2)
- 4 ley física: cierre como halo; «generado» sale del borde (Z2-Z4)
- 5 dos caminos: fork o copia (Z4)
- 6 dos acometidas: con y sin skill al mismo import (Z5)
- 7 recorrido trazado: instalación y vuelta (Z4, Z6)
- 8 mobiliario: pasos como mojones (Z4, Z6)
- 9 pregunta como peldaño: carteles y pregunta fija (Z6)
- 11 ciclo por el borde: vuelta upstream (Z6)
- 13 signo transversal: insignia ◆ forma (Z2)
- 14 lo que no es pieza: límites como barandas (Z5)
- 16 la obra: `Rule-Set-`, `Tool-Prompt-`, MCP, sin etiquetas (Z2, Z3, Z7)
- 17 no trazar lo que no se sabe: grafo de ejemplo, reglas sin rótulo (Z2)
- 18 viñeta del pedido: «¿Cómo se carga una?» (Z5)
- 19 aviso honesto: «No es un registro en línea» (Z0)
- 20 nombre real: `copiar.py`, `BASE-FIJADA.md`, `Hereda-de` (todo)
- 21 fichas abajo: Z7
- 22 procedencia: *adaptada*, *del pedido*, «grafo de ejemplo»
- 23 segundo canal: patrón de arista, forma de clase
