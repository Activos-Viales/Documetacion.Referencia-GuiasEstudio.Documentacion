# Texto7b · guía 7 a UICascaron 0.5.3 (1956)

Sáb 19/12, 18:20-18:33. RG `construccion/2.3`, HEAD `62f9f15`, status vacío al empezar (al cerrar, sólo `M` del aplicador A). En RG no escribí nada. Respaldo en el scratchpad `g7e-respaldo/1956/texto7b/`. **HECHO.**

## Capítulos (L de G7, después del cambio)
- **U-N13.5** (11 de 771, 1,4 %): L23 instala v0.5.3; EJ-N13.6 con la 0.5.0 (diff de herramientas vacío hasta la 0.5.3, comprobado); EJ-N13.7 en un teléfono. L90 Diagnóstico por el menú ⋮, `adb reverse`, capturas `0.5.3-telefono-1..10`. L92 §9.3 y FC_PREFIJO/FC_SESION (`guion.sh`@v0.5.3 L75-L78, L82-L90; nombres fijos en v0.3.0 L96). L125 barra nativa hasta la 0.5.0 y menú ⋮ desde la 0.5.1 (tel-3). L132 cabecera de un renglón; versión en la página, Versiones y Diagnóstico (`app.css`@v0.5.3 L557-L569; tel-2, tel-5). L134 tel-6. L143, L270 (EJ-N13.6), L642, L656, L665 (tel-7..10, tel-8), L194 fuente.
- **U-N13.6** (9 de 1196, 0,8 %): L21 versiones. L289 «Por enviar» = cifra bajo 600 px (L557-L583; tel-3 del ingreso lo escribe entero). L882-L884 Dónde, FC_PREFIJO, sin red SIN VERIFICAR, parar/servir, menú ⋮. L902-L903 tel-1 y tel-2 (punto de red; 3 y 4 del emulador quedan con su versión). L1073 ingreso, sesión y Diagnóstico en el teléfono (tel-3..5); FcDesbloqueo Ninguno/Sistema (`IngresoDelCascaron.targets`@v0.5.3 L14-L17, L29; `MainActivity.cs` L20-L24) y §9.7. L1177, L1196.
- **U-N13.7** (13 de 643, 2,0 %): L23 instala 0.5.3, compuerta en v0.5.2 (D97). L28 marca. L84-L95 órdenes `v0.5.2`, verde 350/117/134, rojo 133 de 134 (§14, igual a §14.3). L97. L126 la subida 0.5.x: los cinco archivos copiados (`plantilla.sh`@v0.5.3 L32, L69-L70, L102-L104, L109-L110). L487, L541, L546 recorrido 219 y `v0.5.3`. L566 puente 3.0.0. L569 lo que muestran 07, 08 y 11 (abiertas).

Capturas: abrí las 10 de EJ-N13.7, tel-1..5 de EJ-N13.9 y 07, 08 y 11 de EJ-N13.3. 1-sin-red, 2, 5-cuenta y las 0.1.x quedan con su versión.

## Temario (D96, #722)
ART L1318, L1327, L1338: sólo descripción. Limpieza de `temario.py` probada en memoria (sin anclas sueltas). **Versión 2.2 sin subir:** 51fe2c4 y 5ae745b cambiaron descripciones sin subirla. 00-Temario lo lleva el armado (`temario.py`, no corrido).

## LG-07 → 2.2
Pares L188, L328, L505; fecha y rótulo; ROTULO del verificador; fila 2.2 en LEEME. `lg07.py` y `render.sh`: 6.530 px. Verificador VERDE 11/11 con la lista V2 en memoria.

## SIN VERIFICAR (en el texto)
Sin red en el teléfono; Cancelar del diálogo de Sistema; la compuerta con la 0.5.3; la subida 0.5.x sobre una app existente; foto, envío y PUT (no se nombran); `guion.sh instalar`.

## Para el aplicador A
- El README de EJ-N13.3 L22 tiene que decir `git checkout -q v0.5.3` (U-N13.7 L546 lo copia).
- U-N13.1 «Versiones»: la compuerta en v0.5.2, como U-N13.7.

## Para la presidencia
- LG-07 L367/L372 («sin cámara, el botón no aparece»): con la 0.5.x el formulario lo explica; no lo toqué, las notas no lo prueban sobre la lámina.
- El 00-Temario publicado L467 perdió `INTERNET` (la limpieza quita mayúsculas entre comillas invertidas) y deja una ruta con `:L`. La fila nueva no tiene ninguna de las dos cosas.
