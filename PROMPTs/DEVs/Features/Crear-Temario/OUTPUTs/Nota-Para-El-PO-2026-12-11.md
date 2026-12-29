# Aviso: las guías 2.1 ya están publicadas (sáb 12/12, 20:00)

**Publicadas:** el PR #1 del repo de las guías quedó fusionado el sábado 12 a las 20:00 (https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/1). Pasó el barrido y un revisor independiente abrió todas las capturas. Lo que sigue de esta nota es lo que podés mirar cuando quieras.

**Sáb 12/12, 17:15. Cambió con tu devolución 0011:** revocaste «Nada de la construcción se publica sin mi revisión» y dijiste «podés publicar sin que las revise». Así que esta nota ya no es para una revisión previa: es un **aviso**. Las guías salen por PR automático el **lun 14 a la mañana**, con el barrido como control (nada de la construcción, ni secretos, ni enlaces rotos) y un revisor independiente. La mesa entera queda respaldada en un repositorio privado. Si después de leerla querés cambiar algo, entra por otro PR.

**Vie 11/12/2026, de madrugada.** La construcción terminó sus corridas. Todo está en la rama `construccion/escritura` del repo de las guías, con commit y todavía sin push.

## Cómo está

- **V1 a V9 en verde** sobre el repo entero:
  - nada de la construcción, ni secretos;
  - ni enlaces rotos;
  - cada guía cita la última revisión de cada ejemplo.
- **Las ocho guías y los dos complementos** están armados en [`Guias/`](../../../../../../Documetacion.Referencia-GuiasEstudio/Guias/), con sus láminas. El temario tiene 98 unidades.
- **Lo que pasó desde tu última mirada** (pizarras y Presentación 001 aprobadas, LC-00 2.1 el 9/12):
  - la cohesión de las diez piezas;
  - las corridas que faltaban;
  - las pruebas en rojo corregidas;
  - el retrabajo de las corridas;
  - la guía 7 con UICascaron 0.1.5;
  - las láminas puestas al día con la guía 8.

  El detalle, en el [CHANGELOG](../../../../../../Documetacion.Referencia-GuiasEstudio/CHANGELOG.md).

## Qué mirar, por orden (cuando quieras, después de publicado)

1. **[README](../../../../../../Documetacion.Referencia-GuiasEstudio/README.md)** y **[mapa conceptual](../../../../../../Documetacion.Referencia-GuiasEstudio/02-Mapa-Conceptual/README.md):** la entrada del lector. El mapa (LC-00) ya suma la guía 8 como ciudad satélite (P-17, abajo): se hizo el sábado 12 a la mañana.
2. **[Guía 7](../../../../../../Documetacion.Referencia-GuiasEstudio/Guias/07-Aplicaciones-Moviles-UICascaron/Aplicaciones-Moviles-UICascaron.md):** es lo que más cambió. Ahora enseña la 0.1.5, sin los rodeos que hacían falta antes. La compuerta da verde sin apagar la auditoría de seguridad, y la vuelta atrás quedó vista en el emulador.
3. **[Guía 8](../../../../../../Documetacion.Referencia-GuiasEstudio/Guias/08-SDD-En-Equipo/)** (la aprobaste con P-10): ya está en las rutas de lectura, en el marco y en la presentación. En la lámina LC-00 ya entró como ciudad satélite de la 5 (P-17).
4. **[Presentación 001](../../../../../../Documetacion.Referencia-GuiasEstudio/Presentaciones/Presentacion-001/Guion.md):** cambiaron sólo la cifra del conjunto (ocho guías, 98 unidades), la lámina de rutas (RL-1 y RL-2 suman la guía 8) y un recorte de LG-05. La guía 8 ya entró en el bloque de la guía 5 con su lámina, y el minuto lo cede Mapas y GIS (P-18). Las líneas «Hoy está trazada» de cada pieza ya dicen lo publicado (la guía 7, con su parte 1).
5. **Las decisiones que tomé** están en [Decisiones-Presidencia.md](Bitacoras-Redaccion/Guias/Cohesion/Decisiones-Presidencia.md), de D1 a D56. Mi-Claudia tiene el monitor. Las de esta semana:
   - **D35 y D36:** la guía 7 sube a UICascaron 0.1.5.
   - **D37:** las láminas, con la guía 8.
   - **D38:** lo que confirmó UICascaron.
   - **D39:** detalles que encontró la última revisión.
   - **D40:** tu respuesta a P-17 y P-18.
   - **D41:** el estilo de las láminas.
   - **D42:** los embeddings de la guía 6 y su póster (abajo).
   - **D43:** el plan para adaptar las guías a cada versión de UICascaron (abajo).
   - **D44:** el harness en la guía 4 (abajo).
   - **D45:** el mapa con la guía 8 hecho, y los restos que se arreglan antes de tu revisión.
   - **D46 a D48:** el diseñador de láminas, escrito, ensayado y ya en la base de la casa.
   - **D49:** la 0.1.6 leída: sólo quita un rodeo, sin emulador.
   - **D50:** el diseño de los embeddings en la guía 6 (abajo).

