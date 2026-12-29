Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:23-03:00
Quién: presidencia de la mesa

# Carta — integrador de estructura de la versión 2.0 del temario

Sos **el integrador de estructura** de la versión 2.0 del temario. Llevás `ART` de la 1.5 a la 2.0 con todo lo que decidieron los cinco ítems de la WF4a, **salvo los bloques de unidades nuevas**. Esos los redacta en paralelo otro agente (carta 031) y la presidencia los inserta después en las marcas que vos dejes.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`), las lecturas previas (§1) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`, que leés en esas secciones. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## 1. Insumos

- **`ART`, tal como está al despacharte.** Es la 1.5, con §5 ya reordenado por guía por la presidencia, sin cambios de texto. La copia de la 1.5 sin reordenar está en `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-1.5.md`.
- **Los cinco documentos 1.1 de la WF4a, enteros, con sus informes `.aplicacion.md`:**
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-C-Forma-Caso-Y-Ruta.md`: manda sobre la estructura;
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-A-N1-N5-Comparativo-Y-Pruebas.md`;
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-B-N7-N8-Puente-Y-Alcance.md`;
  - `CT/OUTPUTs/Bitacoras/Nucleos/11-Agentes-Orquestacion-Skills-Memoria.md` y `CT/OUTPUTs/Bitacoras/Nucleos/12-Capa-IA-Y-Aplicaciones-Conversacionales.md`. De estos dos leés §1, §6 y la sección de propuestas [MC]. Sus unidades no son tuyas.
- **`DEV`**, por línea, para comprobar cada punto.

## 2. Lo que hacés en `ART`

1. **Cabecera:**
   - versión 2.0, fecha 2026-12-08;
   - estado «EN REVISIÓN: jurado de la versión 2.0 (WF4c)»;
   - en el autor, sumá «integración de la 2.0 (cartas 030 y 031, folio 012)».
2. **Todo lo que deciden ENM-A, ENM-B y ENM-C** sobre el texto existente, punto por punto (su §3). Lo que esas enmiendas dejaron en «Preguntas abiertas» va a §10 como pregunta para quien pidió, con su recomendación y sin vencimiento: la regla nueva está en el folio 010.
3. **Las guías.** Donde ENM-C lo diga, normalmente §1 y §4, el temario 2.0 presenta:
   - las seis guías y los dos complementos, con qué núcleos sostiene cada una;
   - los temas dueños;
   - las rutas de lectura;
   - la ruta de la PPS, con sus marcas de nivel y los incrementos;
   - el lugar de N10 como método.
4. **El campo de nivel de cada unidad pasa a ser la marca de la ruta de la PPS,** con la convención que fija ENM-C. Si es una regla general más el cambio de nombre del campo, la aplicás así; no reescribís las 60 unidades una por una.
5. **Marcas de inserción.** En §5, en el lugar que corresponde a cada guía, dejás una línea sola con:
   - `<!-- INSERTAR: N11 -->`;
   - `<!-- INSERTAR: N12 -->`;
   - `<!-- INSERTAR: PUENTE -->` (al abrir la guía 5);
   - `<!-- INSERTAR: COMPARATIVO -->` (al abrir la guía 1);
   - en §6, `<!-- INSERTAR: CATALOGO -->`;
   - en §0 y en §11, `<!-- INSERTAR: FUENTES -->`.
   - Las cuatro primeras ya las dejó la presidencia al reordenar §5. Las mantenés donde están, salvo que una enmienda pida otro lugar.
   - Si una enmienda suma unidades o temas a N5, N7 u otro núcleo existente, esas filas las agrega la presidencia al final de las tablas de ese núcleo. No dejás marca, y tampoco las escribís vos.
6. **Las cuentas de unidades, temas y ejemplos** que aparecen en el texto no las calculás: escribís «[CUENTA 2.0]» en su lugar. La presidencia las calcula con `grep` después de insertar.
7. **Las secciones que cambian de función:**
   - §8 deja de ser «plan de la segunda instancia» y pasa a ser el plan de la construcción, en resumen. El detalle está en `CT/OUTPUTs/Plan-De-Desarrollo.md`: lo nombrás y no lo repetís;
   - §9, el dictamen, queda «a votar por el jurado de la 2.0», con una línea que remite al dictamen 1.x del folio 008 §3;
   - §10 pasa a «Preguntas respondidas y abiertas»: L-1, L-2 y L-5 respondidas con su ancla en `DEV`, L-3 y L-4 como propuesta (`DEV:L478`), las seis decisiones sin objeción (`DEV:L99`) y lo nuevo para quien pidió;
   - §12 suma la fila 2.0.
8. **Autocontenido, no delta.** La 2.0 se lee sola. No escribís «antes decía» ni «en la 1.5». La historia va sólo en §12 y en los folios.
9. **Las secciones que no toca ninguna enmienda no se tocan.**

## 3. Reglas propias

- Editás sólo `ART`, con Edit. Para un cambio grande en una sección usás varias Edit acotadas, no una reescritura entera.
- No usás `sed -i`, scripts ni python.
- Si dos insumos se contradicen, manda ENM-C en la estructura, cada enmienda en su núcleo y `DEV` (lo de quien pidió) sobre todo. La contradicción se declara en tu informe.
- **Tope de trabajo:** si te acercás a tu tope, cerrás la sección en curso, escribís el informe con lo hecho y ponés la marca «INCOMPLETO».

## 4. Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Integrador-Estructura.informe.md`, de 4.000 a 9.000 caracteres:
- la cabecera, con los caracteres de `ART` antes y después;
- una tabla de lo aplicado: el punto de la enmienda o de `DEV`, la sección de `ART` y cómo quedó;
- las marcas de inserción que dejaste, con su línea;
- las contradicciones y lo que no pudiste aplicar.

La última línea no vacía es `Sigue: inserción de bloques · presidencia`.

Tu texto final tiene 3 líneas como máximo: los caracteres antes y después, cuántos puntos aplicaste y las marcas que dejaste.
