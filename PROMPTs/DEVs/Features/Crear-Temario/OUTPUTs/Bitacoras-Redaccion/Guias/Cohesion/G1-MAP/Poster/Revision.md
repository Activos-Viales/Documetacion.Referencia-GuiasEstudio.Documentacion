# LG-01E · Revisión (paso 6, §2.7) · revisor

Jue 17/12/2026 02:12. No compuse. Sin contenedores. Recortes propios en `revision-recortes/` (`rev-01` a `rev-07`). Lo publicado, de `origin/main` (`02be85b`).

**Verificador.** Con la lista privada (26 términos, en memoria): `VERDE: 21 controles`. Con la lista vacía: `ROJO 14`. Su verde no ve H1, H2, H5 ni H6 (H12).

**Cotejo, carácter por carácter** (textos del SVG, no de la definición). Las 13 configuraciones y las 13 «qué queda en la base» son iguales a las celdas del anexo; la única diferencia es de lugar (H9). Contra `src/Filas/` de EJ-N2.15: 9 filas letra por letra; 4, 11 y 13 están abreviadas en el propio anexo (H13). Contra `SALIDA.md`: abrí las líneas citadas de las 13 filas y de las notas (L242 a L1183); todas dicen lo que el póster dice; los discos 23505 (2, 8, 9) y 23503 (5, 6) y los tres rombos tienen su línea.

**30 segundos.** 1) El pórtico verde: cuatro necesidades, A a D. 2) Bajo cada una, postes con placa gris de código y corte beige con discos rojos y rombos amarillos. 3) El tablero y, abajo a la izquierda, el marco rayado y el hueco naranja. Lo que se entiende mal: que 1 y 3 son de la necesidad D (H1) y que en R1 falta una fila (H7).

**10 segundos,** con cuatro necesidades mías (tiempos estimados sobre el PNG de pantalla). «Que un tramo no tenga dos fichas»: panel A o celda 2 → poste 2, `HasForeignKey<FichaDeTramo>`, 23505: 4 s. «Guardar la línea del tramo con su SRID»: celda 11 → C → poste 11: 7 s. «Tramos y campañas sin clase de unión»: celda 3 → «D» → el panel D dice otra cosa; el poste 3 está al pie de la columna: 12 s y con duda. «Que la API no devuelva el costo interno»: celda 13 → «banquina», que el lienzo no rotula: 9 s, por el rayado. Pasan dos; fallan las filas sin necesidad (1, 3 y 13). Criterio 9: 4, falla local.

**Inventario** (Carta §1). §1.1: 13 casos, completos y literales. §1.2: 4 necesidades literales y las 2 entradas; falla la letra de 1 y 3 (H1). §1.3: 2 códigos, bien. §1.4: notas 1, 4 y 5 bien; la 2, sin condición (H2); la 3, en el rótulo. §1.5: la 13 fuera de la base, bien. §1.6: M1 a M7 están. §1.7: el mojón, bien. §1.8: nada de lo excluido se dibuja.

**Privado.** Nada: ni host, ni ruta, ni repositorio. De la jerga interna sólo «R1» (H7).

**Legible.** Reduje un recorte a 0,285 (la hoja en 2000 px, `rev-07`): el código de 62 a 64 px se lee de corrido; la base (48) y las notas (46) se leen con esfuerzo: son de 50 cm o de zoom. Nada tapado.

## Hallazgos

**H1 · P1 · Las celdas 1 y 3 del tablero dicen «D».** `rev-01`, `rev-02`; definición L269 y L346; el control 4 lo exige (`verificar_lg01e.py` L238). «D» es «ocultar filas sin borrarlas · fila 12»: el índice les inventa una necesidad (Carta §1.2; contrato, criterio 9). Opciones: a) marca propia en las celdas 1 y 3, como «banquina» en la 13, repetida en el panel blanco; b) además, más pasillo entre el carril de la 12 y el panel blanco; c) no moverlas a R1: gasta la reserva.

**H2 · P1 · La nota 2 de los postes 6 y 7 perdió su condición.** `rev-04`, `rev-06`; definición L433-L442 y L474-L476. Bajo «cada tipo tiene todas sus columnas» se lee «ninguna tabla tiene las columnas de la progresiva… pierde la progresiva sin avisar»: parece el resultado de la fila. El anexo lo ata a «la jerarquía de la fila 5, con la progresiva como `ComplexProperty`, pero en TPT y en TPC». Opciones: a) esa oración en lugar de «Al configurar no salta ninguna excepción […]», en 6 y en 7; b) sumar «Por eso las filas 6 y 7 llevan la progresiva en columnas propias.»; c) etiqueta «nota 2 · con `ComplexProperty` (ad.)».

