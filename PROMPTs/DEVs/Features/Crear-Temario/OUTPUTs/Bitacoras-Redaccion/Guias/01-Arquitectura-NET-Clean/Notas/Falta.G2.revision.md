# Falta: G2, revisión ligera (fase 1236)

Capítulos U-N1.10, U-N1.2 y U-N1.3. Cada diff revertido da el «antes» del ajustador: 132.899, 50.477 y 60.119 caracteres.

**Veredicto: CONFORME**, con una corrección de forma.

## Lo comprobado

- **Código:** los bloques anteriores (41, 17 y 21) siguen iguales y en orden; se suman 2, 1 y 1, los de las órdenes.
- **URLs y citas:** no se perdió ninguna URL de enlace ni cita entre «» ni línea `>`.
- **Enlaces:** no hay anclas rotas nuevas; `#mr-*` está en el marco y lleva `<!-- etapa 6 -->`.
- **Pistas:** 34, 16 y 15, una bajo cada pregunta; ninguna da la respuesta. La de T-N1.2.3 dice que la guía no la responde.
- **Órdenes:** iguales a su `SALIDA.md`: EJ-N1.11 paso 6, EJ-N1.14 paso 5, EJ-N1.22 pasos 3 y 4. En EJ-N1.22, los `sed` van entre comillas simples y `dotnet run` sin `> /tmp/app.log &`. No hay otro paso mandado sin orden.
- **Siglas:** E, C, N e I se explican en L8 y remiten al marco. No queda `PC:`, `PA:`, `PG:` ni `ART` a la vista. `ARQ:L…` cita líneas de `ARQ`, completa en su primera «Fuentes».

## Corrección de forma

- U-N1.10, falla 1: el bloque de arriba deja al lector en `src/EJ-N1.22.Arranque` (`cd … &&` sin `&`), y el `sed` usa rutas desde la carpeta del ejemplo. Además, el texto pide Development y Production, y el bloque sólo trae Production. Se sumó un comentario en la primera línea: `# desde la carpeta del ejemplo; la corrida, una vez con Development y otra con Production`. El capítulo pasa a 135.482. Se regeneró `diffs/U-N1.10.1236.diff`; revertido, da el «antes».

## Para la presidencia

- EJ-N1.22: la `SALIDA.md` no crea `/tmp/Program.cs.original`. Sin la orden que repone, la falla 2 se hace con la 1 encima. No se inventó.
- `AC` y `Ext` (marcas de ejemplo) no se explican ni figuran en §2.5 (como en G7).
- Anclas rotas de antes, no del diff: `#t-n13-2-1` (U-N1.10), `#t-n8-2-1` (U-N1.2), `#u-n5-3` (U-N1.3).
