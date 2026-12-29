# U-N3.4 · Ejecución (fase 1214, cap. 30)

2026-12-09. Ejecutor (019 §2.2). Sin commit. Rutas en `RG/Ejemplos/01-Clean/`.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N3.10 (E) | no se corre: `JWT/…/ProductsController.cs:L22`, `L48`; `Program.cs:L34-L35`; `capturas/11-curl-flujos.txt` (4 líneas con 403). `LD/` en `19fa5b9`, pero `Guides/RestAPI/` sin versionar (como EJ-N3.7) | la de la fuente | — |
| EJ-N3.11 (AC) | copia de EJ-N3.9 más los niveles | `EJ-N3.11-Politicas-Por-Nivel/SALIDA.md`: 191/191 con base; 3 fallas | 1063 (volumen de root), 1064, 1065 (base), 1066 (colgada), 1081, 1085 (final) |
| EJ-N3.12 (AC, opc., ILUSTRATIVO) | copia de EJ-N3.11 más la zona | `EJ-N3.12-Autorizacion-Por-Recurso/SALIDA.md`: 197/197; 1 falla | 1085 |
| EJ-N1.22, 3.er caso | ya lo había construido la 1144; SALIDA recapturada entera | mismo resultado | 1082 |

Más 1086 (`sln add`). ~25 min.

**La forma (la heredan 3.15 y 4.12).** Niveles = roles de Identity (`AddRoles<IdentityRole>()`, sin migración nueva): `Consulta` (1), `Carga` (2), `Administrador` (4, el primer arranque). Políticas en `Contracts/Cuentas/Niveles.cs`: `Lectura` (1, 2, 4) en el controlador y `AltaYModificacion` (2, 4) en el alta; lo acumulativo va en la política, una cuenta tiene un rol. `SetFallbackPolicy` = usuario autenticado. Pruebas con base: `operador` (2) y `consulta` (1); `ClienteDe(usuario, clave)`. En Development, `CuentasDeEjemplo__Clave` crea `consulta` y `carga`. El rol viaja en la cookie: el panel lo recibe y no lo usa.

**Medido.** 403 al nivel 1 aun con cuerpo inválido (la autorización va antes que la validación); sin la política del alta, el nivel 1 escribe (201); sin respaldo, `GET /api/cuentas/sesion` da 200 `{"usuario":null}` sin cookie; con la autorización antes que la autenticación, todo 401 y el 403 desaparece. Los 403 no quedan en el registro (`Microsoft.AspNetCore` en Warning).

**Decisiones que se avisan.**
1. EJ-N1.22: no toqué el código; U-N1.10 transcribe `Program.cs` y `Tramos.cs` enteros. La falla con identidad real es el paso 8 de EJ-N3.11. Corregí «cuatro compilaciones» → cinco.
2. La e2e de EJ-N3.11 corre sobre la base vacía: el alta de nivel 2 da 422 (ruta inexistente); el 201, en las pruebas.
3. EJ-N3.12: regla de zona por cuenta (reclamo `zona`) inventada; `IConsultaDeRutas.ZonaDeAsync` nueva sólo ahí.

**Pendiente.** Digest de PostGIS: SIN VERIFICAR. HC-7, criterio 3 (panel): sin alta en el panel, pasa a EJ-N4.12. EJ-N1.22 sigue fuera de `Ejemplos.sln` y del catálogo (pendiente de la 1144, de la presidencia).

**Fuentes (abiertas, 2026-12-09).** learn.microsoft.com/aspnet/core/security/authorization/resourcebased (act. 2026-12-08): «Attribute evaluation occurs before data binding and before execution of any method that loads a resource». …/authorization/secure-data (act. 2026-12-04): «Setting the fallback authorization policy to require users to be authenticated protects newly added Razor Pages and controllers».

**Sin BLOQUEO.**
