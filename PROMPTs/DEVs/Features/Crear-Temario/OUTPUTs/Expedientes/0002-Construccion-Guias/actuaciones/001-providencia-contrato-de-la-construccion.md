| Fila | Valor |
| --- | --- |
| Tipo | providencia |
| Fecha | 2026-12-08 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Providencia — el contrato de la construcción

## 1. El OK

Quien pidió dio el OK el 2026-12-08 a las 15:35, en la consola de workspace-dev-9d (transcripto 84068e68, origin human; INFRA lo verificó a las 15:4x). Literal:

> «aprobado, no se si vos vas a ejecutar al prompt o le vas a dejar como tarea con sus fases para que INFRA te planifique la ejeución de sus fases - revisalo con INFRA y decime como lo van agestionar, por es muchisimo trabajo y tal vez lleve una, dos o tres semanas»

**Lo que aprueba:**
- el Plan de Desarrollo 1.1 (`CT/OUTPUTs/Plan-De-Desarrollo.md`);
- el prompt `CT/Redaccion-Guias-Y-Ejemplos.md`;
- su revisión del mismo día, AJ-1 a AJ-10, con AJ-5 diferido (`CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`).

A las 16:09, por Mi-Claudia, pidió acortar el plan aunque se retrase lo demás. INFRA adelantó la etapa 0 y subió a tres el máximo de fases de esta sesión en paralelo.

## 2. Cómo se ejecuta

- **Por fases de INFRA.** La tarea 189 tiene las fases 1133 a 1165 (`CT/OUTPUTs/Bitacoras/Integracion-2/Fases-Construccion.md`). Cada fase se lanza en su franja, después de `infra.puede_lanzar`, y nunca hay más de tres de esta sesión a la vez.
- **Un workflow por fase** (Plan §9.2 a). Cada uno tiene su carta en `evidencia/`, asentada antes de despachar, y al cerrar se deja una constancia con su consumo medido.
- **Rige el OK por etapas** (Plan §9.1 a). Lo posterior a la etapa 0 espera la aprobación de quien pidió (fase 1140), y la etapa 2 espera su pase con la medida del piloto (fase 1142).
- **Dónde se escribe:**
  - los borradores de las mesas, en `CT/OUTPUTs/Bitacoras-Redaccion/`;
  - el código, en `RG/` (`GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`), en una rama local y sin push;
  - las bitácoras, en `CT/OUTPUTs/Bitacoras/`.
- **El temario.** La 2.1 (fases 1133 a 1135) es la que queda fija. Después, un error del temario va como errata a este expediente (Plan §6.3).

## 3. Restricciones que siguen

1. **`Mis-Devoluciones/`, `INPUTs/` y `Establecer-Planificacion-Y-Temario.md` no se tocan.** Del PO, sólo se edita `Redaccion-Guias-Y-Ejemplos.md`.
2. **Nada se publica sin la revisión de quien pidió.** Publicar es hacer push a la rama principal de `RG/`, que es público (fases 1164 y 1165).
3. **Ningún ejemplo con IA usa datos reales** de SigmaVial ni del organismo.
4. **Cada framework y cada biblioteca van con versión fija, fuente oficial y fecha.** Lo que no se verificó va «SIN VERIFICAR».
5. **No se nombra infraestructura privada.** Para la IA, se dice «servidor Ollama local». Los conocimientos privados (`IA.Knowledge.Base`, el estilo de PushDispatch) se leen y su contenido se traslada con ejemplos propios, sin enlazarlos ni nombrarlos.
6. **El cómputo va con turno de INFRA,** en contenedor (`correr-con-turno.sh`), y no se instala nada en los hosts.
7. **El modelo de IA se elige por configuración:** el servidor Ollama local, Gemini en su nivel gratuito o Claude por API. Nunca una suscripción de consumo.

## 4. Lo que decidió quien pidió

Rigen las decisiones del Plan §9:
- 9.1 a 9.11, aceptadas a las 14:40;
- 9.12, controladores con Minimal APIs como contraste (15:12);
- 9.13, Gemini como tercer proveedor (15:15).

## 5. Estimación

Son ≈ 23.200 ktok, repartidos entre las fases (Plan §7: 23.300, de 16.400 a 31.600). Desde la fase 1143, la estimación es provisional: el piloto la recalcula.

Sigue: carta 001 y despacho de la fase 1136 (0a: marco y plantilla) · presidencia
