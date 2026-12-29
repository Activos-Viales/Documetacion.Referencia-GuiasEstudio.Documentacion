Método: aplicador del marco (D1; carta 037 §2) · 2026-12-10 · Copia previa: `Notas/antes-cierre/` · Diff: `Notas/diffs/cierre-aplicador-marco.diff`

# Cierre: aplicación de D1 en el marco

## Lo aplicado (`Marco-De-Referencia.md`, 0.3.0 → 0.3.1)
- **Línea C.** L190 y L192 con el texto de `ART` 2.1.3 §3.2 (L247 y la tabla de L249): Spec Kit 1.4.9 desde una funcionalidad, SK-0 a SK-9, y Spec Kit como herramienta abierta de GitHub, que no es una norma. B y C quedan como contraste, sin descenso común. L246: la porción vertical pasa a ser de la guía 3 (`ART` L1005 y L1025), y la guía 5 no la usa (`TR5` §10, MR-1).
- **Comprobación.** Ya no choca con la guía 3 (00-Como-Leer:L58, U-N7.2:L70, U-N7.3:L77: «parte de una funcionalidad») ni con la guía 5 (U-N8.0:L17; U-N8.1:L64 y L245). Los pasos SK-0 a SK-9 son los de U-N8.0. En U-N8.* no aparecen «porción» como concepto, «historia del Sprint» ni «mismo descenso».
- **L61:** «salvo EJ-N11.10 a 12».
- **Anclas (R2):** 109 `<!-- etapa 6: … -->` fuera del bloque mermaid. La columna «Fuente» del glosario pasa a comentario dentro de «Qué no es», para que no quede vacía en `RG/`.
- **L20 y L59** sin fases. **L287:** «(quien hizo el pedido)». **Historial:** versión y rol, sin fases ni cartas, más la fila 0.3.1.
- **Prueba:** sobre el texto sin comentarios (`comun.sin_comentarios`), los patrones de `V1_bitacora.py` dan 0 de 109, y no hay comentarios con `--`. Caracteres visibles: −5,5 %.

## No aplica / sin cambios
- `Caso-De-Estudio.md`: el relevamiento no lo nombra y V1 no da nada en él.
- SIN VERIFICAR: `Cierre.vis.md` §«No abiertas» dice «Ninguna».
- Corridas: no hay ninguna nueva. El armado y V1 a V9 ya están en el orden 3 de las decisiones.

## Para la presidencia (descubre; propuesta, fuera de D1)
1. §10, la tabla de siglas (L275-L283) y L285, explica siglas que el lector ya no ve, y L279 y L285 hablan de la construcción («trazado», «§10 pidió»). Propuesta: pasarlas a un comentario y que L20 diga «Marcas en…».
2. L287 dice que una guía lleva su ancla `PA`/`PC`/`PM` «si le sirve al lector», y R2 las oculta: choque de criterio.
3. L93 (C1: «el resultado no cambia») contra U-N8.0:L17 («si llegan al mismo resultado es lo que compara EJ-N8.10»). L177: «Cada historia baja por el ciclo SDD».
4. L205: la guía 5 sigue como «Desarrollo con SDD» y no como «SDD (Spec Kit)». L217-L218: RL-1 y RL-2 sin la guía 8 (como D17).

## Incidente
Un ensayo del script escribió sobre la copia previa. La restauré desde el original sin tocar (`cmp`: iguales) antes de aplicar.
