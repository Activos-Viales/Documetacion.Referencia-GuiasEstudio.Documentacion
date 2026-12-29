# Cohesión · lector · Mapas, tramo 1 de 3 (U-N9.1, U-N9.2)

Leído: TR §1-§2, PLAN §4.2, Aplicacion-Cruces, Pendientes-Presidencia-MAP. Sin editar.

| # | Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | NE (contradicción) | U-N9.1:L208 | `GRANT SELECT, INSERT, UPDATE ON "Tramos" TO tramos_aplicacion, tramos_qgis;` | Choca con U-N9.2:L1060 y con T-N2.2.2 (U-N2.2:L20, «no toca geometría»): en EJ-N5.8 la app escribe la geometría. En L216, decir que el permiso es por tabla y remitir a T-N2.2.2. El cambio de EJ-N5.8 va a Corridas-Pendientes |
| 2 | VOC | U-N9.2:L472; U-N9.1:L292 | «en el sistema de referencia (el sistema web del dominio…)» | En U-N9.2, «sistema de referencia» es también el SRC (L6, L502). En N9: «SRC» para el concepto técnico y «el sistema de referencia del dominio» para el de contraste. Al glosario |
| 3 | VOC | U-N9.1:L47, L325 | «su clase se escribe «Servicio de mapas»» | Choca con L394: «una sola clase: API de mapas, GIS o ninguna». Poner «API de mapas (el servicio del fondo)» |
| 4 | REM | U-N9.2:L294 | «la plantilla del complemento (`Plantilla-Ficha-De-Capa.md`…)» | El archivo no existe: `find` en RG y BR da 0. TR §5 la proponía. O el armador la lista como faltante, o el texto dice «se comenta aquí», como en L1003. Además, «en dos momentos» lista cuatro secciones |
| 5 | PAR | U-N9.2:L556-L575 | Paso 2: 0,0538…, 5.095,457… y 5.094,459… | Repite T-N2.2.3, paso 6 (U-N2.2:L658-L670): la misma línea y las mismas cifras. L15 dice «lo usa y no lo repite». Resumir en una línea y remitir. Lo propio de la sección queda: un solo SRC, `ST_DWithin` y F3 a F5 |
| 6 | NE | U-N9.2:L704 | «del sistema vigente del organismo (el SAER, en el Plan)» | Sigla sin explicar en el complemento; la explica U-N7.2. Tampoco dice si es o no «el sistema de referencia». Agregar una línea y la remisión |
| 7 | NE | U-N9.2:L8 | «a cargo del perfil B» | Los perfiles A, B y C no están definidos aquí ni en MR. Agregar una glosa |
| 8 | NE | U-N9.2:L738 | «En C1, B y C difieren…» | Agregar «(B, tradicional; C, SDD)» (MR:L93) |
| 9 | VOC | U-N9.1:L8, L12, L106; U-N9.2:L14 | «`MR` §9» frente a «marco de referencia, §9» | Usar siempre «marco de referencia (§n)», con enlace a `01-Marco-De-Referencia/` |
| 10 | REM | U-N9.2:L970 | `](Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/capturas/red-en-qgis.png)` | La ruta está escrita desde la raíz. El armador la pasa a relativa (V4) |
| 11 | NE | U-N9.1:L401 | «búsquedas 1 a 9» | L16 y L332 dicen «ocho búsquedas», y SALIDA.md:L6 dice «el commit y ocho búsquedas». Poner «el commit y las búsquedas 2 a 9» |

**REM, control.** Hay 34 remisiones `](#id)` distintas en los dos capítulos. Cada una tiene un solo `id="…"` en `BR/Guias/` (`grep -rln`): ninguna rota.
**V1.** Los términos de V1 y las anclas dan 0 coincidencias, salvo 17 `<!-- etapa 6: FPT:… -->` en U-N9.2, que saca la limpieza.

**PEND (para la 1163)**
- Secciones de más de 30.000 caracteres: no aplica en este tramo. La mayor es T-N9.2.5, con unos 29.700 bytes.
- VIS, `S:` y `MAP`: vigente. En `Visibilidad-Fuentes.md`, el `grep` da 0.
- Frontmatter, `related` de Entorno: ya no aplica si el armador usa el árbol del PLAN (§5.4, línea 21), que nombra la carpeta igual que el frontmatter. Sólo la carpeta de BR se llama `Complemento-Entorno`.
- Cláusula de Google: vigente. U-N9.1:L304 la atribuye al Plan sin la marca SIN VERIFICAR.
- Lo que se le pidió a la 1328 para U-N9.1 y U-N9.2: en el capítulo, hecho (U-N9.1:L16, `372f648`; U-N9.2:L241-L247, F5; L421, la distancia sobre geometry da 0; L427, «a 0,3 m de la línea»). En RG lo comprueba V5.

**Los tres más graves:** 1 (la contradicción de permisos entre guías), 2 (dos sentidos de «sistema de referencia» en el capítulo del SRC) y 4 (la plantilla que se cita como artefacto de evaluación no existe).
