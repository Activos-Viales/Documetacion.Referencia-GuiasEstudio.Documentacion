# Cohesión · lector · guía 1, tramo 8 de 12

Leídos U-N3.3 y U-N3.4 enteros; antes, `TR` §1-§2, `PLAN` §4.2, los cruces y los pendientes de G1.

**Los tres más graves:** filas 1, 2 y 3.

| # | Tipo | Dónde | Cita | Propuesta |
|---|---|---|---|---|
| 1 | NE | U-N3.4:L144, L839 | «`AddRoles` (línea 37)», «64 a 72», «87 y 88», «110 a 113»; «línea 70» | El bloque es igual al archivo de `RG/` (`diff` vacío), y ahí son 38, 65-73, 88-89, 111-114 y 71: `aa7a889` sumó un comentario. Corregir (los `diff` de L693 y L952 son de antes) |
| 2 | NE | U-N3.4:L2137 | «EJ-N4.12 … todavía no tiene salida» | Su `SALIDA.md` existe (`73a6603`, `dbde341`). Remitir a ella, también en L2121 |
| 3 | PEND vigente | U-N3.3:L634, L1493; U-N3.4:L32, L725 | EJ-N3.7, EJ-N3.10 «Ext pendiente» | `git ls-tree origin/main` del clon de Lab-Documentos (sin fetch): 0 archivos en `Guides/RestAPI/`. Por la decisión de la 1214, salen. Al crítico |
| 4 | VOC | U-N3.3:L14, L39, L67, L100, L597 | «la política por omisión» | U-N3.4:L803 la llama «de respaldo» y reserva «por defecto» para `DefaultPolicy`; unificar (PEND 1214; U-N3.2, 16 veces) |
| 5 | VOC | U-N3.3:L8; U-N3.4:L8 | «perfil C (acceso…)» y «tradicional (B) o SDD (C)» | Misma letra para el perfil y el método; decir «método C» |
| 6 | PAR | U-N3.4:L146-263 | `Program.cs` completo, 6.716 car. | 96 de 116 líneas iguales a U-N3.3:L102-207: basta el `diff`, como en L1159 |
| 7 | PAR | T-N3.3.2 63.190; T-N3.4.1 48.949; T-N3.3.1 41.219; T-N3.3.3 33.645; T-N3.4.3 31.884; T-N3.4.4 31.295 | más de 30.000 | Las pruebas completas (p. ej., U-N3.3:L1119-1317) pueden remitir por ruta |
| 8 | NE | U-N3.4:L4, L1042 contra L1070 | «niveles 3 y 4, sin fuente en el Plan» | Luego cita el Plan para los dos: «sin marca PPS» |
| 9 | NE | U-N3.3:L544, L1382 | «la salida no trae la que la deshace»; «…» en 7.7 | Las órdenes no están en `SALIDA.md` (`grep 'cp '`: 0), aunque su L28 dice «`cp` lo deshace»: a `COH/Corridas-Pendientes.md` |
| 10 | NE | U-N3.3:L552; U-N3.4:L1382 | «aquí llevan el proyecto y el de arranque de su paso 2» | «La `SALIDA.md` las abrevia; aquí van completas» |
| 11 | NE | U-N3.3:L2145 | «[ ] El texto dice «criterio del material»…» | Control del autor: quitar |
| 12 | VOC | U-N3.4:L1634, L1764 | clase `Reclamos` | La prosa dice *claim*. Falta una línea que diga que son los *claims* |
| 13 | NE | U-N3.3:L22 contra U-N3.4:L21 | `postgis:18-3.7` sin marca / «digest: SIN VERIFICAR» | Misma marca en los dos (PEND 1214) |
| 14 | NE | U-N3.4:L1050 | «en el servidor [8]» | [8] sin decir qué es (L2113 sí) |
| 15 | NE | U-N3.3:L587, L1507, L2103; U-N3.4:L735, L1001 | «¿Cuándo no aplica?» con la respuesta | Plantilla (117 en 35 capítulos) contra carta 026 L10: al crítico |
| 16 | NE | Fuentes, U-N3.3 y U-N3.4 (9) | «`RG/Ejemplos/…`» | `RG/` sin explicar: ruta relativa |

**REM.** Cada `](#id)`, buscado con `grep -rl 'id="<id>"'` en `BR/Guias/`, resuelve salvo `#mr-escenarios` y `#mr-contextos`, que están en `01-Marco-De-Referencia/` (armador).

**REP.** Sin hallazgos: MAUI, claves y secretos se remiten.

**PEND (1214, 1236):**
- Reenvío de la cookie: hecho (paso 8); la subcadena, sin revisar.
- `Secure`: hecho (paso 9). `WWW-Authenticate`: queda como desvío declarado (L577).
- Etiqueta de la prueba: hecho («(por defecto)» en `RG/` y en L898).
- EJ-N1.22 en `Ejemplos.sln` y `README.md`: hecho.
- Comentarios de `Program.cs` de EJ-N3.9 y bloque copiado: hecho (`diff` vacío).
- Paso 7.7: vigente (fila 9). «Por omisión», digest y EJ-N3.7/EJ-N3.10: vigentes (filas 4, 13 y 3).

**V1 y 1397.** `grep` de «SDD estándar», «estándar de la industria», «del PO», «quien pidió», «ID-1», «I5» y «PdC»: 0 en los dos capítulos.
