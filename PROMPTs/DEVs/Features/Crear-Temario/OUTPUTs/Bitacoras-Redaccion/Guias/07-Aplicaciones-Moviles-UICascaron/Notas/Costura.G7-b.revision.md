Método: revisor de costura (carta 039 §2.2; despacho 1328) · 2026-12-09 · G7-b (U-N13.5 a U-N13.7) · sin cómputo

# Costura G7-b · revisión

**Veredicto: OBSERVADA** (dos puntos para la presidencia; lo demás, conforme, con correcciones de forma).

**Remisiones:** la lista no trae ninguna para G7-b. Las anclas de la pieza existen, salvo `#u-n13-8` (6 veces; parte 2, para el barrido).

**Pendientes:** todos hechos o con su motivo.
- P0, §7 de EJ-N13.7: comparé §7.6.1 y §7.6.2 con `g7emu-1155/` (`v2.log`, `refirmar.log`, `sinlisto.log`, `ev/primera/sinlisto-con-listo.log`) y son iguales, salvo las líneas de turno. El rodeo dice el texto de la decisión y no nombra el repo privado ni R-0012. T-N13.5.3, parte 4: la tabla de arranques, el `diff` y «Diagnóstico» son iguales a §7.3 y §7.6.3. T-N13.5.1 remite a §7.3.
- Paso 1 con token: EJ-N13.6 §3 y EJ-N13.7 §3 y §7.3 tienen las dos variables y no traen `add source`. El bloque de T-N13.5.4 es igual a EJ-N13.6 §3, salvo los comentarios. Comprobé `contenedor.sh` (L18-L19, L44) y `nuget.config` de la plantilla (L21-L22) en `v0.1.3`.
- EJ-N13.14: la «Segunda corrida» es igual a `n1314/corrida.log` y `corrida2.log`. El `.gitignore` cubre `envios.db` (`check-ignore`). Las tres órdenes están marcadas «del guion». U-N13.6 cita lo mismo (L752, L765, L1192).
- EJ-N13.10: §3 y «Una sola copia» de §6 coinciden con U-N13.7, punto 1 (L259-L283) y punto 5. Ahí está `patch` 2.8.

**Marcas de otra fase:** ninguna. Los `<!-- -->` que quedan son preguntas de plantilla o `etapa 6`.

**Corregido por mí en `RG/` (forma: bitácora y precisión).**
- EJ-N13.7 `SALIDA.md`: saqué la viñeta «Turnos» de §7.1 y las 10 líneas `turno NNNN …` de §7.6. La nota del extracto lo dice. En la línea SAN de §7.6.1, `<HOST>.<tailnet>.ts.net` pasa a `<host-corto>, <HOST>`, y `<ip>` a `127.0.0.1` (registro y §6).
- EJ-N13.14 `SALIDA.md`: saqué «Turnos 1449 y 1470» y las dos líneas `turno … cerrado`. «Da 200 «repetido»» pasa a «da 200»: la salida pegada muestra sólo el `HTTP/1.1 200`.
- Ningún capítulo copiaba esas líneas.

**`RG/` sin bitácora.** Después de las correcciones, el `grep` de turno, hosts, `tailnet`, presidencia, fase, R-0012, `UICascaron.Documentacion` y rutas del borrador en las cuatro carpetas no encuentra nada. «Carta muerta» es contenido. No quedan `bin/`, `obj/` ni `envios.db`.

**Para la presidencia.**
1. H7 y H8 de EJ-N13.14 usan tokens firmados con `firmar.cs`, que sólo está en el borrador (`g7b-1328/n1314/`). El lector no puede repetir esas dos pruebas desde `RG/`. Falta sumar el archivo o la receta (¿1163?). Además, se leyó la clave de `user-jwts` de la corrida. Es de demostración, se generó ahí y no se muestra, pero la carta 039 dice «ninguna clave se lee».
2. El riesgo que anotó el ejecutor: sin `add source`, no se sabe cómo `dotnet new install` llega a GitHub Packages. Queda SIN VERIFICAR en EJ-N13.6 §4 y EJ-N13.7 §4 y §7.4. Hay que preguntárselo a UICascaron. EJ-N13.1 §3 todavía trae `add source` (G7-a o el barrido).
