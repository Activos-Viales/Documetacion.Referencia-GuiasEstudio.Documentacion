Método: aplicador del capítulo (carta 019 §2.5; despacho 1215, pieza 4; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: aplicación de U-N4.8 (cap. 41)

# U-N4.8 · Aplicación

**Caracteres finales (`wc -m`, antes → después):** apertura 3.270 → 3.624; T-N4.8.1 580 → 580; T-N4.8.2 17.228 → 18.887 (dentro de 11.000-26.000); T-N4.8.3 491 → 481; archivo 21.569 → 23.572 (+9,3 %, regla 12).

**Aplicados** (cada cita, abierta el 2026-12-09 y comparada con el código en `1f02f40`):
- H1: párrafo de la colección en el segundo concepto (`Visible`, L20; vaciar y llenar, L90-L91; `CollectionChanged`), par «bueno» y pista de la pregunta 1. Cambié la cita: la de `MS-BIND` unía con «…» dos frases de un aviso sobre hilos. Va el resumen literal de la clase en `MS-OC` (página oficial de la API).
- H2: «qué modelos sí (WebAssembly autónomo y Hybrid)» y la fila de la tabla en «Qué es», con la conclusión literal de `MS-HOST`.
- H4: L85 → L84 en los dos lugares (verificado: L84 es `AddCommand`).
- H5: la regla de nombre con su cita (`MS-RC`), sin SIN VERIFICAR. Se suma a «Fuentes».
- H6: ancla `MS-CB` en la fila de `x:DataType`; se suma a «Fuentes».
- H7: pregunta 5 cambiada por la del ejemplo («¿de dónde salen los datos?»), con pista.
- H8: sale la historia del texto. En EJ-N4.15 queda «las capturas de `evidencia/` son de una revisión anterior y no muestran este código»; sale el antipatrón de las capturas y la mitad de la casilla. Queda acá: capturas de `evidencia/2026-09-12-maui/` tomadas en `10ce735`, antes del cambio de nombres (`946d023`, `e9dea2a`); en EJ-N4.16, último cambio de `Demo/` en `820541c` (2026-11-02), y su `README.md` registra corridas de sus autores que esta guía no repitió.
- H9: nombre completo y sigla la primera vez (`MS-HOST`, `MS-MVVM`, `MS-OBS`, y las tres nuevas); C5 explicado con remisión al marco (verificado en el marco, §3).
- H10: frase de `partial`, con la cita de `MS-OBS` (la clase es `sealed partial`, L14). «partial» va al glosario común.
- H11: cabecera de T-N4.8.3 con id, estado y remisión.
- H12: «Antipatrones (criterio de esta guía)».

**Rechazados:** ninguno.

**Pendiente de corrida (H3, para la presidencia):** EJ-N4.15 y EJ-N4.16 no tienen `SALIDA.md`; G2 sigue abierta. Hace falta una `SALIDA.md` de lectura en `RG/Ejemplos/01-Clean/` para cada uno, sólo con `git` (`clone`, `checkout`, `ls`, `grep -n` de las líneas de las tablas; para EJ-N4.16, `git grep -E 'ObservableObject|BindingContext'` sobre `Demo/`). Después, las órdenes de la parte 4 se reemplazan por las de la `SALIDA.md` (regla 11) y EJ-N4.16 suma las suyas. El texto no se tocó en eso.

**Para la presidencia:**
- La errata de EJ-N4.17 (cuenta de 97 A CONSTRUIR) todavía no está en EXP2.
- El clon local de `LE/` está 18 commits detrás de `origin/main`.
- `SIN VERIFICAR` queda una vez: la versión de MAUI que pone el workload.
