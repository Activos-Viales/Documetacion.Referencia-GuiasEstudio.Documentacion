# U-N7.4 · ejecución (fase 1151)

Fecha: 2026-12-09, 14:3x. Rol: ejecutor del capítulo (carta 019 §2.2; despacho 1151).

## Ejemplos

| Ejemplo | Estado | Carpeta | `SALIDA.md` | Turno |
| --- | --- | --- | --- | --- |
| EJ-N7.9 (AC) | construido y verificado, sin ejecución | `RG/Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/` (`README.md`, `TAREAS-HC-2.md`, `SALIDA.md`) | sí: V1 a V8, campo «Tareas por capa» de la plantilla, remisiones por id, HC-2 literal; 14:35 | ninguno: no se levantó ningún contenedor (despacho, «Imágenes» y decisión 6) |

Entrada sumada al catálogo `RG/Ejemplos/README.md` (fila EJ-N7.9, estado como EJ-N7.7 y EJ-N7.8). No va a `Ejemplos.sln`. Sin commit (lo hace la presidencia).

Medidas (`wc -m`): `TAREAS-HC-2.md` 10.978; `README.md` 2.723; `SALIDA.md` 12.439.

Al terminar: `docker ps --filter name=guias-` muestra dos contenedores de la 1155 (`guias-g7-…`), no míos; no frené nada.

## Lo que sirve a la mesa de escritura

- **Historia:** HC-2 (porción A, E1, I2), texto literal del caso (paso 10 de la salida). Criterios numerados HC-2.1 a HC-2.6 en el orden del caso, con la convención de EJ-N5.9.
- **Tareas:** t1 Dominio, t2 Aplicación (punto 2 de terminado); t3 Infraestructura, t4 API (punto 3); t5 Panel, «Empieza cuando t4 está hecha»; cierre t6 (punto 1), t7 (4), t8 (6). Cada una remite por id a la guía 1 o 2 (EJ-N1.12, 1.13, 2.7, 3.3, 3.16, 4.10; EJ-N5.7, 5.8, 5.9; U-N6.1, 6.2, 6.5), comprobado contra el catálogo y el temario.
- **T-N7.4.1:** tabla de análisis funcional y técnico; trabajo técnico sin historia TT-1 (esqueleto) y TT-2 (base en contenedor), con `GJ:L70` y `L72` (público, `19fa5b9`).
- **T-N7.4.3:** `mermaid` de la porción y contraejemplo ILUSTRATIVO «repartir capas entre personas»; «cuándo no aplica»: esqueleto de la tarea 5 por referente (`PC:L341`; FPT tarea 5).
- Citas textuales del Plan tomadas de `FPT` (L452 reparto; L1555-L1567 terminado; tarea 6, L674-L677; «ramas cortas…», L660).

## Decisiones técnicas que se avisan

1. **Capas:** las cinco del Plan; la guía 1 tiene seis proyectos (`WebAPI` + `Contracts`): aquí cuentan como una capa, con remisión a T-N1.2.1 y T-N1.6.3.
2. **Punto 5 de terminado** no tiene tarea en HC-2: lo pide HC-8 (I4). HC-2 queda «aceptada y no terminada» en I2, como dice EJ-N5.9.
3. **La plantilla de historia** todavía no existe (la escribe la mesa de U-N7.3): se verificó contra la pregunta del campo en `TR` §5.
4. **V6** es una búsqueda de palabras; para que no sea fácil de pasar (R2) lleva un control: el contraejemplo da 0 de 3. Su límite está dicho en `SALIDA.md`.
5. Sin anclas `PC:L`/`PA:L` ni ids de bitácora en `RG/` (paso 12: 0).

## SIN VERIFICAR

- Render del `mermaid` de la sección 4 (sin intérprete; se captura al publicar, 1165).
