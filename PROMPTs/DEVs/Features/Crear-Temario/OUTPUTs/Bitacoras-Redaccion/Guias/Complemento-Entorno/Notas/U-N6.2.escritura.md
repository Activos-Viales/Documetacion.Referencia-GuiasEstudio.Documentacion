Método: mesa de escritura (carta 019 §2.3), fase 1143 · 2026-12-09 · voces V-OPS, V-EDM, V-ACA, V-NOV

# U-N6.2 · escritura

**Caracteres (`wc -m`):** apertura 2.030; T-N6.2.1 10.752; T-N6.2.2 11.163; T-N6.2.3 12.844; T-N6.2.4 6.915; fuentes 829. Más que los 6.000 del trazado (SIN MEDIR); cerca del piloto (11.649), por las salidas y el SQL completos.

**Lo que `PL` no resolvió:**
1. El estado de un AC ya corrido. Escribí «AC: construido y corrido el 2026-12-09, con `SALIDA.md`».
2. «Dónde» de un ejemplo sin commit. Puse la revisión base `79d501f` y «revisión del commit pendiente del cierre de la fase».
3. El Plan de Trabajo es privado (`VIS`). Lo cito como «el Plan de Trabajo de la PPS», con su texto y sin sigla ni ruta, como U-N6.3. Las anclas son `PA:L239` (DoD 3), `PA:L422-L423` (licencias), `PC:L341` (motor permitido), `PA:L269` (datos iniciales) y `PC:L233` vía `N6` (PostgreSQL con PostGIS).
4. Las fuentes van en un bloque al final, como en U-N6.3.

**V-NOV marcó:**
- kernel, anfitrión, VM, etiqueta, digest, PGDATA, daemon, rc, root, uid, `:ro`, `--rm`, `-d` y `-p`. Se definen al usarlos por primera vez y van al glosario.
- No sabía SQL. Va «se da por sabido» y remite a U-N2.2.
- Instalar el motor no tiene unidad. Va «se da por sabido» en la apertura. **Deuda del temario.**

**Decisiones técnicas (se avisan):**
1. **EJ-N6.6:** el lector no lo escribe; lo corre. Van completos `crear.sql` y `leer.sql`, y de `correr.sh`, textuales, las líneas `docker run` de A y de B. `paso.sh` va descrito, no copiado (M4).
2. **«Qué no es la capa escribible»** (`ART` T-N6.2.3) se mantiene, con el matiz del ejecutor. Con esta imagen, sin `-v`, va a un volumen anónimo que `--rm` borra (cita de la documentación); en C no se listó. Lo medido es que el tramo no pasa de C a D. Sin `--rm`, no se midió.
3. Las órdenes de una base que queda corriendo (`docker run -d -p`, `docker rm -f`) van en el anexo de T-N6.2.3, rotuladas SIN VERIFICAR y sin salida. Montar en `/var/lib/postgresql/data` con la 18: SIN VERIFICAR.
4. **Base en volumen, código en bind mount:** criterio de esta guía, apoyado en la documentación de Volumes.
5. **PostgreSQL 18 y no 19:** criterio, porque el soporte de Npgsql 10.0.3 (`RG/Directory.Packages.props:L21`) está SIN VERIFICAR (carta §4).
6. **EJ-N6.4 y EJ-N6.5** se citan como existentes (`LD@19fa5b9`), con su salida copiada tal como está. No se corrieron.
7. **Engine 29.10.1 y Compose v5.8.1:** salen de EJ-N6.6, etapa 0, y cierran el SIN VERIFICAR de `TR` §9.
8. **Fuentes web abiertas el 2026-12-09** con cita textual: *What is a container?*, *What is an image?*, *Volumes*, *Docker Engine* (Apache 2.0 y cliente-servidor), *Desktop license* («Government entities») y la página de `postgis/postgis` en Docker Hub. Podman: licencia SIN VERIFICAR.

**Para otros:**
- `EJ-N6.6/` no trae `README.md`, que `TR` §3 pide.
- Remisiones que apuntan a anclas de otras guías: `#t-n6-1-3`, `#u-n2-2`, `#u-n2-6`, `#t-n12-3-5`, `#u-n9-3` y `#t-n6-5-4`.
