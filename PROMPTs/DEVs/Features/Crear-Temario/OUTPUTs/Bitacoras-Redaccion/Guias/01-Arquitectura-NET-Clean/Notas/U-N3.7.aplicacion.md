# U-N3.7 · Aplicación (fase 1214, cap. 33)

Fecha: 2026-12-09. Aplicador (carta 019 §2.5; despacho 1214). Sólo Edit sobre `U-N3.7.md`; sin corridas. Los 12 hallazgos, aplicados; ningún rechazo.

| N.º | Decisión | Qué se hizo |
| --- | --- | --- |
| H1 | Aplicado; pendiente de la presidencia | Cabecera: «E; ruta y revisión: A CONSTRUIR, al publicarse». El párrafo del clon sale; queda A CONSTRUIR y SIN VERIFICAR para el lector. Se suma `/auth/validate` (`AuthEndpoints.cs:L49`, verificado). Esperar la publicación o retirarlo: presidencia, junto con EJ-N3.1 y EJ-N3.4. |
| H2 | Aplicado | OIDC: «El Plan no lo pide», con la cita literal de `PC:L232` (no dice dónde viven las cuentas). «Cuentas dentro de la aplicación», como criterio de esta guía, con el sistema concreto SIN VERIFICAR y remisión a T-N3.3.3. Igual en el servidor independiente. |
| H3 | Aplicado (G4, PROPUESTA) | OIDC: ingreso hecho por otro servicio, «a menudo de otra organización»; frase: la cuenta que ya tienen en el organismo. Servidor independiente: «decisión de despliegue propia», con su «no es OIDC». |
| H4 | Aplicado | MAUI: «su propio ciclo de entrega: el contenedor por la tienda y el contenido por el canal», con [U-N13.1] y marca de etapa 6. |
| H5 | Aplicado | `LD` reemplazado por el nombre de la guía y su tema en el primer uso (`TAUTH`, `TEM-CONSUMO`). MAUI y ADR al glosario de la unidad. |
| H6 | Aplicado | BFF: «mismo nombre, otro foco», con la cita literal de `TEM-ARQ` L140 (abierta en `19fa5b9`) y su fila en Fuentes. |
| H7 | Aplicado | BFF: el argumento con el caso (cookie, llamada desde el servidor, sin token); L123 queda para el caso con token. |
| H8 | Aplicado | «Criterio de esta guía» en API key, servicio a servicio y mTLS; en mTLS, las dos frases literales de `TAUTH` L115. |
| H9 | Aplicado | Mermaid: nodo «Emisor de tokens» para el celular y nodo «BFF» entre el panel en el navegador y la API. |
| H10 | Aplicado | «Para quién»: por qué no tiene escenario propio; E5 por la guía 7 (`ART:L167`). |
| H11 | Aplicado | Primera pregunta rotulada «(Identificación)» y reescrita como producción. |
| H12 | Aplicado | Plan de Trabajo en Fuentes (cuerpo, L177, L178, L231, L232), como U-N1.7. |

**Aviso para U-N3.3 (H7):** `TEM-CONSUMO` L125: un `DelegatingHandler` de `IHttpClientFactory` corre en otro scope que el circuito de Blazor y no ve sus servicios scoped; pesa sobre el reenvío de la cookie.

**Coherencia con U-N3.3 (no escrito aún):** la cabecera remite a T-N3.3.2 para EJ-N3.7, y la fila BFF a [U-N3.3] para la cookie; si U-N3.3 cambia la forma, alinear.

**Pendiente de corrida:** ninguno. **Lámina** (`N` §8, ítem 6): no es de este rol.

**R5:** sin búsquedas nuevas.

**Caracteres finales (`wc -m`):** apertura 2.375; criterio y glosario 2.370; mapa 1.110; tabla y familia 8.737; EJ-N3.7 1.652; preguntas 929; calidad y puntos clave 1.625; fuentes 1.713. Total 20.511 (antes 18.399; ×5,1 de `TR` §3; no se recorta, M13).
