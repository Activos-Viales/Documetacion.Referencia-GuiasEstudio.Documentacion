Método: revisor de costura (carta 039 §2.2; despacho 1328), grupo MAP-b, sin cómputo
Fecha-hora: 2026-12-09T21:4x-03:00
Quién: revisor de MAP-b (U-N9.3)

# Costura MAP-b · revisión

**Veredicto: CONFORME.** Hay 2 pendientes hechos y 1 en BLOQUEO, con sus turnos y su motivo, como permite el §2.1. Hice dos correcciones de forma.

## Pendientes «Para la 1328»

| Pendiente | Comprobación |
| --- | --- |
| Los dos `CHECK` de T-N9.3.4 | BLOQUEO, turnos 1479 y 1482. El texto sigue SIN VERIFICAR, con su motivo: L1636 dice «no se corrió» y la ficha, en L1932, «sin correr». Bien que no se pegue nada en `SALIDA.md`: el turno 1465 corrió otra versión, con `SET ROLE`, y el caso `RN99990050`/`RH0001` no dio salida. |
| `.env.example` con `../../../../` | Hecho (`git diff`). Los `README.md` de EJ-N9.4 y EJ-N9.5 dicen `"$HOME/pruebas-mapas.env"`, lo mismo que el capítulo en L110, L111 y L1143. |
| `372f648` en «Dónde» | Está en L90 (EJ-N9.4) y en L1137 (EJ-N9.5). Es ancestro de HEAD y trae las dos carpetas, y desde ahí no hay commits sobre ellas. |

## Controles

- **Remisiones:** la lista no pide ninguna para U-N9.3. Las 22 anclas `](#…)` existen: las de N9 están en la pieza y las de otras guías, en 01, 02 y Entorno.
- **Código del capítulo y `RG/`:** comparé los 45 bloques con un script. 38 son iguales a `RG/`. Las diferencias son intencionales: el diagrama, el `cd` de L108 y L1141, la elisión de L1162, los `CHECK` de L1627 (son criterio, no están en `RG/`) y las preguntas de L1939.
- **Bitácora en `RG/`:** busqué con `grep` presidencia, hallazgo, fase, turno, despacho, `etapa 6`, `<!--`, SIN VERIFICAR y «pendiente de corrida» en EJ-N9.4 y EJ-N9.5. No hay nada. «Estado: A CONSTRUIR, construido y corrido» es la fórmula de 10 README.
- **Encendido:** `docker ps -a --filter name=guias-ej-n9` da 0, sin volúmenes de EJ-N9.4 ni EJ-N9.5.

## Correcciones de forma (revisor)

1. En U-N9.3, L1636, saqué `<!-- pendiente de corrida: presidencia (aplicación de la 1150, hallazgo 2) -->`, que era un comentario a la presidencia. El SIN VERIFICAR visible se queda. La corrida va abajo, para el barrido.
2. En U-N9.3, L1888, EJ-N5.13 decía «Su estado: A CONSTRUIR.», pero ya está construido en `Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/` (`b71537c`, en HEAD). Ahora dice «Dónde: `Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/` del repositorio de guías.».

## Para el barrido y la presidencia

- **`Corridas-Pendientes.md`:** hay que correr `EJ-N9.5/tests/reglas-del-codigo.sql` después de los pasos 1 y 2 de `correr.sh`, con un turno de 2 CPU y 4 GB. Si confirma, sale el SIN VERIFICAR de L1636 y de L1932 y se agrega un paso «3b» en `SALIDA.md`.
- **`tests/reglas-del-codigo.sql`** está en `RG/` sin seguimiento (`??`) y sin correr en su versión final. Nada lo cita: en el commit se deja o se saca.
- **Cohesión (V5):** `372f648` no trae los README ni el `.env.example` corregidos en esta fase. Después del commit de cierre, el «Dónde» de EJ-N9.4 y EJ-N9.5 queda una revisión atrás.
