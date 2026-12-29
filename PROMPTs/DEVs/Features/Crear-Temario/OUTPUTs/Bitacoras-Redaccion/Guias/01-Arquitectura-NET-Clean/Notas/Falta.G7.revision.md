# Falta: revisión ligera del grupo G7 (fase 1236; U-N4.1, U-N4.9)

**Veredicto: CONFORME.**

## Lo comprobado

- **Código:** con los diffs revertidos, 21 y 33 bloques, iguales a los de antes.
- **Citas y enlaces:** ninguna cita «…» se perdió ni cambió; ningún enlace se perdió. Las anclas nuevas existen: `#mr-escenarios`, `#mr-contextos` y `#mr-incrementos` en el marco; `#t-n4-*` y `#u-n4-9` en cada capítulo. Las secciones del Plan coinciden con el índice: L178 en §2.3 (fila «Compromiso»), L231 en §2.4 (fila «Panel web») y PA:L239 en el Anexo B.
- **Fuentes:** la cita completa de `MS-RM`, `MS-NAV`, las `SALIDA.md` y el `README.md` queda en «Fuentes» de T-N4.1.1 y T-N4.9.1; las dos fechas de consulta quitadas de la prosa (W3C, MDN) siguen ahí.
- **Pistas:** 19 de 19 remiten a una parte, pregunta, prueba o falla que existe, y ninguna da la respuesta. Los bloques 2, 6 y 7 de «En un navegador» son los de la corrida (Tab; 1024/991 px).
- **Siglas:** 0 anclas `PC:`, `PA:`, `ART`, `DOC-UX` fuera de comentario. E1-E7, C1-C5 e I1 se explican en su primer uso.

## Corregido (forma)

- «C1 es el método, tradicional, B, o con SDD, C» pasa a «tradicional (B) o SDD (C)», como en los otros ocho capítulos. Diffs regenerados; `wc -m` final: 61.835 y 120.254.

## Para la presidencia

- **Órdenes del navegador (T-N4.9.1, T-N4.9.2):** el hueco es menor de lo anotado. Con el SDK local, «Cómo se corre» (T-N4.9.3) ya da `dotnet run … --urls http://127.0.0.1:5081`, y el `README.md` de EJ-N4.19 (L48) sigue con «abrir `http://127.0.0.1:5081/` en un navegador». Sólo el camino Docker no tiene orden: falta `-p`, que la `SALIDA.md` no trae.
- **Marcas sin explicar:** `E\*` (U-N4.1) y `AC` (U-N4.9) no están en el marco ni en el capítulo. Afectan a 9 y 35 capítulos y no figuran en §2.5.
- Queda en pie la contradicción «tres hoy; cuatro» que anotó el ajustador (T-N4.9.3, parte 3).
