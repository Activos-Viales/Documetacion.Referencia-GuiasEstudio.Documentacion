# LG-06E · Concepto 1 · «La tabla y su plan de consulta»

Mar 2026-12-15 · `concepto-1`, a ciegas · inventario `Carta.md` §1 · propuesta.

## 1. Metáfora y por qué

Quien lee escribe filas con índices y lee con `WHERE`, orden y `TOP`. **Indexar es el `INSERT` que llena una tabla** (id, texto, nivel, vector); **preguntar es un plan de consulta**: filtro por permiso, dos búsquedas por índice, la mezcla por puesto, `TOP k`. El encuentro es **la tabla con sus dos índices**. Territorio con el proceso adentro.

- **Estructura.** Una figura del oficio por tipo (§3); cada relación se cita: permiso empujado a las dos ramas (L769-L771), evidencia antes de la mezcla (L843), el mismo modelo al escribir y al leer (L338).
- **Convención del oficio**, con fuente oficial: «Operators with no inputs, at the far right of the tree, are leaf nodes that typically read data from storage» y «In the graphical execution plan, arrows point from right to left, representing data flow» (learn.microsoft.com/sql/relational-databases/showplan-logical-and-physical-operators-reference, abierta el 2026-12-15). Hojas pegadas a la tabla, raíz en la punta, **espejado** a izquierda → derecha (apartamiento declarado); el grosor no dice filas.
- **Malentendido:** «hace falta una base» (Δ5). Aviso bajo la tabla: «La tabla es la forma de los datos, no una base: los vectores pueden vivir en memoria» (adaptada).

## 2. Composición (A2 apaisado, 7016 × 4961, margen 60)

| Zona | Rectángulo aprox. | Qué va |
| --- | --- | --- |
| A Título | alto 420 | título, U-N12.4, T-N12.4.3 a T-N12.4.5 |
| B Modelos | alto 760 | embeddings al centro, con dos brazos; chat a la derecha; regla y cita |
| C1 Indexar | izq., 1900 × 2100 | el `INSERT` en 3 operadores |
| C2 La tabla | centro, 2100 × 2100 | la tabla y sus dos índices; franja de 4 motores; 5 criterios |
| C3 Preguntar | der., 2900 × 2100 | el plan de 6 operadores y la salida |
| D Fichas | alto 1500 | R1-R7 · se mide · corre / SIN VERIFICAR · leyenda |

**30 s:** 1.º la tabla con flechas de los dos lados; 2.º el modelo cuyos brazos bajan a los dos caminos; 3.º dos ramas que se cierran en la mezcla. Frase: «dos modelos; escribir y preguntar llegan a la misma tabla con el mismo modelo; dos listas que se mezclan por puesto».

**Reserva (§3.3, sin medir):** `R-PLAN`, carril libre bajo las ramas de C3; `R-MOTOR`, 5.ª celda de la franja; un renglón de leyenda. Reubicable: la ficha «se mide».

## 3. Tabla de correspondencias

| Tipo | Figura (forma mínima) |
| --- | --- |
| Modelo (papel) | servicio externo: caja oscura con enchufe |
| Cita | cartel colgado del servicio, URL y fecha en Mono |
| Camino | trazo continuo azul (indexar) · trazo a rayas ocre (preguntar), con punta |
| Paso de un camino | operador del plan: rectángulo redondeado con ícono |
| Lugar de los vectores | motor: celda de la franja bajo la tabla |
| Encuentro | la tabla (4 columnas) con índice de texto e índice de vectores |
| Criterio de elección | casilla de lista de control junto a la franja |
| Nombre de .NET | rótulo Mono sobre la figura que nombra |
| Fórmula | panel de propiedades del operador de mezcla |
| Regla-garantía | escudo numerado R1-R7 en el punto donde rige; texto entero en D |
| Lo de después | consumidor del resultado, contorno fino |
| Medición (conducta) | regla graduada con borde punteado (ficha D) |
| Carril aparte | `SELECT` por clave: línea fina que no pasa por la tabla |
| Lo que corre / SIN VERIFICAR | sello lleno / sello rayado |
| Ejemplo ILUSTRATIVO | fila de muestra en cursiva con etiqueta ILUSTRATIVO |
| «Qué no es» | renglón tachado con «no es» |
| *Previstos:* lista · reordenador · motor · proveedor · a medio hacer | 3.ª rama en `R-PLAN` · operador antes de `TOP` · celda en `R-MOTOR` · otro enchufe · operador a trazos con franjas |

Gramática: celda < operador < tabla; transversal nuevo = escudo; recorrido nuevo = trazo con patrón.

## 4. Ubicación del inventario

