Método: mesa de escritura del capítulo (carta 019 §2.3; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T12:xx-03:00
Quién: escritura de U-N5.4 (fase 1149). Voces: V-QA (técnica), V-ACA, V-EDM, V-NOV

# U-N5.4 · Escritura

**Largo (`wc -m`).** Apertura 9.998 (con el ejemplo base); T-N5.4.1 32.107; T-N5.4.2 33.427; T-N5.4.3 33.527; archivo 109.059. Código y salida: 14.071, 15.725 y 15.100. **Alarma (026 §3, 13): las tres secciones pasan de 30.000; se señalan.** Motivo: M4 y 026 §3 (1 y 3) piden enteros los 13 archivos de EJ-N5.8 (≈ 30.000), y cada sección pega la salida de su falla provocada.

**Fuentes y corridas.** Sin cómputo. Código y salidas, copiados por script desde `RG/` (`[…]` = omitido). EJ-N3.15 y EJ-N2.12 en `aa7a889`; EJ-N5.8 sin commit (`<!-- etapa 6 -->` en «Dónde»). Abiertas el 2026-12-09: módulo PostgreSQL de Testcontainers (`grep -ci postgis` = 0 en el HTML), Resource Reaper y el apéndice A de PostgreSQL 18; fechas de NuGet por su API. Plan: `PC:L236-L237`, `PA:L131`, `L239`, `L262`, `FPT:L616`, `L752-L756`, `L1562`, verificadas.

**Decisiones técnicas (se avisan).**
1. EJ-N5.8 va como «Ejemplo base» de la apertura (PL §4): atraviesa los tres temas.
2. Reparto: T-N5.4.1, proyecto, ayudante, cuentas, negativas y falla 1; T-N5.4.2, escrituras y falla 2, con la tabla criterio → prueba; T-N5.4.3, `compose.yaml`, guiones, generador, la espera y Testcontainers.
3. `esquema.sql` es generado: sólo su tramo del disparador (L91-L110), del que dependen las salidas; entero en T-N2.5.1.
4. La falla 2 se presenta sin nombrar a ID-1 (lo de ID-1 es aviso). La línea de ID-1 va como pidió la presidencia, con «I4» en lugar de «etapa 4», que el lector no conoce.
5. TC-801 (Anexo de T-N5.4.2) sigue la numeración de U-N5.6 (HC-2.1 → TC-201).
6. La prueba de la fecha no se vio en rojo en EJ-N5.8: el texto lo dice y remite a EJ-N2.11.

**Lo que `PL` no resolvió.** El estado de un AC sin commit en «Dónde». La ficha de un ejemplo hueco dentro de la parte 4 (§11.4 es para H-n): usé sus tres rótulos en negrita, sin `###`.

**V-NOV.** Marcó: superusuario, rol y SQLSTATE (términos de apoyo); `session_user` y `clock_timestamp` (una frase); cuenta frente a autor (bloque 2 de T-N5.4.1); `app_tramos` frente a `tramos_app` (una línea); el código 1 sin pruebas (T-N5.4.3). Queda declarado: `await using` y la transacción se dan por sabidos (C# básico; T-N2.1.3).

**Glosario común.** Superusuario, rol, SQLSTATE, Testcontainers.

**Para la presidencia.**
(a) Tres secciones de más de 30.000.
(b) `La_base_rechaza_con_42501`: si la base acepta, la aserción falla antes de `RollbackAsync`; deshace el `await using` (SIN VERIFICAR). Un `try/finally` lo haría explícito: pendiente de corrida.
(c) El límite imprime «escrito por tramos_app» aunque la cuenta sea `postgres` (texto fijo): el extracto de la falla 1 no lo pega.
(d) Para cerrar la fecha en EJ-N5.8 haría falta una falla que la ponga en rojo: pendiente de corrida.
(e) Revisión de EJ-N5.8 tras el commit.
