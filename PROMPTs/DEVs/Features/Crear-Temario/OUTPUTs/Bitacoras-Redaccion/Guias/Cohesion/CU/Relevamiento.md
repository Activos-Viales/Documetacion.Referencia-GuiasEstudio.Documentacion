# CU · Relevamiento (dom 20/12/2026, origin/main)

## Piezas
| Pieza | Dónde | Aporta | Falta |
|---|---|---|---|
| Descubrir funcionalidades | G3 T-N7.3.2 | Entrevista por perfil; cita la tarea 1 del Plan: «registrar los casos de uso actuales» | Cómo registrarlos: no lo enseña |
| Historia | G3 T-N7.3.3, T-N7.3.4 | Rol, qué, para qué; dado/cuando/entonces | Sólo dice «no es un caso de uso», sin definirlo |
| Análisis funcional y técnico | G3 T-N7.4.1, EJ-N7.9 | Datos, reglas, error; dónde se valida | Flujos, precondición, poscondición |
| Actores | Marco §4 | Usuarios de los ejemplos y actores de la idea | Actor como técnica, primario o secundario |
| Historias HC-1 a HC-14 | Caso-De-Estudio §3.2 | Historias con criterios y estado del código | Una especificación de CU |
| Caso de uso de Clean | G1 U-N1.5, T-N1.5.1, T-N1.5.4 | Command + handler; «¿Qué quiere hacer el usuario de carga?» | Que el handler realiza un CU de análisis |
| Issue de entrada | G8 T-N14.3.2, EJ-N14.3 | Sección «Casos de uso»: 1 flujo + 3 rechazos de HC-5 | Es una lista de escenarios; nadie la define |
| Spec | G5, Plantilla-Spec | User Scenarios, Edge Cases, CA-x.y | Puente con flujos y excepciones |
| Cadena SDD | Lab-Documentos SDD-Guide §6, §12 | NB → CU-XX → RN-XX → ADR → US; un archivo `CU-XX-*.md` | Plantilla de CU: no la trae |
| Glosario | Anexos/Glosario.md | Caso borde, caso de prueba | Caso de uso, actor, flujo, regla de negocio |
| Temario | 00-Temario | Ids hasta U-N7.7; U-N7.8 aprobado (traspaso) | Id libre: U-N7.9, o T-N7.3.5 en U-N7.3 (esencial, tarea 1) |

## Ejemplos candidatos
- **CU Alta de tramo** (HC-2). Actor: carga. Excepciones: código repetido, ruta inexistente (422), forma (400). Clase: `AltaDeTramoHandler` (EJ-N1.13); tareas en EJ-N7.9.
- **CU Alta de bacheo** (HC-5). Precondición: el tramo existe. Excepciones: progresiva fuera, área ≤ 0, tramo inexistente, iguales al issue de EJ-N14.3. Clase: `AltaDeBacheoHandler` (EJ-N4.11; T-N1.5.4).
- Opcional: **Consultar tramos** (HC-3, query `ObtenerTramoPorId`) y **Dar de baja** (HC-14, poscondición: se conserva).
- Sin clase (A CONSTRUIR): HC-4, HC-6. HC-7, HC-8 y HC-9 son requisitos, no CU.

## Puente que falta
Hoy «caso de uso» tiene tres sentidos sin enlace: clase de Clean (G1), lista de escenarios del issue (G8) y CU-XX de la cadena SDD. Falta una fila que diga: historia HC-n ↔ CU (actor, flujos, pre y pos) ↔ RN ↔ criterios CA ↔ command/handler. Las alternativas y las excepciones pasan a criterios y casos borde, y la poscondición a la prueba. Sin plantilla de CU en ninguna de las dos fuentes, la plantilla y el diagrama se investigan en la fase que redacte (R1, R3).
