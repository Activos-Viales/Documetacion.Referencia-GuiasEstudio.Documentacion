# U-N1.2 · Ejecución (fase 1144, cap. 5)

Fecha: 2026-12-09. Rol: ejecutor del capítulo (carta 019 §2.2; despacho 1144).

**El capítulo no tiene nada que correr.** No se abrió ningún turno ni contenedor, y no se creó ni editó nada en `RG/`.

| Ejemplo | Tipo | Estado | Salida | Turno |
| --- | --- | --- | --- | --- |
| EJ-N1.11 | cadena (eslabón 1) | construido y corrido por la cadena (fase 1202); no se reconstruye (despacho) | `RG/Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md` (corrida del 2026-12-09 03:26, `mcr.microsoft.com/dotnet/sdk:10.0.403`) | el de la cadena, no de esta fase |
| EJ-N1.10 | Ext, sólo lectura | lectura conceptual: no se copia ni se corre (TR §3, fila 5) | no lleva | — |

**EJ-N1.11, revisión:** `RG/` en la rama local `construccion/escritura`, `HEAD` = `883da154856d08a94bf0050c8223217beecfb762` (último commit que toca la carpeta: «Cadena de la guía 1: el panel en cada paso y las validaciones del diccionario»). La `SALIDA.md` ya trae lo que piden los temas del capítulo:
- T-N1.2.1 (la flecha hacia adentro): paso 2, las referencias de cada proyecto (el panel sólo nombra `Contracts`); paso 5, falla provocada 1 (`Domain` nombra un tipo de `Infrastructure` sin referencia: `CS0234`, rc 1); paso 6, falla provocada 2 (la referencia prohibida `Domain → Infrastructure`: `MSB4006`, dependencia circular, rc 1).
- T-N1.2.4 (lo que se paga): paso 7, lo que el compilador no ve (`Domain → Contracts` compila y la prueba de arquitectura de Domain lo detecta, rc 1); paso 8, estado final con 5 pruebas en verde.
- La mesa de escritura cita esas salidas tal como están; no hace falta corrida nueva.

**EJ-N1.10, visibilidad medida** (carta 019 §1, regla 5; método de §2.1): `GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote https://github.com/dotnet-architecture/eShopOnWeb.git HEAD` respondió, rc 0, `HEAD` = `4da8212117e87d808d4bbc7da6286fd2147ce606` (2026-12-09). **Público.** No hay clon local. No figura en `VIS`: la escritura o la presidencia lo suman (este rol no edita `VIS`). Que esté archivado y en .NET 8 viene de TR §3; no lo medí.

**Sin BLOQUEO.**
