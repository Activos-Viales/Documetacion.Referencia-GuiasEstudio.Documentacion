# U-N2.2 · escritura (fase 1145, cap. 17)

**Largo (`wc -m`):** apertura 5.662; T-N2.2.1 14.919; T-N2.2.2 14.866; T-N2.2.3 18.682. Total 54.129 (TR: 18k, 3,0×). Pesan el código a mano (M4) y las salidas; sin recorte (019 §5). 21 `####`.

**Lo que `PL` no resolvió:**
1. **Ejemplo base sin todos los temas propios.** EJ-N2.10 va en la apertura (PL §4), aunque T-N2.2.1 se apoya sobre todo en EJ-N2.7, paso 9.
2. **EJ-N2.6:** TR y `ART` dicen E\*; el despacho, E. Va «E, fragmento de una guía pública; no se corre», sin salida. G2 puede marcarlo.
3. **Revisión de EJ-N2.10 y de la línea NTS de `Directory.Packages.props`:** sin commit; «revisión pendiente» y comentario para la presidencia.
4. **Plan de Trabajo:** citado con su línea (cuerpo L178, L275, L277; anexos L239, L260, L262, L387); no en **Fuentes.**

**V-NOV:**
- «Cuenta de la base» y «permiso»: definidos en la parte 2 de T-N2.2.2; lo previo, «se da por sabido» (deuda).
- Cuenta de la base frente a nivel del usuario: un «qué no es» y una pregunta guía.
- SRC, SRID, `geography`, EPSG: en una frase cada uno; el porqué del SRC, a T-N9.2.3.
- «0,05» sin unidad: tabla malo/bueno.

**Decisiones técnicas (se avisan):**
1. **T-N9.2.3 con 0,05** (despacho): la pregunta va en T-N2.2.3 como «¿Por qué el largo de mi tramo dio 0,05?» y remite. `ART:L1359` dice 0,02 (ILUSTRATIVA): errata a la cohesión. El «0,02 %» de la diferencia 5348/geography es otra cosa.
2. **Tabla vía × permiso:** celdas «medido» sólo las de la sonda; el resto ILUSTRATIVO o SIN VERIFICAR. Filas de técnico y consulta traducen `PA:L262`. Fila «Migración (dueña del esquema)»: criterio de esta guía.
3. **Límite hallado en la sonda:** con el `INSERT` completo, la app podría escribir la línea en el alta. Se enseña como límite; la salida (excluir la columna del `INSERT` o regla en la base) va SIN VERIFICAR, al ADR.
4. **NTS en Domain:** decisión de diseño con alternativa SIN VERIFICAR; ADR (T-N1.7.2) y T-N1.7.3.
5. **Los ejemplos usan `postgres` para todo:** advertido en T-N2.2.2.
6. **Fuentes abiertas el 2026-12-09 (R1: 3 páginas):** Npgsql *NTS*, PostgreSQL *GRANT* (doc. 19; la imagen corre 18.7) y PostGIS *ST_Length*, citadas literal. `Pruebas-de-API.md:L263` leído en `LD@19fa5b9`. NuGet de NTS 2.6.0, no abierto: se cita por `Directory.Packages.props`.

**Para la presidencia:**
- EJ-N2.10 da de alta `RN99990020` entre los km 20 y 25,1; `CDE` §3.1 dice 0 a 12,5. El texto lo declara; conviene alinear el ejemplo o el caso.
- La orden del `README`/`SALIDA` (`--network container:`) no es la que corrió (red por omisión): la `SALIDA.md` lo dice; no se tocó.

**G1/G2:** siete partes y siete filas (E5 a E7 juntas) por tema; ninguna pregunta identificadora contiene su término. Sin salidas predichas: SIN VERIFICAR la variable ausente, el borrado y la estructura de la app, las cuentas de técnico y consulta y la alternativa sin NTS en Domain. Sin repos privados nombrados ni hosts.
