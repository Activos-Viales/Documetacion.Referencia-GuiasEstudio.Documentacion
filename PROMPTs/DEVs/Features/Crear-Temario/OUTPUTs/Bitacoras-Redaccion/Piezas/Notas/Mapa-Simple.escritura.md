# 02-Mapa-Conceptual/Mapa-Simple.md · escritura (unidad 1, escritor A)

Voces: V-EDM, V-ACA, UX, V-NOV. Sin cómputo.

**Largo** (`wc -m`): 8.663.

**Procedencia, medida al escribir** (`python3 -I` con el PIL del host, que no levanta contenedor):
- `CT/INPUTs/mapa-simple.bmp`: 25.145.382 bytes (`stat`), RGB de 2732 × 3068. No se tocó (R-N10.3).
- `RG/02-Mapa-Conceptual/mapa-simple.png`: RGB de 2732 × 3068, sha256 `576bb461c3c55ca9…`, 378.996 bytes (commit `7cbcc15`). `ImageChops.difference(bmp, png).getbbox()` = `None`: idéntico píxel a píxel. Coincide con lo que anotó el ejecutor de U-N7.1 (`Guias/03-…/Notas/U-N7.1.ejecucion.md`).
- No hubo BLOQUEO: el PNG ya estaba al abrir la fase.
- Que GitHub no muestre el BMP sigue SIN VERIFICAR (`ART` §8, ajuste 3); va así en el texto, una vez.

**Autoría del original.** La devolución 0001 (`Mis-Devoluciones/0001-…/Plan-De-Desarrollo.md`), L23: «Algo como lo que armé en el [mapa-simple]», y L34: «En el mapa-simple está claro el ciclo de desarrollo del software». En el texto va como «el responsable de estas guías», sin nombre; el ancla, en un comentario de etapa 6.

**Lectura de la imagen.** Rótulos y preguntas transcriptos de la imagen completa y de un recorte de la zona de las historias (500-1800 × 300-1100 px). Lo que vi: pasos rotulados 1, 2, 3, 4, 5, 7, 8, 9 y 10, más «Paso 4: Descubrir funcionalidades» a la derecha. **Ausencia, con su búsqueda:** en esas dos lecturas no aparece un rótulo «Paso 6». La historia de usuario y la identificación del trabajo no tienen número. El texto lo dice como hecho del mapa; si la revisión lo ve distinto en la resolución completa, se corrige.

**Dominio ajeno.** Los ejemplos del mapa son de reclamos ciudadanos de una municipalidad (K13 de `TR-G3`: el dominio no se copia). El texto cita una sola frase, para que el lector lo reconozca, y remite a EJ-N7.6 para el descenso vial.

**Dónde se usa.** Tomado con `grep -l 'EJ-N7.1[^0-9]'` en los capítulos escritos: guía 3, apertura, U-N7.1, U-N7.4, U-N7.5 y U-N7.6. `TR-G3` L124 nombra U-N7.4 y «el descenso entero».

**Remisiones:** T-N7.1.3, T-N7.4.1, T-N7.4.2, T-N7.5.1, T-N7.5.2, T-N7.6.3, T-N7.6.4, U-N7.4, U-N7.5 y U-N7.6, todas escritas.

**V-NOV marcó:** «PNG», «sin pérdida», *milestone* y *The Scrum Guide*. Quedaron explicados en una línea o atribuidos a la guía 3.
