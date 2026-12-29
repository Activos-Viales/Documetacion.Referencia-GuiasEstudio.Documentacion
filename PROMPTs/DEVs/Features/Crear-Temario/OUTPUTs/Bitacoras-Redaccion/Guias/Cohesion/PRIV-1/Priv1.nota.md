# Priv-1 · Respaldo privado de la mesa (fase 1709)

Hora: 2026-12-12 18:21 -03. Decisión de quien pidió: devolución 0011, N203 (actuación 041).

## Repo Activos-Viales/Documetacion.Referencia-GuiasEstudio.Private
- **Antes:** GET 404. Se creó (POST 201) con private=true, sin wiki ni issues, vacío.
- **Inmediatamente antes del push:** private=true.
- **Después:** private=true. main remoto = local = `f0c426450e9a1dd9c58a7ebd68dbaed0da85ccbb`, comprobado por la API (branches/main) y por ls-remote.
- Un commit (identidad Claude) con el mensaje «Respaldo de la mesa: el .Documentacion entero y los guiones de fase, al 12/12/2026».

## Totales: 2237 archivos, 286,0 MB
| Carpeta | Archivos | MB |
| --- | --- | --- |
| PROMPTs | 2156 | 285,4 |
| Guiones-De-Fase | 75 | 0,5 |
| Mis-Devoluciones | 2 | 0,1 |
| raíz (README, .gitignore, barrido.py, sincronizar.sh) | 4 | 0,0 |

Ninguno pasa de 50 MB. El mayor es INPUTs/mapa-simple.bmp, con 24 MB.

## Barrido
Patrones de V3_secretos.py aplicados a todo el árbol, sin el filtro de git ni el de extensión, más los nombres *.env, *.pem, *.key, *.pfx, *.p12, id_rsa* y credentials*. Se probó antes con una falla plantada: detectó un token de GitHub, una clave de AWS, una clave privada y un .env.
- **Hallazgos reales: 0.** Ningún archivo salió del respaldo.
- **Datos de prueba plantados, que no cuentan:** URL con usuario y clave en armado/verificar/probar.py L146 (la falla plantada de V3) y en V3_secretos.py L9 (su docstring). Los dos correos están en la misma línea de probar.py.
- 328 imágenes binarias quedaron fuera de la búsqueda de texto.

## Qué quedó fuera y por qué
- .git/, bin/, obj/, node_modules/, __pycache__/ y *.pyc: son derivados o historia de otro repo. No había carpetas *.prueba-*.
- El README.md del .Documentacion, que tenía una sola línea de título: lo reemplaza el README del respaldo.
- Los .sql y el resto del scratchpad, que no se pidieron.
- Lo borrado del disco en el .Documentacion (14 entradas en git status): la copia refleja el disco.
- Lo que ignoran los .gitignore copiados (como evidencia/local/) entró igual, con git add -f.

## Para lo que siga
sincronizar.sh, en el clon, repite la copia (rsync --delete, que respeta lo propio del respaldo), el barrido con barrido.py (frena si encuentra algo), el commit si hay cambios, la comprobación de privado, el push y la verificación del main. Los guiones de fase se toman de $GUIONES, sin --delete. Hoy no se volvió a correr.
