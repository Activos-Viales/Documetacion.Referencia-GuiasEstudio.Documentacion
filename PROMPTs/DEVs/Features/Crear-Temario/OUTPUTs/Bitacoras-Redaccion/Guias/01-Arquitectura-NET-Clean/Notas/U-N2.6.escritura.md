# U-N2.6 · escritura (fase 1145, cap. 23)

**Largo (`wc -m`):** apertura 4.771; T-N2.6.1 16.547; T-N2.6.2 17.270. Total 38.588 (TR: 12k, 3,2×). Pesan los SQL a mano (M4) y las salidas; sin recorte (019 §5). 14 `####`.

**Lo que `PL` no resolvió:**
1. **Ejemplo base** (PL §4) con EJ-N2.12 en la apertura: cruza los dos temas (guion 1 en T-N2.6.1; 2 y 3 en T-N2.6.2).
2. **Guiones de captura** (`comun.sh`, `probar-permisos.sh`, `1..3-*.sh`): no van completos; sí los 4 SQL y las órdenes que escribe el lector (M4). Los guiones envuelven esas órdenes.
3. **Fichas sin archivo** (ficha de respaldo, guion de restauración): comentadas en la parte 7 (PL §5.2, `TR-G6` PL 6); criterio de esta guía.
4. **Plan de Trabajo:** citado por línea (anexos L228, L262, L390), no en **Fuentes**, como U-N2.2.

**V-NOV:**
- Rol, superusuario, contenedor limpio, `psql`, código de salida, TOC y ACL: definidos en su primer uso.
- Leer `\dp`: las letras `r`, `a`, `w` se deducen cruzando `GRANT` (paso 1.7) con `\dp` (paso 1.4); `d D x t m`, SIN VERIFICAR (no abrí la página de privilegios: tope R1).
- «Los datos están» frente a «los permisos volvieron»: par malo/bueno y pregunta guía.
- Bash corto: «se da por sabido» (deuda del temario).

**Decisiones técnicas (se avisan):**
1. **Fuentes abiertas el 2026-12-09:** PostgreSQL 18 (doc. 18.7, la versión de la corrida) *SQL Dump*, *pg_dump*, *pg_restore*, citas literales. `ART`/N2 citan `PG-DUMP` en `current` (19); uso la 18.
2. **Cuentas y sus claves en `sql/cuentas.sql`:** el Plan pide «Contraseñas fuera del repo» (L262). El texto lo enseña como límite del ejemplo (ILUSTRATIVAS, base descartable) y remite al ADR.
3. **Nombres de cuentas:** EJ-N2.12 usa `tramos_app`; la sonda de EJ-N2.10, `app_tramos`. Se declara en T-N2.6.1, parte 4; unificar es de la presidencia.
4. **Lo no corrido va SIN VERIFICAR:** `pg_restore` sin cuentas (su rc), restaurar con cuenta no dueña, otra versión de PostgreSQL, `template1` modificada, base con datos, `ANALYZE`, tamaño con base grande.
5. **EJ-N2.I:** «se construye en la ola 3», sin salida; anclado a `ART` §7 (I5).

**Para la presidencia:**
- Revisión de EJ-N2.12 pendiente de commit (comentario en la apertura). Digest de `postgis/postgis:18-3.7` no leído: la versión 18.7 sale de la cabecera del volcado.
- EJ-N2.12, paso 3.4, mide tres celdas que T-N2.2.2 deja SIN VERIFICAR (app no borra: `permission denied`; app no cambia estructura: `must be owner`; técnico no cambia superficie), sobre el esquema sin geometría. Lo digo en T-N2.6.2; actualizar U-N2.2 es de su aplicador.
- `ART` U-N2.6 pide «N6»: tomé U-N6.2 (T-N6.2.2, T-N6.2.3), como `TR` §9; T-N6.5.3 remitido en E4.

**G1/G2:** siete partes por tema, siete filas (E5 a E7 juntas); preguntas identificadoras sin su término (T-N2.6.1 y T-N2.6.2 las de `ART`). Toda salida citada sale de `SALIDA.md` con su paso; extractos de `\dp` y de `pg_restore --list` copiados textuales. Sin repos privados ni hosts.
