# Barrido G5 · publicación 0.4.0 (construccion/2.4)

**Veredicto: PASA.** HEAD auditado: `cf3b4f4` (rama construccion/2.4, status vacío al empezar). Fecha: 2026-12-20 11:24. Etiqueta: g5. Alcance: origin/main...construccion/2.4, 36 archivos (18 nuevos, 18 cambiados), 2 commits.

| # | Qué se miró | Cuántos | Resultado |
|---|---|---|---|
| 1 | V1 a V9 (correr_todo.py) | 9 controles, 5167 archivos | Verdes. V1: 12 por excepción (D87); V2: 3 por excepción (D13); ninguna más |
| 2 | Mensajes de commit (f7d8c0c, cf3b4f4) contra los patrones de V1 y la lista V2 (en memoria) | 2 mensajes | 0 coincidencias en las 5 clases y en V1; sin av-11, turnos ni el nombre privado |
| 3 | Imágenes nuevas o cambiadas, abiertas una por una | 7 PNG (5 capturas EJ-N13.12/13, LG-07, LG-07-pantalla) | Capturas de navegador sin barra del sistema: sin redes, cuentas, notificaciones, teclado, serie ni logcat; LG-07 sin hosts, IP, rutas, personas ni tokens |
| 4 | PIN del teléfono (cuenta por archivo, sin verlo; variable no vacía) | 36 archivos + mensajes | 0 en todos |
| 5 | Tamaños | 36 archivos | Mayor: LG-07.png 5,35 MB (< 50 MB). Archivos tocados: 12,28 MB, de los que 9,01 MB son PNG; neto sobre main +0,41 MB (PNG +0,27 MB) |
| 6 | Etiquetas citadas (id1-i1..i5, id2c-i1..i3; las vN.N.N son de proyectos externos) | 8 | Las 8 existen en local y en origin con el mismo commit; 7 son ancestros de main; id1-i1 (fd95a76) no, ya así en origin (D87, no es NO PASA). Faltan en origin: ninguna |
| 7 | README y CHANGELOG | 2 | Vigente 0.4.0, «0.4.0 · 2026-12-20 · temario 2.2»; sin «Sin publicar» ni nada de la construcción |
| 8 | Diff de Guias, Ejemplos, Integracion, 00-Temario y 02-Mapa-Conceptual | 2226 líneas + | IP sólo 127.0.0.1 (5) y localhost; sin hosts, av-*, turnos ni rutas personales. GitHub: sólo UICascaron-Framework/UICascaron y hdcm-dev/Lab-Documentos, ambos públicos (API: private=false). «RelevamientoVial»: 4 en main y 4 en la rama, mismos archivos; las 2 líneas + son las de main con el enlace a la guía agregado, sin enlace ni ruta al repo. Menciones nuevas: 0 |

Nada para arreglar.

Cierre: status --porcelain | wc -l = 0 · rev-parse --short HEAD = cf3b4f4
