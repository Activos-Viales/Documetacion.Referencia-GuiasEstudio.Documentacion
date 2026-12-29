# U-N2.8 · escritura (fase 1145, cap. 20)

**Largo (`wc -m`):** apertura 3.022; T-N2.8.1 19.688; T-N2.8.2 13.287; T-N2.8.3 17.897. Total 53.894 (TR: 18k, 3,0×): pesan las salidas capturadas; sin recorte (019 §5). 21 `####`.

**Lo que `PL` no resolvió:**
1. **Ejemplo sin commit:** el «Dónde» de EJ-N2.16 lleva ruta, `SALIDA.md`, fecha y versiones, sin revisión (como EJ-N1.15 en U-N1.7). La presidencia la suma al hacer el commit.
2. **Bacheo frente a tramo:** las preguntas identificadoras son las de `ART` (la de T-N2.8.1, partida en sus dos conceptos). T-N2.8.3 pregunta por el bacheo; la parte 4 enseña con el alta del tramo y remite al `INSERT INTO "Bacheos"` de EJ-N2.14 (paso 4, `883da15`). Erratas a la cohesión: la ficha pide el bacheo, y `ART` dice «el *scaffold* de la base de EJ-N2.15» (se hizo sobre EJ-N2.7).
3. **Manifiesto:** `dotnet new tool-manifest` y `dotnet tool install` sin salida capturada, y `isRoot`/`rollForward`, SIN VERIFICAR (R1: tres páginas, no abrí la de `dotnet tool`).

**V-NOV:**
- «Tiempo de diseño», «clase parcial», «mensaje de registro», «categoría», «manifiesto de herramientas», «proyecto de destino» y «de inicio»: definidos en su primer uso; al glosario común.
- La clase parcial no la enseña ninguna unidad: deuda del temario.
- `fail:` con código 0 (paso 5): trampa marcada. Ensamblado frente a carpeta en el mensaje del paso 4: explicado.

**Decisiones técnicas (se avisan):**
1. Escenarios: T-N2.8.1 E1, E4; T-N2.8.2 E3, E4 (QGIS es su motivo en `ART`); T-N2.8.3 E1, E2.
2. La orden del registro va sin `--filter`: en la corrida no achicó (26 pruebas); causa SIN VERIFICAR, dicho en el texto.
3. La API no se corrió: que su consola muestre el SQL va SIN VERIFICAR; lo visto es el paso 7.
4. EJ-N2.14 muestra valores sin `EnableSensitiveDataLogging` porque su registrador lee los parámetros del comando (`LogTo` por evento): se explica como código de prueba.
5. Manda lo medido: el *scaffold* no trajo `CK_Tramos_Superficie` (Microsoft dice que lee «constraints») ni la tabla del historial; causas SIN VERIFICAR. `Tramo.Propio.cs` no se compiló. Sin `--output-dir` no se corrió: SIN VERIFICAR.
6. Fuentes abiertas el 2026-12-09, citadas literal: *EF Core tools reference*, *Reverse Engineering*, *Simple logging*. *Migrations Overview*, por el temario (2026-12-08).
7. El digest de PostGIS no se usa aquí (sigue SIN VERIFICAR, para T-N6.3.4). La fila de EJ-N2.16 en `Ejemplos/README.md` y `Ejemplos.sln`, para la presidencia.

**G1/G2:** siete partes y siete filas por tema (M8); ninguna pregunta contiene su término; ids de `ART`. Salidas copiadas de `SALIDA.md`, ninguna predicha. Plan de Trabajo en el texto (anexos, L239), no en **Fuentes.** Sin privados, hosts ni datos reales; la clave del contenedor, ILUSTRATIVA.
