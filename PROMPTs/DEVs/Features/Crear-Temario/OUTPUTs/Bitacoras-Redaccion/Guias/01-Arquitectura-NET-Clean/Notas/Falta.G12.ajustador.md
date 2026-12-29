Método: ajustador (carta 031 §2.1), fase 1236, grupo G12 · 2026-12-09

# Falta G12 · ajustador (U-N4.10, U-N4.7, U-N4.8, H-1, Anexo-Mapeos)

Script: `Notas/diffs/G12.1236.aplica.py` (reemplazo exacto, cada cadena una sola vez). Diffs: `Notas/diffs/<capítulo>.1236.diff`; los de U-N4.8 y H-1, vacíos. Bloques de código existentes: intactos (comparados uno por uno).

## Pistas

| Capítulo | Preguntas | Con pista | Sumadas | Sin pista |
| --- | --- | --- | --- | --- |
| U-N4.10 | 19 | 19 | 19, debajo, con ancla `[T-N4.10.x, parte n](#…)` | 0 |
| U-N4.7 | 23 | 23 | 0: ya la traían | 0 |
| U-N4.8 | 6 (T-N4.8.2) | 6 | 0: ya la traían | 0 |
| H-1, Anexo | sin parte 5 | — | — | — |

Ninguna pista da la respuesta. Ninguna respuesta falta en la guía. Para la presidencia: las pistas de U-N4.7 y U-N4.8 van en la misma línea y nombran la parte sin enlace. Las de U-N4.10 van debajo y con enlace. U-N4.8, «¿Cuándo no aplica?», remite además a T-N13.2.3 (etapa 6).

## Órdenes

Sumadas, copiadas de la `SALIDA.md` de cada ejemplo:
- **U-N4.10:** «Cómo se corre», en la apertura: los dos `docker run`, Node y SDK, con el orden de uso. Además, la orden de cada paso: paso 3 (`npm run anfitrion &` y `wget`), paso 4 (`mv mapa-tramo/dist mapa-tramo/dist.aparte`), paso 6 (`dotnet test … --logger "console;verbosity=detailed"`) y paso 7 (`dotnet run … --launch-profile http &` y `curl`).
- **Anexo-Mapeos:** los `docker run` de la base y del SDK, y `docker stop`, en lugar de «está en `SALIDA.md`».

Faltan (no se inventaron):
- **U-N4.10, paso 5:** la orden que borra `bin/`, `obj/` y `wwwroot/` no está en §5. Hay una en F2, pero borra también el panel.
- **U-N4.10, paso 4:** la `SALIDA.md` dice «se devolvió después», sin la orden.
- **Fallas F1 a F4 y viaje en navegador:** el texto las muestra como evidencia y no manda reproducirlas. Sus órdenes siguen en `SALIDA.md` §8 y §11.

U-N4.7 y U-N4.8 ya traían sus órdenes.

## Ajuste mecánico y siglas

- **Fuentes:** en U-N4.10, `MS-JS` y `LF-INS` pasan a sigla en su segunda mención (en «Fuentes» de T-N4.10.2 y de T-N4.10.3). Sale la fecha de consulta que «Fuentes» ya trae en cuatro lugares: `schedule.json` y NUnit (U-N4.10), `WCAG22-ERROR` (U-N4.7) y *What's New in EF Core 11* (Anexo). En U-N4.7, las URL de L78 y L562 están dentro de archivos del ejemplo: no se tocaron.
- **Entorno:** «Qué se necesita» de T-N4.10.1 pasa a la forma corta, con remisión a la apertura. Lo demás está en «Precondiciones», «Fuentes» o en la tabla de versiones: queda.
- **«En C1 no hay diferencia»** (U-N4.10, L84 y L796): queda. Los dos párrafos siguen con lo que cambia con C.
- **Siglas:** 5 anclas `PC:L…` (U-N4.10) y 8 `ART:L…` (U-N4.7) pasan a `<!-- etapa 6: … -->`. E1 a E7, C1 a C5 e I6 se explican en «Para quién» de U-N4.10, con enlace al marco. En U-N4.7 se explican E3 a E7 y C1 a C5. U-N4.8 y H-1 ya las explicaban, y el Anexo no las usa.

## Caracteres (`wc -m`)

| Capítulo | Antes | Después | Δ |
| --- | --- | --- | --- |
| U-N4.10 | 104.978 | 109.110 | +4.132 |
| U-N4.7 | 106.412 | 107.065 | +653 |
| U-N4.8 | 25.185 | 25.185 | 0 |
| H-1 | 3.848 | 3.848 | 0 |
| Anexo-Mapeos | 14.399 | 15.021 | +622 |
| **G12** | **254.822** | **260.229** | **+5.407 (+2,1 %)** |
