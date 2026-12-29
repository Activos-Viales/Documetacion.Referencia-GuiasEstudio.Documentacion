# Anexos/Glosario.md · escritura (fase 1160, unidad 3, escritor C)

**Caracteres** (`wc -m`): 66.540, con 386 entradas. **Pasa los 30.000: se señala a la presidencia.** Motivo: cada término que los 75 capítulos mandan al glosario lleva su línea, y cada remisión su `<!-- etapa 6 -->` (unos 6.400). No se recortó.

**Método.** Candidatos: 140 párrafos de `BR/Guias/*/U-*.md` con «glosario común» o «término de apoyo», las 86 notas de `grep -rli glosario` y las líneas de trazado del despacho: 535 términos. Definición: la oración del capítulo (negrita seguida de «es», «:» o paréntesis), recortada sin agregar contenido. La remisión va a la sección de esa oración. Comprobado: los 186 ids pasan el `grep` del despacho, y cada término aparece en su sección de remisión (386 de 386). Las líneas de `TR-G5` del despacho son hoy L401-L413.

**Pendiente de su guía** (esa búsqueda no halló la oración que lo define; puede estar dicho de otro modo): daemon, STS, metadato del ensamblado, transitividad, árbol de expresión, unidad de trabajo, escalón, señal, CPM, conversor, sistema proyectado, faja, LINQ, protocolo, cuerpo, encabezado, transformer, interfaz de prueba, prohibición, esquema de autenticación, política de claves, Data Annotations, validación al arrancar, SSO, @Assets, insumo de construcción, HttpClient tipado, LIKE, toast, módulo JS, code-behind, contexto de enlace, CDN, tarea técnica, oráculo, hook, checkpointer, handoff, GUID, historial, token de cancelación, salida estructurada, corpus, prefijo, ventana, fragmento, embedding, hit rate@k, MRR, conjunto de oro, no respondible, puente simulado, headless, fast-forward, toolchain, rollForward, .gitattributes, Dockerfile, contexto de construcción, .dockerignore, archivo de variables, healthcheck, exec, respaldo probado, routing, geometry_columns, dato de negocio y cartográfico, OGC, ZIP, subcapa, clave de cruce, capa de sólo lectura, DynamicComponent.

**Decisiones técnicas (se avisan).**
1. Dos sentidos, dos entradas con su ámbito y un «No es» de desambiguación (no es definición nueva): capa, acuse, categoría, identidad, puerto, semilla, token, requisito, funcionalidad; contenedor frente a contenedor de servicios y nativo (`TR-G7` L125); anfitrión frente a host.
2. Los términos del caso no se repiten: lista al final con enlace a `MR` §9. Compuerta remite a G1-G5 de ese glosario.
3. Lo de la guía 5 lleva `<!-- etapa 6: guía 5 sin aprobar -->` (sin OK de la 1240 a las 20:30).

**Para la cohesión.** «Caso de prueba»: U-N5.1 lo usa para el método `[Test]` y U-N5.6 para el `TC-` (U-N5.6, revisión, H4); la entrada sigue a U-N5.6 y lo dice. «Falla provocada» (T-N5.3.1) y «rojo provocado» (T-N5.8.2) nombran lo mismo; también «punto de quiebre» (T-N4.4.4) y «punto de corte» (T-N4.9.2). `MR` §9, «Porción vertical», y §7, línea C, contradicen la guía 5 rediseñada (MR-1, MR-2 y MR-5 de `TR-G5` §10, pendientes).

**V-NOV.** Términos sin entrada (Scoped): quedan con la remisión. Token y capa, separados.
