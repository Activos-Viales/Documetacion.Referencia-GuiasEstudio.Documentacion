# T24 · Ajustes (0.6.0, temario 2.4)

Inicio 19:04: rama construccion/2.7, HEAD 6b9b028, status con 20 M y 18 ?? previos. Sin git de escritura.

## Aplicado
- P1-1 y P2-5 (U-N4.1.md, T-N4.1.3): «por defecto» en el prerenderizado; WebAssembly también se prerenderiza, así que necesita la interfaz o desactivar el prerenderizado. Va en la tabla, en «Por qué una interfaz», en la parte 4 y en los puntos clave. Las citas de MS-API, comprobadas hoy en la página abierta (vista 10.0): «prerendered by default», «run successfully from both the client and the server», «option of disabling prerendering».
- P1-2: «por la API, como hoy; cambia desde dónde sale la llamada», más un párrafo nuevo con tres consecuencias (alcance desde el navegador, CORS con cita comprobada, credencial en el navegador) y qué archivos cambian, lo que responde la pregunta guía.
- P1-3: README a 2.4 y 0.6.0, en las tres líneas.
- P1-4 y P2-10: LG-01.def.json con bandas de 34 y 56 (38+34+56=128). verificar_lg01.py comprueba ahora cada banda y que la suma dé la cabecera: rojo con 30/55 y verde corregido. lg01.py, verificar_todas da verde y rojo con --vacia; render.sh, laminas_rg.py.
- P2-6: nombres de EJ-N4.22 (TramosContext, «Tramos», ListarPorRutaAsync/TramoResumen, ConsultaDeTramosEnCliente/EnServidor).
- P2-7: ?view=aspnetcore-10.0 en los enlaces del README de EJ-N4.22.
- P2-8: URL de MS-RM en Fuentes; en MS-API se suma «CORS».
- CHANGELOG 0.6.0: las bandas corregidas y el control.
- armar.py (0 remisiones sin destino) y temario.py (V1 0, V2 {}): salida 0.

## No aplicado
- P2-9: unificar «(L55)», «(L57)» y «(L88)» toca dos láminas y sus generadores; no se arregla con una frase. P3 (11 y 12) quedan fuera del encargo.
- El código del ejemplo no cambió (sólo el README), así que no hubo que correr las pruebas de nuevo y SALIDA.md queda igual.
- No se corrió la lista V2 sobre el texto nuevo (está fuera de mi parte); el armado da V2 0 y en mi texto no hay palabras de la bitácora.
