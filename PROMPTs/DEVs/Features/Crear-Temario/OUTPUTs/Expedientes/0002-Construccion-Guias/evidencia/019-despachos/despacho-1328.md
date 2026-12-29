# Despacho de la fase 1328 (anexo de la carta 039) — las costuras de las guías 2 a 7, Entorno y Mapas

Presidencia. 9/12 20:2x. Rige la carta `EXP2/evidencia/039-carta-costuras-guias-2-a-7.md`. Los grupos están medidos con `wc -m` al lanzar (4.300.715 caracteres en 56 archivos; tope de 300.000 por grupo).

## Los grupos (en paralelo; en cada uno, el ejecutor y el revisor en serie)

| Grupo | Pieza | Capítulos | Caracteres |
| --- | --- | --- | --- |
| G2-a | `02-Pruebas` | U-N5.1. U-N5.2. U-N5.3 | 170.440 |
| G2-b | `02-Pruebas` | U-N5.4. U-N5.5 | 228.720 |
| G2-c | `02-Pruebas` | U-N5.6. U-N5.7. U-N5.8 | 255.742 |
| G3-a | `03-Desarrollo-Tradicional` | 00-Como-Leer. U-N7.1. U-N7.2. U-N7.3. U-N7.4. U-N7.5 | 280.440 |
| G3-b | `03-Desarrollo-Tradicional` | U-N7.6. U-N7.7. G3-Pruebas | 128.695 |
| G4-a | `04-Agentes` | U-N11.1. U-N11.2. U-N11.3. U-N11.4 | 291.285 |
| G4-b | `04-Agentes` | U-N11.5. U-N11.6 | 134.212 |
| G5-a | `05-Desarrollo-Con-SDD` | U-N8.0. U-N8.1. U-N8.2. U-N8.3 | 245.145 |
| G5-b | `05-Desarrollo-Con-SDD` | U-N8.4 | 93.206 |
| G6-a | `06-Capa-IA` | 00-Como-Leer. U-N12.1. U-N12.2 | 230.426 |
| G6-b | `06-Capa-IA` | U-N12.3. U-N12.4 | 206.530 |
| G6-c | `06-Capa-IA` | U-N12.5. U-N12.6 | 237.946 |
| G6-d | `06-Capa-IA` | U-N12.7. U-N12.8 | 175.877 |
| G6-e | `06-Capa-IA` | U-N12.9 | 200.973 |
| G7-a | `07-Aplicaciones-Moviles-UICascaron` | U-N13.1. U-N13.2. U-N13.3. U-N13.4 | 277.595 |
| G7-b | `07-Aplicaciones-Moviles-UICascaron` | U-N13.5. U-N13.6. U-N13.7 | 244.743 |
| ENT-a | `Complemento-Entorno` | U-N6.1. U-N6.2. U-N6.3. U-N6.4. U-N6.5 | 297.073 |
| ENT-b | `Complemento-Entorno` | U-N6.6 | 51.631 |
| MAP-a | `Complemento-Mapas-Y-GIS` | U-N9.1. U-N9.2 | 153.704 |
| MAP-b | `Complemento-Mapas-Y-GIS` | U-N9.3 | 147.638 |
| MAP-c | `Complemento-Mapas-Y-GIS` | U-N9.4. U-N9.5 | 248.694 |
| INT | `Integracion/ID-1` | id1-i1 (construir desde un clon limpio), PdC-4 sobre id1-i2, EJ-N4.12 (guía 1, U-N4.5) | — |

**Lo que no puede faltar:** la lista de trabajo de cada pieza es su `Notas/Pendientes-Presidencia-*.md` (secciones «Para la 1328»). El grupo INT toma las tres filas de `BR/Integracion/ID-1/Notas/Pendientes-Presidencia-ID.md` y no toca nada de lo que construyen la 1157 y la 1158.

**Lo que esta fase no hace:**
- el enlace de B con `id1-i3` a `id1-i5`: lo pone la presidencia al cerrar la 1157 y la 1158;
- nada con modelo: `guias-ia-modelos` se borró al cerrar la 1154, y lo que lo pida queda SIN VERIFICAR;
- el emulador, salvo que un grupo lo necesite: entonces se pide el turno kvm de 3 CPU y 7 GB (carta 039).

**Estimado:** 3180 (tarifa medida de 130 por grupo de ejecutor y revisor, y 40 por barrido; 22 grupos y 8 barridos). Lo carga la presidencia.

**Al terminar no queda nada encendido.**
