Fila 14, medido (EF Core 10.0.12/Npgsql 10.0.3 y 10.0.16/10.0.4): con sólo `HasNoKey()`, `migrations add` genera `CreateTable("BacheosDeTramo")` con sus columnas.
La deja fuera `.HasNoKey().ToTable("BacheosDeTramo", t => t.ExcludeFromMigrations())` (0 tablas en la base; `FromSql` y su `Where` andan); quitarla después no lo ve `HasPendingModelChanges`.

# 1827 · filas (EJ-N2.15, filas 14 y 15) · mié 16/12/2026 13:41 · PARCIAL

**Creado** (Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/): `Filas/Fila14EntidadSinClave.cs`, `Filas/Fila15FuncionMapeada.cs`, `Fallas/FallaEntidadSinClave.cs`, `Migraciones/Fila14/20261216163400_Inicial*` y `Fila15/20261216163402_Inicial*` (generadas; `migrationBuilder.Sql` de la función a mano en Up/Down). Editados: `Program.cs` (filas 14 y 15), la prueba (casos 14 y 15 + `La_migracion_crea_la_funcion_y_ninguna_tabla_para_una_entidad_sin_clave`, 2 casos), README y SALIDA.md («Cuarta corrida», pasos 19-31). Compartidos: no tocados.

**Corridas** (lanzador, perfil prioritario; base `ej-n2-filas-pg` del 2104, parada al final). SDK `sdk:10.0.403` @`sha256:212fe4cb…1e61e`; base `postgis:18-3.7` @`sha256:d15ce495…21269`.
- 2105: build 0/0, `migrations add Inicial` 14 y 15, rc 0.
- 2106 (publicada, 13:35-13:36): build 0 avisos; **17/17**; `filas 14 15` rc 0; las 15 filas corren; falla: CreateTable `BacheosDeTramo`; vigente en copia: 17/17, diff = historial y el Guid del parámetro.
- Rojos: R2 (la migración crea `bacheos_del_tramo`) rojo 1/2; R3 (`HasName("area_bacheada")`) rojo 1/2; R4 (2107: precisión de `AreaM2` en la fila 15 sin migrar) rojo 1/15. **R1 (sin `ExcludeFromMigrations`) no da rojo**: 15/15.

**Lo que no salió (BLOQUEO de un paso):** para que R1 diera rojo sumé a la prueba de la función «toda entidad sin clave con tabla está excluida». 2107: la prueba quedó en rojo con el código limpio, porque `db.Model` (modelo de ejecución) no trae `ExcludeFromMigrations` [hipótesis]. Corrección: el modelo de `IDesignTimeModel`. 2108 (reintento): `error CS0246: 'IDesignTimeModel' could not be found` (falta el `using` de su espacio de nombres, sin verificar cuál). Sin más reintentos, la prueba vuelve a su versión de la 2106 (la medida en verde). Pendiente: la corrección y una corrida; entonces R1 y la cláusula «crea una tabla para una entidad sin clave» de la falla-si de la segunda prueba, que hoy no tiene rojo.

**No medido:** `ToView(null)` como otra salida; por qué la instantánea no ve el cambio.
