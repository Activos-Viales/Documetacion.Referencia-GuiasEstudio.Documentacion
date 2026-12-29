# G7B-4b · texto D102 (1180)

texto-d102, 20/12 10:41-10:52. GE: construccion/2.4, 027f662; status al empezar: 17 M y 5 ?? (ajenos). Respaldo: `scratchpad/g7b-respaldo/texto-d102/`.

## Cambios (U = BR/Guias/07-…/U-N13.8.md)
- U:10 y U:28 enlazan PdC-8 a su carpeta; U:32 «Dónde corre» (4 de 4, SALIDA §2); sale la carpeta A CONSTRUIR.
- U:118 EJ-N13.12: 10 comprobaciones, 0 fallas, sobre sin `ubicacion`; la falla vieja como corrida anterior; fuera el CS0029 (ya no está en la SALIDA).
- U:196 aviso: A CONSTRUIR porque la guía 1 no envía avisos; iría en el caso de uso del alta (T-N2.5.1).
- U:272-274 receptor en la API: A CONSTRUIR porque EJ-N13.14 es aparte; fotos: corrió la ruta (14/14, 201, 200, 415, 413, 422) con enlace a «La ruta de fotos»; app → foto SIN VERIFICAR. U:329 y U:346 igual.
- U:262 y U:346: Program.cs L44-L49 y L41-L49 (corrieron 2 renglones).
- U:335-342 anexo: tabla con pregunta y respuesta de EJ-N13.14 (Fotos con ancla); sin «<!-- ¿».
- U:403 §6 de EJ-N4.18 enlazada con ancla; SDK 10.0.403 declarado.
- BR/01-Marco-De-Referencia/Marco-De-Referencia.md:181 enlaza PdC-8 (el armado lo copia a GE).
- grep «<!-- ¿|falta» en U-N13.*: 0 en U-N13.8 y U-N13.4; lo que queda es de la parte 1 (plantillas de U-N13.1, .5 y .7), fuera de este encargo.

## Armado y verificación
armar.py 0; laminas_rg.py 0; temario.py 0; prueba_identidad.py 0 (26, 0 distintos); comprobar.py 1 (V1 7, V2 3, igual que antes; rotos 0). correr_todo.py 0 con V4 ROJO; probar.py 0; verificar_todas LG-07 0 (A CONSTRUIR VERDE, 2 excepciones); control-rg 0 (36 archivos, 8 [bitácora] de coordenadas de LG-07.svg).
A CONSTRUIR de la guía 7: todos en D101 (audio, video, ubicación/GPS, vibración y sonido, teselas, cola reanudable, EJ-N13.15) o D102 punto 4 (aviso, receptor en la API), con su motivo.

## Rojos que quedan (2, V4, de la corrida D102, no de este texto)
1. `Ejemplos/07-Movil/EJ-N13.12-Un-Toque/SALIDA.md:9` → `#5-la-comprobación-que-falla`; el título es «5. La comprobación del sobre».
2. `Ejemplos/07-Movil/EJ-N13.14-Envio-A-La-API/SALIDA.md:10` → ancla de «Segunda corrida», con código en el título (V4 la enmascara; el arreglo es el de EJ-N13.13). U la cita sin ancla.
