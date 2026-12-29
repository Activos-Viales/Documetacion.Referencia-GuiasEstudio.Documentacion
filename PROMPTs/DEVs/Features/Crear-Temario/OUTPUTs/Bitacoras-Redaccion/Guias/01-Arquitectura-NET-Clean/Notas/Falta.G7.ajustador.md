# Falta: ajustador del grupo G7 (fase 1236; U-N4.1, U-N4.9)

Script: `Notas/diffs/G7.1236.ajuste.py` (reemplazos literales con cuenta esperada; se detiene si cambia un bloque de código). Diffs: `Notas/diffs/U-N4.1.1236.diff` y `U-N4.9.1236.diff`.

## Caracteres (`wc -m`)

| Capítulo | Antes | Después | Diferencia |
| --- | --- | --- | --- |
| U-N4.1 | 60.726 | 61.838 | +1.112 |
| U-N4.9 | 118.368 | 120.257 | +1.889 |

Suman las 19 pistas y las remisiones al marco. El ajuste mecánico quita poco: los dos capítulos ya citaban por sigla, y la mayoría de sus URL son destinos de enlace, que no se tocan.

## Ajuste mecánico y siglas

- **Fuentes:** la segunda cita completa del capítulo pasa a sigla con remisión a la primera: `MS-RM` y la `SALIDA.md` de EJ-N4.1 (U-N4.1); `MS-NAV` (sigla nueva en la primera cita) y la `SALIDA.md` de EJ-N4.19, dos veces (U-N4.9). En la prosa de U-N4.9 salen dos «consultada el…» (W3C y MDN).
- **Versión y entorno:** forma corta en la parte 4 de T-N4.1.1 (dos «SDK 10.0.403»), y en «Qué se necesita» de T-N4.9.1. Lo de «Precondiciones», «Dónde» y «Fuentes» queda.
- **«En C1»:** los cinco párrafos dicen qué cambia con B o con C; quedan todos.
- **Siglas:** `PC:L231`, `PC:L178`, `PA:L239`, `ART:L…`, `ART` §5.1 y `DOC-UX:L389` pasan a `<!-- etapa 6: … -->`, y en el texto queda el Plan con su sección (§2.3, §2.4, Anexo B) o «el temario». E1-E7 y C1-C5 se explican la primera vez, con remisión a `MR` (`#mr-escenarios`, `#mr-contextos`); I1, con `#mr-incrementos`. Quedan 0 anclas fuera de comentario.

## Pistas, por capítulo

- **U-N4.1.** T-N4.1.1: 4 de 4 con pista. T-N4.1.2: 3 de 3.
- **U-N4.9.** T-N4.9.1: 4 de 4. T-N4.9.2: 4 de 4. T-N4.9.3: 4 de 4.
- **Sin pista (5):** la de cierre de cada sección, «¿Cuándo no aplica?» (en T-N4.9.2, «¿Cuándo no conviene…?»), que `PL` §5.2 pide con su respuesta.
- **Respuesta fuera de la guía (para la presidencia):** T-N4.9.1, «Recorré la barra… con el teclado» (cuántos Tab), y T-N4.9.2, «¿Y a 800 px…? …qué comprobaste en una pantalla»: la pista lo dice y remite a la corrida en navegador de EJ-N4.19 (`SALIDA.md`, «En un navegador», bloques 2, 6 y 7).

## Órdenes

- **Sumadas: 0.** U-N4.1 no manda reproducir ningún paso: da la orden de EJ-N4.1 y las fallas son relato. En U-N4.9, «Armá la pantalla “Señales”» ya tiene sus órdenes en «Cómo se corre», al final de la parte 4 de T-N4.9.3.
- **Faltan (para la presidencia):** el recorrido con el teclado de T-N4.9.1 y la comprobación en pantalla de T-N4.9.2 piden abrir el panel en un navegador. La `SALIDA.md` de EJ-N4.19 sólo trae la corrida automática (`docker run … playwright:v1.62.1-noble bash /g7/nav.sh`, sobre el panel publicado en el paso 13 y el runtime copiado a la carpeta de trabajo, copia que no tiene orden), y ninguna orden expone el puerto 5081 al navegador del lector. No se inventó.

## Para la presidencia, fuera de §1

- U-N4.9, parte 3 de T-N4.9.3: «las pruebas de la hoja en verde (tres hoy; cuatro cuando se sume la del foco)» contradice la parte 2 y los puntos clave, que dan cuatro pruebas, una por condición. No se tocó: es contenido.
- El defecto del botón del cajón y la corrida en navegador son de la 1234 (carta 026 §2.4): no se tocaron.
