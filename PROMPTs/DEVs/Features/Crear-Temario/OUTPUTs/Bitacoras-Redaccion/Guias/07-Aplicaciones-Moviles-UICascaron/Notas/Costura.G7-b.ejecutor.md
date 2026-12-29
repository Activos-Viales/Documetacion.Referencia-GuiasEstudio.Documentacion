Método: ejecutor de corridas (carta 039 §2.1; despacho 1328) · 2026-12-09 20:2x–20:55 · G7-b: U-N13.5 a U-N13.7

# Costura G7-b · ejecutor

| Pendiente | Estado |
| --- | --- |
| P0 · EJ-N13.7 §7 (0.1.3) | Hecho, sin volver a correr: con `g7emu-1155/` (logs, `ev/`, volcados de Diagnóstico) y la transcripción del agente «emulador EJ-N13.7» (`wf_34e8c99f-67a`). Trae qué se corrió, pasos y capturas, órdenes del lector con rodeo, diferencias, H4 y salida. No faltó ningún dato. Además, L32 y §3 paso 1 de la SALIDA, H4 en §5 y README |
| P0 · T-N13.5.3 parte 4 | Cita §7 como corrida; rodeo declarado tras la adaptación. Trampa 2: el SIN VERIFICAR sale (la recuperación está en §7.4 y §7.6.2) |
| P1 · T-N13.5.1 | Remite a §7.3, pasos 1 a 6; §3 queda para la 0.1.2 y las capturas 1 a 4 |
| Rodeo (consulta 48) | Texto de la decisión en T-N13.5.3, §7.3, §7.5 y README. Sin nombrar el repo privado; R-0012 sólo en esta nota |
| Paso 1 con token (EJ-N13.6/7) | Alineados a `Insumos-UICascaron.md`: dos variables. Sale `dotnet nuget add source` de EJ-N13.6 §3 y de T-N13.5.4; el párrafo del texto plano pasa a `contenedor.sh` L18-L19, L44 y `nuget.config` L21-L22 (`v0.1.3`, abiertos); sale la fuente de Learn. **Riesgo:** sin la fuente, no se sabe cómo `dotnet new install` del host llega a GitHub Packages (sin token: SIN VERIFICAR) |
| EJ-N13.14 · H7 | Corrido: 401, `invalid_token`, «The token expired at…». Token firmado aparte con la clave de `user-jwts`, que no acepta fechas con `Z` («could not be parsed»): el primer intento dio 400 y no cuenta. Control vigente: 200. Tabla de 6.3 |
| EJ-N13.14 · H8 | Corrido: 500, `InvalidOperationException` «El token no trae «sub»…». Control con `sub`: 200. T-N13.6.5 y antipatrones de 6.3 |
| EJ-N13.14 · H3 | Corrido el `docker run` del README, con escritura, sobre una copia con la estructura del repo y sin `-it`: 10 de 10, 201/200, un registro. Quedan `bin/`, `obj/` y `envios.db` (más `-shm` y `-wal` mientras corre). Punto 6 |
| `envios.db` a `.gitignore` | Hecho: `EJ-N13.14/.gitignore` con `envios.db`, `-shm` y `-wal`; `check-ignore` rc 0 en los tres y rc 1 en `Program.cs` |
| Tres órdenes en SALIDA | Hecho: base nueva, espera y `kill` del paso 6, más espera y `kill` del 4, marcadas «del guion; no imprime» (`g7-1155-n136/correr.sh`). Sin CR perdidos |
| EJ-N13.10 · H4 | Las tres órdenes van en §3. Corrida sobre una sola copia, sólo con git, patch y diff, sin la compuerta (§6 «Una sola copia»): antes del `rm -f`, `diff -rq` nombra `.orig`; después, rc 0. Fuera el SIN VERIFICAR del punto 1 |
| EJ-N13.10 · H8 | GNU patch 2.8. Al aplicar dice «Hunk #1 succeeded at 17 (offset 2 lines)» y deja `.orig` limpio (`cmp` rc 0); al deshacer, el `.orig` tiene el error. Punto 5, sin condicional |
| Fuera de la lista | El README de EJ-N13.6 decía «no se escribe código a mano», y el paso 5 es Python (aplicación de U-N13.5): corregido |

**Turnos:** 1449 y 1470 (i9dev, prioritario 2/4), terminados. El 1449 estuvo unos 13 min en cola. Sin emulador ni kvm. `docker ps --filter name=guias-`: ninguno mío.

**Para G7-a o el barrido (no se tocó):** la SALIDA de EJ-N13.1, §3, también trae `dotnet nuget add source`.

**Para el revisor:**
- el bloque de T-N13.5.4 difiere de EJ-N13.6 §3 sólo en comentarios, como antes;
- el `diff` de §7.3 es igual al del capítulo (comparado);
- `wc -m`: U-N13.5 71.323 (−80), U-N13.6 110.134 (+460), U-N13.7 64.033 (+367).

**Borradores:** `scratchpad/g7b-1328/`.
