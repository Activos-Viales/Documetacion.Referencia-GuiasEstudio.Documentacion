Método: ejecutor de corridas (carta 039 §2.1; despacho 1328)
Fecha-hora: 2026-12-09T20:3x-03:00
Quién: ejecutor G2-a (U-N5.1 a U-N5.3)

# Costura G2-a · ejecutor

Lista: `Pendientes-Presidencia-G2.md` («Para la 1328» de la 1149 y la 1221) y `U-N5.1..3.aplicacion.md`. Un turno, **1436** (prioritario 2/4, i9dev, ~20:28–20:32, `terminado`). Sin cola. `docker ps --filter name=guias-`: nada mío encendido (`guias-1328-g6b` es de G6-b).

| Pendiente | Estado |
| --- | --- |
| EJ-N5.7, tercera prueba que pasa siempre (U-N5.2 H2) | **Hecho: se saca.** Reescribirla como «sin ruta o código → incompleto» duplica la primera: `Tramo` no tiene ruta propia, `Ruta => Valor[..6]` sale del código (`CodigoDeTramo.cs`). Corrida nueva: 2/2 verde; falla `=> false`: 1 rojo (`Expected: True But was: False`), 1 verde; repuesta 2/2. Cambian `TramoIncompletoTests.cs` (prueba y comentario), `README.md`, `SALIDA.md` (entera, 20:29) y la fila de `Ejemplos/README.md`. U-N5.2 copia otra vez el `.cs` (`diff` 0, también el `.csproj`), salidas de los pasos 2 y 3, «tres»→«dos» (L52, L73, L119, L241) y sale el párrafo de «la tercera». 57.794→57.100. |
| Frontera 400/422 (U-N5.3 P2) | **Hecho.** `[Required]` fuera de `ProgresivaDestinoKm` en una copia de EJ-N3.3: 14/15, en rojo sólo `Falta_un_dato_400_sin_llegar_a_la_accion`, con **500** (no 422). Repuesto: 15/15. Pegado en T-N5.3.1 tras «El límite de esta falla», con órdenes y salida. Lo del 500 sale del código (`!.Value`; la salida no muestra la excepción) y el texto lo dice. Salida completa: `Notas/Costura.G2-a.ejecutor.salida.md`. T-N5.3.1: 46.006→48.677. |
| Cabecera de T-N5.1.1: EJ-N5.7 «A CONSTRUIR» (1221) | **Hecho.** L25 y L147 de U-N5.1 pasan a «AC, con `SALIDA.md`», y «se construye» pasa a «se presenta» en T-N5.2.1. |
| Otros «pendiente de corrida» de U-N5.1..3 | No hay: U-N5.1 declara 0, y los de U-N5.2 y U-N5.3 son los dos de arriba. |

**Anotado, no tocado (son de otro grupo o de otra pieza):**
- **G2-c (U-N5.8, EJ-N5.12):** la `SALIDA.md` de EJ-N5.12 (L136-L139, L296-L299, L358) y U-N5.8 (L182-L185, L192, L212, L379-L382) muestran 3 pruebas de EJ-N5.7, con `Un_tramo_sin_codigo_no_tiene_ruta`. Ahora son 2: falta volver a correr EJ-N5.12 o anotarlo. La falla de U-N5.8 §329 sigue igual, porque esa prueba queda.
- **Guía 1 (EJ-N3.3):** si la presidencia quiere la frontera en `RG/`, sería un paso 13 en la `SALIDA.md` de EJ-N3.3, tomado del archivo de salida de arriba.
- **Para el revisor y la cohesión:** U-N5.2, T-N5.2.3 (L495, L532, L566), con el «Ejemplo propio: A CONSTRUIR». No está en la lista ni se construyó (la fase no agrega). T-N5.3.1 sigue con más de 30.000 (ya está en la lista de la 1163).

**Nada con modelo y ninguna clave leída.** Los commits los hace la presidencia: en `RG/`, sólo `Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto/` (3 archivos) y la línea 74 de `Ejemplos/README.md`. Los cambios de ID-1 y de `Ejemplos.sln` no son míos.