## Lo que ya decidiste (por Mi-Claudia, vie 11/12 a las 00:38)

- **P-17 → (d), tu opción.** La guía 8 especializa la 5: tiene su cuerpo completo y profundiza su temática. En el mapa va como **ciudad satélite** de la 5: pegada a ella, con un camino corto y su signo en la leyenda, sin reacomodar la red, y con más aire entre los bloques donde se pueda. Elegí «ciudad satélite» y no «barrio» porque en el mapa los barrios ya son los temas de cada ciudad. La 8 conserva su número: las cuentas siguen diciendo «ocho guías», como el temario. El marco y el glosario definen el tipo nuevo de pieza, la especialización (D40). Lo hace la fase 1499, el sáb 12 de 08:00 a 10:00, así que el lunes revisás el mapa ya hecho. **Medido antes de lanzar:** con todo su contenido no entraba sin mover ciudades. Por eso va en forma mínima (nombre, unidades, núcleo e insignia; su cartel y sus temas están en su lámina, LG-08), y para hacerle lugar el bloque de la integración ID-2 pasa arriba del obrador. Ninguna ciudad se mueve. En la presentación, el minuto de la guía 8 sale de otra parte del mismo bloque, así que las dos horas no cambian.
- **P-18 → la guía 8 va dentro del bloque de la guía 5,** con un minuto más y LG-08. La agenda no cambia.
- **D41 → el diseñador de LC-00, escrito para volver a pedirle láminas y pósters** (a las 00:41 pediste hacerlo ya). La pieza dice cómo se arma ese diseñador ante un pedido nuevo, con la misma inventiva y los mismos recursos creativos:
  - una metáfora rectora en el mundo del lector;
  - varios conceptos con ángulos distintos y un jurado que elige;
  - una sola figura por tipo de pieza;
  - la extensión con la misma lógica cuando aparece algo nuevo (la ciudad satélite);
  - el estilo estético y el formato póster.

  Va en la base de la casa: `IA.Knowledge.Base`, `Knowledge-Laminas-Poster-Con-Metafora`. El borrador de BOT2, de ilustración técnica, queda como compatible. Se hace en tres fases, el sábado, después de la 1499 (de 10:00 a 14:45):
  - **1501:** la mesa que diseñó LC-00, con los mismos roles y su obra, escribe su oficio.
  - **1502:** un ensayo. Una mesa nueva, armada sólo con la pieza, diseña conceptos para un pedido de prueba, y un jurado los compara con LC-00.
  - **1503:** la revisión y el PR a la base, avisando antes a CDD, que la mantiene.

## Lo que pediste el vie 11/12 a las 09:23 (por Mi-Claudia)

- **El panorama de embeddings y búsqueda vectorial en .NET, en la guía 6:** lo propongo para la **2.2**, sin tocar la 2.1 que revisás el lunes. Meterlo ahora correría la publicación por lo menos una semana. Si lo querés en la 2.1, decímelo el lunes en la revisión y la publicación se corre. Entra en la unidad «¿Qué sabe el modelo?» como dos temas nuevos:
  - los dos modelos, el de chat y el de embeddings, y el almacén vectorial formal frente a los vectores en memoria;
  - la búsqueda híbrida.

  Sale del capítulo 8 de la guía de capa de IA, que se completa el sábado. Las cuentas siguen igual: 98 unidades.
- **El póster de ese panorama:** será el **primer pedido real** al diseñador de láminas (D41). Va cuando el diseñador ya esté en la base (el sábado) y los temas estén escritos, después de publicar la 2.1. No lo uso como pedido de prueba del sábado: esa prueba mide al diseñador con un tema fijo y no dibuja; vos querés el póster hecho. Sale en tamaño póster, como lámina de la guía 6 y para proyectar.
- **Fases:** cinco. El diseño se hizo el sábado 12. La escritura con su ejemplo, el póster, el armado y la revisión van el martes 15, después de publicar la 2.1.
- **Lo que salió del diseño (D50):**
  - Dos temas nuevos: «Dos modelos y un almacén» y «Búsqueda híbrida».
  - Un ejemplo con PostgreSQL y pgvector, porque su búsqueda híbrida fusiona como enseña el tema.
  - La lámina de la guía 6 suma su paso 5, y el póster va aparte, con su versión para proyectar.
  - Sobre Anthropic, la guía dice lo que dice su página: no tiene modelo de embeddings y nombra a Voyage AI. No dice que lo recomiende.
  - Si querés otra cosa, decímelo el lunes.

