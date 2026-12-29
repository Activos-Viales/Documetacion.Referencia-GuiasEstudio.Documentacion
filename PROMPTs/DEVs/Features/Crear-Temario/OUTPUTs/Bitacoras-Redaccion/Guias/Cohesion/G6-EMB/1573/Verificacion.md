# 1573 · Verificación (etiqueta: verificacion)

Mar 15/12/2026, 15:11-15:25. No corregí nada. Comienzo: `construccion/2.2`, `eee92fb`; status con 9 M y 5 ?? (los de Armado.md, ni uno más), sin cambios al terminar.

## Corridas
- `correr_todo.py`: rc 0. V1 a V9 VERDE (V4: 12462 enlaces, 0 rotos).
- `probar.py`: rc 0, PASA 16 de 16. La carpeta (145 MB) está borrada.
- `verificar_todas.py LG-06-Capa-IA LG-06E-Embeddings`: rc 0, las dos VERDE, 0 marcas. Con `--vacia`: rc 1, ROJO en las dos (LG-06E: control 14, privado).
- `verificar_lg06.py`, con la lista en memoria: rc 0, «VERDE: los catorce controles», 9 unidades y 35 temas del trazado, T-N12.4.4 y T-N12.4.5, +805 px. Acá sí corrió el control 11.
- `verificar_lg06e.py`: rc 0, VERDE con 22 controles.
- `Presentacion-001/.../verificar.py --pizarras … --prohibidos`: rc 0, «RESULTADO: ok»; el json está en la ruta pedida.

## Comprobaciones
- Las anclas `t-n12-4-4` (L7699) y `t-n12-4-5` (L7904) están en `Capa-IA.md`. Los saltos de L65, L66, L123 y L206 resuelven, igual que los cuatro archivos de la LG-06E de L121-L125: OK.
- La LG-06E está en `Guias/06-Capa-IA/` (png, pantalla, svg, def) y la citan `Capa-IA.md` y el CHANGELOG: OK.
- `00-Temario/README.md`: la cabecera dice 2.2; conté 98 U y 344 T (no hay cifra escrita). Las filas T-N12.4.4 y T-N12.4.5 enlazan a sus anclas, con «§8.8 de la 1.3.0». En el archivo no hay ningún «.0:» y los paréntesis de las filas cierran: OK.
- `EJ-N12.27-Almacen-Y-Busqueda-Hibrida/` tiene README.md y SALIDA.md: OK.
- `CHANGELOG.md` L6 «## Sin publicar · temario 2.2»: OK.
- Status: no hay nada fuera de lo que declaran el armado y la cohesión: OK.
- Imágenes:
  - El paso 5 de la LG-06 (recorte y=4130-5540) tiene los temas nuevos, las tres preguntas y la ficha con «¿qué cuenta como evidencia?» (H9).
  - La LG-06E 1.1 (2400×1697) tiene la cita entre «», «· si es un almacén», «el mismo modelo indexa y consulta», el trazo de «aquí se encuentran» que cruza R4 y la nota de `HybridSearchAsync` (H1 a H7 de Aplicacion.md).
  - Los 6 archivos (png, svg y pantalla de las dos láminas) dan el mismo md5 que en `OUTPUTs/Laminas/`: son los finales. OK.

## Rojos
Ninguno.

## Observaciones (no son rojos)
- V9 tiene fija la lista CON-4 a CON-8 (L24): no controla CON-9 ni CON-10. Para que las controle hay que agregarlas a `CANDIDATAS`.
- De la presidencia (Armado.md): EJ-N12.27 no figura en `Ejemplos/README.md`, y `comprobar.py` da rc 1 con los rojos de antes (D11/D13).
