Método: ajustador de hashes y revisor (carta 035 §1.2), fase 1324 · 2026-12-09

# Costura 2 · revisión

**Veredicto: OBSERVADA** (una sola observación, de forma, en `RG/`).

**Hashes.** Script con 95 reglas verificadas: 91 líneas de 22 capítulos (`Notas/diffs/hashes.1324.diff`). Último commit de cada carpeta: `aa7a889`, `264647b` (EJ-N1.2, N1.7, N2.8, N2.13, N4.1 y N4.2) y `73a6603` para `Directory.Packages.props`. El `883da15` de EJ-N2.14 corresponde y queda. Los `<!-- presidencia: revisión del commit… -->` de U-N2.2, U-N2.5 y U-N2.6 pasan al hash. **Quedan como «revisión pendiente» hasta el commit** (cambios sin commit): EJ-N3.3 y EJ-N3.16 (U-N3.1, U-N1.4 L699, U-N1.0 L146 y L377) y EJ-N4.13 (U-N4.4 L23). Fuera de la carta, sin tocar: las 8 `revisión \`<rev>\`<!-- etapa 6 -->` (U-N3.2 a U-N3.6 y U-N4.5; con el commit, todas `aa7a889`, salvo EJ-N3.6, que queda pendiente) y el `264647b` de U-N1.0 L73 y L377 (fijado para las líneas).

| Pendiente | Comprobado |
| --- | --- |
| U-N3.1: alta por `curl`, `[Required]`, `rn9999` | Hecho; L396-L408 = EJ-N3.3, paso 11 |
| U-N3.1: tramo sin código (opcional) | SIN VERIFICAR: correcto |
| U-N3.2 H4, H6b, H3 y H12 | Hecho; paso 11 [200, 401], L298 y `SALIDA.md` L52 concuerdan; L530, L898 y L1271 citan los pasos 12 y 13 |
| EJ-N1.20, pasos 2 y 7 | Hecho; `unset ConnectionStrings__Tramos` en `SALIDA.md` L364 y U-N3.1 L599 |
| EJ-N1.20, la espera | No hecho («si se decide»): correcto |
| U-N4.4 L359, EJ-N4.13 | Hecho; la copia de `AltaDeTramo.razor` (L279) = `RG/`; la frase, con el catálogo v1 (§5.2) y §4.3 («Ripio», inválido) |

**Marcas.** Ningún «pendiente de corrida» en la guía; nada de presidencia ni de ola en U-N3.1, U-N3.2 y U-N4.4 (siguen los de U-N4.3 L1634, de la 1147).

**Bitácora en `RG/` (la observación).** Las `SALIDA.md` nuevas nombran la fase en 16 líneas de 5 archivos: «fase 1324» en los títulos «Corridas que se sumaron después», en las filas 11 a 17 y en un comentario del código de comprobación de EJ-N3.6 (L387 del diff). El repositorio confirmado no tiene ninguna. **Antes del commit:** quitar «fase 1324» y dejar la fecha y la hora, que ya están.

**Otros.** `Ejemplos/Ejemplos.sln` y `Ejemplos/README.md` tienen cambios sin commit ajenos al ejecutor. `docker ps --filter name=guias-` sólo muestra `guias-g2a-n59-*`, de la guía 2. El `docker exec` en el contenedor del turno 1225 se hizo dentro del turno: anotado, sin falta de cómputo.
