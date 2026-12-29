# U-N3.7 — ejecución (fase 1214, cap. 33)

U-N3.7 no tiene nada que correr: es opcional, sin escenario ni ejemplo propio (TR §3, fila 33; despacho 1214), y no se lanzó ningún contenedor ni se pidió turno.

| Ejemplo | Tipo | Estado | SALIDA | Turno |
|---|---|---|---|---|
| EJ-N3.7 (topología) | E, se cita | `JWT/src/RestApiJwt.Auth/` = `LAB/Lab-Documentos/Lab-Documentos/Guides/RestAPI/Ejemplos/RestApiJwt/src/RestApiJwt.Auth/`. No se vuelve a correr: tiene su salida registrada en `…/RestApiJwt/capturas/` (00-entorno a 15-reenvio-peticion, del 2026-11-24). | la de la fuente, en `capturas/` | ninguno |

**Aviso para la escritura y la revisión: EJ-N3.7 no tiene revisión publicada.** Lo medido el 2026-12-09 con git:
- `git rev-parse HEAD` del clon = `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` (main, 2026-11-27), igual que `ls-remote` de `hdcm-dev/Lab-Documentos` HEAD;
- `git status --short Guides/RestAPI` da `?? Guides/RestAPI/`, y `git ls-tree origin/main Guides/RestAPI/` no devuelve nada: la guía RestAPI entera y su ejemplo `RestApiJwt` están sin seguimiento. No figuran en ningún commit, ni en el clon ni en el remoto.

Consecuencia: aunque VIS da `JWT/` como público (el repo lo es), lo que cita EJ-N3.7 no se puede abrir en el repo público, y la cita no se puede anclar a una revisión. La escritura de U-N3.7 lo cita como «sin revisión publicada» o se apoya sólo en la fuente oficial (Microsoft Learn), y no le da al lector un enlace que no existe. Lo mismo vale para U-N3.3 (cap. 29), que usa el mismo ejemplo. Lo hace la presidencia: anotarlo en VIS y decidir si se espera a que el dueño de Lab-Documentos lo publique. El ejecutor no tocó ese repo.
