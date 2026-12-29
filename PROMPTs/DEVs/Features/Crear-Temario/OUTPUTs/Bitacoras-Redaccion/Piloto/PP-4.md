Método: análisis sin cómputo (carta 017 §1.5) · Fecha: 2026-12-08 · Quién: V-CAI
Siglas: las de la carta 002 §1 y la 017; `TR-G6` = `BR/Guias/06-Capa-IA/Trazado.md`; `MR` = `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`; `PRF` = el Profile.

# PP-4 · ¿Hace falta E8?

**Respuesta: no. Alcanza con E1 y E2** (más E4 en U-N12.7). Recomendación: cerrar PP-4 sin adoptar E8 y quitar la condición de `TR-G6:L287`. Es un juicio [E2], no una medida.

## Evidencia

1. **Lo conversacional es un canal, no una situación.** `PRF` define el escenario como «situaciones típicas» y el contexto como lo que diferencia «el tratamiento dentro de un mismo escenario» (`PRF:L29-L30`; `MR:L66`, `MR:L87`). E8, «consulta y registro conversacional del estado de un tramo», repite E1 (consulta de sólo lectura) y E2 (registro con catálogo) por otro canal (`ART:L163-L164`). Ese canal ya lo cubren C2 y CTX-EXISTENTE en todas las unidades de N12 (`ART:L1160`).
2. **Ningún tema queda sin escenario.** El criterio de `PRF:L33` es que un tema «que no se cruza con ningún escenario ni contexto sobra». Las nueve unidades de la guía 6 tienen E1 o E2 (`TR-G6:L123-L131`).
3. **E1 y E2 ya tienen la pregunta conversacional.** Para E1: «sin poder cambiarlo» (`MR:L72`), que es el estado «sin permiso» de la consola (`ART:L1206`). Para E2: «qué pasa cuando un dato no respeta el diccionario» (`MR:L73`), que es «la salida inválida es un camino normal» (`ART:L1187`).
4. **El caso deja la IA afuera.** La idea la deja «fuera de la versión» (`CT/OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md:L81`), y `ART:L1452` la ubica fuera de I0–I7. Un escenario de §2.1 es vocabulario del caso para todas las guías (`ART:L157`). E5 entró porque es una situación del caso, el relevamiento sin señal (`ART:L167`). E8 metería en el marco algo que el caso excluye (K-N12.1, `N12:L300`).
5. **La sigla ya está usada.** «E8» nombra un ítem de ENM-E (`CT/OUTPUTs/Bitacoras/Enmiendas/ENM-E-Guia-1-Sistema-De-Diseno-Y-Bundle-JS.md:L164`), una errata (`EXP2/evidencia/016-carta-version-2-1-1.md:L49`) y el rótulo de origen en la lámina de la misma guía (`CT/OUTPUTs/Laminas/LG-06-Capa-IA/LEEME.md:L31`). Ya se renombraron las etapas del CDF para no chocar con E1–E7 (`ART:L1181`).

## Lo que cambia si se cierra

- `N12:L65` y `N12:L248` ya quedaron superados por `ART:L1172` (U-N12.8 en E1 y E2). No hay que tocar nada.
- `TR-G6:L46` y `L287`, y `LEEME.md:L107`: se cae la condición «si se adopta». La cabecera de U-N12.8 y la lámina LG-06 no cambian.

## Prueba que puede reabrirla (R4)

Al escribir U-N12.8 y U-N12.9, se cuentan los temas cuya parte 3, «Aplicación por escenario», necesita una situación que no esté en E1, E2 ni E4. El umbral es 0: con 1 o más, PP-4 se reabre.

Un redactor que fuerce el encaje pasaría la prueba (R2). Por eso V-NOV revisa la parte 3 de esas dos unidades y pregunta: «¿qué situación del caso es esta?».
