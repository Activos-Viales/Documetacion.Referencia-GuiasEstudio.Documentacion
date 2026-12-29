# 1846 · verificacion

Mar 15/12 21:52 (-03). `RG`: `construccion/2.2`, `47cf7ac`; status: los 10 ` M` que lista la nota del armado. No es BLOQUEO.

## Corridas
- `correr_todo.py`: rc 0, V1 a V9 VERDE.
- `probar.py`: rc 0, 16 de 16. Carpeta borrada.
- `verificar_todas.py` LG-06 y LG-06E: rc 0, catorce y 23 VERDE, A CONSTRUIR 0. Con `--vacia`: rc 1 (LG-06 [11], LG-06E 14). (1.ª llamada con rutas: KeyError; reintento con nombres).
- `verificar_lg06.py`: rc 0, VERDE, los catorce, 35 temas. Sin lista: ROJO en el [11].
- `verificar_lg06e.py`: rc 0, VERDE, 23, en `OUTPUTs/Laminas` y en la copia de `Poster/LG-06E`.
- `verificar_proyeccion.py`: rc 0, VERDE, 17. Con la lista vacía: rc 1 en el 13.
- `Presentacion-001/.../verificar.py --pizarras` con `Laminas.prohibidos.json`: rc 0, «RESULTADO: ok».
Lista V2 en memoria, por variable.

## Texto (`Capa-IA.md`, Glosario, temario)
- P1-1 CONFORME: el «Qué se aprende» y la respuesta dicen «sin evidencia, vacío»; lo no respondible se mide, 0 de 6 (T-N12.6.1); la pista dice «ningún fragmento tiene evidencia». La pregunta del bloque y el póster siguen preguntando «cuando nada del corpus contesta»: es la pregunta, no la garantía.
- P1-2 CONFORME: «la gana» 0; «cuál acierta cada una se mide»; «Qué mirar en t01» con 1/61 + 1/62 y el desempate por id.
- P2-1 a P2-7 CONFORMES: RRF sin «(60)», «*No es:* promediar puntajes»; la pregunta y la respuesta en lugar de «Cómo se mide.»; «Si el diseño prevé…»; «Los demás temas… `19fa5b9`» y «de la 1.3.0» (temario «§8.3 de la 1.3.0», sin «( de la»); sin «2026-10-14»; `--network ej-n12-27-almacen_default`; `--guion` con las dos listas.
- P2-8: sin cambio (D20). P2-9: CHANGELOG con 2.3 y los tres paquetes, sin «en revisión».
- Temario: 98 unidades y 344 temas, 0 restos.

## Ejemplo y láminas
- P1-1 CONFORME: sin `estado` en la definición; el rótulo no dice «en revisión» (PNG de pantalla mirado; igual a `OUTPUTs`).
- P2-1 CONFORME: «Dónde» en la definición, el SVG y el PNG.
- P2-2 CONFORME: el aviso explica `bin/`, `obj/` y `/tmp/repo`.
- P2-3 CONFORME: la viñeta del README coincide con el código (`BuscadorEnAlmacen.cs` L166-L168). Observación para la presidencia: `SALIDA.md` no muestra una corrida que lo pruebe; vale por el código, no por una corrida.
- P2-6 (SALIDA L10) CONFORME, según `compose.yaml`. P2-pre CONFORME: VERDE. P2-4 y el README del catálogo: sin cambio (D65).

## Status final
Los 10 de las notas; nada más.

## Rojos
Ninguno.