**H3 · P2 · «banquina» nombra un lugar sin rótulo.** `rev-01`, `rev-06`. Es palabra de la metáfora, no del anexo. Opciones: a) la celda 13 dice «no es un mapeo» con su rayado; b) rotular el marco rayado; c) las dos.

**H4 · P2 · «Herencia sin tabla base» pide saber «TPC».** `rev-01` (celda 7), `rev-06`. Opciones: a) negrita en «No hay tabla `Elementos`», al abrir el corte de la 7; b) dejarlo y declarar el criterio 9 en 4.

**H5 · P2 · Puntuación de la prosa pegada al código.** `rev-03`, `rev-04`; definición L426, L467 y L589 (`union`). Se dibuja `UseTptMappingStrategy().`, `UseTpcMappingStrategy().` y `…4326)");`. Donde el renglón que sigue empieza con «.», un punto final se lee como cadena sin terminar, y no está en `Fila06` ni en `Fila07`; el «;» de la 11 es de la prosa del anexo. Opciones: a) la unión abre el renglón de prosa; b) no se dibuja, y el control 1 reconstruye igual; c) separada y en gris.

**H6 · P2 · Leyenda: dos muestras iguales para dos tipos.** `rev-05`. Panel blanco y dueño son el mismo rectángulo blanco con borde; la muestra del mojón no trae su franja roja. Opciones: a) dueño con «→ T-…», panel blanco con su punta, mojón con franja; b) un control que compare muestras.

**H7 · P2 · R1 se lee como una fila que no compila.** `rev-06`. «R1 · tramo en obra» más «Una fila sin compilar no se publica.» afirman una fila en camino; «R1» es nombre de la especificación, y el borde naranja pesa en los 30 s. Opciones: a) «Lugar para una fila nueva (ad.)», sin «R1»; b) la leyenda con «Para sumar una fila.» delante; c) borde gris.

**H8 · P2 · El rombo de la 12 no es «lo que la base deja pasar».** `rev-02`, `rev-05`. En 7 y 11 la base acepta una escritura; en la 12 no pasa nada por la base: filtra EF. Opciones: a) leyenda «Lo que la base no impide (ad.)»; b) sin rombo en la 12 y negrita en «ve 2»; c) otra figura.

**H9 · P3 · La «Alternativa» de la 10, en la placa de código.** `rev-03`; Veredicto, Δ6. En el anexo va en «Qué queda en la base», y la leyenda dice que la placa es lo que compiló EJ-N2.15. Opciones: a) placa propia bajo el corte, como la de `CASCADE` en la 1; b) dejarla y anotarlo como apartamiento de lugar.

**H10 · P3 · La tercera columna de la leyenda arranca sobre el título.** `rev-05`; `LEEME` A6. Sus cuatro muestras parecen pie del poste 3. Opciones: a) un filete con el título repetido; b) alinearla y pasar M5 a S-B.

**H11 · P3 · Espacio doble antes de cada tramo en Mono.** `rev-03`: «guarda  Reparado», «en  Fichas», y justo después «InicioKm y». Dirección: medir el espacio con la familia del tramo que sigue, en el generador.

**H12 · P3 · Verificador ciego.** Exige H1; el control 19 acepta un corte «[…]» que quita la condición (H2); el 2 no mira lo que se pega al código (H5); el 16 no compara muestras (H6). Un control por cada uno, visto en rojo contra la 1.0.

**H13 · P3 · Del anexo, no del póster.** «Tal como la compiló EJ-N2.15» no vale letra por letra para 4 (`Fila04` L27 sigue con `, p =>`), 11 (`Fila11` L24 y L29: `npgsql.UseNetTopologySuite()` y `{Srid}`) y 13 (`Fila13` L41). El póster repite el anexo, que es lo pedido; va a la presidencia (Carta Δ2, Δ3 y Δ5).

**Sin P0.** Orden para quien aplica: H1, H3, H4 (10 s), H2, H7 (30 s) y el resto.
