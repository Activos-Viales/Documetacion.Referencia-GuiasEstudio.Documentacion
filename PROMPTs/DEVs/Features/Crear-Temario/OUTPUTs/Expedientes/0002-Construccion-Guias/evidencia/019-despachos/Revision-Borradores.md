Método: revisión cruzada de la carta 030 §3.2 (fase 1245)
Fecha-hora: 2026-12-09T10:4x-03:00
Quién: revisor cruzado

# Revisión de los doce borradores

Leídos enteros. Cotejé las dependencias con `infra.tarea_dependencia`, las ventanas con `inicio_plan` y `fin_plan`, y las imágenes con `docker image ls` en i9dev. Ninguno pasa de 9.000 caracteres.

## Una línea por borrador

- **1149 · LISTO.** Trae del 1 al 8. Corregí la forma: la alternativa de «esperar a la 1157 (I4)» cerraba un ciclo (1157 ← 1156 ← 1151 ← 1149), y ahora lo dice.
- **1150 · LISTO.** Trae del 1 al 8. El proyecto `guias-id3` lo vuelve a usar la 1159, pero después, y la 1150 borra sus volúmenes. Los puertos del compose de ID-3 no coinciden con los de la 1159: va en la nota A.
- **1151 · LISTO.** Corregí la forma de P-5. La 1156 contesta su punto 9: `B-Tradicional/` es de ID-2 (1158). Su punto 5 quedó verificado: TR-G5 2.1 (L49, L315) ya no pide la guía 3.
- **1153 · LISTO.** Corregí la forma: el aviso por regla 9 «vence» a las 13:00, no «venció». Sobre quitar 1153 ← 1151, coincide con la 1151 y con el TR 2.1.
- **1154 · OBSERVADO.** Ver las notas B y C. Además, `open-webui:v0.10.2` no está en «Para la presidencia», aunque depende de P-6.
- **1155 · OBSERVADO (forma).** «Para la presidencia» no nombra dos imágenes que no están en la lista de la carta 030: `fc-demo-build:f327f6144f9b` (está en i9dev) y `android-emu:local` (hpdev). Su punto 5 («si faltan, no espera») contradice sus dependencias 1155 ← 1149 y 1155 ← 1150.
- **1156 · OBSERVADO.** Ver las notas B y C. Corregí la forma: la 1157 levanta su propio proyecto, `guias-id1-4b`, no `guias-id1`; también la forma de P-5.
- **1157 · LISTO.** Corregí la forma: los puertos pasan de 8180/8181 a 8280/8281, porque 8180/8181 son de la 1154, que sigue abierta hasta las 17:27 y la 1157 abre a las 17:11. También la forma de P-5. Su punto 2 no hace falta: 1157 ← 1156 ← 1151 ← 1149.
- **1159 · OBSERVADO.** Faltan 1159 ← 1221 (abre a las 17:27, y la 1221 cierra a las 17:45) y 1159 ← 1157 (lo recomiendan la 1157 y la 1159). Los cambios en la base son de la presidencia y de INFRA. Su punto 3: ni la 1156 ni la 1157 editan `CDE`. Ver la nota A.
- **1160 · OBSERVADO.** Abre a las 15:30 y depende sólo de la 1151, pero remite a la 1153 (19:00), a la 1154 (cierra a las 17:27) y a la 1221 (cierra a las 17:45). Hay que decidir entre moverla y partirla. Su punto 5 está cubierto: la 1151 deja `mapa-simple.png`.
- **1161 · LISTO.** Las dependencias coinciden con la base (1151, 1221). Su pedido de 1161 ← 1236 sigue abierto.
- **1221 · LISTO.** Trae del 1 al 8. Sus dependencias coinciden con la base (1149, 1150), y prevé que EJ-N5.11 y P-3 vuelvan de la 1149.

## Choques entre borradores

- **A. Puertos de ID-3.** La 1150 usa 127.0.0.1:18080–18089 y la 1159 usa 8090–8093, sobre el mismo `compose.yaml` de `RG/Integracion/ID-3-…`. Propuesta: que el compose los tome por variable, como hace ID-1.
- **B. La misma etiqueta para imágenes distintas.** `compose.yaml` de ID-1 fija `image: tramos-api:0.1.0` y `tramos-panel:0.1.0` (L43, L58). La 1154 (`guias-g6-id1`, panel con la consola, 15:12–17:27) y la 1156 (`guias-id1`, 15:26–17:11) construyen con `--build` al mismo tiempo, y cada build pisa la imagen de la otra. Lo mismo pasa con la 1157 y la 1159. Hace falta una decisión: una etiqueta por variable (con la excepción a la regla 2 en la carpeta de la 1148) o el U-N12.8 de la 1154 después de la 1157.
- **C. ID-1 cambia mientras la 1154 lo lee.** La 1154 parte de ID-1 mientras la 1156 lo construye, y quizás también edita los Dockerfile de EJ-N6.10 (`ARG PREFIJO`, su punto 2). Hay que fijar el commit de la 1148 antes de las 15:12, o mover U-N12.8.

## Sin choque

- **Nombres.** `guias-id1` (1148 → 1156), `guias-id1-4b` y `-cero` (1157), `guias-g6-id1` (1154), `guias-id3` (1150 → 1159), `guias-pdc5`, `guias-ia` (1219 → 1220 → 1154), `guias-ci`, `guias-g2a-*`, `guias-g2b-*`, `guias-sdd-e1` y `guias-emu-1155` (hpdev).
- **Puertos.** 8080/8081 para `guias-id1`, 8180/8181 para la 1154, 8280/8281 para la 1157, 11435 para `guias-ia`.
- **Imágenes.** Ninguna aparece con dos etiquetas: `node:22-alpine` es `1314fb30…`, el digest que citan la 1150 y la 1159; `nginx:1.27.5-alpine` es la misma imagen que `1.27-alpine`; el digest de postgis `d15ce495…` coincide.
- **Decisiones de quien pidió.** Ninguna se contradice:
  - P-2: plan B en SQL (1150, 1159, 1221);
  - P-3: sólo corre en la 1221, y sólo con un «sí»;
  - P-4: la rama (a) de la 1153 es el plan B de la 1154;
  - P-5: el umbral sale de la 1162, así que en todas las fases queda PROPUESTA. Lo uní en la 1151, la 1156 y la 1157.
