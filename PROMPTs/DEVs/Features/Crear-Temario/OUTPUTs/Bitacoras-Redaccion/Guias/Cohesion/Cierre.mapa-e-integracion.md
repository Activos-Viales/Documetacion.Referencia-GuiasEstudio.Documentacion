Método: aplicador del mapa, los anexos y la integración (armador «mapa» por D17) · 2026-12-10 · Decisiones D17, D18 y D29 · Diff: `Cohesion/diffs/cierre-mapa-e-integracion.diff` (12 archivos)

# Cierre: mapa, anexos e integración

## D17 (R8) · `Piezas/02-Mapa-Conceptual/`
- Los 5 `[U-N13.8](#u-n13-8)` pasan a «U-N13.8 (A CONSTRUIR)», sin enlace: `Estoy-Aca-Que-Aplico.md`:L82, L127, L173, L176; `Rutas-De-Lectura.md`:L273. `grep 'u-n13-8'` en la pieza: 0.
- `Rutas-De-Lectura.md`: «Son siete» → «Son ocho» (L19); fila 8 en la tabla de guías y `U-N14 | Guía 8` en la de ids, para que la cuenta cierre; RL-1 y RL-2 suman la 8 «si trabaja en equipo con SDD», como `ART` 2.1.3 §4.3.2 (L446-L447).
- `RG/Ejemplos/README.md`: fila `` `08-SDD-En-Equipo/` | 8 · SDD en equipo `` tras la de `07-Movil/`.
- Hallazgo, fuera de D17: `02-Mapa-Conceptual/README.md`:L72 describe el título de LG-MAP: «siete guías, dos complementos y 91 unidades». Es la lámina: va al armador (lámina), no se tocó.

## D29 · `Piezas/Anexos/Glosario.md`
Con la definición de T-N2.9.4 (`U-N2.9.md`, §2) y remisión a ella: anomalía de serialización, fallo de serialización (SQLSTATE 40001), lectura fantasma, lectura no repetible, lectura sucia y nivel de aislamiento («no es» la atomicidad, como dice la sección). La «serialización» que ya estaba (T-N3.1.1) suma el ámbito «(en la API)», por la regla de un sentido por entrada. SQLSTATE ya estaba, con su dueño T-N1.4.3: no se duplicó.

## D18 · `RG/Integracion/`
- Salen los 22 «<!-- etapa 6»: `grep -rn 'etapa 6' Integracion/` da 0. Lo que pedía cada uno (enlace pendiente) está en `BR/Integracion/ID-1/Notas/Cierre.etapa6.md`, `ID-2/…` e `ID-3/…`.
- PdC-6 (sin carpeta en `BR/Integracion/`): `Pruebas-De-Concepto/PdC-6-Dos-Metodos/README.md`:L27 pedía dos enlaces, a T-N8.1.1 y a U-N3.2.
- `PdC-3.Tramos.Autor.Tests.csproj`:L4, «(NI §6; ART §7; HC-8)» → «(HC-8)». Con el mismo criterio (regla 1), `PdC3Tests.cs`:L24 deja «según NI §6», que V1 no marcaba. Son comentarios: no cambian la compilación. Anotado en la nota de ID-1, donde están las de PdC-3.
- Total aplicado: 28 del relevamiento, más el de `PdC3Tests.cs`.

## SIN VERIFICAR
`Cierre.vis.md` («No abiertas: Ninguna») no deja fuentes sin abrir, y el mapa y los anexos no citan URL (`grep -o 'https\?://'`: 0). No se marcó nada.

## Corridas
Ninguna nueva: V1 a V9 después del cierre ya están previstas (orden 3). Nada a `Corridas-Pendientes.md`.

Sin BLOQUEO. No se tocaron `ART` ni los archivos protegidos. No hubo commit.
