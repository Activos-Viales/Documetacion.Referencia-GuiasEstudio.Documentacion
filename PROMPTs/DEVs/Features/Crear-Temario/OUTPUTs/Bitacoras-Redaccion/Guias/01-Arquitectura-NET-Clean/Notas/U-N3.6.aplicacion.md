# U-N3.6 · Aplicación (fase 1214, cap. 32)

2026-12-09. Aplicador (019 §2.5). Se aplicaron los 12 hallazgos, ninguno se rechazó. Se abrieron Learn *Use HttpContext* («HttpContext isn't thread safe») y PostgreSQL 18 `functions-info`, y se cotejaron `U-N2.2.md:L252,L414`, `U-N2.5.md:L288`, `ART:L828,L1284`, EJ-N4.10, EJ-N4.11, EJ-N2.11 (`app_tramos`), el esquema `identidad` de EJ-N3.15 y que `Bacheos` no tiene trazabilidad ni disparador.

| # | Resultado |
| --- | --- |
| 1 P1 | Aplicado: ⚠ de U-N2.5 ajustado a `Bacheos` (a `tramos_qgis` sin función según el Plan, sin fecha ni autor, SIN VERIFICAR), la fila E2 corregida y la pista mandada a T-N2.2.2. **Pendiente de corrida:** sacar `tramos_qgis` de `Bacheos` en la migración de EJ-N3.15 |
| 2 P2 | Aplicado en la apertura («Qué deja»), E2 de T-N3.6.1 y T-N3.6.2, y «Lo que no mide»: la subcadena de identidad (EJ-N3.9 → EJ-N3.15) y remisión a U-N4.3 (EJ-N4.10, EJ-N4.11). HC-8, criterio 4, queda sin medir |
| 3 P2 | Aplicado: «de las seis pruebas que se corrieron…», el resto de la suite SIN VERIFICAR; «no escribe» como deducido del código (parte 2 y falla 2). **Pendiente de corrida:** la suite entera con la API de la falla 1, y un `SELECT count(*)` o el log tras el 500 de la falla 2 |
| 4 P2 | Aplicado: el segundo bloque de T-N3.6.2 se fundió en el de T-N2.2.2 (`pg_has_role` y `session_user` en dos frases, remisión a T-N2.5.1); pistas ajustadas |
| 5 P2 | Aplicado: la mitad de la base citada de EJ-N2.11; el SIN VERIFICAR queda para la API con una cuenta así, con lo que le faltaría (esquema `identidad`, `__EFMigrationsHistory`, inferencia); fila API de la tabla |
| 6 P3 | Aplicado en parte: fuera los encabezados del ejecutor de pruebas y los dos pedidos repetidos de la falla 1 (unos 1.400). **Aviso a la presidencia:** T-N3.6.1 sigue sobre los 30.000, porque las aclaraciones de 3, 8 y 12 suman; el resto es M4 y M5, y por la carta 019 §5 no se recorta para llegar a un número |
| 7 P3 | Aplicado: «¿Qué identidad arma el servidor en cada pedido, que quien llama no puede escribir?» |
| 8 P3 | Aplicado: cita de Learn y una frase «criterio de esta guía» sobre por qué va el accesor |
| 9 P3 | Aplicado: `/docs/18/`, cita completa de `session_user` con `SET SESSION AUTHORIZATION` (texto comprobado en la página de la 18) |
| 10 P3 | Aplicado: nombres fijos e ILUSTRATIVOS; claves generadas en cada corrida |
| 11 P3 | Aplicado: T-N13.8.3 como propuesta de la guía 7 |
| 12 P3 | Aplicado: anexo con `consulta` (existe) y `admin` (no existe); el Plan en las fuentes de T-N3.6.1; ola 3 con «A CONSTRUIR, se construye en la ola 3» |

Extra, por coherencia con el 3: el punto clave de la falla peligrosa y el antipatrón «camino feliz» ya no afirman lo que no se midió.

## Caracteres finales (`wc -m`)

| Sección | Caracteres |
| --- | --- |
| Apertura | 6.530 |
| T-N3.6.1 | 51.075 |
| T-N3.6.2 | 14.329 |
| Total `U-N3.6.md` | 71.934 |
