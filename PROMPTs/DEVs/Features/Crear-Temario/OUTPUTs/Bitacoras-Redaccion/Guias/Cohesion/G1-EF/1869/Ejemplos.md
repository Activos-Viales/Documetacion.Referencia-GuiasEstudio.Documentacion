# 1869 · ejemplos · jue 17/12/2026 07:30-07:40 · HECHO

Al empezar: rama `construccion/2.2`, HEAD `c0919ba`, `status --porcelain` vacío.

**1. R1 de EJ-N2.15 (D68): aplicado.** Espacio de nombres: `Microsoft.EntityFrameworkCore.Metadata`. Fuente: Microsoft Learn, https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.metadata.idesigntimemodel?view=efcore-10.0 («Namespace: Microsoft.EntityFrameworkCore.Metadata»). `FilasYMigracionesTests.cs` L3 (`using`) y L71-L77: en `db.GetService<IDesignTimeModel>().Model`, toda entidad sin clave con tabla tiene `IsTableExcludedFromMigrations()`. Siguen siendo 17 pruebas.
- Corrida (turno 2163 del lanzador, base `ej-n2-apl-pg` con el turno 2162, 10:34:46-10:35:19 UTC): build 0/0; **17/17**; `filas 14 15` rc 0, 0 FALLA. En la copia apl/: **R1 rojo 1/17** (`But was: < "BacheosDeTramo" >`, SALIDA L2325-L2328). **Cláusula «crea una tabla»: rojo 1/2** (migración con `name: "BacheosDeTramo"`, `tablas.Intersect`, L2345). Repuesto 17/17. Base parada, `docker ps` vacío.
- SALIDA.md: «Quinta corrida» (pasos 32 a 37, L2244 en adelante). L1872: «quedaba pendiente: la agrega la quinta corrida (paso 35)». README L29 (17 pruebas) sigue valiendo.

**2. P2 de Revision-Ejemplos.md: los cuatro resueltos.**
- P2-1, aplicado: README EJ-N2.15 L11 dice qué mira el modelo de diseño y que R1 da rojo.
- P2-2, aplicado: SALIDA EJ-N2.17 L247. Quedan 8 en rojo de las nueve que emite el programa; D-EF con el código libre es de control y no separa D-EF de D-EF-1 (los separa el código repetido, L303 contra L320).
- P2-3, aplicado: L261 pasa a «Salida de las siete variantes (recortada: D-EF-1 con el código libre)».
- P2-4: va al texto.
- P2-7 de Revision-Texto.md, aplicado: EJ-N2.19 SALIDA L776 y L945 y README L61 pasan a `--connection "${ConnectionStrings__Tramos/Database=tramos;/Database=tramos_nueva;}"` (`_2` en L945). La nota va al final de L30, en la misma línea, para que no se corran las anclas `SALIDA.md:L…`. No volví a correr el ejemplo: comprobé en bash que la expansión da la misma cadena que la orden registrada, así que la salida no cambia. L21 (`-e` del contenedor de prueba, clave ILUSTRATIVA) no se tocó.
- EJ-N2.17: sólo cambió el texto, no se corrió.

**Rechazado:** nada. Decisiones para la presidencia: ninguna.

## Para el texto
- `U-N2.7.md:L1380`. Hoy: «**No ve** que se quite `ExcludeFromMigrations` después de generar la migración: siguen 15 de 15 (paso 25, L1857), y el motivo no se midió. Hasta que una prueba lo vea, lo mira quien lee la migración (parte 6).» Nueva: «La prueba de la migración y el modelo **no ve** que se quite `ExcludeFromMigrations` después de generar la migración: siguen 15 de 15 (paso 25, L1857), y el motivo no se midió. Lo ve la de la función, que mira el modelo de diseño (`IDesignTimeModel`): quitarlo da 1 de 17 en rojo (paso 35, `SALIDA.md:L2325`-`L2328`).»
- `U-N2.8.md:L1055` cita `SALIDA.md:L776`-`L783`: sigue valiendo (las líneas no se movieron).
