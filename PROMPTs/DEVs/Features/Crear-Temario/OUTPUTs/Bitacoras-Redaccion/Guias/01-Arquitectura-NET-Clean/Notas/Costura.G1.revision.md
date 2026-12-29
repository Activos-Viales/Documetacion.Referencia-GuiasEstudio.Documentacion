# Costura G1 · revisión (fase 1234)

Capítulos: U-N1.0, U-N1.9, U-N1.1. Sin cómputo. Contra la lista, la nota del ejecutor y el despacho 1234.

**Veredicto: CONFORME.**

## Lo que corregí (Edit, sólo esas líneas)

- U-N1.0, mermaid (L50-L51): T-N1.1.3 lleva «con sus preguntas»; T-N1.0.2, «un adelanto» de los cuatro.
- U-N1.0 L166 y L222: «usa las mismas» y «son las de T-N1.1.3» eran falsos. T-N1.1.3 arma sus cuatro preguntas con otras palabras.
- U-N1.0 L84: EJ-N1.14 iba «en la cadena». Ahora dice que es una copia de EJ-N1.13, fuera de la cadena, como en L101.
- U-N1.9 L50: decía «tal como está escrita». `SALIDA.md` da dos diferencias, la base en primer plano y el SDK sin `-it`, y ahora el capítulo las nombra.
- `RG/…/EJ-N1.17/README.md`, «Cómo se corre»: no tenía la espera de `pg_isready`, y la sección nueva de `SALIDA.md` dice que sigue «la guía y el `README.md`». Puse el bloque del capítulo, ya corrido; `diff` sin diferencias.

## Comprobaciones

| Punto | Resultado |
| --- | --- |
| Pendientes del grupo | Los 9 están hechos. Los ejercicios del capítulo son iguales a los de `SALIDA-Ejercicios-CSharp.md`, con 23 pruebas en verde, el rojo `Expected: 2`/`But was:  1`, `CS0117` y `MemoryExtensions::Contains`. La corrida 3 de EJ-N1.1 da rc 155 con 10.0.404. EJ-N1.18 tiene la §2 con «Los puertos», la §3 y la §4, y la `SALIDA.md` hace 19 búsquedas. |
| Líneas contra `264647b` | Cotejé 23 citas con `git show`: 16 de EJ-N1.17, 5 de EJ-N1.14 y 2 de EJ-N1.21. Iguales; los archivos no cambiaron. No quedan `<!-- presidencia -->`. |
| Marcas de otra fase | No quedan «ola», «pendiente de corrida» ni comentarios para la presidencia. Los `<!-- etapa 6 -->` se quedan. Los SIN VERIFICAR de U-N1.9 L372, L494 y L646 son del formulario sin navegador: contenido, fuera de la lista. |
| Anclas | Todas existen. Las de otras guías (`u-n5-2`, `u-n6-2`, `u-n6-5`, `u-n7-3`, `u-n7-4`, `t-n5-1-4`, `t-n8-2-1`) llevan `<!-- etapa 6 -->`. |
| Código frente a `RG/` | Los bloques de EJ-N1.1, EJ-N1.13 y EJ-N1.17 son iguales a `RG/`. Sin par, sólo plantillas, extractos con «…» y cabeceras de ruta. |
| Bitácora en `RG/` | `grep` en las 7 piezas tocadas: sin fases, cartas, turnos, hosts ni rutas del workspace. |
| Nada encendido | No hay `guias-` de G1. Los que siguen son `id1`, `g9`, `n421` y `n215`, de otros grupos. |

## Para la presidencia, al hacer el commit

- U-N1.1 L110 y L288 dicen «revisión A CONSTRUIR» de EJ-N1.1. Va el hash nuevo, porque la `SALIDA.md` cambió.
- U-N1.0 L73 y L377 citan EJ-N1.13 en `883da15`, pero su `README.md` cambió en esta fase. U-N1.9 L27 cita EJ-N1.17 en `264647b`, y su `README.md` y su `SALIDA.md` también cambiaron. Las dos salidas nuevas se citan sin revisión.
- U-N1.0 L261 dice «el material de C# es A CONSTRUIR». Falta asignarle id y carpeta (decisión 1 del ejecutor).
- Cohesión: las cuatro preguntas (interfaz, `record`, constructor privado y `async`) están en T-N1.0.2 y en T-N1.1.3 con distinta redacción. Paráfrasis entre capítulos.
