Método: ejecutor de corridas (carta 039 §2.1; despacho 1328, grupo INT), fase 1328
Fecha-hora: 2026-12-09T21:25-03:00
Quién: ejecutor del grupo INT

# Costura INT · ejecutor

**Estado: BLOQUEO.** Desde las 20:53, más o menos, el motor de Docker de i9dev no crea contenedores. Entre 20:58 y 21:24 `docker events` no registra ningún `create` ni `start`. Otros `rm` e `inspect` quedan colgados. Lo de leer anda (`ps`, `info`, `exec`). Hace falta que INFRA lo revise. No lo rodeé.

| Pendiente («Para la 1328») | Estado |
| --- | --- |
| `id1-i1` desde un clon limpio | **Construye; `up` en BLOQUEO.** Turno 1468: `git clone` local, `switch --detach id1-i1` (= `fd95a76`, 0 cambios), proyecto `guias-1328-i1` (por `COMPOSE_PROJECT_NAME`, para no chocar con `guias-id1` de la 1157), y `build --no-cache`, que da rc 0 y deja `tramos-api:1328-i1` y `tramos-panel:1328-i1`. **La etiqueta construye sola: eso confirma la decisión 3.** `up -d --wait` quedó colgado 20 min sin crear contenedores. `probar.sh` no corrió. Turno 1468 cancelado |
| PdC-4 sobre `id1-i2` | **Ajustado; corrida en BLOQUEO** (turno 1474, activo y sin contenedor; cancelado). La prueba reconoce los proyectos por su tipo en el `.deps.json` (lo que no es `package`) y no por el prefijo `Tramos.`. La lista cerrada es `Tramos.Contracts` y `Componentes`. `.slnx`, `csproj` y `probar.sh` apuntan a EJ-N4.20. Hay un paso 5 nuevo: el panel usa `Utiles`, un proyecto sin el prefijo. R2: el filtro de la 1156 no ve ese paso. El control está listo (`control.sh`), sin correr. README marcado SIN VERIFICAR; `SALIDA.md` sigue siendo la de I1 |
| U-N4.5 / EJ-N4.12: ingreso sin la API | **Corregido; corrida en BLOQUEO** (turno 1475, cancelado). `EndpointsDeSesion.cs`: un `try` alrededor del `PostAsJsonAsync`, y con la `HttpRequestException` vuelve a `/ingreso?estado=sin-api&ReturnUrl=…`. `Ingreso.razor`: el estado `sin-api`, con su aviso. README: una fila, SIN VERIFICAR. **Sin compilar.** No toqué U-N4.5: copia el cambio cuando haya corrida (pasos 15 a 17 que siguen en `ej412.sh`) |

**Para la presidencia**
- **No commitear EJ-N4.12 sin la corrida.** Para volver atrás: `git checkout -- Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/`.
- **Para reintentar**, todo está en `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/int1328/`: `i1.sh` (compose, un turno), `lanzar.sh` (correr-con-turno, con 20 min de cola), `control/ej412.sh` y `control/control.sh`, más los originales. El clon y las claves ya se borraron.
- **Quedan sin borrar**, porque el motor no responde: el volumen `guias-1328-i1_datos` (vacío; «in use» por un contenedor fantasma, `ca2c462e…`, que `inspect` no encuentra) y las imágenes `tramos-api:1328-i1` y `tramos-panel:1328-i1` (`image rm` colgado). Se borran cuando el motor vuelva. La red ya se borró.
- **La misma falla en EJ-N3.9 y EJ-N3.11:** su `EndpointsDeSesion.cs` es igual al original de EJ-N4.12 (`diff` vacío), y U-N3.3 lo copia (L887). No es de este grupo: va a la 1163 o a quien tome la guía 1.
- **PdC-2:** su README (L42) y su `SALIDA` §3 dicen que el ingreso sin la API da 500. Cuando EJ-N4.12 corra, quedan viejos: hay que corregir esas dos líneas o volver a correr PdC-2.
- Con PdC-4 corrida, queda viejo el «nadie vigila el panel en I2» del README de ID-1 (1157).

**Encendido:** `docker ps --filter name=guias-1328` da 0 y no quedan contenedores míos. Turnos 1468, 1474 y 1475 cancelados. No corrí nada sin turno.
