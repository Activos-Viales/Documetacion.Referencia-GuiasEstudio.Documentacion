# LG-06 · Aplicación de la revisión (versión 1.1)

Aplicador de la carta `EXP2/evidencia/014`, §3.3, 2026-12-08. Toda corrección va en `LG-06.def.json`. El generador no cambió. El verificador suma el trazo TL y tres fragmentos al inventario.

## Hallazgos

| # | Nivel | Decisión | Qué se hizo |
| --- | --- | --- | --- |
| H1 | P1 | Aplicado | K1 sale de Z5 y entra a Z4 Mecanismos (`"a": "MEC"`), no al puerto. Sube por el canal que queda entre TA4 y el puerto, sin cruzar ningún trazo. Para abrir ese canal, Z6 se angosta (1840-2700), Z5 se ensancha (2760-4851) y el puerto pasa a 2880-3760. Se dejó una sola flecha a Z4 y no dos, porque Z4 ya se llama «caso de uso o redacción» y el escalón elige cuál. El primer escalón va escrito en Z5: «Una cifra va por un caso de uso, nunca por parecido» (`ART:L1187`, literal) |
| H2 | P2 | Aplicado | Se suma el trazo TL, fino y del estilo del turno, que va del puerto a Z7 Proveedores de IA, con el rótulo «en ejecución, la llamada sale del puerto por el adaptador» en el hueco de Z7. En la leyenda quedan «el turno, en ejecución» y «dependencia al compilar, hacia adentro». Fuente: T-N12.1.2, «el modelo, detrás de un adaptador» (`ART:L1176`) |
| H3 | P2 | Aplicado | La explicación de la flecha gruesa sale de Domain, que queda con «lo que es verdad del tramo». Su sentido pasa a la leyenda. La segunda frase («Infrastructure / AI depende de Application…») no se trasladó, porque ya la dicen las flechas con la leyenda |
| H4 | P2 | Aplicado | El subtítulo dice ahora «Nombra los tres proveedores de la guía». No se usó «uno local y dos en la nube», porque `ART` no lo dice con esas palabras |
| H5 | P3 | Aplicado | «Cómo se lee» dice ahora «(de la 2 a la 10; la 1 decide si hay capa)». Se quitó «de la 1 a la 10» para que el texto entrara en la caja (el verificador marcaba 18 px de más) |
| H6 | P3 | Aplicado | El título de Z5 va a la izquierda, como los demás |
| H7 | P3 | Aplicado, con otro texto | Las siglas suman «k de M: la conducta se informa como k de M (por ejemplo, 27 de 30), con el rótulo de la corrida: modelo, servidor, fecha». Es el texto de `ART:L1192`. No se usó «aciertos sobre corridas», porque `ART` no lo dice |
| H8 | P3 | Aplicado | E18 queda en una franja (110,3270-1700,3420). El recorrido gana alto (hasta 3230, con separación de 34). Z8 baja a 2990 para dar a la leyenda el renglón que suma H7. El hueco de Z7 lo ocupa el rótulo de H2. Queda aire en Domain (A12) |

## Verificación y render

- El verificador, con la lista de términos privados de la casa en `LG06_PRIVADOS`, dio **verde** en los once controles y en lo privado: 104 formas, 133 renglones, 10 trazos y 46 elementos.
- Los renders (regla 5) dieron `LG-06.png` de 4961 × 3508 en 1,3 s y `LG-06-pantalla.png` de 2400 × 1697 en 0,7 s.
- Se miró el PNG de pantalla entero y dos recortes de impresión, que quedan en la carpeta:
  - `recortes/apl-k1-llamada.png`: K1 entra a Z4 y TL sale del puerto a Z7;
  - `recortes/apl-z5-z6-leyenda.png`: Z6 en dos renglones, Z5 con el título a la izquierda y la leyenda con las siglas.
- K1 ya no apunta al puerto, y eso se comprobó mirando el PNG. El verificador no juzga hacia dónde va un trazo (R2 del `LEEME.md`).

## Lo que cambió en el `LEEME.md`

- Las zonas y los trazos (son diez).
- A9 corregida, A12 actualizada y A13 nueva.
- El resultado de la 1.1.
- La fila 1.1 del control de cambios.
