Láminas del retrabajo (carta 037 §3.5; D34) · 1400 · 2026-12-10 · sin copiar a `RG/` · diff: `diffs/retrabajo-corridas-laminas.diff`

## Qué cambió (en `LAM/`)

| Lámina | Antes → ahora | SVG |
| --- | --- | --- |
| LG-ENT | pie «el trazado del complemento…» → «el complemento de entorno (capítulos U-N6.1 a U-N6.6…)»; `meta.fuentes` → `meta.pie_fuentes` (cierra el BLOQUEO 1 de los armados) | cambia |
| LG-03 | 4 «fuente» → «guía 3, «Las pruebas en la línea tradicional», 8.k»; «adaptado» → «(guía 3, T-N7.2.1)» | igual |
| LG-05 | pie → «guía 5 (U-N8.0 a U-N8.4…)»; 31 anclas | cambia |
| LG-06 | marca → «(T-N12.6.3)»; cierre → «los capítulos y temas de la guía 6» | cambia |
| LG-08 | pie → «la guía 8 (U-N14.1 a U-N14.7)»; 50 anclas → «guía 8, «La lámina de la guía»» o el tema que remite; control 15 | cambia |

Mismo alto en los cuatro SVG y PNG con `render.sh`.

## Pruebas

- Nuevo control D34 en los cinco verificadores: ni la definición (sus valores) ni el SVG citan el trazado.
- `verificar_todas.py`: 5 verdes; `--vacia`: 5 rojas.
- `plantar.sh`, en copias del scratchpad: 5 copias sin cambios verdes. Rojas: una cita plantada en cada definición, un literal plantado sólo en el SVG de LG-ENT y un ancla de LG-08 sin clave, sin tema y sin la lámina (control 15).
- `laminas_rg.py --seco` en el scratchpad: 0 BLOQUEO, 0 «fuentes» que quedan, «trazado» 0.

Turno: ninguno. No se levantó ningún contenedor. Inkscape corrió en el host, como dice cada LEEME. Sin corridas pendientes y sin fila en `Corridas-Pendientes.md`. Los capítulos no cambian.

## Para la presidencia (fuera de D34)

1. Todavía citan el trazado: LG-01 (leyenda «(trazado §6)») y LG-02 («citada en el trazado §4»).
2. LG-05 dice «Antes: → guía 3»; la guía 5 dice «La guía 3 no hace falta». En sus anclas, lo que la guía no desarrolla queda como «lámina complementaria».
3. Las anclas de LG-08 nombran `IS/Fuentes.md`.

Falta que el armador vuelva a correr `laminas_rg.py`.
