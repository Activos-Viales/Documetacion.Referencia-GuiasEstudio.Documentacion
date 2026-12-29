# Costura G3-a · revisión (fase 1328, 2026-12-09)

00-Como-Leer y U-N7.1 a U-N7.5, contra `Pendientes-Presidencia-G3.md` («Para la 1328»), los `*.aplicacion.md` y `Costura.G3-a.ejecutor.md`. Sin contenedores: herramientas de texto en el host, sobre copias.

**Veredicto: CONFORME.**

**Remisiones.** Todo `](#…)` de los seis capítulos tiene su ancla en la pieza o lleva `<!-- etapa 6 -->`, y todo T-N7.x.y citado existe. **Corrección (una línea):** U-N7.3 L32 decía «El Product Goal del caso, iniciar el módulo…», y eso choca con T-N7.2.3 después del H1. Ahora dice «el módulo de red vial e inventario de la etapa base, completo», con la misma redacción de U-N7.2 y del paso 3 de EJ-N7.6.

| Pendiente | Comprobación propia | Resultado |
| --- | --- | --- |
| U-N7.3 H2 (casillas 62 y 66) | Las casillas de la plantilla, contra las de T-N7.3.3 y T-N7.3.4 (L493, L624) | Igual excepción |
| U-N7.3 H3 y H4 | Rehíce la historia vaga con su `sed` y `verificar.sh`, sacado de `SALIDA.md` | Las 25 líneas registradas salen iguales |
| U-N7.2 H4 y H1, sha | `FPT:L90` está bajo «## 1. Introducción». `sha256` `9ba8b9d2…` y `wc` 20.016. Las 9 órdenes de `SALIDA.md` que no usan `fuentes/` | Iguales |
| U-N7.4 H3 y H4 | Rehíce el guion de EJ-N7.9 (caso 0.2.0, temario `ART-2.1`) | Igual salvo la hora |
| U-N7.5 H1, H3 y H4 | Las órdenes 1 a 4 y la de la falla C, sobre el archivo y sobre una copia con «Bloque 3» en la fila 20: las cuatro dan rc 0 y la nueva da rc 1. Los ítems 18, 24 y 25 contra `FPT:L879` | Igual; cubren la fila |
| U-N7.5 H10 | U-N7.1 L242: `7cbcc15` (`git log` del PNG) | Hecho; EJ-N7.6 a EJ-N7.9, con hash al commit |
| Copias en los capítulos | Cada línea de los bloques y tablas copiados de `RG/`, contra los archivos del ejemplo | Iguales. Única diferencia, que ya estaba: `<ruta>/Caso-De-Estudio.md` en `SALIDA.md` frente a `01-Marco-De-Referencia/…` en U-N7.3 (L404, etapa 6) |

**No hecho, con motivo (aceptado).** El paso 1 del `README.md` de EJ-N7.5 («secciones 1 a 3») no está en la lista, y U-N7.2 L84 lo presenta como variante. El §2.1 de ese `README.md` es correcto (`FPT:L133`, §2.1).

**Marcas de otra fase.** No quedan «pendiente de corrida», «A CONSTRUIR (11xx)» ni comentarios a la presidencia. Los tres SIN VERIFICAR tienen su motivo: macOS (U-N7.5 L170, U-N7.3 L442) y Windows (U-N7.3 L291). El mermaid de T-N7.3.1 va a la 1165 (decisión 3). U-N7.1 L284 conserva un comentario de etapa 6, «revisión del commit que agrega el PNG», que ya puede decir `7cbcc15`.

**`RG/` sin bitácora.** Busqué roles, fase, presidencia, hosts, FPT y ART en EJ-N7.5 a EJ-N7.9. **Corrección (una línea):** `SALIDA.md` de EJ-N7.7, l. 19, decía «el ejecutor del capítulo U-N7.3… queda para la revisión del capítulo». Ahora dice «quien construyó el ejemplo… queda para quien use el ejemplo», como en EJ-N7.9. Esa línea no la lee ninguna orden.

**Para el commit.** Cambiaron EJ-N7.6 a EJ-N7.9; EJ-N7.7, también aquí.

`docker ps --filter name=guias-`: no hay nada de G3-a.
