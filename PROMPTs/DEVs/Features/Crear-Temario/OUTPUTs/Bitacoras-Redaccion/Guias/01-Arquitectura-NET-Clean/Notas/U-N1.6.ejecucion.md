Método: ejecutor del capítulo (carta 019 §2.2; despacho 1144)
Fecha-hora: 2026-12-09
Quién: ejecutor de U-N1.6 (cap. 11), fase 1144

# U-N1.6 · ejecución

**Nada que correr.** Los dos ejemplos del capítulo (despacho, cap. 11) son E y Er: ninguno es AC ni E\*. Sin contenedores ni turno. La cadena (EJ-N1.11, cap. 5) no se reconstruye ni se edita.

| Ejemplo | Estado | Ruta y revisión | Salida |
| --- | --- | --- | --- |
| EJ-N1.6 (T-N1.6.1) | E, salida registrada | `LAB/capturas/L23-estructura.txt` (56 líneas, 2.188 bytes), repo `hdcm-dev/Lab-Documentos` (público, `VIS`). `HEAD` del clon = `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` (`main`); último commit del archivo = `203ebd7ed507643c23667293f8e4c11d1e16406a` (2026-09-20); sin cambios locales | La captura misma: `dotnet sln list`, `find src tests` y `cat MyProject.slnx`, 2026-09-18, imagen `mcr.microsoft.com/dotnet/sdk:10.0`, digest `sha256:e1ffd2a9…a64c`, **SDK 10.0.400** (no el 10.0.403 de `RG/global.json`: es salida de otra corrida y vale como tal; no se re-corre) |
| EJ-N1.8 (T-N1.6.2, contraste) | Er | `LE@1f02f40` = `1f02f402054f8b256489e875e10879852dcfc16d` (2026-11-22), repo `hdcm-dev/Lab-E2E.WebBlazor` (público, `VIS`). `git ls-tree` confirma `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` (99 líneas) y `docs/adr/0003-capas.md`; en el árbol local no existen (`HEAD` local `59399ba`, atrasado; `origin/main` local ya = `1f02f40`) | Sin salida registrada: es lectura de contraste, no se corre. El texto no puede dar un resultado de esas pruebas |

## Para la mesa de escritura

- **EJ-N1.8, lo que dice el archivo** (`git show 1f02f40:…`): ADR 0003 se titula «Capas como carpetas de un ensamblado, vigiladas por una prueba», estado «propuesta». `ArquitecturaTests` (NUnit, `[Test(Description=…)]`) trae, entre otras, `Application_SinInfrastructure`: la regla de capas la vigila una prueba que lee los tipos del ensamblado, no el compilador. Las demás pruebas (SDK de IA, funciones de sólo lectura, votos) son del dominio de ese lab: no hace falta transcribirlas.
- **La detección de la referencia prohibida ya está corrida en la cadena:** `RG/Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md`, falla 1 (CS0234, sin referencia el tipo no existe), falla 2 (`dotnet add reference` acepta `Domain → Infrastructure` con rc 0 y el error sale en el build), falla 3 (`Domain → Contracts` compila y lo ve la prueba de la capa) y `/capas` (transitividad: la WebAPI alcanza `Domain` por `Application`). T-N1.6.1 y T-N1.6.2 pueden citarla; T-N1.6.3 tiene el Panel → Contracts de la cadena (K-I.1).
- Ninguna salida nueva en `RG/`; ningún volumen `guias-` creado.
