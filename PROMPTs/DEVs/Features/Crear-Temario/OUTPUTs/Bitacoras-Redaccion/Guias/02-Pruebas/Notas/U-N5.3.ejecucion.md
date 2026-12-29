Método: ejecutor del capítulo (carta 019 §2.2; despacho 1149)
Fecha-hora: 2026-12-09T11:4x-03:00
Quién: ejecutor de U-N5.3 (fase 1149)

# U-N5.3 · Ejecución

**U-N5.3 no tiene nada que correr** (despacho: «U-N5.3: no construye»). Sin turno y sin contenedores.

| Ejemplo | Estado | Dónde | Revisión | SALIDA.md |
|---|---|---|---|---|
| EJ-N5.2 | E, se cita (SQLite: mecanismo) | `LE/tests/MovilidadUrbana.ApiWeb.Tests/` (`ApiWebApplicationFactory.cs`, `LocalidadesTests.cs`) | `59399ba6678c` = HEAD de `main`, sin cambios locales; último commit de la carpeta `946d023` | no se vuelve a correr |
| EJ-N3.16 (201 y 400) | E de la cadena, ya corrido | `RG/Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/tests/…WebAPI.Tests/Api/ApiConBase.cs` | `883da15` (HEAD `95c5fdd`, `construccion/escritura`; sin cambios) | `…/EJ-N3.16-DTO-Y-Mapeo/SALIDA.md`, 2026-12-09 03:29 |
| EJ-N3.15 (matriz 200 y 403) | E de la cadena, ya corrido | `RG/Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/tests/…WebAPI.Tests/Api/MatrizNivelPorOperacionTests.cs` | `aa7a889` (ídem) | `…/EJ-N3.15-Autor-Sin-Suplantacion/SALIDA.md`, 2026-12-09 10:33 |

**Lo que sirve a la escritura (leído, no corrido):**
- **201 y 400:** EJ-N3.16 `SALIDA.md` paso 4 (detallado): `POST /api/tramos` → `201 Created` con `Location`; `GET /api/tramos` sin `ruta` → `400 Bad Request`, `application/problem+json`, `errors.ruta` (prueba `Sin_la_ruta_400`). Fallas provocadas sobre la misma prueba en proceso: pasos 6 a 8 (rc 1). Las altas inválidas del caso dan **422**, no 400 (paso 10).
- **Matriz 200 y 403:** en EJ-N3.15 `SALIDA.md` la corrida con base (paso 5) da sólo totales (WebAPI 61 de 61); los nombres de los casos (`Consultar_un_tramo(Nivel1,200)`, `Dar_de_alta_un_tramo(Nivel1,403)`, `(Nivel2,201)`…) aparecen como `Skipped` en el paso 4, sin base. La salida caso por caso, con el pedido y la respuesta (`403 Forbidden`, ProblemDetails), está en `RG/Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/SALIDA.md` (≈ L255-L325, `aa7a889`). El archivo de la matriz es idéntico en EJ-N3.11 y EJ-N3.15 (`diff` desde `class`: 0 líneas). Para mostrar 200 y 403 con salida, conviene citar EJ-N3.11; para el id del despacho, EJ-N3.15.
- La matriz también muestra un **400** del alta: el cuerpo sin `progresivaDestinoKm` (`La_autorizacion_va_antes_que_la_validacion`).
- `Microsoft.AspNetCore.Mvc.Testing` 10.0.11 en `RG/Directory.Packages.props` (L55); 11.0.0 no entra sin corrida.

**Al terminar:** `docker ps -a --filter name=guias-g2a` vacío; este rol no creó contenedores ni volúmenes.
