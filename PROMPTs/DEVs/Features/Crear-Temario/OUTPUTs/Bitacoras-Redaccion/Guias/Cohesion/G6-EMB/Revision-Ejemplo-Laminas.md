# G6-EMB · Revisión del ejemplo y de las láminas (rev-ejemplo, fase 1574)

Mar 2026-12-15, 21:00 a 21:10 (-03). No escribí lo revisado ni corregí nada. Las rutas cortas son relativas a `OUTPUTs/` o a la raíz del repo de las guías.

## Veredicto

**CONFORME CON OBSERVACIONES** · P0 = 0 · P1 = 1 · P2 = 4 (más una preexistente). El ejemplo hace lo que dice SALIDA.md y sus pruebas muerden. El póster cumple el inventario y «Los dos caminos». La LG-06 2.3 sólo cambió el paso 5 y el rótulo. La proyección cumple el formato.

## 1. El ejemplo EJ-N12.27

- **Corrida propia** sobre una copia en el scratchpad, con el SDK 10.0.403, `--user`, `HOME=/tmp`, 2 CPU y 4 GB (turno 2043, prioritario): **«Passed! - Failed: 0, Passed: 55»**, como SALIDA.md L22 y L50.
- **El código hace lo que dice SALIDA.** `FusionRrf.cs` L28: `puesto = i + 1` y `1.0 / (Constante + puesto)`, con la constante en 60. `Evidencia.Fusionar` aplica `Exigir` antes de fusionar. El nivel se filtra antes de puntuar en los términos (`ListaPorTerminos.cs` L31), en el coseno en memoria (`BuscadorEnMemoria`) y en el almacén (`Filter`). La dimensión se comprueba al arrancar (`ExigirDimension` y `ComprobarDimensionAsync`). Hay una colección por modelo (`NombreDeColeccion(modelo)`). Sin modelo o con el generador caído, sólo términos, y lo dice. La raíz no arranca con «memoria» más «conector», ni `BuscadorEnAlmacen` L77 con un conector sin híbrida.
- **Las pruebas muerden.** Un cambio por vez, con el original restaurado entre uno y otro. El primer intento falló por `--no-restore`; una corrección y un reintento con un turno nuevo. Qué rompe cada cambio:
  - el puesto desde 0: `ElPuesto_EmpiezaEn1` y `LaConstante_EsLaDeRrfYSeDeclara`;
  - el promedio de puntajes: 6, entre ellas `ElOrden_EsElCalculadoAMano` (con el anterior, prueba el «Falla si…» de README L83);
  - sin umbral de coseno: 8;
  - el coseno sin nivel: 3, entre ellas `ElNivel2_NuncaSePuntuaParaElNivel1`;
  - los términos sin nivel: 4;
  - sin comprobar la dimensión: 3 (`LaDimensionDistinta_NoArranca` y `…SeRechazaAlArrancar`);
  - el conector sobre InMemory: `LaFusionDelConector_SobreInMemory_FallaAlArrancar`;
  - la colección sin el modelo: `UnaColeccionPorModeloYDimension`.
- README L3 abre con los cinco criterios y la respuesta del caso, `BuscadorEnMemoria`.
- No quedó ningún contenedor encendido. Borré la copia y los recortes. No quedaron `bin/` ni `obj/` en el repo.

## 2. El póster LG-06E

- **Está instalado.** `Laminas/LG-06E-Embeddings/` tiene el mismo md5 que `Poster/LG-06E/` y que `Guias/06-Capa-IA/` en el SVG y los dos PNG. La definición de `Guias/` no trae `fuentes`, a propósito: el control 15 usa `sin_fuentes`.
- **Inventario**, sección por sección:
  - 6.1: 2 modelos y la cita, con URL y fecha.
  - 6.2: Indexar con 4 pasos y Preguntar con 6.
  - 6.3: los 4 lugares, con «× No es "memoria, a mano"» en InMemory.
  - 6.4: los 5 criterios, en orden.
  - 6.5: los 14 nombres, literales y contados uno por uno (el 7 recortado y marcado, Δ1; el 9 con «sólo si el conector la trae», Δ2).
  - 6.6: la fórmula, literal, con «60 = la constante de RRF» y «No es promediar puntajes.».
  - 6.7: R1 a R7.
  - 6.8: 4 elementos.
  - 6.9: los 2 ejemplos, ILUSTRATIVOS.
