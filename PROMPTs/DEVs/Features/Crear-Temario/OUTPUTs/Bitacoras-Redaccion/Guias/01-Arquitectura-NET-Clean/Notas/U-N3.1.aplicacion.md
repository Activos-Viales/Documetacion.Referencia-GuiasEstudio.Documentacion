# U-N3.1 · Aplicación (fase 1146, cap. 25)

Fecha: 2026-12-09. Aplicador (carta 019 §2.5; despacho 1146). Sólo Edit sobre `U-N3.1.md`; sin corridas.

| N.º | Decisión | Qué se hizo |
| --- | --- | --- |
| 1 | Pendiente de la presidencia | Construir o retirar EJ-N3.1. La cabecera sigue «A CONSTRUIR»; la parte 4 ya no lo da por corrido (ver 4). |
| 2 | Aplicado | (a) EJ-N3.3: párrafo de origen (EJ-N2.14 + segunda parte de EJ-N2.7: `AddInfrastructure`, CK, `Ruta.cs`, `TramoConfiguration.cs`, `Inicial`; los tres archivos medidos con `diff`, iguales a EJ-N2.7) y la orden `dotnet ef migrations add Bacheos` de `SALIDA.md`. (b) EJ-N3.16: `IConsultaDeTramos.cs` completo y los dos registros con su `using` (`Program.cs:L2,L15`; `DependencyInjection.cs:L4,L31`). |
| 3 | Aplicado | L550: SIN VERIFICAR, pendiente de corrida (falla con `[Required]` en el código). L564: deducido de `AltaDeTramoHandler.cs:L28-L35`, SIN VERIFICAR. L1054 (`rn9999`): deducido, SIN VERIFICAR, pendiente de corrida. Sin «revisión de la cadena» ni «sonda». |
| 4 | Aplicado | «Por criterio de esta guía/propio» en L158, L639, L645, L647 y puntos clave; L639 sin comillas y con remisión al ADR (T-N1.7.2, etapa 6). L379 y L689 reducidos a A CONSTRUIR sin la historia. |
| 5 | Aplicado | «Lo que la compuerta no ve»: `codigo` es `string?`; un tramo sin código daría `Null` y rojo (deducido, SIN VERIFICAR). |
| 6 | Aplicado | El 23503 viene del `curl` con `RN99990040` contra la base sin rutas (paso 8, L1101-L1107), no del pedido de la prueba. |
| 7 | Aplicado | Fila «origen negativa»: 422 SIN VERIFICAR por la API; dominio `Tramo.cs:L54-L55`, prueba `TramoTests.cs:L37`. «Completa» sale. |
| 8 | Aplicado | Cita entera de `TMIN:L276` (verificada en `19fa5b9`); la fila del 400 de Minimal APIs gana el tipo y el ancla, sigue SIN VERIFICAR. |
| 9 | Aplicado | T-N3.1.2: «Fuera de las pruebas, con `curl`», con las órdenes del paso 8. El alta sana por `curl`: **pendiente de corrida** (no se predice). |
| 10 | Pendiente de la presidencia | Revisión de `RG/` para EJ-N3.2 tras su commit. |
| 11 | Aplicado | (a) 422: RFC 4918 §11.2 «Unprocessable Entity» = RFC 9110 «Unprocessable Content» (abiertas hoy por `curl`, texto plano). (b) `.Valor`, simplificado. (c) `PUT`: HC-4 sin ejemplo en la guía; `TR` no nombra unidad que la construya, así que no se inventa remisión. |
| 12 | Aplicado (PROPUESTA) | «Qué no es» de T-N3.1.2 (endpoint frente a HTTP) y de T-N3.1.3 (ProblemDetails frente al código). Las preguntas de `ART` no se tocan. |

**Pendiente de corrida (presidencia):** falla con `[Required]` en el código (3); `rn9999` sin normalizar (3); el alta sana por `curl` (9); tramo sin código contra la compuerta (5, opcional).

**Caracteres finales (`wc -m`):** apertura 2.954; T-N3.1.1 12.029; T-N3.1.2 25.487; T-N3.1.3 19.705; T-N3.1.4 9.346; T-N3.1.5 25.203; total 94.724.