## Lo que pediste el vie 11/12 a las 16:16: las guías y las versiones de UICascaron

El plan te lo presenta Mi-Claudia: está en [Para-Mi-Claudia.md](Bitacoras-Redaccion/Guias/Cohesion/UIC-ACT/Para-Mi-Claudia.md), y el detalle, en la misma carpeta. En corto: sí conviene actualizar, sin apuro, porque la guía fija la versión que instala el lector. Cada versión se lee, se prueba, se corrige el texto y la revisa alguien que no participó; vos recibís una nota de una página como aviso. **Con tu respuesta de la 0011** («razón pura»), la adaptación a la 0.1.6 se reemplaza por una ronda de actualización cuando UICascaron cierre su tramo 1, sobre la versión que resulte. La regla de cuándo publicar la decide la mesa, y los arreglos chicos salen con aviso.

**Actualización del sábado 12:** la 0.1.6 salió a la mañana. Ya se leyó: sólo quita el rodeo del permiso de los guiones y no cambia nada de lo que va dentro de la app, así que no hace falta el emulador. Las corridas del martes confirman el camino del lector.

## Lo que preguntaste el vie 11/12 a las 20:13: el harness en la guía 4

Te contesté en la consola; el detalle está en [Respuesta.md](Bitacoras-Redaccion/Guias/Cohesion/HARNESS/Respuesta.md). En corto: **en parte**. La guía 4 enseña las reglas, la memoria, las skills y los hooks, y cómo elegir entre ellos. Le faltan los permisos del agente y el harness de los agentes embebidos en la aplicación (el Harness Agent de Microsoft Agent Framework). Te quedan dos preguntas:
- si corrijo antes del martes la línea que dice que el hook es «lo único que se cumple» (los permisos también se cumplen);
- si van a la 2.2 los dos temas nuevos de la guía 4: los permisos y el harness embebido.

## Lo que sigue abierto

- **P-5** (la guía 4 con los pasantes) y **P-7** (`Guides/RestAPI`; sin respuesta, rige la decisión de la fase 1214), sin cambios.

## Lo que sabés que falta (declarado en cada lugar, no se cierra en esta versión)

- **ID-1, el compromiso desde cero:** las 309 pruebas pasan. En la matriz, un criterio no tiene caso (HC-7.3) y tres son parciales (HC-8.3, HC-9.1 y RNF-M.1). Van a la versión 2.2.
- **Avisos de seguridad (`NU1903`)** en EJ-N4.19 y EJ-N12.26, por una dependencia de ASP.NET Core 10.0.13. El capítulo los explica. Subir la versión toca todos los ejemplos: va a la 2.2. En la guía 7 ya se resolvió con la 10.0.16.
- **Secciones de más de 40.000 caracteres:** 21. No se parten en esta versión.
- **Sin verificar:**
  - que la espera de 600 s de la base de PdC-1 alcance con el equipo cargado (corrió con la base lista en 15 s);
  - en la guía 7, `guion.sh parar` y el `chmod` de los guiones antes de la primera orden.
- **UICascaron:** el permiso de los guiones (R-0020) sigue abierto en la 0.1.5 y lo arregla la 0.1.6. La guía enseña el camino que funciona (empezar por `bash scripts/guion.sh`). Cuando salga la 0.1.6, o en la parte 2 de la guía 7, se muestra el paso (D38).
- **Detalles de la última revisión (D39):** se arreglaron el sábado, junto con P-17:
  - la insignia N9 de la guía 5 en LC-00;
  - dos cifras viejas del obrador de LC-00;
  - un «A CONSTRUIR» de LG-02 que ya está construido;
  - la tabla de guías del marco sin la 8;
  - un prerrequisito que le falta a LG-05.

## Antes de publicar (lo hace la mesa en el PR del lunes)

- **Los mensajes de los commits:** uno solo nombra una fase interna, el primero de la rama, sin ningún dato privado. No lo reescribo, porque cambiaría todos los identificadores que las guías citan como revisión de cada ejemplo.
- **El peso de las láminas:** hay 117 MB de PNG en `Guias/` (141 MB en todo el repo, 203 archivos), sobre todo por las versiones de impresión. Se publican como están, porque son parte de los documentos; bajarlo queda para la 2.2.
- **El barrido final del contenido**, que repite V1 a V9.
