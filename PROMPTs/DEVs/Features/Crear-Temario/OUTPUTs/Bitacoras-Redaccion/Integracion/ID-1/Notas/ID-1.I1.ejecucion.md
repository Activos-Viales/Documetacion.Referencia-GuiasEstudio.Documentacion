Método: constructor del incremento (despacho 1156, orden 3; decisiones 1, 2 y 4), fase 1156
Fecha-hora: 2026-12-09T15:45-03:00
Quién: constructor de I1 (V-NET, V-OPS)

# ID-1 · I1 · ejecución

**Estado: corrido, rc 0.** Salida en `RG/Integracion/ID-1-Compromiso-Desde-Cero/SALIDA.md`. Parte de `95c5fdd`; I1 = EJ-N1.11 + `db` (`ID-1.D8.md`).

| Corrida | Turno | Resultado |
| --- | --- | --- |
| `pruebas/compilar.sh` (sdk 10.0.403, `--user`, repo `:ro`) | 1321 | build 0/0; 5 pruebas verdes; Panel → sólo Contracts |
| compose `build --no-cache`, `up -d --wait`, `probar.sh`, `down -v` | 1323 (tarea 189) | `/capas` 200; panel 200; `tramos_app` + PostGIS 3.7.0; base de `tramos_duenio`; `create table` denegado; claves 0 veces en imágenes |
| Dockerfile de EJ-N6.10 sin `--build-arg` (EJ-N3.16) | 1325 | api y panel compilan; imágenes temporales borradas |

Turnos `prioritario` 2/4, «terminado»; ~5 min. Override de etiquetas y límites fuera de `RG/`.

**Lo que dejé en `RG/`:**
- `ID-1-Compromiso-Desde-Cero.slnx`: los proyectos de EJ-N1.11, por ruta relativa.
- `compose.yaml` de I1; `pruebas/probar.sh` de I1 (3.er argumento: archivo de variables); `pruebas/compilar.sh` (nuevo); `.env.example` con `ETIQUETA_ID1=i1`; `SALIDA.md` de I1.
- EJ-N6.10 (decisión 2): `ARG PREFIJO=EJ-N3.16` y `${PREFIJO}` en COPY/RUN.

**Decisiones técnicas (se avisan):**
1. En I1 la base monta sólo `20-cuentas.sh`: sin `esquema.sql` ni `datos.sql`, porque EJ-N1.11 no tiene entidad ni migraciones.
2. La API sin `ConnectionStrings` ni `depends_on`: no usa la base. «Secretos fuera» se prueba con las cuentas de la base.
3. **Más allá de «sólo esas líneas»:** los `Dockerfile.dockerignore` de EJ-N6.10 son listas de permitidos. Sin una línea para EJ-N1.11, el build no ve el código. Sumé 1 línea (api) y 2 (panel). Con el valor por defecto, EJ-N3.16 sigue compilando (turno 1325).

**Para la presidencia (riesgo):**
- **El etiquetador sólo agrega `Integracion/ID-1-…`.** Los 4 archivos de EJ-N6.10 quedan fuera del commit `id1-i1`, y sin ellos la etiqueta no construye. Hay que commitearlos antes o junto (regla 6: yo no hago commit).
- `README.md`: lo editó otro rol (I0) a las 15:34.

**Para el escritor:**
- Quedaron en la carpeta, sin uso en I1: `db/30-esquema.sh`, `db/esquema.sql`, `db/generar-esquema.sh`, `pruebas/sin-espera.yaml`, `INSTALACION.md` y `THIRD-PARTY-NOTICES.md`, del estado EJ-N6.11. No los borré. Hay que declararlos, o que la presidencia decida.
- U-N6.5 y EJ-N6.12 citan esta carpeta en el estado EJ-N6.11, que ahora está sólo en `95c5fdd`. Anclarlos ahí.
- Cuatro diferencias declaradas en `SALIDA` §3: sin entidad, sin base usada por la API, sin ingreso y sin `HttpClient`.

**PdC-4 y PdC-2:** la solución y `compilar.sh` sirven de base. La prueba del Panel no existe: es de PdC-4.

**Encendido:** `docker ps --filter name=guias-id1` da 0, y no quedan volúmenes `guias-id1*`. Quedan las imágenes `tramos-api:i1` y `tramos-panel:i1` (sin contenedor). `RG/` queda sin commit.
