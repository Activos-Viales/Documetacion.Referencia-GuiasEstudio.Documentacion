# U-N3.2 · Aplicación (fase 1146, cap. 26)

Fecha: 2026-12-09. Aplicador (carta 019 §2.5; despacho 1146). Sólo Edit sobre `U-N3.2.md`; sin corridas. El código sigue idéntico a `RG/`: lo que corrige un comentario va en prosa.

| N.º | Decisión | Qué se hizo |
| --- | --- | --- |
| 1 | Aplicado en el texto; pendiente de la presidencia | T-N3.2.2 parte 2: el requisito no depende del esquema; la identidad del panel, [U-N3.3]. Decidir antes de la 1214: cookie en el contrato o Bearer provisional. |
| 2 | Pendiente de la presidencia | Construir o retirar EJ-N3.4. Sumado a la cabecera de T-N3.2.2 como A CONSTRUIR (`DET:L160`). |
| 3 | Aplicado | «Lo que la firma no ve»: `codigo` obligatorio en el generado y no en el contrato, con la cita de *include-metadata* («required»). `required` en la firma: pendiente de corrida. |
| 4 | Aplicado | Parte 2: los dos 200 también declarados; sin atributos, SIN VERIFICAR, pendiente de corrida. Párrafo tras el controlador sobre su comentario. `SALIDA.md`: presidencia. |
| 5 | Aplicado | 24 → 23. `SALIDA.md`, paso 4: presidencia. |
| 6 | Aplicado | (a) Se cita *include-metadata*, «Numeric types» (`AllowReadingFromString` por omisión; `decimal` → `[number,string]`; `Strict` → `number`); se quitó lo de la corrida. (b) Pregunta guía como condición; nota tras `DocumentoOpenApiTests.cs`: «Un null también da 400», pendiente de corrida. |
| 7 | Aplicado | Antipatrón y fila de criterios, «criterio de esta guía», con la opción oficial «Limit OpenAPI document access to authorized users». |
| 8 | Aplicado | «`<rev>`» con marca de etapa 6 (apertura y EJ-N3.5); EJ-N3.4 «no publicada; lo cubre EJ-N3.6»; sin «K-I.1» ni «temario». |
| 9 | Aplicado | Ancla `#abstract` (medida con `curl`) y título de la sección, en la cita y en las fuentes. |
| 10 | Aplicado | Punto 3 de la definición de terminado (`PA:L239`), como U-N3.1:L10. |
| 11 | Aplicado | EJ-N3.5 «E, salida del 2026-12-09», en la cabecera y en la parte 4. |
| 12 | Aplicado | Tras `TokenDePrueba.cs`: `MapInboundClaims` (omisión `true`) y `ClockSkew` (omisión 300 s; el token vence hace 5 min), citados; con la tolerancia por omisión, SIN VERIFICAR. «el campo `codigo`». Scalar sin «línea 10.0». La medida de 4,1×: dato para la presidencia. |
| G4 | Aplicado (PROPUESTA) | «Qué no es»: el README (T-N3.2.1) y Postman (T-N3.2.4). Las preguntas no se tocan. |

**Fuentes nuevas** (abiertas hoy, cita literal): *include-metadata*; `MapInboundClaims`; `DefaultClockSkew`.

**Pendiente de corrida (presidencia):** el generado sin `ProducesResponseType` (4); un pedido con `null` (6b); `required` en la firma (3); token vencido con `ClockSkew` por omisión (12, opcional).

**R5:** «TokenValidationParameters DefaultClockSkew» y «JwtBearerOptions MapInboundClaims default» → la referencia de la API.

**Caracteres finales (`wc -m`):** apertura 4.982; T-N3.2.1 38.616; T-N3.2.2 12.919; T-N3.2.3 27.795; T-N3.2.4 18.593; total 102.905.
