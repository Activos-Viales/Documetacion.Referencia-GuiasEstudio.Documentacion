# T23 · armado · 2026-12-20 17:4x
RG al empezar: rama `construccion/2.6`, HEAD `565c482`; status 16 ` M` y `?? Guias/Complemento-CDD/`. Al terminar, igual (17 rutas en `lista.txt`). Sin commit.

## 1. Versión: VERDE
CHANGELOG:5-6 `cl-0-5-0` «0.5.0 · 2026-12-20 · temario 2.3»; README:80 vigente 0.5.0; 00-Temario:3 «Versión 2.3 del temario, 2026-12-20»; complemento `version: 0.5.0`. Sólo la guía 5 cambia frontmatter (0.1.0 → 0.5.0; cambió texto).

## 2. Armado
- armar.py: 28 documentos, sin destino 0, ids repetidos 0.
- laminas_rg.py: rc 0, 0 BLOQUEO, 14/14 `generador_reproduce_svg` true.
- temario.py: sin destino 0, V1 0; filas: **101 unidades, 356 temas** = CHANGELOG:11.
- prueba_identidad.py: 27 comparados, 0 distintos.
- comprobar.py: **rc 1**. V1 7 en 3 archivos (3 «quien pidió», 4 «ancla»: la cifra de D11; las 12 de D87 las da correr_todo). V2 122, todas la sigla del método.

## 3. Verificación
- correr_todo: V3-V9 VERDE. **V1 ROJO** y **V2 ROJO** (abajo).
- probar.py: 16 de 16; carpeta borrada.
- verificar_todas LG-05-Desarrollo-Con-SDD: VERDE (trece); `--vacia`: ROJO. Con `LG-05` a secas da KeyError: pide el nombre de carpeta.
- Generadores/verificar.py con pizarras y prohibidos: RESULTADO ok, 0 FALLA.
- control-rg sobre la lista: 68 «repositorio u organización privada» (la sigla; rutas y texto) y 5 «bitácora»: «mesa» en Complemento-CDD.md:85, 121, 122 y 00-Temario (término definido de CDD, del autor: queda); «1203» en :205 (progresiva vial: falso positivo).
- armar.py otra vez: status y contenidos idénticos.

## Rojos (no corregidos)
1. **V1**: Guias/Complemento-CDD/Complemento-CDD.md:205 «la 1203» (bloque de código del autor) cae en «fase (número suelto)». Hace falta una excepción por texto en V1_bitacora.py o que el autor cambie el ejemplo.
2. **V2**: 143 (+2 por D13), en vez de las 3 de D13. a) La sigla del método en temario (40), glosario (24), CHANGELOG (17), CON (15), rutas (11), README (6) y 28 rutas: falta decidir si es pública (excepción por clase o por N15). b) Guion.md:193 era la línea de D13 (huella `b1dde866…`); el cambio a «SDD ágil» la rompió y :194 es nueva: renovar las huellas en V2_privados.py:33-37.

## Observaciones
- V8 cuenta 6 de 6 rutas: no controla RL-7.
- CHANGELOG:10 nombra «SDD continuo» como historia del cambio de nombre.
- Guion.md:194 «no está en la ruta de la práctica»: es el guion para practicantes; revisar contra D111.
