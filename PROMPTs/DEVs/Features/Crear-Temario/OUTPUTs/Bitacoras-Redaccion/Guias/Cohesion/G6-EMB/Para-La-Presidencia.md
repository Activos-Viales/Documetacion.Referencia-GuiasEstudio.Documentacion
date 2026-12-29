# G6-EMB · Para la presidencia

Sáb 2026-12-12. La refutación dio 0 P0, 9 P1 y 7 P2: se aplicaron todos, ninguno se rechazó (`Diseno.md` §9; la versión 1 está en `Diseno.v1.md`). Los ocho «[F?]» quedaron cerrados, con fuente o SIN VERIFICAR.

## Lo que cambia de D42

1. **El verbo.** D42 dice que Anthropic «recomienda Voyage AI». La página dice «Anthropic does not offer its own embedding model», nombra a Voyage AI y pide evaluar varios proveedores. La guía escribe «nombra».
2. **El costo.** De 780 a 880: 350, 300, 140 y 90 (`Plan-De-Fases.md`). Sale de lo que la refutación sumó al ejemplo y a la cohesión.
3. **«LC-00 no cambia»** vale para su contenido. Su rótulo dice «temario 2.1» y el README raíz, «2.1.3»: se tocan cuando salga la 2.2 entera, no en estas fases.

Lo demás de D42 se mantiene: dos temas en U-N12.4, 98 unidades, cambia la LG-06, nada con clave, nada privado.

## Lo que queda por decidir

- **D1. Ids y títulos:** T-N12.4.4 «Dos modelos y un almacén», T-N12.4.5 «Búsqueda híbrida con RRF», EJ-N12.27, y LG-06E para el póster.
- **D3. El conector es PostgreSQL con pgvector,** no Qdrant: su fusión usa la constante 60 que el tema enseña; la de Qdrant es un filtro por palabra con otra constante. Si la prueba aislada con que arranca la 1571 falla, rige la regla de reemplazo (`Diseno.md` §4), hasta dejar el almacén real «A CONSTRUIR» sin frenar los temas.
- **D2. Voyage AI, sólo nombrado,** sin adaptador: no se encontró un SDK oficial de .NET. Se aparta de lo que la guía hace con Gemini y Claude, y lo dice.
- **D7. La evaluación de U-N12.4** suma la ficha de la recuperación. Es una celda de la unidad; si no se quiere tocar, el objetivo nuevo queda sin evaluar.
- **D6. La versión del material** para el temario 2.2.
- **La «lámina de la guía 6» del pedido** se leyó como la LG-06 en 2.3, con su paso 5 extendido, y no como una lámina nueva. Si el PO quería otra, la 1572 crece.
- **Quién instala.** La 1572 compone en la bitácora y la 1573 instala en el repositorio de las guías. El plan cargado nombraba la LG-06 en las dos fases.

## Lo que el diseño no pudo cerrar

- El ejemplo, por sus propios criterios, va a memoria: el almacén se muestra y el README lo declara.
- Con 30 preguntas no se va a poder afirmar que la fusión gana: se informa una corrida.
- Tres datos de la híbrida del conector (si acepta el filtro, si cuenta el puesto desde 1 y con qué idioma busca) los da la prueba aislada.
