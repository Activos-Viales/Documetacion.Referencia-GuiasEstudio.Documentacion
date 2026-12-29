Método: ejecutor del capítulo (carta 019 §2.2; despacho 1149)
Fecha-hora: 2026-12-09T11:20-03:00
Quién: ejecutor de U-N5.1 (fase 1149)

# U-N5.1 · Ejecución

**U-N5.1 no tiene nada que correr** (despacho: «U-N5.1: nada»). Ningún AC; la sonda de versiones va aparte, en `Notas/Sonda-Versiones.md`.

| Ejemplo | Estado | Dónde | Revisión | SALIDA.md |
|---|---|---|---|---|
| EJ-N5.1 | E, se anuncia sin código | `LE/`, `59399ba` (despacho) | no se vuelve a correr | — |
| EJ-N5.7 | AC, se anuncia sin código; lo construye U-N5.2 | `RG/Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto/` | — | lo deja U-N5.2 |
| EJ-N1.13 (T-N5.1.4) | E de la cadena, ya corrido | `RG/Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/` | `aa7a889` (último commit que lo toca; HEAD `95c5fdd`, rama `construccion/escritura`; sin cambios locales) | `…/EJ-N1.13-Alta-De-Tramo/SALIDA.md` (2026-12-09, 03:27 y 10:18) |
| EJ-N1.17 (T-N5.1.4) | E de la cadena, ya corrido | `RG/Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/` | `aa7a889` (ídem) | `…/EJ-N1.17-Alta-Esquema-Clasico/SALIDA.md` (2026-12-09, 06:53) |

**Turnos:** el único es el de la sonda, 1227 (prioritario, i9dev, ≈ 0,06 h, terminado). Ninguno para el capítulo.

**Resultado de la sonda que importa a las otras mesas:** `Microsoft.Playwright.NUnit` 1.62.1 no está en nuget.org (registro, lista de versiones y `dotnet restore` con NU1603). El props no cambia (1.62.0) y **EJ-N5.11 pasa a la 1221**, como manda el despacho. NUnit.Analyzers 4.7.0, coverlet.collector 6.0.4 y Appium.WebDriver 8.0.0 van a la tabla de versiones con su fecha, sin tocar el props.

**Al terminar:** `docker ps -a --filter name=guias-g2a` vacío y sin volúmenes `guias-g2a-*`: no quedó nada encendido.
