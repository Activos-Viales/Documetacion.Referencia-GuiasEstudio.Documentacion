# Retrabajo de las corridas · aplicador de texto (1400, 10/12)

Sin cómputo: no hubo turno ni contenedores. Lugares buscados por contenido.

| Punto | Dónde | Qué |
| --- | --- | --- |
| G1-C2 | U-N4.2, antes del `AltaDeTramo.razor` | La página es `@rendermode InteractiveServer`; remite a EJ-N3.9 `SALIDA.md` §8 (WebSocket: cookie de la apertura; sin WebSocket: `HttpContext` null, 401). Fila marcada «hecho, 1400» |
| D32 | U-N14.6, T-N14.6.3, tras la tabla de escenarios | Párrafo con la convención: un PR, las tareas de una persona, lo revisan las otras dos; se parte si mezcla; `require_last_push_approval` en `false` y no detectaría tareas mezcladas |
| D33 (1) | Marco §10 y L20 | Tabla de siglas y su párrafo en comentario (el ancla `PLAN §5.7` quedó como texto dentro); L20 «Marcas en…» |
| D33 (2) | Marco, «Cómo cita una guía el Plan» | El ancla `PA`/`PC`/`PM` va como comentario (R2) |
| D33 (3) | Marco, fila C1 | «la arquitectura no cambia, y el resultado esperado es el mismo: si lo es, lo compara EJ-N8.10» |
| D33 (4) | Marco §8 | Guía 5 «SDD (Spec Kit)»; RL-1 y RL-2 suman la 8, con las palabras de `Rutas-De-Lectura.md` |
| D34 | U-N2.9 | Bloque `Casos.cs` igual a RG/ (diff vacío) |
| D34 | U-N12.9 «Dónde» y «Fuentes» | A del 2026-12-10, B y D a F del 2026-12-09, «El foco…» del 2026-12-10 |
| D34 | Mapa README L72 | «ocho guías, dos complementos y 98 unidades» (98: `ART` 2.1.3 §4.1.1 en el Plan, y 98 ids en `00-Temario/README.md`) |
| D34 | `Caso-De-Estudio.md` | `doc_id: caso-de-estudio` |
| D34 | RG/ Mapas | Sólo comentarios: `capas.sql` L1 (EJ-N9.9), `editar-como-tecnico.py` L24 (EJ-N9.4), `generar.py` L14 (EJ-N9.8); prosa de `SALIDA.md` L19 de EJ-N9.9. Copias en U-N9.3 y U-N9.5 iguales a RG/; los `.py` compilan |

Cambio por capítulo, sin D33: U-N4.2 0,44 %, U-N14.6 0,73 %, U-N2.9 0,11 %; el resto, menos de 0,1 %. Marco: 16 líneas del diff.

Para la presidencia (descubre; propuestas):
1. La lámina `02-Mapa-Conceptual/LC-00` en RG/ sigue con «7 guías · 2 complementos · 91 unidades · temario 2.1», y la tabla de ciudades del README no tiene la guía 8 y llama a la 5 «Desarrollo con SDD». Ahora el texto de L72 no coincide con la imagen: le toca al aplicador de láminas.
2. EJ-N9.2 `SALIDA.md` L20 dice que la línea de `RN99990020` «es la del tramo sintético de EJ-N6.6»: es cierto de la línea, y queda como está.
3. Los cambios en RG/ quedan en el árbol, sin commit (4 archivos de `Ejemplos/Complementos/Mapas/`). Hay que volver a armar.
