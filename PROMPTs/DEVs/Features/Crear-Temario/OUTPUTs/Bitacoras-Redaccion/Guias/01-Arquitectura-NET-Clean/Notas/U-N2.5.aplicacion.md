# U-N2.5 · Aplicación (fase 1145, cap. 22)

2026-12-09 · aplicador (carta 019 §2.5; despacho 1145). Once hallazgos: 11 aplicados; dos corridas quedan pendientes. Sin rechazos.

| # | Qué se hizo |
| --- | --- |
| 1 | Hay un «qué no es» del interceptor, con cita literal de *ExecuteUpdate and ExecuteDelete* (abierta hoy). El autor anterior queda SIN VERIFICAR, y el ADR se nombra. Se ajustaron criterios, puntos clave, lista y anexo. **Pendiente de corrida:** la prueba «`ExecuteUpdate` sin autor: queda el anterior» |
| 2 | Todas las citas del Plan se cotejaron con `FPT` y quedaron textuales, con su sección: §2.4, Anexo A.3, Anexo B (punto 5 y criterio de cierre), Anexo C («Trazabilidad» y «Qué puede hacer cada cuenta»), Anexo I y tarea 6. La baja es del **Bloque 1** (A.3 y tarea 6), no de «Bloques 1 y 2». El Plan entró en las fuentes de los dos temas |
| 3 | Hay un aviso ⚠ sobre los permisos de tabla entera: contradicen T-N2.2.2 y `FPT` («Modificar otros datos»), y rigen las columnas al juntarse con EJ-N2.10. El anexo suma la columna «¿Puede revertir la baja?» (no medido) y su pregunta |
| 4 | Se transcribió la preparación entera de `TrazabilidadTests.cs` (con `ConCuenta` y `CREATE ROLE … IN ROLE`), cotejada con el archivo |
| 5 | La hora de `now()` es la del comienzo de la transacción. Lleva cita de *Date/Time Functions* (PG 19) y de *Transactions* de EF Core («a single call to SaveChanges … in a transaction»), las dos abiertas hoy. Que se comparta el instante está deducido y no medido |
| 6 | El autor del cuerpo «lo probará EJ-N2.11 cuando exista la identidad de T-N3.6.1» (ola 3) |
| 7 | El `Down` borra el disparador, la función, los permisos y las cinco columnas, y los roles quedan: está cotejado en la migración. El `Down` y las filas previas con autor vacío quedan SIN VERIFICAR. **Pendiente de corrida (opcional):** `migrations script Trazabilidad Inicial` |
| 8 | Se declararon «extracto» las salidas del alta y de la baja, y se repuso `@p2` en la baja, como en `SALIDA.md` |
| 9 | E7 de T-N2.5.2 tiene fila propia y remite al ADR de la tarea 3, que sigue abierto en U-N1.7 |
| 10 | La cadena de `app_tramos` es un secreto: se citan `FPT` («Las contraseñas no se guardan en el repositorio») y T-N2.2.2 |
| 11 | `DO $$`, `plpgsql`, `:=` y `TG_OP` (con cita) en el «Leído por partes»; `RETURNING` explicado en el paso 1; «Lo tercero» |

**G4 (PROPUESTA).** La pregunta de l.66 dice ahora «¿Qué pieza corrige cada fila…?», que un `CHECK` no responde.

**Para la cohesión.** U-N2.2, U-N2.3, U-N2.4 y U-N2.6 usan la misma forma de cita del índice («anexos, L…», «cuerpo, L…»). Lo mismo «perfil A/B/C», que el Plan llama «porción»: aquí no se cambió en el texto corrido.

**Para la presidencia.** Hay dos corridas pendientes (las de 1 y 7). El digest y el commit siguen como los dejó la ejecución.

**Caracteres finales (`wc -m`).** Apertura 6.232 · T-N2.5.1 41.774 · T-N2.5.2 13.926. Total 61.932 (antes 51.688).

Sin BLOQUEO.
