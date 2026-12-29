# 1827 · Estrategias: EJ-N2.19 (constructor «estrategias», 2026-12-16 13:30 a 13:55)

**Creado:** `RG/Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` (`.slnx`, un proyecto de consola, `sql/` con la base heredada y dos cambios, `README.md`, `SALIDA.md`). Los ocho pasos de `Diseno.md` §5, **sin recorte**: el 3(b) va, y en el paso 8 se reponen los cuatro objetos (función, procedimiento, `CHECK` y vista). **Compartidos sin tocar:** `Directory.Packages.props` y el manifiesto no necesitan nada; `Ejemplos.sln` y `Ejemplos/README.md` no tienen EJ-N2.16 a EJ-N2.18, y sumar sólo el 19 rompería la serie: queda para el integrador o la presidencia.

**Corridas** (turno 2104 para la base `ej-n2-estrategias-pg`, ya parada; SDK por `correr-con-turno.sh`, turnos 2109 a 2112, todos `terminado`):
- 2109, pasos 0 a 8a: el *scaffold* falló con `NETSDK1004` (sin restore). Una corrección (un `dotnet build` antes del *scaffold*) y un reintento, 2110: verde. La base no había cambiado.
- 2111, pasos 8c y 8d: la reposición se escribió y compiló; `dotnet ef` faltaba (`dotnet tool restore`). Reintento 2112, sin reescribir la reposición: verde.
- Pasos 1, 8b y 8e, con `docker exec` (psql y pg_dump).
- `docker ps -aq` antes y después: nada mío encendido.

**Verde:** compila con 0 avisos; lista los tres tramos tras cada paso; `migrations list` sin pendientes tras la línea base (forma B); `has-pending-model-changes` sin cambios; `diff` de `pg_dump -s` vacío con la reposición.

**Rojos provocados, vistos:** paso 3a sin `--force` (rc 1, «already exist»); paso 5, `42P07: relation "rutas" already exists`; paso 8b, `diff` con la función, el procedimiento, el `CHECK` y la vista faltantes en la base nueva (rc 1); 8e, un `CALL` con `'pavimento'` choca con el `CHECK` repuesto.

**Medidas que cambian lo esperado por el diseño:**
- La vista **sí** la lee el *scaffold* (`TramosPorRutum`, `HasNoKey().ToView`), pero **no** entra en `LineaBase`: también falta en la base nueva. Riesgo (b) del diseño: cambia el contenido del paso 8, no su sentido.
- El `CHECK` no lo lee (igual que en EJ-N2.16).
- `pg_dump` 18.7 escribe `\restrict`/`\unrestrict` con clave al azar: se filtran antes del `diff`.
- `"Name=ConnectionStrings:Tramos"` no se usó: la consola no tiene *host*; la cadena va por `"$ConnectionStrings__Tramos"` y `--no-onconfiguring` (0 `Password` en lo generado). Name= en consola: SIN VERIFICAR.
- La imagen del SDK no trae `psql`: los cambios desde el SDK los manda el programa (`dotnet run -- sql`).

**Para el redactor de T-N2.8.4/5:** cita por número de paso de `SALIDA.md` (1 a 8e). Pregunta de §8.1 (Model First) sigue abierta.
