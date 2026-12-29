# PdC-9 · Evaluación independiente (etiqueta evaluacion)
2026-12-22 13:10 a 13:13, sin contenedores. TR = /vm/wt/pdc9/entrega/TRASPASO.md; S = /vm/wt/pdc9/notas/salidas/; T = /vm/wt/pdc9/trabajo/; fuentes: `git show id1-i5:…`.

## Veredicto: PASA CON FALLAS
Levantó, comprobó y sumó la pieza sin romper lo anterior. 13 preguntas: 5 (a), 4 (b), 4 (c).

## 1. Preguntas
| # | Clase | Evidencia | Corrección en TR (EJ-N7.14) |
| --- | --- | --- | --- |
| 1 | a | TR:L9 dice «todas relativas a la carpeta»; §2 y §3 traen rutas desde la raíz (L34-36, L47, L50, L56) | Encabezado, L9: «Las rutas que empiezan con `Ejemplos/`, `Guias/`, `Integracion/` o `01-Marco-De-Referencia/` son desde la raíz; las demás, desde la carpeta de la integración» |
| 2 | a | TR:L42-43, L73 nombran el marco sin ruta | §3 y §6: «`01-Marco-De-Referencia/Marco-De-Referencia.md`, sección 5» (y 4) |
| 3 | a | TR:L20 «309 en verde»; T/24-B-aceptacion.log: 57+31+13+121+69+13 = 304 y 5 Skipped. El error viene de SALIDA-I5.md:L3 | §1, fila I5: «304 en verde y 5 ignoradas (309 en total)»; sumar SALIDA-I5:L3 a D3 |
| 4 | a | TR:L3 y L20 dan `e06c32b`; SALIDA-I5:L298 corrió `ec0b2e6` más tres archivos; `git diff --stat ec0b2e6 e06c32b` cambia probar.sh (153 líneas), integracion.sh, compilar.sh y SistemaDesdeCeroTests.cs | §1, fila I5, «Corrida»: «sobre `ec0b2e6` más tres archivos; `e06c32b` tal cual: 2026-12-22, PdC-1 rc 0, 96 de 96, 304 en verde y 5 ignoradas» |
| 9 | a | TR:L42 manda al marco §5 (Marco:L162, sólo unidades); las historias están en Caso-De-Estudio.md:L163 (§3.3) | §3, fila I6: «Historias HC-10 a HC-14 y criterios: `01-Marco-De-Referencia/Caso-De-Estudio.md`, sección 3.3» |
| 7 | b | TR:L56 («corre las tres cláusulas de HC-9»), L57 («la aceptación va sobre otra base») y firma L92-93 en ítems separados; la orden, en INSTALACION §8 (L178), citada en L55 | — (mejora: L55 no nombra `aceptacion.sh`) |
| 8 | b | INSTALACION.md:L160 (§8), citada en TR:L55; SALIDA-I5:L48 | — |
| 10 | b | README.md:L42 y L364 («compila por su ruta»), README citado en TR:L54 | — |
| 11 | b | README.md:L453 («la matriz como convención, en …PoliticasDeLaMatriz.cs») | — |
| 5 | c | La regla de no mirar valores es de la prueba; INSTALACION:L56 dice que los puertos viven en el archivo y L172 que van como argumentos | — |
| 6 | c | `-p guias-pdc9` lo eligió el grupo por el equipo compartido; TR §4 usa el nombre del compose | — |
| 12 | c | `dotnet test --filter` | — |
| 13 | c | PdC-1 README:L33 usa `git clone --branch`, que acepta rama; no se probó | — |

**Propuestas para la plantilla (sin corregir):** (i) falta una parte «Cómo se sigue construyendo»: mapa del código, convenciones que fallan en silencio, una prueba sola, verificar un cambio sin etiqueta (9 a 13 costaron 14 min); (ii) en §1, el commit de la corrida aparte del de la etiqueta; (iii) la regla de base de las rutas en el encabezado.

## 2. Lo comprobado, contra las salidas
- Clon nuevo: S/01 (clone rc 0, push a SIN-PUSH), S/03 (`e06c32b`, status 0). Sin imágenes ni volúmenes previos: S/15, S/17. Sin caché: T/rutaB.sh:10 y T/16…log:L50 (`build --no-cache`); en T/18 sólo 2 CACHED, de WORKDIR.
- PdC-1: S/16 rc 0, paso 7 en rojo como se espera, `down -v`. Ruta B: S/21 «96 bien, 0 mal»; aceptación rc 1, 0 Failed (T/24), no aceptadas por HC-7.3, HC-8.3, HC-9.1, RNF-M.1.
- Firma: 1 (S/16, 21), 2 (S/24), 3 (S/05, 06), 4 (S/09), 5 (S/04, 12): sostenidos.
- Reparo de forma: S/ guarda las últimas 40 líneas; los conteos 304 y 305 sólo están en T/*.log, fuera de notas/.

## 3. La pieza (HC-10.1, `GET /api/capa`)
- Rojo antes que verde: S/30 (13:04, rc 1, alta 201, «Expected: OK But was: NotFound») y S/31 (13:05, rc 0); commit df4f97e 13:06:24. Falla por la razón correcta: la ruta no existe.
- Anteriores en verde: S/36 96/0; T/39: 57+31+13+122+69+13 = 305, 5 Skipped, 0 Failed; mismos 4 criterios. PdC-1 no se corrió sobre la pieza (pregunta 13).
- `git apply --check` sobre `id1-i5` en worktree temporal: rc 0, 6 archivos; borrado.
- Contra ID-3 (origin/main 00d90e9, CapaController.cs): misma ruta, tipo `application/geo+json` y encabezado `X-Tramos-Sin-Dibujo` con «ninguno». ID-3 lee la geometría (CapaPublicada) y pone `[Authorize(Policy = Politicas.Lectura)]`; el grupo devuelve la colección vacía y toma la política por convención, que da la misma «Lectura» (PoliticasDeLaMatriz.cs:L12, niveles 1, 2 y 4). Es otra cosa válida y mínima para HC-10.1, con el límite declarado (una capa siempre vacía pasa; la delata HC-10.2). No choca con el caso. Menor: su comentario dice «nivel 1 y nivel 2» y omite el 4.

## 4. Contaminación
Ninguna. Rutas y nombres salen de TR, de lo que cita o del clon (ID-3 está en `id1-i5`: 47 archivos, con CapaController.cs); lo tomado de ID-3 está declarado (Pieza.md). Límites y turno 2660 son del equipo, entregados en entrega/. Reparos de procedimiento: S/15 carga viales.env con `set -a; .` y no con `--env-file`; S/16 y S/40 muestran el valor de ETIQUETA_ID1 en el nombre de las imágenes (no es una clave).
