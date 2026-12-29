Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T10:5x-03:00
Quién: presidencia de la mesa

# Carta — la vuelta corta de las costuras (fase 1324) y el ajuste de las láminas LG-01, LG-03, LG-06 y LC-00 (fase 1325)

`G1` = `BR/Guias/01-Arquitectura-NET-Clean/`. Rigen las cartas 019 (§1, §2.2, §5, §6 y **§7, el turno en cola**), 027 y el despacho de la 1234 (`EXP2/evidencia/019-despachos/despacho-1234.md`).

## 1. Fase 1324 · lo que la 1234 dejó abierto

1. **Ejecutor (con cómputo).**
   - **Las corridas de G6,** que no se hicieron porque el turno quedó en cola. Las detallan `G1/Notas/Pendientes-Presidencia-G1.md` (U-N3.1, U-N3.2 y EJ-N1.20, en las secciones de la 1146 y la 1215) y `G1/Notas/Costura.G6.revision.md`:
     - U-N3.1: el código con `[Required]`, la ruta `rn9999` sin normalizar, el alta sana por `curl` y, opcional, un tramo sin código;
     - U-N3.2: el documento generado sin `ProducesResponseType`, un pedido con `null`, `required` en la firma y, opcional, el token vencido con `ClockSkew` por omisión;
     - EJ-N1.20: los comentarios de `RG/` (H1 y H6) con el paso 2 corrido otra vez, y la orden del paso 7 de `SALIDA.md`.

     Igual que en la carta 027 §2.1: si la salida confirma el texto, se quita el «pendiente de corrida»; si lo contradice, se corrige.
   - **U-N4.4 L359:** EJ-N4.13 usa las superficies «Ripio» y «Tierra». Se alinea con el catálogo del caso (`BR/01-Marco-De-Referencia/Caso-De-Estudio.md`, catálogo v1), el mismo que usa la cadena después de U-N1.10 H12. Se corre otra vez el paso 5 y se corrige la frase.
   - Todo `docker run` va con `correr-con-turno.sh`. **Si el turno queda en cola, carta 019 §7.**
   - Al terminar no queda nada encendido.
   - Escribe `G1/Notas/Costura-2.ejecutor.md`, de 3.000 caracteres como máximo.
2. **Ajustador de hashes y revisor (sin cómputo), después del ejecutor.**
   - En los capítulos de la guía 1, reemplaza cada «revisión pendiente», cada `883da15` que ya no corresponde, y cada «revisión: se fija con el commit» por el hash del último commit de la carpeta del ejemplo (`git -C RG log -1 --format=%h -- <carpeta>`).
   - Lo hace con un script, guarda el `diff` en `G1/Notas/diffs/hashes.1324.diff` y no toca nada más.
   - Después comprueba lo del ejecutor como el revisor de costura de la carta 027 §2.2.
   - Escribe `G1/Notas/Costura-2.revision.md`, de 2.500 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

   Los hashes de lo que corrija el ejecutor quedan «revisión pendiente» hasta el commit de la presidencia, y se dice así.

## 2. Fase 1325 · las láminas LG-01 y LG-06

Quien pidió aprobó las pizarras a las 10:55. Siguen dos ajustes que estaban en marcha:
1. **La LG-01:** la flecha Panel → Contracts, como hace el código de la cadena (K-I.1; errata 2.1.3, fila de LG-01).
2. **La LG-06:** suma lo nuevo de la guía 6, desde `BR/Guias/06-Capa-IA/U-N12.3.md` (T-N12.3.5 y T-N12.3.6) y `Notas/Lamina-Ecosistema.concepto.md`:
   - el ecosistema de IA local con compose (motor, gateway e interfaz web opcionales);
   - la conexión opcional del editor.

   Va como zona o como hoja aparte, en el estilo de la LG-06; si va aparte, se dice en su LEEME. Nada de la infraestructura propia: «tu ecosistema de IA local».

3. **La LG-03, elemento 20:** con el rediseño de la guía 5 (aprobado a las 10:55), la LG-03 deja de ser hermana de la LG-05. El elemento 20 se corrige para que no prometa un puente a SDD (despacho de la 1151, decisión 5).

4. **La LC-00, los nodos de la guía 5:** el mapa del conjunto muestra la guía 5 rediseñada: el SDD estándar con Spec Kit, un desarrollador con su agente, desde una funcionalidad. Se sacan los «dos niveles» y el puente a Scrum, se nombran sus cinco unidades según `TR5` (versión 2.1, o 2.2 si ya está) y la LG-05E es su lámina. Nada más de la LC-00 cambia (quien pidió la aprobó a las 10:55; errata 2.1.3, «LC-00, nodos de la guía 5»).

**Constructor:** con el generador de cada carpeta (`OUTPUTs/Laminas/LG-01-…/` y `LG-06-…/`). Regenera, verifica y actualiza `LEEME.md` y el control de cambios. Escribe `OUTPUTs/Laminas/Ajuste-1325.md`, de 2.000 caracteres como máximo.

**Verificador:** comprueba los dos ajustes contra el código y el capítulo, y que no se nombre nada propio. Suma su veredicto al final de `Ajuste-1325.md`.

Cada rol termina con un texto de 3 líneas como máximo.
