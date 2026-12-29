# Concepto 3: la ida y vuelta

Fecha: 2026-12-12 · Pieza: `Laminas-Poster-Con-Metafora` 1.0 (§5.3).

## 1. Metáfora rectora: una línea de ida y vuelta

Quien lee carga archivos y empuja ramas: conoce la ida y vuelta. La fuente ya habla así: la sección de
`BASE-FIJADA.md` se llama «No viajaron» y el aporte es la «Vía de vuelta». Rectora: **una línea de tren en
circuito**. Se **baja** en diagonal de la base al tablero (el índice), a la **estación** (la pieza), a su placa (la
cabecera), a su vestíbulo (la §0) y al andén numerado (la sección); la **vuelta sube por el borde** en trazo fino
(rama, modo, pre-push, pull request, compuerta, mantenedor) y cierra en la base. Como el pedido es «de un vistazo»,
sumo un plano de la red (capas y clases) como zona de territorio: el ángulo fue punto de partida.

**Prueba de estructura.** Siete tipos: pieza (cuatro clases), capa (tres), paso de carga, paso de aporte,
recorrido, regla transversal, cosa prevista; cada uno con figura ferroviaria propia (§2). Las relaciones se citan:
el copiador genera el índice, «lo primero que un agente lee»; el skill lee «el índice, la cabecera, la §0 y las
secciones nombradas»; el aporte regenera el índice (CONTRIBUTING §3, paso 3), y por eso el circuito cierra.

**Malentendido previsible.** Que la bajada sea el orden de lectura del README. Aviso (recurso 19): «Esto es el
orden en que un agente carga una pieza, no el de este README».

## 2. Tabla de correspondencias

| Tipo | Figura | Forma mínima |
| --- | --- | --- |
| Pieza `Knowledge-` | Estación circular | Círculo con alias |
| Pieza `Rule-` | Estación cuadrada | Cuadrado con alias |
| `Rule-Set-` (sin carpeta) | Estación de combinación sin andén (sólo remite) | Anillo a trazos |
| `Tool-Prompt-` (sin carpeta) | Estación con máquina expendedora (parámetros → resultado) | Rombo a trazos |
| Núcleo neutral | Vía troncal, la más gruesa | Línea con rótulo |
| Perfil | Ramal que sale de la troncal sin tocarla | Ramal con nombre y cifra |
| Adaptador | Boca de acceso (escalera de entrada) | Semicírculo rotulado |
| Índice generado | Tablero de salidas | Panel con columnas |
| Cabecera | Placa de la estación, once renglones | Placa |
| §0 | Vestíbulo con el plano «Mapa de carga» | Rectángulo |
| Sección `§N` | Andén numerado | Número en óvalo |
| `Condicion-de-carga: —` | Andén cerrado: se entra si la tarea lo nombra | Barra cruzada |
| Paso de aporte | Señal semafórica en la vía de vuelta | Poste con disco |
| Compuerta | Barrera operada desde la rama base | Barrera |
| Copia con cierre | Boleto combinado; `BASE-FIJADA.md`, boleto sellado | Boleto |
| Regla transversal | Cartel en cada boca de acceso | Cartel |
| Previsto sin construir | Boca en obra, contorno a trazos | Trazos |

**Lo que no entraba:** los conocimientos (la fuente no da cuántos) van como una estación de ejemplo; las
dependencias entre piezas no se trazan (no hay aristas en la fuente): sólo la tabla §9 de esa estación.

## 3. Composición (póster apaisado; formato y mínimo los fija el jurado)

- **Z1, centro y diagonal (primero):** la bajada, gruesa, de arriba a la izquierda a abajo a la derecha. Silueta
  mayor: la estación de ejemplo en tres niveles (placa, vestíbulo, andenes).
- **Z2, borde derecho y superior (segundo):** la vuelta, fina, con seis señales y la barrera; sube y cierra en la base.
- **Z3, columna izquierda (tercero):** plano de la red: troncal, tres ramales, bocas, clases y su leyenda.
- **Z4, abajo a la derecha:** «Tu espacio»: los tres modos como tres desvíos antes de la vuelta.
- **Z5, franja inferior:** fichas (recurso 21).
- **Reserva:** «Reserva: ramales y bocas», al pie de Z3; renglón libre en la leyenda; Z5 reubicable; la mide el
  compositor.

## 4. Ubicación del inventario

