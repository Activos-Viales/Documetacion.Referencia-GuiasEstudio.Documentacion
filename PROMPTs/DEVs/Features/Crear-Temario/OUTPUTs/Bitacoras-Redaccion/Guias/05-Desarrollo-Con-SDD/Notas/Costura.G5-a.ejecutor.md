Método: ejecutor de corridas, grupo G5-a (carta 039 §2.1; despacho 1328) · 2026-12-09T20:3x-03:00

# Costura G5-a (U-N8.0 a U-N8.3) · ejecutor

Sin contenedores: todo es git, curl y grep en el host. `docker ps --filter name=guias-`: sólo de otros grupos.

| Pendiente | Estado |
| --- | --- |
| U-N8.0 · mapa §1-§4 y §7 + corrida | Hecho. §1 carpeta real `001-alta-tramo`, estados ILUSTRATIVOS; §2 Kiro «Review» y Quick Spec; §3 sintaxis por agente (`cli.md` 21-31) y clarify «por vuelta»; §4 = tabla de T-N8.0.3 (+ «Converged»); resp. 5: «Converged» no termina. Guion con 8 citas nuevas: **46/46** (20:30), prueba de falla 44/2 |
| U-N8.0 · clave §7 resp. 5 (H2) | Hecho (arriba) |
| U-N8.0 · capítulo | **Contradicho:** «Use the form…» está en `cli.md:31`, no en 21-28: corregí L451 y Fuentes a «21 a 31». «38 de 38» → «46 de 46». L631, ILUSTRATIVO como en el mapa |
| U-N8.1 · SALIDA de EJ-N8.4 (d. 4) | Hecho: `RG/Ejemplos/05-SDD/EJ-N8.4-Documentacion-Desde-El-Codigo/` (README + SALIDA). Repo público (`ls-remote` sin credenciales); clon nuevo, `ls-tree 4510b22`: los 10 del capítulo (`diff` vacío), 0 spec; 5 citas del capítulo, con `git grep`. Comentario quitado; «Dónde» remite a la SALIDA. No «Ext pendiente» |
| U-N8.1 · `ej-n8-12.sh` aparte (H12) | Hecho: `RG/03-Metodos-Y-Marcos/ej-n8-12.sh`, sacado de la SALIDA. Corrido: sobre `b71537c`, igual a lo registrado; sobre `a9d26fc`, cambia sólo la línea de la revisión. Capítulo y SALIDA lo nombran. **No hecho:** revisión de `RG/` en el «Dónde» (sale del commit de cierre) |
| U-N8.1 · render del mermaid | SIN VERIFICAR hasta la 1165 (despacho) |
| U-N8.2 · órdenes de commit (H4) | Hecho: EJ-N8.7 `SALIDA.md` §3 (mensajes ILUSTRATIVOS: el repo de trabajo se borró y no quedó registro). Árboles de EJ-N8.6 y EJ-N8.7 en un repo nuevo: el mismo `diff --stat`. El capítulo remite a §3 |
| U-N8.2 · SK-4 a SK-6 sobre el pedido suelto (H7) | **SIN VERIFICAR: pide modelo** (carta 039). El texto ya dice lo que falta. `TR5` §9.1.2 sin cambio. A `Corridas-Pendientes.md` |
| U-N8.2 · clarify sin la instrucción de supuestos (opcional) | SIN VERIFICAR, mismo motivo |
| U-N8.3 · 24 criterios (EJ-N8.8 §4) | Hecho: orden y salida con fecha. `tasks.md` 24 ids y 80 tareas; `spec.md`, 24 criterios. Confirma el texto |
| U-N8.3 · «20 llamadas» (EJ-N8.9 §2) | **Contradicho y corregido:** el registro del envoltorio da 19 llamadas en la sesión (16:22:18-16:44:38): 4 build, 7 test, 3 migración, 5 consulta o restauración. Salen de 17 órdenes y hubo 6 negadas (L29, 32, 135, 137, 355, 357). El capítulo (4 build) ya coincide |
| Decisión 1 (400/422) | Hecho: U-N8.2, parte 4, tras los tres pendientes: la regla, con remisión a U-N5.3 y a cómo los resolvió EJ-N8.8 §1 (superficie 400, formato 422, forma primero). Antes el capítulo no la decía |
| Cadena · root en el contenedor de Spec Kit | Hecho: EJ-N8.5 `SALIDA.md` §1 (apt-get git, root, `chown`). La SALIDA no lo decía; el método no cambia |
| U-N8.4 · `EJ-N8.8/SALIDA.md:417` | No lo toqué: ya lo había cambiado G5-b. Sus cambios en EJ-N8.8 y EJ-N8.9 §11 siguen ahí |
| Cadena · README de EJ-N8.17 | De G5-b |

**Para el revisor:** U-N8.3 L584 sigue con «converge, la matriz y el cambio de E2, A CONSTRUIR»: está construido (es una marca de otra fase). Las copias antes de editar están en `scratchpad/1328-g5a/`.
