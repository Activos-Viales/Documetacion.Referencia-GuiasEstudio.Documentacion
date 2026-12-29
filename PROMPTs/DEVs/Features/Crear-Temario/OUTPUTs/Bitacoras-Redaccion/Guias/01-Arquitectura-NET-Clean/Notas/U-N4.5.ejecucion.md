# U-N4.5 · Ejecución (fase 1214, cap. 37)

2026-12-09. Ejecutor (019 §2.2). Sin commit. Rutas en `RG/Ejemplos/01-Clean/`.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N4.8 (E\*) | corrido, `LE/` limpio en `1f02f40` (`Routes.razor` y `Login.razor` en `946d023`), sin E2E | `EJ-N4.8-Ingreso-Y-Ruta-Protegida/SALIDA.md` | 1097, 1103, 1104, 1105 (final) |
| EJ-N4.12 (AC) | copia de EJ-N3.11 más la vista por nivel | `EJ-N4.12-Consulta-Sin-Permiso/SALIDA.md`: 210/210 con base; 3 fallas | 1091, 1092, 1094; 1096 (base); 1098, 1099, 1100 (final); 1101 (sembrado); 1102 (punta a punta); 1106 (`sln add`) |

~20 min de contenedor. Catálogo y `Ejemplos.sln`: los dos (EJ-N4.8 sólo en el catálogo).

**Medido, para la escritura.**
- Paso 12: panel intacto y API sin la política del alta → el nivel 1 no ve nada y da de alta igual por la API (201). Paso 11: página sin política y API intacta → abre el formulario, la API dice 403 y el panel muestra «sin permiso» (HC-7, criterio 3, que dejó U-N3.4).
- En SSR estático `NotAuthorized` no actúa: el nivel 1 recibe 302 a `AccessDeniedPath` sin cuerpo; en EJ-N4.8, sin sesión, 302 a `/login?returnurl=…` (servidor), no `?estado=sesion-requerida` (`NotAuthorized`). Fuente abierta: learn.microsoft.com/aspnet/core/blazor/security (act. 2026-12-02): «Blazor router features that display `<NotAuthorized>` and `<NotFound>` content aren't operational during static server-side rendering (static SSR)». `NotAuthorized` se ve sólo con bUnit (autorización de prueba).
- Sin el `[Authorize]` de la página, `AuthorizeRouteView` tampoco protege (paso 6).

**Decisiones que se avisan.**
1. Para el criterio 3 de HC-7, el panel suma un alta mínima en `/tramos/nuevo` (sin errores por campo). EJ-N4.10 y EJ-N4.20 tienen la suya en otra rama de la cadena.
2. Las políticas se repiten en el panel con los roles de `Contracts`; `AccessDeniedPath = /sin-permiso`.
3. Sin CSS nuevo: el alta usa `form-ingreso` (lo exige `HojaTests`).
4. La lista sigue leyendo `DatosDeEjemplo`: el alta se ve en la API, no en la lista.
5. Carpeta de EJ-N4.12, la de `TR` §3; la de EJ-N4.8, mía.
6. `sembrar.sql`: el conjunto de ejemplo del caso, con `psql` de la imagen de PostGIS.

**Pendiente.** Digest de PostGIS: SIN VERIFICAR. `NotAuthorized` en ruteo interactivo con navegador: SIN VERIFICAR (no hay navegador en la imagen). Alta de bacheo por nivel (HC-7): no hay endpoint en esta cadena.

**Host:** `docker run` con turno; base en `--tmpfs`, sin volúmenes; se cerró sola con un archivo de señal. Desvío: leí una vez `docker ps -a --filter name=ej-n4-12` (vacío) para confirmar que no quedó; la carta sólo autoriza `docker version`. R5: «Blazor NotAuthorized static SSR AuthorizeRouteView».

**Sin BLOQUEO.**
