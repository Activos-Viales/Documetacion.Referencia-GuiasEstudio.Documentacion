Método: revisor de costura (carta 039 §2.2; despacho 1328, G2-c)
Fecha-hora: 2026-12-09T21:4x-03:00
Quién: revisor G2-c (U-N5.6 a U-N5.8), sin cómputo

# Costura G2-c · revisión

**Veredicto: OBSERVADA** (puntos 1 y 2, para la presidencia).

**Remisiones.** Las anclas `#t-n5-…` y `#u-n5-…` de los tres capítulos existen en la pieza.

| Pendiente | Comprobación |
| --- | --- |
| EJ-N5.9, TC-201 | Hecho. `matriz.psv`, `AltaDeTramoCriteriosTests.cs`, `.env.example` y `compose.yaml`: iguales a `RG/` (comparación por bloque) |
| EJ-N5.9, `VERSION_DEL_CODIGO` | Hecho. Ver el punto 2 |
| Fallas A, B, C y el filtro `Historia=HC-2` | BLOQUEO, turno 1481. El capítulo rotula la salida como de la corrida anterior y deja SIN VERIFICAR HC-2.1 y el filtro (L778 y L1217) |
| `Definicion-De-Terminado.md` | Hecho. Los 6 puntos coinciden con `Final-Plan-Trabajo.md` L1555-L1566, que abrí. La copia es igual |
| EJ-N5.14, paso 5 | Hecho. En U-N5.7 no queda SIN VERIFICAR, y la fila del anexo (L1320) nombra los pasos 2, 3 y 5 |
| EJ-N5.10, sin corrida | Hecho. El guion, `sesiones.psv` y `defectos.psv` son iguales a `RG/` |
| EJ-N5.12, «En una rama» | Hecho. `grep` da 0 en `RG/` |

**Código copiado.** Los 23 bloques que copian un archivo de `RG/` son iguales. Los extractos de salida están en su `SALIDA.md`.

**Correcciones de forma (Edit).**
- U-N5.8, L23: decía «A CONSTRUIR, se completa en la guía 5», pero EJ-N8.9 ya está construido y corrido (`a9d26fc`, su `README.md` L5 y L11). Ahora remite a EJ-N8.9 (guía 5) y a [U-N8.4](#u-n8-4), cuya ancla existe.
- `RG/…/EJ-N5.9/SALIDA.md`: saqué la bitácora de la prosa y de la columna «Corrida»: «fase 1328/1149», «Turno 1446» y la frase del turno 1481. Ahora dice «vigente» o «fallas»; las salidas literales no cambian, y el `grep` da 0.

**Para la presidencia (no es de forma; no lo toqué).**
1. **EJ-N5.7, cambiado por G2-a, deja a EJ-N5.12 y U-N5.8 desfasados de `RG/`.** Hoy `TramoIncompletoTests.cs` tiene 2 pruebas. En cambio, el `README.md` (L65) y la `SALIDA.md` de EJ-N5.12 (L132-L136 y L281-L296), además de U-N5.8 (L26, L178-L182, L367-L379, L394, L404, L410 y L452), cuentan 3 y usan `Un_tramo_sin_codigo_no_tiene_ruta` como «falso verde real». Hay que volver a correr EJ-N5.12 con turno y decidir en qué se apoya la respuesta de T-N5.8.2.
2. **Hay bitácora en un archivo generado.** `Informe-De-Aceptacion.md` L8 dice «a9d26fc, con los cambios de la fase 1328 sin commit», y U-N5.6 L1177 lo copia. No lo edito, porque es la salida literal y el texto dice que el informe «lo repite tal cual». Propuesta: en la corrida que destrabe A, B y C, poner `VERSION_DEL_CODIGO` con el hash del commit de cierre y volver a copiar el informe.

**Menores.** En U-N5.6, la parte 6 pone como ejemplo de lo malo «101 pruebas en verde», y la corrida vigente da 102 resultados. Va a la 1163.

**Estado.** No hay contenedores ni volúmenes `guias-g2c`, ni `bin/`, `obj/`, `resultados/` o `core.*` en EJ-N5.9. La nota del ejecutor tiene 3.488 caracteres.
