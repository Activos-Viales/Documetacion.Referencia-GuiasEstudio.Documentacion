# Anexos/Glosario.md · aplicación (fase 1160, unidad 3)

Fecha: 2026-12-09, 21:00. Sin cómputo. Reemplazos exactos y altas en orden alfabético.

**H1 (P1), remisiones: aplicado.** Revisé las 19 entradas con su oración fuente. Cambian 7: Objeto de valor → T-N1.4.1, con su «No es» (entidad; `enum`); Orquestar → T-N11.2.3; Staging → T-N13.5.1 y Semilla de la app → T-N13.5.2, las dos con la respuesta del dueño y su «No es»; Tarea → T-N7.4.2, con «No es» (trabajo sin historia, la historia, la tarea del Plan); Diccionario de datos → T-N2.1.4 (la definición de la guía 1, L50 de U-N2.1); ADO.NET, misma remisión, con la oración de T-N2.2.1 en vez de la de T-N9.2.5. Quedan 12: su oración define en el lugar, y el enlace que trae va a un ejemplo o a un uso, no al dueño.

**H2 (P2): aplicado.** Bind mount: «el montaje de una carpeta del anfitrión dentro del contenedor» (U-N6.2 L386), y la cita de Docker pasa al «No es». Agente de código: dueño T-N11.1.1, «el programa que ejecuta al modelo». **Para la cohesión:** U-N8.1 L34 remite a T-N11.2.1; el dueño del término es T-N11.1.1.

**H3 (P2), segunda pasada: aplicado.** Sobre los 74 pendientes de la nota de escritura (contando aparte «dato de negocio» y «dato cartográfico»), con cuatro patrones: `**término**`, «término (», «término es» y «Respuesta: … término», fuera de bloques de código. Se sumaron 31 entradas con la oración de la guía (entre ellas LINQ, unidad de trabajo, embedding, Dockerfile y *healthcheck*). «Tarea técnica» entró en «Tarea». **Siguen pendientes de su guía 42**: los de la nota de escritura menos estos 32. En 23, los cuatro patrones no dieron nada. En los otros 19 hubo coincidencias, pero ninguna es una oración que defina: escalón, señal, protocolo, cuerpo, encabezado, prohibición, SSO, contexto de enlace, GUID, historial, salida estructurada, ventana, fragmento, conjunto de oro, OGC, ZIP, subcapa, clave de cruce y capa de sólo lectura. La búsqueda fue esa: «en las guías leídas no aparece con esos patrones», no «no existe».

**H4 (P2): aplicado.** Entrada «Agente» (en la guía 4) → T-N11.2.1, con «No es»: workflow, asistente que sólo responde texto, agente de código.

**H5 (P3): aplicado.** Funcionalidad (guía 5): «*No es:* la porción del compromiso (glosario del caso)». Agente de código: «*No es:* … ni el asistente conversacional», y «en la guía 5 se lo llama, corto, "el agente"», que es uso y no historia.

**H6 (P3), largo: para la presidencia.** No se recorta.

**Comprobaciones.** 199 ids, todos con `grep '^#\{2,3\} <id>'`. El barrido sin comentarios da limpio. Entradas: 387 → 419.

**Caracteres finales** (`wc -m`): 73.244 (antes, 66.540). **Pasa los 30.000: se señala a la presidencia.** Es un solo bloque de entradas, por letra.
