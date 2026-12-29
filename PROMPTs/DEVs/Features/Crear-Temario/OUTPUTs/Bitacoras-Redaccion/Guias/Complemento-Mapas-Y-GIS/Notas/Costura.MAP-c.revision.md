Método: revisor de costura (carta 039 §2.2; despacho 1328), grupo MAP-c, sin cómputo
Fecha-hora: 2026-12-09T21:3x-03:00
Quién: revisor de MAP-c (U-N9.4, U-N9.5)

# Costura MAP-c · revisión

**Veredicto: CONFORME** (6 hechos y 1 en BLOQUEO con turno y motivo, como permite §2.1; dos correcciones de forma, abajo).

## Pendientes «Para la 1328»

| Pendiente | Comprobación |
| --- | --- |
| Paso 3 de F1, lado .NET | `SALIDA.md` §4: `dotnet run` rc 0, `head` con `-34.6, -58.4`, `diff` rc 0 y 5 de 5 al restituir. El bloque del capítulo (paso 3) es igual al de §4. |
| Paso 3 de F1, lado Node | BLOQUEO, turno 1478. Capítulo: «las copias no quedaron registradas (SIN VERIFICAR)». Fila para el barrido. |
| L32 | Dice lo que pasó: la capa se puso en lugar de `fixture/capa.geojson` y se restituyó. |
| L54 | Cotejé con rfc-editor.org/rfc/rfc7946.txt, abierta hoy: §3.1.1, §4 (la nota), B.1 y §12 son textuales. |
| L128 y los cierres de L527 y L599 | Los bloques cierran bien. |
| L15, cláusula 3 | Remite a EJ-N9.I; «1 tramo, 1 en el mapa» = `ID-3/SALIDA.md`, fila 6. Después del `UPDATE 1` sólo hay `curl` y el navegador: la tabla no se volvió a consultar. |
| `372f648` en «Dónde» | Está en EJ-N9.6, 9.7, 9.8, 9.9 y en EJ-N9.I. Es ancestro de HEAD y trae las cinco carpetas; desde ahí no hay cambios en ellas, salvo el `SALIDA.md` de esta fase. |

## Controles

- **Marcas de otra fase:** no quedan «pendiente de corrida» ni comentarios a la presidencia. Se deja `<!-- etapa 4 (1159): … ID-3 queda A CONSTRUIR … -->` (U-N9.4, EJ-N9.I): es correcto, porque ID-3 sobre la base de ID-1 sigue sin construir (`EJ-N9.I.constructor.md`, «Para la etapa 4»). Los SIN VERIFICAR que quedan tienen su motivo en el texto.
- **Código copiado = `RG/`:** 35 bloques «(el archivo entero)» comparados por guion: 23 en U-N9.4 y 12 en U-N9.5, todos iguales. En `RG/` no se cambió código (`git status`: sólo `EJ-N9.6/SALIDA.md`).
- **Bitácora en `RG/`:** `grep` de turno, fase, presidencia, hosts, 1328 y 14xx sobre EJ-N9.6 a 9.9 y `ID-3`: un solo hallazgo, corregido abajo.
- **Anclas internas** de U-N9.4 y U-N9.5 sin `etapa 6`: todas existen en la pieza.

## Correcciones de forma (revisor)

1. `RG/…/EJ-N9.6-Mapa-Tramos/SALIDA.md` §4: «el turno de cómputo quedó en cola más de 20 minutos y se canceló» pasa a «no se volvió a correr: queda SIN VERIFICAR, y lo que registra de ese lado es el apartado 2». Ese texto era bitácora en `RG/`; el turno queda en esta nota y en la del ejecutor.
2. U-N9.4, EJ-N9.I, «Otras piezas del complemento»: el tramo incompleto remitía a EJ-N9.3, que es el KMZ. Pasa a «EJ-N9.5, EJ-N9.3 y EJ-N9.10, EJ-N9.7 y EJ-N9.8». EJ-N9.5 marca el incompleto (U-N9.3, L16; `RG/EJ-N9.5`).

## Para el barrido

- `Corridas-Pendientes.md`: la fila del lado Node del paso 3 de F1 (EJ-N9.6): las copias, `npm test` y `cmp`, con su turno.
- Encendido: `docker ps --filter name=guias-` muestra sólo `guias-id1-4b-*`, que son del grupo INT. De MAP-c no hay ninguno.
