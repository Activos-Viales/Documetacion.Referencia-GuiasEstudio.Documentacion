Fecha: 2026-12-09 · Quién: aplicador de U-N1.8 (cap. 13, fase 1144)

# U-N1.8 · aplicación

**Hallazgos (12: 12 aplicados, 0 rechazados, 0 pendientes de corrida).**
- H1 (P1), aplicado. La definición se ancla en `LD` §10.1 (L521-L531); §6.4 (L373) queda avisada como parte de frontend (RCL). Última columna reescrita: hoy un área (E1 → E2); el Plan prevé «las etapas se suman como módulos» (`PC:L230`), y la señal es una etapa nueva con reglas y datos propios. Contradicción de `LD` declarada en el texto: §10.4 (L563, «separación por carpetas», MVP 1-3 devs) frente a §6.4. Fuentes: suma §10.4 (L557-L566). Verificado en `19fa5b9`.
- H2 (P2), aplicado. CQRS: cita directa de Fowler («a different model to update…», «should only be used on specific portions of a system»), reabierta por este rol el 2026-12-09. El «qué no es» suma la proyección a DTO de EJ-N3.16 (`ConsultaDeTramos.DeLaRutaAsync`, misma base y mismo esquema), con remisión a T-N2.7.5 y T-N3.1.5 (marca etapa 6). Se usó T-N3.1.5 («DTO y su mapeo») en lugar de U-N3.1 porque es el tema exacto. El límite va como criterio de esta guía. Fuente de Fowler actualizada.
- H3 (P2), aplicado. Glosario: monolito, escalar y sincrónico, y las siglas DDD, CQRS (en castellano) y MVP.
- H4 (P2), aplicado. Las citas en inglés de Vertical Slice, microservicios, eventos y DDD estratégico llevan la idea antes en castellano.
- H5 (P2), aplicado. DDD estratégico: el contexto es un borde del modelo, no del código ni del despliegue (criterio de esta guía).
- H6 (P3), aplicado. Eventos de dominio en el «qué no es» de eventos, como criterio de esta guía (`TAQ` §3.5 los lista, L201; `TAQ` no se cita).
- H7 (P3), aplicado. Son tres pasos (página de Microsoft reabierta el 2026-12-09: domain analysis, tactical DDD, identify microservice boundaries); la página no usa «strategic»: queda como término de esta guía.
- H8 (P3), aplicado. Vertical Slice: la razón es lo que se observa hoy (`AltaDeTramoHandler` de EJ-N1.13 comprueba la ruta y el código y confirma con `IUnidadDeTrabajo`); la razón pedagógica pasa a criterio de esta guía.
- H9 (P3), aplicado. Malo de la fila 3: ILUSTRATIVO; segundo antipatrón: criterio de esta guía.
- H10 (P3), aplicado. Microservicios suma «Dominio de negocio cohesivo sin fronteras claras» (`LD` L124).
- H11 (P3), aplicado en el texto (un prerrequisito por línea). La forma de una unidad sin temas queda para la presidencia, para `PL` 0.5 (vale también para U-N3.7).
- H12 (P3), aplicado. El «ningún prerrequisito» se ancla en `TR-G1` §1 (L37) y `DET`, U-N1.8, «Nivel» (`N10` §5.4); `ART` §5.1.2 queda sólo para «opcional».

**Caracteres finales** (`wc -m`, por bloque): apertura 1.777; criterio, glosario y siglas 1.811; tabla y párrafo de cruces 8.228; preguntas guía 556; calidad, antipatrones y puntos clave 1.451; fuentes 1.420. Total 15.243 (antes 11.830).

**Para la presidencia.** Pedido a `PL` 0.5: la forma de una unidad sin temas (H11). Sin corridas pendientes.
