# Aplicación · LG-ENT 2.0 (pizarra)

Aplicador de la carta 018 §3 · 2026-12-08. Sobre `Revision.md` (H1 a H8). La aplicación de la 1.1 está en `version-1.1/Aplicacion.md`.

## Hallazgos

Cada uno se comprobó contra su fuente antes de aplicarlo.

| # | Decisión | Qué se hizo | Fuente comprobada |
| --- | --- | --- | --- |
| H1 | Aplicado | La nota «Mismo SDK no es misma imagen» dice ahora: la etiqueta `sdk:8.0.425` trae hoy el mismo SDK con otro OpenSSL y otro tzdata (EJ-N6.16), y eso pide digest. EJ-N6.17 pasa a T-N6.3.2, como la prueba de `global.json`. | `N5X/README.md` E5-2 y E5-6 |
| H2 | Aplicado | T-N6.4.2: «no escrita en un archivo versionado». | `ART` §5.8.1, T-N6.4.2 |
| H3 | Aplicado | EJ-N6.7 nombra `Permission denied` y dice «con `.gitattributes` (`eol=lf`) y el bit de ejecución en el repo». | `N5X/README.md` E5-3 |
| H4 | Aplicado | T-N6.2.4: «En Windows, el motor lo fija el organismo (pregunta abierta L-3)». En «Cómo se lee», un símbolo nuevo (`ficha`, en el generador): «E = escenario · C = contexto (C1 método, C3 alcance) · DoD = definición de terminado · Tn = tarea del plan · In = incremento». Las fichas quedan como están. | `ART` §2.1, §2.2, tabla de incrementos y L-3 (§10) |
| H5 | Aplicado como nota | Paso 3 ya tiene su rama (B frente a C), y el generador admite una por paso. Las capas van como nota al costado, «Las capas 1 a 4 (T-N6.3.1)»: 1 bytes del fuente, 2 toolchain (SDK), 3 dependencias, 4 SO e imagen base, y «la falla de una capa inferior no se arregla en una superior». El tema dice «(al costado)». | `GEN:L288-L300` |
| H6 | Aplicado | Entradas sumadas. Paso 1: guía 1 U-N2.3, guía 3 (su metodología), guía 5 U-N8.3 y guía 7 U-N13.7. Paso 2: guía 1 U-N2.6. Paso 3: guía 7 U-N13.5 (sólo para los ejercicios). En el pie, RL-1 va sola, y RL-2 y RL-3 llevan lo suyo: «la guía 5 pide el paso 1 en U-N8.3» y «más el paso 2 antes de U-N12.3 y la lectura del paso 5 en U-N12.7». Se usa el texto del trazado, no la propuesta de la revisión, que perdía lo de RL-2. La decisión 7 del `LEEME` queda corregida. | `Trazado` §1 (L54-L55) y §4 |
| H7 | Aplicado | «Rama de 8 h de trabajo o menos, y 7 días corridos como tope». | `ARTIFACTs/Temas/06-…:L139` |
| H8 | Aplicado | Las fuentes del rótulo dicen «temario 2.1.1». `ART` está en la 2.1.1, y la §5.8.1 no cambió: la `Aplicacion-2-1-1.md` no la toca, y las líneas «qué es» siguen coincidiendo. El `LEEME` lista los recortes `c01` a `c05`, `r01` a `r07` y los de esta aplicación. El rótulo de la carta no cambia. | `ART` cabecera; `Integracion-21/Aplicacion-2-1-1.md` |

No se rechazó ninguno.

## Regeneración, render y verificación

- `python3 Generadores/lgent.py`: 2.400 × 8.268 px, con 162 formas, 383 renglones y 33 trazos. Antes eran 8.111 px.
- `verificar_lgent.py`, con 11 términos privados en `LGENT_PRIVADOS`: **verde en los nueve controles**. La cobertura da 27 de 27 ids.
- Render con la regla 5 (`timeout 60 taskset -c 23 inkscape`): la de pantalla, 2.400 px, tardó 6,50 s; la de impresión, 3.600 px, tardó 11,72 s. Las dos entran en los 60 s.
- Se miraron tres recortes en `recortes-aplicacion/`: `a01` (paso 3), `a02` (pie y leyenda) y `a05` (remisiones del paso 1 y temas del paso 2). No hay texto fuera de su caja ni renglones que se pisen.
- El `LEEME.md` suma la fila «2.0 (aplicación)» al «Control de cambios». También actualiza las zonas, el alto, los conteos, el tiempo de render y las decisiones 7 y del molde.

## Lo que queda

- La relación entre el ancho real y el estimado sigue [SIN MEDIR] en esta lámina, como dice el `LEEME`.
- La definición se volvió a escribir con `json.dump`, con sangría de 1. Los temas, que antes ocupaban un renglón cada uno, ahora se abren en varios. El contenido no cambió, salvo lo de arriba.
