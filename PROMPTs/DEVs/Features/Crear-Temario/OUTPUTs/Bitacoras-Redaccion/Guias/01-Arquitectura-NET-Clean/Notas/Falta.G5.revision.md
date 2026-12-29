# Falta: revisión ligera del grupo G5 (fase 1236)

Capítulos: U-N2.8, U-N2.4, U-N2.5 y U-N2.6. Se reconstruyó el «antes» de cada uno aplicando al revés su `Notas/diffs/<capítulo>.1236.diff`; los `wc -m` coinciden con los del ajustador.

**Lo que no se rompe.** Los 98 bloques de código de antes siguen iguales y en orden (los 5 nuevos son los de «Cómo se corre»). No se perdió ningún destino de enlace; los nuevos van a `#t-n2-*`, que existen, y a `#mr-escenarios` y `#mr-contextos`, que existen en el marco. Una cita literal sí se perdió: en U-N2.6, T-N2.6.1 parte 3, el segundo «B y C no difieren» quedó como «Metodología» sola. **Corregido** (de forma): se repuso la cita; el diff de U-N2.6 se regeneró. U-N2.6 pasa a 55.984 caracteres; el grupo, a 254.756.

**Pistas.** 49 de 49, una por pregunta (U-N2.4 15, U-N2.5 10, U-N2.6 9, U-N2.8 15). Ninguna da la respuesta: nombran parte, bloque o paso. Los títulos que citan entre «…» existen todos en su capítulo. Las 4 cuya respuesta no está en la guía lo dicen, como anota el ajustador.

**Órdenes.** Los pasos que manda reproducir cada «Qué deja» tienen su orden: U-N2.4, 6, 7, 9 y 13 de EJ-N2.9; U-N2.5, 3, 7 y 8 de EJ-N2.11; U-N2.6, paso 0 y guiones 1 a 3; U-N2.8, 1, 3, 4, 6, 7, 8, 10 y 12. Las de los dos bloques nuevos coinciden con `SALIDA.md` (contenedores y líneas `$`), con las tres salvedades que el ajustador anota (sin el recorte de `tail`, comillas en el filtro y el registrador, paso 5 desde el `README.md`).

**Siglas.** Ningún `PC:`, `ART`, `DET` ni otra sigla de la bitácora queda fuera de un comentario. E1 a E7 y C1 a C5 se remiten al marco en el «Para quién» de los cuatro capítulos, donde aparecen por primera vez.

**Veredicto: CONFORME** (con la cita repuesta en U-N2.6).
