# TextoC (1714), vie 18/12, 14:58-15:00
RG: `construccion/2.2`, `51fe2c4`, 6 `M` en `Ejemplos/07-Movil/` (1712). No edité nada: sin respaldo.

- **N33.** No publicada: `main` de Lab-Documentos = `eced836` (14/12), sin `Guides/RestAPI`; `curl` a su página: 404. §4 no lista citas. Guía 1 intacta.
- **N24.** §4/§7 sin marca; grep en guía 5 (fuente y RG): 0 marcas de aprobación pendiente. Nada.
- **Otras guías y glosario.** grep de `auth.session`, Keycloak, `FC_OIDC`, `v0.1.x` fuera de G7: 0. Sin cambios ni entrada en CHANGELOG.

## Para el PO: dos filas del temario
Reemplazos literales en `ART`; el resto de cada fila no cambia.

**T-N13.4.2 (`ART:L1327`).** Antes: «la pantalla esconde la función (`T02:L63-L64`) · no es». Después: «la pantalla esconde la función (`T02:L63-L64`); en la 0.2.0, el contenido de la demo pone `auth.session` en `requires` (`UIC/Demo/src/UICascaron.Content/declaracion-del-contenido.json:L4-L5` @ `v0.2.0`) · no es». Por qué: en la 0.1.5 `requires` estaba vacío (L4); el recuento de EJ-N13.3 corrió en verde con la 0.2.0.

**T-N13.6.5 (`ART:L1338`).** Antes: «(`IDEA:L196`). ROPC sólo vale con el emisor de ensayo; en producción, OAuth 2.0 para aplicaciones propias o el navegador del sistema (`DG:L240-L241`)». Después: «(`IDEA:L196`), salvo con `FcIngreso=Api` en la 0.2.0. El ingreso sencillo es usuario y clave contra la API, que da tokens opacos (`UIC/07-Red-Y-Autenticacion.md` §2.4.1 @ `v0.2.0`); en producción, OAuth 2.0 para aplicaciones propias o el navegador del sistema (`DG:L240-L241`), que queda como teoría (`Oidc`, §2.4.4)». Por qué: N34 (Keycloak teórico); `Api` sin desbloqueo, §2.4.3 L194; el ingreso corrió por `curl` (1712), en el teléfono SIN VERIFICAR (1922, BLOQUEO).