| Sección | Zona | Cómo |
| --- | --- | --- |
| 6.1.1-6.1.2 | B | «redacta» (der.) · «da los vectores» (centro), `qwen3-embedding:0.6b` |
| 6.1.3 | B | cita literal, URL, 2026-12-14 (Δ3); «nombra» Voyage AI, SIN VERIFICAR |
| 6.1.4 | B | «un modelo por función»; no es: pedirle los vectores al modelo de chat |
| 6.2 Indexar (4) | C1→C2 | los 4 pasos literales; el 4.º es la tabla |
| 6.2 Preguntar (6) | C3 | los 6 literales; permiso y evidencia en cada rama |
| Δ8 | B→C3 | brazo derecho del modelo en «lista por coseno» |
| 6.3 (4) | C2 franja | «memoria, a mano» · `InMemory` «sólo para prototipos» · «la base que la aplicación ya tiene, con su conector» · «un motor dedicado» (Δ4); costo SIN VERIFICAR |
| 6.4 (5) | C2 | los cinco, en orden; tilde en Origen con su literal (L701) |
| 6.5 (14) | sobre su figura | 1, 13 modelo · 2 marco · 3 caja externa · 4 tabla · 5-7 cabeceras (Δ1) · 8 rama coseno · 9 corchete a trazos sobre ramas y mezcla (Δ2) · 10, 11, 14 franja · 12 marco del plan |
| 6.6 | C3 | propiedades de la mezcla: la fórmula literal, «la constante de RRF» (Δ6), «No es promediar puntajes.», A y B ILUSTRATIVO (L745) |
| 6.7 (7) | escudos + D | R1 modelo · R2, R3 tabla · R4 permiso · R5 evidencia · R6 rama de términos · R7 consumidor |
| 6.8.1 | C3→B | contexto «`[Fuente: <id>]`» → modelo de chat; rótulo «el ejemplo sólo recupera» |
| 6.8.2 | D | los dos nombres y las líneas base, sin cifras |
| 6.8.3 | C3 arriba | `SELECT` aparte: «El dato exacto se consulta» |
| 6.8.4 y Δ7 | D | corre / SIN VERIFICAR, con los cinco de Δ7 |
| 6.9 (2) | C3 | filas de muestra: FL-3 en la rama de términos; «grietas a lo largo» en la de coseno |

**Preguntas** (literales, como comentario `--` en cursiva sobre su zona): L334 (C1), L530 (B), L538 y L546 (C2), L733, L739, L749, L755 y L767 (C3). **Fuera:** Δ9, Δ10 y la versión del paquete; los nombres «fuera del inventario» salvo `BuscadorEnMemoria`, que lo decide el jurado.

## 5. Los dos caminos

Indexar entra por la izquierda (azul continuo); preguntar, por la derecha (ocre a rayas). **Un** modelo de embeddings, arriba, con dos brazos: a «vector de cada fragmento» y a «lista por coseno». Los dos glifos de vector (ocho celdas) se tocan en la columna `vector`, en el punto «coseno», rotulado «se indexa y se consulta con el mismo modelo» (L338). La rama de términos, del mismo tamaño, toca `texto`.

## 6. Lenguaje gráfico

Fondo `#FFFFFF`, tinta `#1F2328`; indexar `#1D3F6E` continuo, preguntar `#C46A1C` a rayas (gris a medir; canal 2: patrón); tabla `#EDEBE6` con borde `#3A3A3A`; servicios `#2D6A4F` con texto blanco (contraste a medir). DejaVu Sans, Condensed y Mono. **Mínimo:** 11 pt × 300 / 72 = 45,8 → 46 px; niveles T0 200 · T1 120 · T2 84 · T3 64 · T4 54 · T5 46. En el PNG de 2400, 46 × 0,342 ≈ 16 px: con zoom. Íconos (embudo, grilla, escudo, enchufe, regla, sello) de 4 a 12 trazados.

## 7. Boceto

```text
+----------------------------------------------------------------------------------+
| Embeddings y búsqueda vectorial en .NET              U-N12.4 · T-N12.4.3-5       |
|        [cita Anthropic]  [MODELO DE EMBEDDINGS]  «un modelo por función» [CHAT]  |
|                          /  «da los vectores»  \                         ^       |
| fuente→fragmentos→ vector  ==INSERT==> +-TABLA-------+ <-[permiso]-- PREGUNTA    |
|  (azul continuo)              id|texto|nivel|vector | ==términos=>[evid]\        |
|                               [idx texto] [idx vec]*<==coseno===>[evid]-MEZCLA   |
|                               | memoria | InMemory | base | motor | R-MOTOR |TOP k|
|                               [x]Origen [ ]Tamaño ...   R-PLAN ........ → contexto|
+--------FICHAS: R1-R7 | se mide | corre / SIN VERIFICAR | leyenda --------------+
```

## 8. Riesgos de legibilidad

- La horquilla de C3 (ida y vuelta): pedido fino arriba, datos gruesos al medio.
- `[VectorStoreVector(...)]`, recortado y marcado.
- Azul y ocre en gris: con patrón.
- El plan espejado confunde a quien lee planes gráficos: va en la leyenda.

## 9. LG-06 2.3 y proyección

**LG-06 2.3:** sin cambios a `Diseno.md` §5; si el jurado pide la remisión, una píldora «→ LG-06E» como las vigentes.

**Proyección** (cuerpo ≥ 40 px, figuras del póster): 1 dos modelos y la cita · 2 el `INSERT` · 3 la tabla, 4 motores, 5 criterios · 4 el plan y el encuentro de los vectores · 5 la mezcla, A y B ILUSTRATIVO · 6 garantías frente a lo que se mide.

## 10. Recursos usados (§1.2)

- 1 idioma del lector: tabla, índices, plan (§1)
- 2 una figura por tipo: §3
- 4 ley física: permiso empujado a las ramas (C3)
- 5 dos caminos: §5
- 6 dos acometidas: 4 motores, una tabla (C2)
- 9 pregunta como peldaño: comentarios `--`
- 13 transversal con signo: escudos R1-R7
- 14 lo que no es pieza: marco del puerto (C3)
- 17 lo no sabido: SIN VERIFICAR (D)
- 19 aviso honesto: bajo la tabla
- 20 nombre real: 6.5 sobre su figura
- 21 fichas abajo: zona D
- 22 procedencia: adaptada, ILUSTRATIVO
- 23 segundo canal: patrón de trazo
- 24 «Estoy acá»: la pregunta (C3)
- 25 hilo del ejemplo: filas de muestra (C3)
