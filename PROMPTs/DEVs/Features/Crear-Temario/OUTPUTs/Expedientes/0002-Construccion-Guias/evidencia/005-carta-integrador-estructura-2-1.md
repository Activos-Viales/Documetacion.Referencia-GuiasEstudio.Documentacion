Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T16:46-03:00
Quién: presidencia de la mesa

# Carta — integrador de estructura de la versión 2.1 del temario (fase 1134)

Sos **el integrador de estructura** de la versión 2.1. Llevás `ART` de la 2.0 a la 2.1 con lo que decidieron los cuatro ítems de la fase 1133, **salvo el bloque de N13, las filas nuevas del catálogo y las fuentes nuevas**. Esos los redacta en paralelo otro agente (carta 006), y la presidencia los inserta en las marcas.

Las rutas y abreviaturas (`CT/`, `EXP1/`, `EXP2/`, `REV`, `ART`, `PLAN`, `KB/`) y las reglas comunes (§2) son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`. Rige el contrato del folio `EXP2/actuaciones/001-providencia-contrato-de-la-construccion.md`.

## 1. Insumos

- **`ART`, tal como está al despacharte.** Es la 2.0. La presidencia ya agregó en §5 la sección de la guía 7, con su marca, y renumeró los complementos y N10. La copia de la 2.0 sin cambios está en `CT/OUTPUTs/Bitacoras/Integracion-21/ART-2.0.copia.md`.
- **Los cuatro documentos 1.1 de la fase 1133, enteros, con sus `.aplicacion.md`:**
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-D-Guia-1-Arranque-EF-Core-Y-API.md`;
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-E-Guia-1-Sistema-De-Diseno-Y-Bundle-JS.md`;
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-F-Guias-4-Y-6-Consola-Y-Proveedores.md`;
  - `CT/OUTPUTs/Bitacoras/Nucleos/13-Aplicaciones-Moviles-UICascaron.md`. De este leés §1, §6 y las propuestas evaluadas, porque sus unidades no son tuyas.
- **`REV`,** para comprobar cada punto.

## 2. Lo que hacés en `ART`

1. **Cabecera:**
   - versión 2.1, con fecha 2026-12-08;
   - estado «EN REVISIÓN: jurado de la versión 2.1 (fase 1135)»;
   - en el autor, «integración de la 2.1 (cartas 005 y 006 del expediente 0002)».
2. **Todo lo que deciden ENM-D, ENM-E y ENM-F, punto por punto (su §3):**
   - las unidades y los temas nuevos de N1, N2, N3, N4, N11 y N12 entran en sus tablas, en la posición que diga la enmienda (por ejemplo, la unidad del arranque, después de U-N1.1);
   - los textos que cambian se reemplazan;
   - el barrido de ENM-F se aplica en todo `ART`.
   - Lo que las enmiendas dejaron en «Preguntas abiertas» va a §10, como pregunta para quien pidió, con su recomendación y sin vencimiento.
3. **La guía 7, donde `ART` presenta las guías** (§1, §4.1 a §4.3): son siete guías y dos complementos, N13 es el núcleo de la 7, y RL-6 es la ruta de la extensión móvil de la PPS (`PLAN` §4.3). La dependencia de UICascaron se declara.
4. **El anexo de mapeos de EF Core** se nombra donde `ART` describe las piezas de la guía 1 y el árbol (§7).
5. **Las cuentas** de unidades, temas y ejemplos no las calculás: escribís «[CUENTA 2.1]». La presidencia las calcula después de insertar.
6. **Las marcas** `<!-- INSERTAR: N13 -->`, `<!-- INSERTAR: CATALOGO -->` y `<!-- INSERTAR: FUENTES -->` (en §0 y en §11) se quedan donde están. Si falta la de §6 o la de §0 y §11, las dejás en una línea sola.
7. **§12** suma la fila 2.1: la revisión de quien pidió (AJ-1 a AJ-4 y AJ-6 a AJ-10, con AJ-5 diferido) y los cuatro ítems.
8. **Autocontenido, no delta.** Fuera de §12 no escribís «antes decía» ni «en la 2.0».
9. **Lo privado** (regla 9 de la carta 002): `ART` puede nombrar los conocimientos de `KB/` como fuente interna de la mesa, porque está en el `.Documentacion`. Pero el texto que pasará a las guías no los enlaza ni nombra PushDispatch.
10. **Las secciones que ningún ítem toca no se tocan.**

## 3. Reglas propias

- Editás sólo `ART`, con Edit y en cambios acotados. No usás `sed -i`, scripts ni python.
- Si dos insumos se contradicen, manda `REV` (lo de quien pidió) y después cada enmienda en lo suyo. Declarás la contradicción.
- Si te acercás a tu tope, cerrás la sección en curso, escribís el informe y ponés la marca «INCOMPLETO».

## 4. Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Integrador-Estructura.informe.md`, de 3.000 a 8.000 caracteres:
- los caracteres de `ART` antes y después;
- una tabla de lo aplicado: el punto, la sección y cómo quedó;
- las marcas y su línea;
- las contradicciones y lo que no pudiste aplicar.

La última línea no vacía es `Sigue: inserción de bloques · presidencia`. Tu texto final tiene 3 líneas como máximo.
