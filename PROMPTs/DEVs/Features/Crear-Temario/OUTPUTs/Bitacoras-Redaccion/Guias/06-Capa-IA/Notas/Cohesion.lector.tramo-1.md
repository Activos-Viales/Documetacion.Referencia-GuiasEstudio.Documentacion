# Cohesión · lector · guía 6, tramo 1 de 5 (00-Como-Leer, U-N12.1, U-N12.2) · 2026-12-10

`wc -m`: 20.297 + 102.276 + 107.709. Sin editar.

| # | Tipo | Archivo:L | Cita o medida | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | PAR | U-N12.2:L71-L1133, L148 | Las 98 filas de tablas de `Mapa-Conversacional-Asistente-Vial.md` (15.121 c) están copiadas igual; `verificar.sh` «va entero» (5.383 c, `diff` vacío con RG) | Dejar las filas que cada sección comenta y remitir el resto y el script por ruta a `RG/` (carta 026 §3, l. 3) |
| 2 | PAR/REP | U-N12.1:L189-L1470 | 29 listados idénticos a `RG/…/EJ-N12.20` (31.047 c): `.slnx` y 5 `.csproj` (L603-L705, L1216, L1380), `appsettings.json` (L1198), `TramosEnMemoria` (L838); el dominio `Bacheo`, `Tramo`, `EstadoDeBacheo` y `DomainException` (L275-L356) es tema de la guía 1 (U-N1.4) | Remitir por ruta lo que no se escribe a mano; resumir el dominio y remitir |
| 3 | PEND | U-N12.1 | Más de 30.000: T-N12.1.1 32.839 y T-N12.1.2 32.803; T-N12.1.3 29.645. `TR` §3: 19.500 frente a 102.276; U-N12.2, 25.500 frente a 107.709 | Vigente; lo alivian las filas 1 y 2 |
| 4 | PEND | U-N12.1:L1300 | `<!-- etapa 6: pendiente de corrida (revisión 1154, H3; 1328: BLOQUEO, turno 1480)` | Vigente: a `COH/Corridas-Pendientes.md` (decisión 1). H1 (`RG/Ejemplos/06-Capa-IA/EJ-N12.2-SALIDA.md` existe), H2 y H12: hechos (`grep 'etapa 6: pendiente'` da sólo L1300) |
| 5 | PEND | U-N12.1:L61 | Decisión 1 de la 1154 (E1 en cabeceras): `TR` §3 trae «E1, E2» | Ya no aplica: queda |
| 6 | VOC | U-N12.1:L8; 00-Como-Leer:L135; U-N12.2:L10 | «E1, la consulta de un tramo» / «E1 (la consulta… ahora por el asistente)» / «E1, el alta y la consulta»; marco L74: «Alta de un tramo con superficie y consulta de sólo lectura» | El nombre del marco y «la guía 6 usa su parte de consulta» |
| 7 | VOC/PAR | U-N12.2:L23 | «Los estados de los ejemplos… AC… Er» repite la tabla de 00-Como-Leer:L117-L125, con otro nombre (marcas) y otra definición de Er | Borrar y remitir a `#g6-como-leer-3` |
| 8 | NE/VOC | 00-Como-Leer:L99; U-N12.1:L77; U-N12.2:L21 | «CDF… en T-N12.2.1», pero U-N12.1 ya lo define («en adelante, `CDF`») y U-N12.2 lo vuelve a definir; `CDF` con formato de código en .1, CDF en texto en .2 | L99: «en T-N12.1.1»; una sola forma |
| 9 | REP | U-N12.2:L705 | «La **herramienta** es la función que «el modelo pide, la aplicación ejecuta» (marco, §9)» | Su dueña es la guía 4, T-N11.1.1 (`PLAN` §4.2): remitir allí |
| 10 | NE | U-N12.1:L111 | «Las diez tareas salen del inventario… sin la de frecuencia más baja»: el inventario tiene 14 (U-N12.2:L120-L133) y salen 4 | Nombrar T-10 y T-12 a T-14 |
| 11 | NE | U-N12.2:L67, L142, L1040-L1046; U-N12.1:L1037, L1091 | «intención» y «falso amigo» antes de definirse (L344 y T-N12.2.3); «juez», «Peores a ciegas»; «PR»; `num_ctx`, nunca explicado | Una línea o una remisión en el primer uso |
| 12 | VOC | U-N12.2:L69; U-N12.1:L89 | «**PO**, quien decide sobre el producto» (papel del CDF), «persona responsable del producto»; marco L129: Product Owner de Scrum | Una línea que los ate (ya lo hace L267 con los tutores) |
| 13 | REM | 00-Como-Leer:L23 | `![…](Lamina-Capa-IA.png)`: en `LAM/LG-06-Capa-IA/` el archivo es `LG-06.png` (2.1) | El armador fija la ruta (V4) |
| 14 | PAR | U-N12.1:L540-L546 y T-N12.3.1; U-N12.1:L785, U-N12.5:L694, U-N12.6:L335 | `IChatClient`, explicado en dos secciones; tres `ClienteGuionado` enteros | Para quien une: una sección dueña |

**REM.** 136 ids de `](#…)` (70 + 40 + 26), buscados con `grep -rln 'id="<id>"' Guias/ 01-Marco-De-Referencia/`: no falta ninguno. Los duplicados están sólo en `Notas/`.
**V1.** Fuera de comentarios, `grep -niE "quien pidió|del PO|SDD estándar|estándar de la industria|presidencia"` da 0; «firma PO» (U-N12.2:L86) es el papel del CDF.

**Los tres más graves:** 1 (U-N12.2 copia entero un archivo de `RG/`), 2 (U-N12.1 copia 29 archivos y el dominio de la guía 1) y 6 (E1 con tres nombres distintos al del marco).
