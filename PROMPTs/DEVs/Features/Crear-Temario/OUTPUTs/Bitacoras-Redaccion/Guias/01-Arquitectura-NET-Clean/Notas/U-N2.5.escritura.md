# U-N2.5 · escritura (fase 1145)

**Largo** (`wc -m`): apertura 6.075; T-N2.5.1 32.543; T-N2.5.2 13.070; capítulo 51.688. `TR` §3 estimaba 12 mil (4,3×): el código escrito a mano (M4) y la salida de cada vía. No se recortó (carta 019 §5).

**Lo que `PL` 0.4 no resolvió:**
- Copia que crece: M4 pide el archivo escrito a mano completo. Los archivos nuevos van enteros; de `Tramo.cs`, `TramoConfiguration.cs`, `DependencyInjection.cs` y `TramoRepository.cs`, sólo lo que se suma, como U-N2.2. Comentarios acortados, con aviso en el texto.
- Prueba de 484 líneas: va entera una (la vía QGIS) y las demás en tabla, con su línea de `SALIDA.md`.
- Prueba de la ola 3: marca «A CONSTRUIR: se construye en la ola 3» en la cabecera, la apertura y la parte 4, como pide el despacho. El texto publicado no debería decir «ola»: lo decide la etapa 6.
- Ejemplo base en la apertura (§4, `TR-G4` PL 5).

**V-NOV:**
- «¿Por qué no basta el valor por defecto?»: tercer bloque de la parte 2.
- `session_user` frente a `current_user`: cita literal; si darían lo mismo, SIN VERIFICAR.
- Siglas 23502, 23505 y 42501: explicadas en su primer uso.
- «¿Quién puede dar de baja?»: el caso no lo fija (§6); dicho en la parte 2.
- Spring: equivalencia `AuditorAware` ↔ `IAutorActual`, con cita (regla 4).

**Decisiones técnicas que se avisan:**
1. El servidor de la fecha es el de la base, porque es el único que ven las dos vías (criterio de esta guía, rotulado). El ADR de la tarea 3 puede elegir otro mecanismo; U-N1.7 sigue abierto (P-14) y se remite.
2. El límite del formato del código (RX12) se enseña en T-N2.5.1 y se remite a U-N9.3, no a T-N9.3.4, que es de reglas espaciales.
3. Se borró una afirmación sobre la respuesta de la API ante 23505: no se corrió (M5).

**Para la cohesión y la presidencia:**
- U-N2.1 (T-N2.1.1, parte 3, E3) deja el límite del conversor SIN VERIFICAR: EJ-N2.11 ya lo midió.
- U-N2.2 (T-N2.2.2): «Borrar filas: No (SIN VERIFICAR)» de la cuenta de la aplicación ya tiene medida (42501). EJ-N2.11 da `INSERT` y `UPDATE` sobre la tabla entera porque no trae la línea; al juntarse con EJ-N2.10 rigen los permisos por columna.
- HC-4 dice «A CONSTRUIR; el tramo no tiene operación de cambio»: `Tramo.Corregir` ya existe en EJ-N2.11 (`Caso-De-Estudio.md` §3.2).
- HC-8 pide trazabilidad también en el bacheo: ningún ejemplo la construye. A CONSTRUIR.
- Revisión del commit de EJ-N2.11 (marca HTML en la apertura) y digest de PostGIS: SIN VERIFICAR.
- Interceptores (2026-10-16), *Trigger Functions* y *System Information Functions* (PostgreSQL 19) y Spring Data JPA 4.2.0 *Auditing*: abiertas el 2026-12-09.
