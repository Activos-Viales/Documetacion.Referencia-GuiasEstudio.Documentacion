Método: constructor del incremento (despacho 1156, orden 5; V-NET, V-OPS), fase 1156
Fecha-hora: 2026-12-09T16:30-03:00
Quién: constructor de I2

# ID-1 · I2 · ejecución

**Estado: corrido, rc 0.** Salida en `RG/Integracion/ID-1-Compromiso-Desde-Cero/SALIDA-I2.md`. I2 = EJ-N4.20 (`ID-1.D8.md`); parte de `id1-i1`.

| Corrida | Turno | Resultado |
| --- | --- | --- |
| `compilar.sh` (sdk 10.0.403, `--user`, `:ro`) | 1351 | build 0/0; 138 verdes; panel → Contracts y Componentes |
| compose 1.ª (tarea 189) | 1352 | `probar.sh` 32/2: dos expectativas mías mal escritas (mayúscula; página 1 en vez de 3). Corregí `probar.sh`, no el código |
| compose 2.ª, desde cero: `build --no-cache`, `up --wait`, `probar.sh`, `run --rm integracion`, `down -v` | 1356 | 34/34; 53 pruebas `Base` verdes contra PostGIS; claves 0 veces en las imágenes |

Turnos `prioritario` 2/4, «terminado». Override (límites y etiquetas) y claves fuera de `RG/`, borrados.

**Lo que dejé en `RG/`** (sólo `Integracion/ID-1-…/`): `imagenes/api` y `imagenes/panel` (Dockerfile + `.dockerignore`); `compose.yaml` de I2; `.slnx` con EJ-N4.20; `.env.example` (`i2`); `pruebas/compilar.sh` y `probar.sh` de I2; `pruebas/integracion.yaml` e `integracion.sh` (nuevos); `SALIDA-I2.md`.

**Decisiones técnicas (se avisan):**
1. **Dockerfiles propios en `imagenes/`.** D8 lo pedía para el panel (Componentes). La API tampoco entra por EJ-N6.10: su `.dockerignore` no deja ver EJ-N4.20. No toqué EJ-N6.10. Así `id1-i2` construye sola.
2. **`SALIDA-I2.md`, no `SALIDA.md`:** la de I1 queda, y la sección I1 del README sigue siendo cierta.
3. **Panel → API por el nombre del servicio** (`http://api:8080/`), no por 127.0.0.1: pasa por el pipeline de la API (sin API, el panel no lee: medido). El loopback literal es de PdC-2.
4. **Datos:** el `sembrar.sql` de EJ-N4.20, por ruta (el caso + 21 de RN9998).
5. **Terminado punto 3:** las 53 `Base` de EJ-N4.20 corren contra el PostGIS del sistema (overlay con `profiles`, como PdC-2). Las 5 `Api` no: escriben y una da de baja.

**Para el escritor:**
- HC-1: sin endpoint. `GET /api/rutas` y `POST /api/zonas` dan **404**. La matriz de `CDE` dice 405: no coincide (404 porque la ruta no existe).
- La baja: el panel tiene el botón, y `tramos_app` no tiene DELETE (medido). La respuesta no se corrió.
- Las escrituras por pantalla no se corrieron por `curl`: las prueban las 54 del panel (API falsa).
- El README («Qué hay en la carpeta», «Cómo se corre») sigue en el estado EJ-N6.11. Ahora sí se usan `db/30-esquema.sh` y `esquema.sql`, y `sin-espera.yaml` vuelve a tener sentido.

**Para la presidencia:** `git status` muestra sólo la carpeta de ID-1, más lo ajeno de siempre (EJ-N6.10 sin commit, de I1). PdC-4: para I2, la `ProjectReference` del panel cambia (su `SALIDA` §4).

**Encendido:** `docker ps -a --filter name=guias-id1` da 0, y `guias-1156` también. No quedan volúmenes `guias-id1*`. Quedan las imágenes `tramos-api:i2` y `tramos-panel:i2`, sin contenedor. `RG/` queda sin commit.
