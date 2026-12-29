# T24 · Armado (0.6.0, temario 2.4)

Inicio 19:08 (lun 21/12): rama construccion/2.7, HEAD 6b9b028; status con 21 M y 6 ?? previos (otras partes). Sin commit ni git de escritura. Respaldo en scratchpad/t24-respaldo/armado/.

## 1. Versión
- CHANGELOG (cl-0-6-0, apertura), README (0.6.0 y 2.4) y 00-Temario («Versión 2.4 del temario, 2026-12-21»): ya estaban; comprobados.
- armar.py, PUBLICADOS a 0.6.0 / 2026-12-21: la parte 4, la parte 2 (cita de la HC-01E) y Arquitectura-NET-Clean.md (instala la HC-01E, D115; no estaba en la lista del encargo, cambió su cuerpo). El anexo, el glosario y las preguntas no tienen frontmatter.

## 2. V8
RUTAS RL-1 a RL-7 y el resumen «%d de %d». Rojo con seis (copia con el README sin la fila RL-7: rc 1, «6 de 7», 1 rojo); verde con siete (rc 0, 7 de 7, 50 enlaces).

## 3. Armado
armar rc 0 (28 docs, 0 sin destino) · laminas_rg rc 0, 0 BLOQUEO, generador_reproduce_svg true en las 15 · temario rc 0: 101 unidades y 357 temas, V1 0, V2 {} · prueba_identidad: 27 comparados, 0 distintos · comprobar rc 1 por diseño: V1 7 = D11, V2 {}, 0 rotos.

## 4. Verificación
- correr_todo rc 0: V1 a V9 VERDE (V1 0 con 12 por excepción = D87; V2 0; V4 0 rotos; V8 7 de 7).
- probar: **15 de 16**; carpeta borrada. Rojo abajo.
- verificar_todas LG-01: verde (13 controles); --vacia: rojo.
- verificar.py --pizarras: RESULTADO ok.
- control-rg sobre lista.txt (39): 59 avisos «bitácora», todos coordenadas de 4 cifras en LG-01.svg (45) y HC-01E.svg (14); 0 palabras de bitácora, 0 secretos, 0 V1, 0 de la lista. Falsos positivos.
- armar.py otra vez: huella de status + diff + no rastreados igual antes y después.

## Rojo
1. probar.py:223, V2+D13-copia: la copia del renglón exceptuado de Guion.md (L288) da 0 hallazgos. No lo causa esta versión: Guion.md no cambió, y desde la 0.5.0 (despacho-1163 tocado 20/12 17:46, después del armado de T23) la lista ya no contiene ese término; V2 informa «más 0 por excepción D13». Hace falta decidir: retirar EXC_D13 (V2_privados.py:33) y su prueba, o apuntar la prueba a un término vigente.

## Observación (texto, no corregido)
README.md:80 dice que la 0.6.0 la llevan «la parte 4, el glosario y las preguntas»; con frontmatter 0.6.0 quedan la parte 4, la parte 2 y el documento índice de la guía 1.

## Archivos de esta parte
armado/armar.py (PUBLICADOS), armado/verificar/V8_readme.py, T24/lista.txt, T24/Armado.md; en RG, lo que reescribió armar.py.
