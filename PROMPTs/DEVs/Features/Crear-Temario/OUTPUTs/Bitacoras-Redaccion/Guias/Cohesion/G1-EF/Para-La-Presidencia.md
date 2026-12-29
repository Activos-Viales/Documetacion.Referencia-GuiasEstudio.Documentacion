# G1-EF · Para la presidencia (fase 1826)

Síntesis, 16/12/2026. Sale de `Diseno.md` versión 2 (§8) y de `Plan-De-Fases.md`. La refutación dio 0 P0, 8 P1 y 10 P2: todo aplicado.

## Decisiones (aviso de la regla 9)

| # | Qué se decide | Por qué | ¿Se deshace fácil? |
| --- | --- | --- | --- |
| 1 | Model First como antecedente; se enseña el camino mixto, nombre de esta guía | Las fuentes confirman los hechos | Sí |
| 2 | La línea base se enseña anotando la primera migración (forma B) | E4 pide crear desde cero | Sí |
| 3 | Tres temas, sin unidad nueva: T-N2.7.6 en U-N2.7; T-N2.8.4 y T-N2.8.5 en U-N2.8 | Orden de lectura | Sí, antes de la LG-01 |
| 4 | T-N2.8.4 esencial y completo (lleva la orden del *scaffold*); T-N2.8.5 complementario; T-N2.8.2 sigue opcional | Un esencial no descansa en un opcional | Sí |
| 5 | EJ-N2.19 nuevo; su base heredada trae una función y un procedimiento, que vuelven por la migración | Une los dos pedidos | Sí, antes de publicar |
| 6 | T-N2.7.6, esencial, corre un procedimiento de U-N2.9 (opcional); L476 lo dice | El ejemplo lo fijó D62 | Costoso después |
| 7 | Las filas 14 y 15 del anexo se compilan en EJ-N2.15 | Regla literal del temario (L1544) | Sí; un constructor más |
| 8 | La ruta cambia en L472 y L476; el tope de 51 h no se toca: SIN VERIFICAR, con +3,5 a 5,5 h estimadas | Mover el tope es de quien pidió | Sí |
| 9 | Las marcas llevan motivo didáctico; D63, sólo en el control de cambios | La tabla pública copia el paréntesis | Sí |
| 10 | Tamaños: 495, 185, 165 y 135 (980, contra 895), en un solo pase | Suma de topes por agente | Sí |

## Para quien pidió, en la entrega

- ¿La tercera estrategia que recordaba era Model First, la del diseñador de EF6? Es una inferencia, no un dato.
- ¿El tope de 51 h de T6–T7 sube con los dos temas esenciales nuevos?

## Lo que cambia de D63

- **La hipótesis:** confirmada en los hechos. Se agrega que la base primero tiene dos maneras oficiales (regenerar o seguirla a mano) y que «camino mixto» no es nombre de Microsoft.
- **El ejemplo de T-N2.7.6:** sigue en EJ-N2.17, y además las dos filas de mapeo van a EJ-N2.15.
- **Los tamaños:** 1827, de 440 a 495; 1828, de 165 a 185; 1829, de 125 a 135; la 1830 no cambia.
- **La 1828 corre con `args.lg01`:** la LG-01 cambia.
- **La 1830 depende de la 1825:** hoy no existe `Cohesion/G1-MAP/Poster/`.
- **Una espera invertida:** una entidad sin clave, sin más configuración, puede volverse tabla en una migración. Lo mide la fila 14.