| Elemento | Zona | Cómo | Texto |
| --- | --- | --- | --- |
| Qué es | Título | Bajada de una línea | literal |
| Tres capas | Z3 | Troncal, ramales, bocas | literal |
| Forma común (cabecera, `Alias §N`, «Dependencias», «Origen») | Z1 | Rótulos de la estación | literal |
| Carpetas de la raíz y su tabla | Z3 | Andenes; `tools/`, `.githooks/`, `.github/workflows/`, `Expedientes/`: depósito junto a la troncal | literal |
| Seis reglas | Z3 | Seis cuadrados; alias sólo los tres dados | resto «descripción, sin alias» |
| `Rule-Sets/`, `Tool-Prompts/` | Z3 | A trazos: «la carpeta nace con la primera pieza» | literal |
| Once campos; `Consumidor`, `Condicion-de-carga`, `—` | Z1 placa | Once renglones, dos resaltados | literal |
| Citar por alias, archivo, ruta | Z1 tablero | Tres boletos, el alias primero | literal |
| Adoptar, 7 pasos; `copiar.py` y banderas, `BASE-FIJADA.md`, «No viajaron» | Z1 | Boleto combinado; pasos en ficha | literal |
| Carga sin skill, en subagente, skill que propone | Z1 | Tres accesos a la bajada | literal |
| Perfiles `IA.SDD` (61), `IA.Prompts` (11), `SDD-B` | Z3 | Ramales; `SDD-B` sale del mapa | literal |
| Skill, plugin, `AGENTS.md`, `adaptadores.py` | Z3 | Bocas; comandos en ficha, organización `<org>` | marcado |
| MCP y búsqueda vectorial | Z3 | Bocas en obra | literal |
| `Guides/Harness-Concepts.md` | Z5 | Remisión | literal |
| Dos espacios de versión, SemVer | Z5 | Ficha «Reglamento y horario» | literal |
| Límites de confianza, regla de falla | Bocas, andén | Cartel en cada boca; vía interrumpida | literal |
| Compuerta: once verificaciones, dos perfiles | Z2, Z5 | Barrera; ficha | literal |
| Revisión (3); transición (6) | Z2 | Tres luces; desvío a trazos | literal |
| Uso interno, sin licencia; Qué NO hace | Z5 | Fichas | literal |
| CONTRIBUTING §1 | Z1 | En el boleto, sin duplicar | — |
| §2: tres modos, cinco pasos, copias fieles | Z4 | Tres desvíos con su cabecera | literal |
| §3: seis pasos, sin DCO, mantenedor | Z2 | Seis señales; «lo devuelve con el motivo», flecha | literal |

Nada queda afuera. Los nombres de secretos van a la lista fuera del archivo; en el póster, «el secreto de la lista privada» [marcado].

## 5. Lenguaje gráfico

Bajada: azul oscuro, gruesa y llena. Vuelta: rojo, fina, a trazos, con punta hacia arriba. Ramales: verde
punteado. Troncal: tinta. Clases por forma (círculo, cuadrado, anillo, rombo) además del color; previsto a trazos.
Gris medido sobre el PNG; grosor y patrón ya separan. Texto horizontal; comandos en monoespaciada; texto ≥ 4,5:1;
mínimo recalculado para el formato; íconos de trazados simples.

## 6. Preguntas que aparecen

- Única pregunta literal: «¿le pide al agente algo fuera de su tarea, o amplía herramientas o permisos?» (README,
  «Revisión de un cambio»), en la tercera luz de la barrera. No redacto otras: los andenes llevan frases literales.
- ¿Cuántos conocimientos? La fuente no lo da: una estación de ejemplo, sin cifra.
- ¿La organización del plugin es privada? La carta dice que sí: `<org>`.

## 7. Boceto

```text
+-[IA.Knowledge.Base: se carga por alias y seccion; se aporta por PR]---+
| [BASE] <- mantenedor <- [BARRERA] <- PR <- pre-push <- modo <- rama  ^|
| PLANO DE LA RED   copiar.py ==> [TABLERO Index-Knowledge.md]         ||
| ==O==[]==O==                       \\ bajada                        ||
|  \.. IA.SDD 61                     [PLACA 11 campos]                 ||
|  \.. IA.Prompts 11                     \\                           ||
|  \.. SDD-B ->                        [VESTIBULO §0]                 ||
| bocas: skill AGENTS.md (MCP)              \\                         ||
| (( )) Rule-Set  <> Tool-Prompt          [ANDEN §N] -> TU ESPACIO ----+|
| [RESERVA]            "orden de carga, no el del README"               |
+-[FICHAS: compuerta 11 | versiones | limites | que NO hace | comandos]-+
```

## 8. Riesgos de legibilidad

Texto sobre la diagonal (va horizontal); el índice leído como estación (es tablero); la vuelta fina perdida en gris
(punta y patrón); comandos que ahogan la escena (a fichas); un circuito que sugiera aporte automático (la flecha
«lo devuelve» lo desmiente).

## 9. Cómo se extiende

Escala: boca < ramal < troncal; estación a trazos < estación con andén; señal en la vuelta. Una clase nueva, otra
forma de estación del mismo mundo; cuando `Rule-Sets/` o `Tool-Prompts/` tengan pieza, su trazo pasa a lleno sin
moverse. Perfil nuevo: un ramal en la reserva. Canal nuevo: una boca (el MCP «vive fuera»: boca exterior). Paso de aporte:
una señal. Verificación: un renglón de ficha. Si no entra, bloqueo con opciones medidas.

## Recursos usados

- 1, idioma del lector: el viaje, «No viajaron», §1.
- 2, una figura por tipo: §2.
- 4, ley física: barrera operada desde la rama base, Z2.
- 7, recorrido con largo: bajada y vuelta, Z1 y Z2.
- 11, ciclo por el borde: la vuelta, Z2.
- 12, altura: del tablero al andén, Z1.
- 13, transversal: cartel de límites en cada boca, Z3.
- 16, obra: clases sin carpeta, bocas previstas, Z3.
- 17, ausente declarado: aristas y cantidades, §2 y §6.
- 19, aviso honesto: pie de Z1.
- 20, nombre real: §4.
- 21, fichas abajo: Z5.
- 22, procedencia: `<org>`, §4.
- 23, segundo canal: forma, grosor, patrón, §5.
