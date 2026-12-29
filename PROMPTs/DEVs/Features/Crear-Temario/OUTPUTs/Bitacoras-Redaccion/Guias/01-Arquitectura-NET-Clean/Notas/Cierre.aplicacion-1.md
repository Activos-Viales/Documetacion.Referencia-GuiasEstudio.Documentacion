Método: aplicador de la pieza, cierre (carta 037 §3.3), vuelta 1 · 2026-12-10 · Copias: `Notas/antes-cierre/` (10) · Diff: `Notas/diffs/cierre-aplicador.diff`

# Cierre · aplicación 1 · guía 1

## V5 (D10, R11): BR ya cita la última
Los 7 rojos son de `RG/`; BR cita la última de cada carpeta: U-N1.0:L152 (EJ-N2.14 `883da15`), U-N2.7:L766 (ídem), U-N2.3:L305 y L711 (EJ-N2.8 `264647b`), U-N2.8:L707 (EJ-N2.16 `aa7a889`) y U-N3.1:L611 (EJ-N3.3 `b2428a1`; EJ-N3.2 `264647b`). El rojo sale de `armar.py`, `revisiones()` (L401-L422): asocia el hash a la ruta que empieza más cerca (suele ser la siguiente) y lo cambia aunque el contenido difiera. `armado.json` lo registra: «aa7a889 -> 883da15 (EJ-N2.14)», «883da15 -> b2428a1 (EJ-N3.3)», «8c59f17 -> aa7a889 (EJ-N2.15)». Así RG cita EJ-N2.16 en `883da15`, donde no existe.
**BLOQUEO (del armador):** `revisiones()` tiene que asociar como `asociar()` de V5 (la ruta antes del hash) y cambiar sólo si `git diff --quiet` da igual (R11).

## Excepciones de V5
| Archivo:L | Cita | Por qué |
| --- | --- | --- |
| U-N2.7:L766 (RG `-2`:L2733) | `EJ-N2.15-Anexo-Mapeos/` (revisión `8c59f17`) | Distinta de `aa7a889`: `SALIDA.md` +329/−4. Queda por R11 |
| U-N2.4:L696 | Ídem | Mismo caso. V5 no la ve porque `armar.py` la reescribe |

## V6: rechazado
H-1 fuera de `traces`: lo arregla el armador (D7 y D22).

## D3: aplicado
Salen EJ-N3.1, .4, .7, .10 y .13: las líneas de ejemplos y los párrafos de U-N3.1 a U-N3.5, más «(`JwtOptions`, en EJ-N3.13)» (U-N3.5 L587) y la frase de EJ-N3.7 en U-N3.3 L691. En U-N3.7: «Ejemplos: ninguno». «Dónde cae EJ-N3.7» (L72-L86, con su diagrama) pasa a «Un emisor de tokens en otro programa». Se sostiene con la RFC 6749 §1.1, que la tabla ya citaba, y dice que falta un ejemplo publicado (SIN VERIFICAR). L10, L64 y la pregunta L94-L95 quedan sin EJ-N3.7.

## D21: aplicado como deuda
El código no sostiene la diferencia. EJ-N4.10 (`TramosController.cs` L38-L56, `errors`) y EJ-N4.11 y EJ-N4.20 (`Extensions["dato"]`) arman el 422 con la misma `DomainException` con campo. El 400, con `errors`, es la validación del modelo. U-N4.2 L856 (T-N4.2.3) nombra las dos formas como deuda. La unificación va a la versión siguiente y arrastra EJ-N4.11, EJ-N4.20, EJ-N5.9, EJ-N12.26 e ID-1.

## D27 y filas «hecho, 1398»: aplicado
- U-N2.9 L654: remite a T-N2.9.4.
- U-N4.3 L29: corrida del 10/12, con 2 avisos `NU1903` (la versión no se cambia) y la categoría `Api` en 3 de 5. Aclarado en el paso 8 de T-N4.3.5.
- U-N4.9: L20 (`NU1903`); L23 y L810 (G1-C4: el botón ya se oculta); L111 y L1502 (G1-C3: el aviso reemplaza al modal).
- G1-C5 a C10 y T-N2.9.4: ya en el texto.

## Sin cambio
`Cierre.vis.md`: ninguna «No abierta». R6: 0 «quien pidió». Corridas nuevas: ninguna.

## Porcentaje contra `antes-cierre/`
Fuera de D3, D21 y D27: 0 % en todos. Lo que mandan, aparte: U-N2.9 0,07 (D27); U-N3.1 0,41; U-N3.2 0,77; U-N3.3 0,72; U-N3.4 0,72; U-N3.5 2,16; U-N3.7 7,29 (D3); U-N4.2 0,41 (D21); U-N4.3 0,28; U-N4.9 0,93 (D27).
