# Falta, G8 (U-N3.3, U-N3.4): revisión ligera (fase 1236)

**Veredicto: CONFORME**, con dos correcciones de forma ya aplicadas.

## Comprobado

Reconstruí el original aplicando el diff al revés (138.549 y 137.076 caracteres, igual a lo que informó el ajustador) y lo comparé con el capítulo nuevo.
- **Código:** los bloques originales siguen iguales y en el mismo orden (47 de 47; 31 de 31).
- **Enlaces y citas:** no se perdió ningún destino de enlace ni ninguna cita «…». Las anclas nuevas `#mr-escenarios` y `#mr-contextos` existen en `Marco-De-Referencia.md`.
- **Pistas:** 12 de 12 y 14 de 14. Ninguna da la respuesta, y las que remiten fuera de la guía (migración `Cuentas`, ADR propio) lo dicen.
- **Órdenes:** las sumadas coinciden con las `SALIDA.md`, con comillas. Lo que la salida no trae está anotado para la presidencia.

## Corregido (forma)

1. Hay dos anclas `PG:L199` (Plan, referencia [8]) que habían quedado a la vista: una en U-N3.3 (T-N3.3.2) y otra en U-N3.4 (T-N3.4.5). Pasan a `<!-- etapa 6: PG:L199 -->`, como `PC:` y `PA:` y como en U-N1.7.
2. **U-N3.3, falla del paso 6 (EJ-N3.9):** faltaba la orden que la pone en rojo, que U-N3.4 sí trae en cada una de sus fallas. Se suma copiada de la `SALIDA.md`, con comillas. La salida no trae el `cp` que la deshace (punto 2 del ajustador).

Diffs regenerados en `Notas/diffs/U-N3.3.1236.diff` y `U-N3.4.1236.diff`; quedan en 143.435 y 143.351 caracteres.

## Para la presidencia

- **U-N3.3, paso 7.7:** el reinicio del panel con `/tmp/otras-claves` y el de vuelta van resumidos con «…» en la salida, que tampoco muestra cómo se detiene el panel anterior. No se completó: no se inventa.
- Siguen en pie los puntos 1 a 4 del ajustador.
