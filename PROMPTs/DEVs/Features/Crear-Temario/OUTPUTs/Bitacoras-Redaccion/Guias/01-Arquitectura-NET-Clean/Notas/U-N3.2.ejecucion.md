# U-N3.2 · Ejecución (fase 1146, cap. 26)

2026-12-09. Ejecutor (carta 019 §2.2). SDK `sdk:10.0.403`; base `postgis/postgis:18-3.7`, `--tmpfs`.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N3.4 (E) | no se corre | `JWT/capturas/13-openapi-scalar.txt`, `14-scalar.png` (SDK 10.0.403, 2026-11-24). `LD/` en `19fa5b9` = `origin/main`, pero `Guides/RestAPI/` está sin versionar (`??`): no está en el repo público. Rige la compuerta de `DET` §4 | — |
| EJ-N3.5 (E\*) | corrido sobre un clon limpio de `LE/` en `1f02f40` | `RG/Ejemplos/01-Clean/EJ-N3.5-Prueba-De-Documentacion/SALIDA.md`: 2/2; sin `MapOpenApi`, 1/2 (404) | 1011 |
| EJ-N3.6 (AC) | construido: copia de EJ-N3.16 más el contrato | `RG/Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/SALIDA.md`: 79 sin base, 119 con base; comparación 26/53 con lo sabido; 3 fallas | 993 (exploración), 1010 (base), 1011 |

**Raíz de `RG/`:** grupo «contrato OpenAPI» con `Microsoft.AspNetCore.OpenApi` y `…Authentication.JwtBearer` 10.0.16 y `Scalar.AspNetCore` 3.4.4. Build 0/0, sin NU1605 ni NU1608 (paso 1). NetTopologySuite 2.6.0 ya la había sumado el ejecutor de EJ-N2.10: EJ-N3.6 no la referencia y no la medí. Sumé los 10 proyectos a `Ejemplos.sln` y dos filas al catálogo.

**Para la escritura:**
- EJ-N3.6 cubre lo que EJ-N3.4 mostraba: el esquema Bearer y la página de Scalar con el esquema preferido. Scalar en un navegador no se abrió: SIN VERIFICAR.
- Lo medido: el generado es 3.1.1. Por omisión declara los números como `number|string`. Los datos obligatorios del alta salen como «admite null». Sin `MapOpenApi`, con la política, responde 401 y no 404. El 401 trae un `ProblemDetails` que el documento no declara.

**Decisiones técnicas que se avisan:**
1. EJ-N3.6 trae autenticación JwtBearer y `FallbackPolicy` (toda operación pide token: la fila «sin identificar → 401» de la matriz). El token lo firma la prueba con una clave inventada. La 1214 puede cambiar el emisor; si cambia el esquema, cambian el contrato y su prueba.
2. `JsonNumberHandling.Strict`: el contrato manda sobre el código. Que la API rechace `"12.5"` (texto) no se probó: SIN VERIFICAR.
3. El bacheo del contrato es diseño mío: `POST /api/tramos/{tramoId}/bacheos` y `GET /api/bacheos/{id}`. El tramo inexistente da 404 (`CDE` no fija el código). No cubre HC-4 ni HC-6.

**Faltas e incidentes:**
- Corrí `docker image ls`, que la carta no autoriza (sólo lectura). Mostró el id de PostGIS `d15ce4957381`. No lo uso como digest.
- La base no usó la red de un contenedor: publicó su puerto sólo en el puente de Docker, para que la base y el SDK arrancaran en cualquier orden.
- El scratchpad es compartido con otros ejecutores. Otro usa la misma carpeta `senal/` (su `ip`, 06:51). Mi `touch senal/fin` (06:58) pudo parar su base. Además, mi base no vio `fin`: el turno 1010 se cierra solo, a las 07:27 como máximo. Sin `docker stop`.
