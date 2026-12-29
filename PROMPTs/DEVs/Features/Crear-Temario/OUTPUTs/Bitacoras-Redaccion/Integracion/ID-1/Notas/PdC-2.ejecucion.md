Método: constructor de PdC (despacho 1156, orden 4; V-QA), fase 1156
Fecha-hora: 2026-12-09T15:58-03:00
Quién: constructor de PdC-2

# PdC-2 · El panel pasa por la API · ejecución

**Estado: corrido, rc 0, 24 de 24 comprobaciones.** Salida en `RG/Integracion/Pruebas-De-Concepto/PdC-2-El-Panel-Pasa-Por-La-API/SALIDA.md`.

| Corrida | Turno | Resultado |
| --- | --- | --- |
| compose `up -d --wait db`, `run --rm pruebas`, `down -v` (1.ª) | 1335 (`prioritario` 2/4, tarea 189) | 17 bien, 6 mal, todas cadenas esperadas mías (`HTTP/1.1`, entidades HTML, un renglón de más). Corregí `probar.sh`, no el código |
| la misma, desde cero (`down -v` antes) | 1335 | 24/24; 15:52–15:55 |

Turno 1335 «terminado». Override de límites y etiquetas, y el archivo de claves, fuera de `RG/` (borrados).

**Los dos tramos del despacho:**
- **I1** (EJ-N1.11): el panel referencia sólo Contracts y su `bin/` trae sólo `Tramos.Contracts.dll` y `Tramos.Panel.dll`. Sin API, `GET /` da 200: no llama a la API. Lo que D8 dedujo leyendo, ahora está medido. «Con la API detenida, el panel falla al leer» se probó sobre EJ-N4.20, que D8 fija como `id1-i2`. Detalle sin API: «No se pudo leer el tramo»; al volver la API, lee otra vez.
- **El 403** (EJ-N4.12; su API es la de EJ-N3.11, con 0 líneas distintas: paso 3.1). Con el panel intacto, `/sin-permiso` sale sin pedido a la API: eso lo pasa el modelo malo. Lo que lo separa: (3.6) el panel sin su política → la API registra 403 y el panel muestra «sin permiso»; (3.7) el mismo binario del panel (sha256 igual) y la API sin su política → 201 y «guardado»; (3.8) la API detenida → no escribe ni deja ingresar. Directo a la API con la misma cookie: 403.

**Decisiones técnicas (se avisan):**
1. Las referencias, también por `bin/`; el rojo provocado es de PdC-4.
2. **`pruebas/Sembrar/`** (corto): el SDK no trae `psql`. Usa `Npgsql.EntityFrameworkCore.PostgreSQL`, que ya está en `Directory.Packages.props`: no suma paquetes.
3. `network_mode: service:db`: base, API y panel en `127.0.0.1`. Loopback literal, sin puertos publicados.
4. Pedidos de la API: `Hosting.Diagnostics=Information` por variable, sin tocar código.
5. Escribí el `README.md` de la carpeta, con la tabla de qué la pasaría sin validar: el despacho no nombra a otro rol para eso. Si lo es del escritor del caso, que lo reescriba.

**Para el escritor y la revisión (no lo cambié; no es de mi rol):**
- EJ-N4.12: con la API detenida, el ingreso por el panel da **500**, porque `EndpointsDeSesion` no atrapa la `HttpRequestException`. Es P3 para U-N4.5 y para la lección del ingreso.
- EJ-N4.20: sin la API, el detalle dice «Tramo *desconocido*» en el `h1`, arriba del aviso. Es P3 de forma.
- Forma para la 1157: `PdC-n-…/` con `compose.yaml`, `pruebas/probar.sh`, `README.md`, `SALIDA.md`; proyecto `guias-pdc<n>`.

**Encendido:** `docker ps -a --filter name=guias-pdc2` da 0, y `docker volume ls --filter name=guias-pdc2` da 0. Sin imágenes nuevas. `RG/` sin commit (carpeta `??`).
