# Refutación v2 (dom 20/12/2026)
Código: origin/main, EJ-N1.13 y EJ-N4.11. Apuntes: Lab-Documentos/Guides/Dot-NET-Arquitectura-Guide.

| # | Grav. | Hallazgo y evidencia | Corrección (aplicada) |
|---|---|---|---|
| 1 | P0 | Cita «Interactive-Guide §2.3»: «no caben en ningún objeto» está en §2.4 (línea 319) | §2.4 |
| 2 | P1 | Fila «flujo, mismo orden» contra el tramo: la ida ponía 2b (`Tramo.Crear`) antes de ruta y repetido; el `Handle` crea después | paso 4 crea, 4a; 5 guarda |
| 3 | P1 | Bacheo: el `Handle` corre `CodigoDeTramo.Crear` antes de `GetByCodigoAsync`; la ida no lo tenía | 2a formato, 2b inexistente |
| 4 | P1 | «Interfaz en Domain o Application» no decide: `ITramoRepository` en Domain, `IConsultaDeRutas` e `IUnidadDeTrabajo` en Application (sus comentarios: «puerto») | objeto guardado → Domain; otro catálogo y confirmación → Application |
| 5 | P1 | Arista leer: T-N7.10.2 pregunta «en qué orden» y nada respondía; redactar tenía §3 | «Orden de escritura» (propuesto) |
| 6 | P1 | Perdido de v1: ruta de la PPS (RL-4) al marcar esenciales | restituido en §1 |
| 7 | P1 | No se lee solo: el diagrama usa include sin definirlo (v1 lo definía) | *Include* en Palabras |
| 8 | P2 | §2 «El criterio» vs §3 «Redactar»: la arista leer no se nombra en el índice; ir a §3 antes que §2 | no aplicado |
| 9 | P2 | Perdido de v1: actores del marco §4 (practicante y tutor no son actores) y la cita del temario U-N1.9 | no aplicado, por tamaño |

Verificado sin hallazgo: Mis-Notas §1–7 (tres pasadas, ocho cosas, intento rechazado, cuarta pregunta, tres columnas, «No decidas»), Guide §3.2, §4.2 y §4.10; `Bacheo.Crear` controla la progresiva y «ya está reparado» es precondición. Sin verificar: rol de carga en la API.
Propuesta: 8.991 caracteres; copia previa en el scratchpad de la sesión.
