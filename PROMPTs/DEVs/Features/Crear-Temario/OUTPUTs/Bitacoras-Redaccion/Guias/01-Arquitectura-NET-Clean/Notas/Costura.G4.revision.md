# Costura G4 · revisión (fase 1234)

Capítulos: U-N2.1, U-N2.7, U-N2.2, U-N2.3. Sin cómputo. Contra `Pendientes-Presidencia-G1.md`, `Costura.G4.ejecutor.md` y el despacho 1234.

**Veredicto: CONFORME.**

## Remisiones

La lista no pide ninguna en estos capítulos (T-N2.1.1 y `ComplexProperty` va a la cohesión; `u-n2-5` es de U-N2.9). Las anclas sin `<!-- etapa 6 -->` existen todas. No edité nada.

## Comprobaciones

| Punto | Resultado |
| --- | --- |
| Pendientes del grupo | 4 hechos y 1 con motivo. Las constantes de `CodigoDeTramo` y la precisión de `Tramo` tocan copias de otros grupos (U-N2.4, U-N2.8), y el despacho dice «corrige y no agrega»: va a la presidencia. U-N2.1 L569 ya lo da como mejora pendiente |
| EJ-N2.15 | Pasos 10 a 12: `Done.`, `grep -c Progresiva` da 0, `Warning` sin líneas, `Debug` con 5 (inicio, cierre, `Done.`). L63 y fila 6 coinciden. U-N2.7 L822, L958 y L981, alineados |
| EJ-N2.10 | `0m, 12.5m` en `RG/` L78 y en U-N2.2. Paso 9: 12.500 km y 5095,457 m, igual que U-N2.2 L647-L651. 62 sin base y 75 con base, igual que la apertura |
| EJ-N2.7, pasos 21 y 22 | 10.0.4 en Infrastructure y en sus pruebas, 10.0.12 en la WebAPI, 67 en verde. `RX12`: el texto de U-N2.1 L545 es el de la salida. U-N2.1, U-N2.2 L160, U-N2.3 L252 y U-N2.7 L1152, alineados |
| Marcas de otra fase | No hay «ola», «pendiente de corrida» ni `<!-- presidencia -->`. Los SIN VERIFICAR que quedan son de contenido y la lista no los pide (U-N2.1 L80, U-N2.2 L156 y L394, U-N2.3, U-N2.7 L264, L496, L1131 y L1150) |
| Código del capítulo frente a `RG/` | Los bloques de `GeometriaTests.cs` de U-N2.2 (L306-L328 y L334-L381) son iguales, sin la sangría de la clase. En los cuatro capítulos, lo que no se halla en `RG/` son plantillas, bocetos ILUSTRATIVOS o extractos |
| Bitácora en `RG/` | `grep` en EJ-N2.7, .8, .10, .13, .14 y .15: no hay fases, turnos, cartas, hosts ni rutas del workspace. No quedaron archivos nuevos: las sondas viven en `/tmp` |
| Nada encendido | `docker ps --filter name=guias-g4` vacío |

## Para la presidencia, al hacer el commit

- Cambiaron en esta fase EJ-N2.7, EJ-N2.10 y EJ-N2.15: hay que poner el hash nuevo. EJ-N2.7 con `883da15`: U-N2.1 L25, L267, L315, L550, L607, L707, L752, L889, L934, L1046 y L1091; U-N2.7 L216; U-N2.2 L82 y L222; U-N2.3 L228, L286 y L669. EJ-N2.15 con `8c59f17`: U-N2.7 L663, L752, L845 y L1007. EJ-N2.10, «revisión pendiente»: U-N2.2 L24, L223, L471 y L738.
- EJ-N2.8 y EJ-N2.13 no cambiaron y ya están en `264647b`. U-N2.3 dice «revisión pendiente» en L96, L286, L416, L469, L548 y L669. No lo cambié porque la marca aparece en toda la guía.
- `Anexo-Mapeos.md` L43 sigue diciendo «Con TPC, la migración no se probó [SIN VERIFICAR]» y que no se registró el log. La salida ya está en EJ-N2.15, pasos 10 a 12. Es de G12 o del barrido.
- Fuera de la lista: la creación de `/tmp/huella-antes` (EJ-N2.7) y la de las copias `/tmp/*.bak` de los pasos 11 y 21 no se ven en las salidas (U-N2.1, aplicación, punto 8).
