Método: ejecutor de corridas del grupo G3 (carta 027 §2.1; despacho 1234) · 2026-12-09

# Costura G3 · ejecutor (U-N1.4 a U-N1.8)

**Corrida:** turno 1165, `postgis/postgis:18-3.7` (`guias-ej-n1-12-pg`, `--tmpfs` en `/var/lib/postgresql`, sin volumen); turno 1182, `sdk:10.0.403` en su red, 13:18:31–13:19:28 UTC. Sobre una copia de `RG/` en el scratchpad (borrada); de vuelta, sólo las `SALIDA.md`. Los dos turnos, cerrados; `docker ps --filter name=guias-` no muestra nada mío.

| Pendiente | Estado |
| --- | --- |
| U-N1.4: la sonda de 22003 y del redondeo, después de la 1233 | **Hecho.** Sección «Sonda» nueva al final de `EJ-N1.12/SALIDA.md` (S1–S5): copia de EJ-N3.3 sin `RevisarPrecision`; `1000000` da **500**, `12.3456` da **201** y la base guarda `12.346`; `numeric(9,3)` solo: `12.346` y `ERROR: 22003: numeric field overflow`. Confirma el comentario de `Tramo.cs`. Con la regla, 422 (EJ-N3.3 paso 6, ya en `RG/`). Texto: L291 con el tramo de salida y sin la marca; L548, L587 y L625 sin SIN VERIFICAR. «Lo que sirve» de `EJ-N1.12/SALIDA.md` deja «medido sobre EJ-N3.16» |
| U-N1.4 H11: «un invariante» en `Tramo.cs` de EJ-N1.12 y en el capítulo | **Hecho** («una invariante»). Las otras 26 copias de la cadena y U-N2.1 y U-N4.3 lo siguen diciendo: son de otros grupos, no se tocaron (un `sed` de la presidencia al cerrar) |
| U-N1.5 H1: la copia previa | **Hecho.** Pasos 3 y 4 de EJ-N1.13 corridos otra vez y reemplazados en `SALIDA.md` (bloque aparte, con su hora): ahora muestra `cp … /tmp/AltaDeTramoHandler.cs`. Mismo resultado (1 rojo, 7 verdes; 32 verdes). Capítulo: sin la marca; el extracto pasa a `[73 ms]` y `Duration: 94 ms` |
| U-N1.6 H3: `Domain → Contracts` sin `Atajo.cs` | **Hecho.** Paso 9 nuevo en `EJ-N1.11/SALIDA.md`: build 0, la prueba de Domain **pasa** (no la ve), `dotnet list` la muestra; al quitarla, 5 verdes. Confirma el texto. L298 con el tramo de salida; la lista de verificación remite al paso 9 |
| U-N1.6 H1: la frase de `EJ-N1.11/SALIDA.md` | **Hecho:** «en otra forma del ejemplo, con otros proyectos, lo señalaba en `Application`» (sale «sin el panel», que era falso) |
| U-N1.7: el ADR 0001 de EJ-N1.15 igual al del capítulo | **Hecho.** L15, L40 y L56 como en el capítulo (`diff` vacío contra la copia de U-N1.7); «una falla equivalente» en `SALIDA.md` L26, L34 y L154 y en `README.md` L28 |
| U-N1.8 | Nada que correr ni corregir en `RG/` |

**Sin código copiado cambiado,** salvo el comentario de `Tramo.cs` (H11), igualado en U-N1.4.

**Fuera de mi grupo, para la presidencia o la cohesión:**
- `EJ-N3.3/SALIDA.md` L61 (de U-N3.1, G6) sigue diciendo «lo midió una sonda sobre EJ-N3.16»: puede remitir a la sonda de EJ-N1.12.
- `Caso-De-Estudio.md` §4 y §8 pueden dejar el SIN VERIFICAR de la base (sonda de EJ-N1.12, S5).
- U-N1.4 L593 (una fila con el destino antes del origen escrita con SQL) sigue SIN VERIFICAR: la lista no la pide. L38 es de fuente, no de corrida.
- Para el revisor: las remisiones de U-N1.4 H6 y las de la lista son suyas; no las toqué.

Sin BLOQUEO.
