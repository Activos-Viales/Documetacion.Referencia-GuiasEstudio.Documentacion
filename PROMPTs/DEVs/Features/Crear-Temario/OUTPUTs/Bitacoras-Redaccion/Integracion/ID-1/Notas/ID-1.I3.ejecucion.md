Método: constructor del incremento (despacho 1157, rol 1; V-NET), fase 1157
Fecha-hora: 2026-12-09T19:40-03:00
Quién: constructor de I3

# ID-1 · I3 · ejecución

**Estado: corrido, rc 0.** Salida: `RG/Integracion/ID-1-…/SALIDA-I3.md`. Parte de `id1-i2`.

**Reanudación.** El constructor anterior (turnos 1390 a 1409) dejó el código sin notas ni SALIDA y fue cortado en la 1409, en `probar.sh` §9. Revisé su código y lo corrí entero otra vez.

| Corrida | Turno | Resultado |
| --- | --- | --- |
| `compilar.sh` (sdk 10.0.403, `--user`, `:ro`) | 1415 | build 0/0; 176 verdes (D 57, A 31, I 17, P 69, W 2); panel → Contracts y Componentes |
| compose desde cero, `-p guias-id1-4b`, 8280/8281: `build --no-cache`, `up --wait`, `probar.sh`, `run --rm integracion`, `down -v` | 1416 (≈1 min en cola) | 65/65; 67 `Base` verdes (I 22, W 45: 7 del alta y 7 de la modificación del bacheo); claves 0 veces en las imágenes |

**Lo que hay en `RG/`** (sólo `Integracion/ID-1-…/`): `src/` y `tests/` (proyectos que compilan EJ-N4.20 y EJ-N4.11 por ruta), `Directory.Build.props`, `.slnx`, Dockerfiles y `.dockerignore`, `compose.yaml`, `.env.example` (`i3`), `db/30-esquema.sh` (+`GRANT` en `Bacheos`), `pruebas/*.sh`, `SALIDA-I3.md`.

**Decisiones técnicas (se avisan):**
1. **Proyectos propios con `Compile Include` por ruta**, no los `.csproj` de los ejemplos en la `.slnx`: EJ-N4.20 y EJ-N4.11 traen cada uno su Domain…Panel con los mismos tipos, y referenciar los dos duplicaría tipos. Es «por ruta relativa, sin copiar» (decisión 5). Propio: los puertos y repositorios que juntan las dos mitades, los `Program.cs`, y HC-6 entero.
2. **Una copia con un cambio:** `ListaDeBacheos.razor` es la de EJ-N4.11 con el enlace al detalle. Lo dice en su cabecera; para la revisión.
3. **HC-6 como dos operaciones:** `PUT /api/bacheos/{id}/area` y `POST /api/bacheos/{id}/reparacion` (204, 404, 422 con `dato`, 400 sin área).
4. **El catálogo (EJ-N2.9) no entra en I3:** su migración siembra las mismas zonas, rutas y tramos que `sembrar.sql` (lo vi en `RedDeEjemplo.cs` y `sembrar.sql`) y chocarían. El estado va como código del `enum` (1/2), sin tabla. Llega en I5 con EJ-N2.I. Lo declara `SALIDA-I3.md` §3. Si la presidencia lo quiere en I3, hay que cambiar la siembra.
5. **Panel:** `JSModulesEnabled=false` y el `.razor.js` en `wwwroot` (BLAZOR106 con `Link`).

**Para el escritor:** el terminado de I3 (puntos 1 a 4) está en `SALIDA-I3.md` §2. Pantalla: el alta y la modificación desde el panel sólo están probadas contra la API falsa. Sin baja de bacheo. Las referencias del panel no tienen prueba (PdC-4 sigue pendiente). README e INSTALACION siguen en I2.

**Para la presidencia:** `git status` de la carpeta: 11 modificados y 36 nuevos, todos en ID-1. Fuera de ella está lo ajeno de siempre.

**Encendido:** `docker ps -a --filter name=guias-id1` da 0 y `docker volume ls --filter name=guias-id1-` da 0. Quedan las imágenes `tramos-api:i3` y `tramos-panel:i3`, sin contenedor. Claves y override, borrados.
