# U-N9.1 · aplicación (fase 1150, tanda 1)

Aplicador (carta 019 §2.5; despacho 1150; carta 026 §3). 2026-12-09. Verifiqué 2, 4 y 5 en `FPT` (L139, L147-L149, L291-L292, L1533-L1534) y `esquema.sql` L83; 3 en `PL` L251. Sin corridas.

## Hallazgos

1. **Pendiente de corrida.** La búsqueda 4 queda como se capturó; comentario para la presidencia: limitarla al código y correrla.
2. **Aplicado.** T-N9.1.2 y T-N9.1.3: el sistema no construye análisis; el Plan comprueba que el cruce sea posible y el análisis lo hace el organismo (citas textuales). Sin ILUSTRATIVO en las escuelas; rehechos la pregunta 1 y «lo que no entra».
3. **Aplicado.** Queda «el visor del sistema de referencia» (`MR` §1, `PL` L251), sin la marca ILUSTRATIVO y sin repo ni enlace.
4. **Aplicado.** Fila E2: el mapa es del Bloque 1 y el control de tipos, del Bloque 2.
5. **Aplicado.** `tramos_qgis` es un rol `NOLOGIN` del que son miembros las cuentas de los técnicos. En T-N9.1.2 (partes 2, 4, 5 y puntos clave) y T-N9.1.3 (tabla y anexo).
6. **Aplicado en parte.** Queda «búsquedas sobre la revisión `8c097dc`» en la apertura y en las tres «Fuentes», y «en esa revisión» en la búsqueda 7. Pendiente de corrida: el commit que trae EJ-N9.1 y volver a correr las búsquedas 4 y 7.
7. **Aplicado con la segunda dirección.** T-N9.1.1 dice que «Servicio de mapas» es la API de mapas del lado del servidor. La tabla no cambió, para que siga igual a `Piezas.md`.
8. **Aplicado.** Puse las versiones en las dos tablas: QGIS 3.44.16 LTR, NetTopologySuite 2.6.0 y Npgsql NTS 10.0.3, tomadas de la búsqueda 5. Leaflet se ancla en leafletjs.com/install.html, que abrí hoy: «Leaflet 1.9.4 is the last 1.x release».
9. **Aplicado.** Saqué las tres frases de C1 (quedan «—») y glosé NuGet, SQL y ASP.NET Core en su primer uso.
10. **Aplicado.** Las 7 órdenes terminan en `; echo "rc=$?"`, como en `SALIDA.md` §3.
11. **Rechazado en parte.** Abrí cloud.google.com/maps-platform/terms y …/maps-service-terms, y las dos extracciones vinieron truncadas [SIN VERIFICAR]. La respuesta ahora dice «según el Plan», y la cita del Plan queda.
12. **Aplicado en el texto.** Queda «patrón general de una aplicación con mapa, dibujado con las piezas del caso», sin citar `MAP` (K13). Lo de `VIS` es de la presidencia.

## Para la presidencia

- **`Piezas.md` (RG) tiene que seguir al capítulo:**
  - versiones de QGIS y NTS;
  - «rol» en la fila de QGIS;
  - en §3, el motivo de «análisis territorial avanzado»: no es «un solo análisis»; el análisis lo hace el organismo.

  Dejé un comentario en T-N9.1.3, parte 4.
- **Sumar `S:` (privado) y `MAP` (público) a `VIS`.**

## Caracteres finales (`wc -m`)

| Bloque | Antes | Después |
| --- | --- | --- |
| Apertura | 3.610 | 3.740 |
| T-N9.1.1 | 10.994 | 11.556 |
| T-N9.1.2 | 11.801 | 12.495 |
| T-N9.1.3 | 15.533 | 16.118 |
| Total | 41.938 | 43.909 (+4,7 %) |

Las tres secciones, en el rango de 11.000 a 26.000. Sólo quité las frases de C1 y dos marcas ILUSTRATIVO.