- **«Los dos caminos»: 5.** La línea a rayas «aquí se encuentran» une el vector de la pregunta, en la lista por coseno, con el del fragmento, en la columna `vector`, y cruza la barra del permiso (R4). Un solo modelo da los dos brazos. Se lee en pantalla y en un recorte del PNG de 7016 px.
- **Verificador:** con la lista de V2 en memoria (27 términos) da «VERDE · 22 controles», código 0; con la lista vacía, «ROJO · … 14 privado», código 1. Además pasé las 5 expresiones de V2 por los SVG, las definiciones, los generadores de `tools/laminas/`, la proyección, el ejemplo, el CHANGELOG y el temario: ninguna coincidencia en texto. En los PNG sólo hubo coincidencias de bytes al azar.

## 3. La LG-06 2.3

- El paso 5 lleva los dos temas con su línea del temario, la rama de tres preguntas y la «Ficha de la recuperación».
- El rótulo, «9 capítulos · 35 temas · 28 ejemplos», coincide con `00-Temario/README.md`: 35 T-N12, 9 U-N12 y una columna Ejemplos que, con los rangos abiertos, da del 1 al 27 más I.
- **Nada más se movió.** Contra `version-2.2/`, la definición cambia sólo en la versión, en tres bloques de U-N12.4 y en el rótulo, y el generador es idéntico. En el PNG, las filas 0 a 4544 son iguales; debajo, con el corrimiento de +805, sólo cambia el rótulo, más un suavizado de 13/255 como máximo.
- `verificar_lg06.py`: con la lista, «VERDE: los catorce controles»; con la lista vacía, «ROJO … [11]».

## 4. La proyección

Son 6 hojas de 1920 × 1080, con la letra más chica de 40 px en los seis SVG. `verificar_proyeccion.py` da «VERDE: 17 controles». Nada que el póster no diga.

## Hallazgos

- **P1-1 · La copia pública dice «en revisión».** Está en `Laminas/LG-06E-Embeddings/LG-06E.def.json` L8 y L335, y se dibuja en `Guias/06-Capa-IA/LG-06E-pantalla.png`. La LG-06 2.3 ya no lleva estado (su LEEME, L118). Dirección: al aprobar, regenerar sin estado y volver a armar `Guias/`.
- **P2-1 · «Donde» sin tilde.** `LG-06E.def.json` L173 y `proyeccion.def.json` L75 (hoja 2) dicen «Donde viven los vectores». La Carta L36 y la hoja 3 dicen «Dónde». Dirección: «Dónde».
- **P2-2 · El comando de SALIDA §1 no es el que corrió.** L31 monta el repo en `/repo`, pero la salida muestra `/tmp/repo` (L39), porque se copió (L12). Quien lo repita deja `bin/` y `obj/` en el repo. Dirección: mostrar la copia o avisarlo.
- **P2-3 · La evidencia después, con el conector.** `BuscadorEnAlmacen.cs` L165-L168 filtra la lista ya fusionada. Es correcto y SALIDA L213 lo explica, pero el README presenta «la evidencia antes de fusionar» sin esa excepción. Dirección: una frase en el README.
- **P2-4 · Dos ideas por hoja.** Las hojas 3 (lugares y criterios) y 6 (garantías, medición y SIN VERIFICAR) llevan dos ideas cada una, por el tope de 6. Dirección: que la presidencia lo acepte, o dejar SIN VERIFICAR sólo en el póster.
- **P2-pre · Ruta de máquina en un verificador privado.** `Laminas/LG-06-Capa-IA/Generadores/verificar_lg06.py` L63 (clase: ruta local). Ya estaba en `version-2.2/` y no se publica. Dirección: derivarla de `__file__`.
