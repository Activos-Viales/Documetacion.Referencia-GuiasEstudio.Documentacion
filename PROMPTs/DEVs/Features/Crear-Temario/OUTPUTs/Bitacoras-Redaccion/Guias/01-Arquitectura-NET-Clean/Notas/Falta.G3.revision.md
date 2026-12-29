# Falta: revisión ligera del grupo G3 (fase 1236; U-N1.4 a U-N1.8)

**Veredicto: OBSERVADA** (punto 1; lo demás, conforme).

## Lo comprobado

El «antes» sale de `patch -R` sobre cada diff; los `wc -m` coinciden con la nota del ajustador.

- **Bloques de código** (cercas ``` y ~~~): los del «antes» siguen iguales y en el mismo orden (18, 21, 12, 8 y 0). Los nuevos son 8 en U-N1.6 y 3 en U-N1.7.
- **Enlaces:** no se perdió ningún destino. Las anclas nuevas `#mr-escenarios`, `#mr-contextos` y `#mr-lineas` existen en el marco. **Citas «…»:** no se perdió ninguna.
- **Pistas:** las 62 preguntas tienen su pista justo debajo (16, 16, 13, 14 y 3). Ninguna da la respuesta. Cada parte y cada bloque nombrados existen donde la pista dice.
- **Órdenes:** cada línea nueva de U-N1.6 (EJ-N1.11) y U-N1.7 (EJ-N1.15) está, letra por letra, en su `SALIDA.md`. Los pasos 2 a 4 de EJ-N1.13 en U-N1.5 ya traían sus órdenes.
- **Siglas:** E y C se explican la primera vez, en «Para quién» o en el párrafo nuevo de la parte 3. `ART` se presenta como «el temario de las guías».

## Corregido (forma)

En U-N1.8, «(marco de referencia, §2, E1)» y «§3, C3» pasan a ser enlaces a `#mr-escenarios` y `#mr-contextos`. Regeneré `diffs/U-N1.8.1236.diff` contra el «antes».

## Para la presidencia

1. **U-N1.7, ADR 0002** (bloque `~~~markdown`, L403–L415): quedan a la vista 5 anclas, `PC:L115`, `PC:L217`, `PC:L159`, `PC:L188` y `PC:L120`. Eso contradice §1.4. El bloque no está en `RG/` y dentro de una cerca no se puede comentar. ¿El ADR cita el Plan sin línea? La nota del ajustador no lo menciona.
2. **U-N1.6, T-N1.6.2, tercera pregunta:** el paréntesis «no se corrió en esta guía» contradice «El paso 9 lo mide», que está en la parte 4 y en la fila 9 de la `SALIDA.md` de EJ-N1.11. Viene de antes, es contenido y el ajustador lo marcó.
3. Ya anotados por el ajustador: T-N1.5.3 (la falla de la ruta no se corrió) y la falta de una orden que escriba `Atajo.cs` o `TramoQueSeGuarda.cs`.
