# U-N4.5 · Escritura (fase 1214, cap. 37)

2026-12-09. Mesa de escritura (019 §2.3), voces V-NET, V-WEB, V-UX, V-EDM, V-ACA y V-NOV (`TR` §1). PL 0.4.

**Caracteres (`wc -m`).** Apertura 6.186; T-N4.5.1 28.168; T-N4.5.2 36.303; total 70.657, de los que 28.960 son código. `TR` estimaba 12.000: el código completo (M4) y las cuatro fallas provocadas explican la diferencia (019 §5, no se recorta).

**Lo que PL no resolvió.**
1. Archivo que cambia en una copia que crece: va «lo que cambia frente a EJ-N3.11» con remisión al tema que lo tiene entero (`ListaDeTramos` en T-N4.9.3, `Navegacion` en T-N4.9.1), como U-N3.4.
2. `AltaDesdeElPanelTests.cs` (7.400 car.) va con la prueba del 403 sola y remisión a la carpeta; M4 pide completo lo escrito a mano. Si la revisión lo pide, se agrega entero.
3. EJ-N4.12 es de U-N4.3 y U-N4.5: va como ejemplo base en la apertura (PL §4) y U-N4.3 lo cita.

**V-NOV.** Marcó: «¿por qué nunca veo `NotAuthorized`?» → las dos capas, la cita de Microsoft Learn y el mermaid de T-N4.5.1; «di de alta y la lista no lo muestra» → límite declarado en la apertura; «302», «SSR estático», «enrutador», «bUnit», `WebApplicationFactory` → definidos en el primer uso. Al glosario común: SSR estático, enrutador, redirección (302), bUnit.

**Decisiones técnicas (se avisan).**
- EJ-N4.8 va «E» con salida del 2026-12-09 (no E\*): ya tiene `SALIDA.md` en `RG/`; forma de EJ-N3.8 en U-N3.3.
- `PA:L255`: se cita textual «Autorización siempre en el servidor»; la segunda mitad nombra el sistema de referencia y va parafraseada, sin el nombre (PL §7).
- `DOC-UX` (L103, L212, L415) se cita por GitHub en `82b2fe1`, último commit del archivo, en `origin/main`.
- Criterio de esta guía, rotulado: la lista debería pedir `Lectura` cuando lea la API (hoy una cuenta sin rol la abre, paso 5).
- Sin equivalencia con Spring ni React: no hizo falta y no abrí fuente.
- H-1 se nombra como «se construye en la ola 3»; U-N5.3 y las de N3 y N1 con `<!-- etapa 6 -->`.

**Citas abiertas hoy (R3).** Microsoft Learn, *ASP.NET Core Blazor authentication and authorization* (act. 2026-12-02): `NotAuthorized` no actúa en el SSR estático, `AuthorizeView` y el código del cliente que se puede saltear. *CookieAuthenticationOptions.AccessDeniedPath* (act. 2026-04-15). R5: «CookieAuthenticationOptions AccessDeniedPath ForbidAsync».

**Para la presidencia.**
- **`RG/Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/carga.txt` y `consulta.txt`** son los archivos de cookies de `curl` y traen el valor de la cookie de sesión `.Tramos.Sesion`. Choca con «Ningún secreto en RG/»: conviene sacarlos antes del commit. No los toqué: no son de mi rol.
- SIN VERIFICAR: el digest de PostGIS y `NotAuthorized` en el ruteo interactivo con un navegador.
- HC-7 en la parte del bacheo: no hay endpoint de alta de bacheo en esta cadena.

Sin BLOQUEO.
