# Crítica de los guiones de la cadena G1-EF (1826, 1827, 1828, 1830 y 1829)

Crítico independiente (Fable), mié 16/12/2026 06:25 (el agente había escrito 06:50; corregido por la presidencia con date). Sólo lectura. **Rutas:** las 38 que los guiones dan por existentes existen (`test -e`); faltan sólo las que crea la cadena (`G1-EF/`, `G1-MAP/Poster/`, los respaldos). Las notas entre guiones coinciden en nombre. **Sin verificar:** los guiones de la ronda 1711–1716 (no están en el scratchpad) y que las imágenes estén en el host (no corrí docker).

## P0 (condicional: depende de la ronda)

**H1 · La 1716 puede publicar la ampliación antes de su revisión.** La 1716 publica por PR el jue 04:45 y la 1829 revisa a las 06:15. `BR1/` y `ART` no están en git: todo `armar.py` o `temario.py` de la ronda arma la guía 1 y el temario con los temas nuevos, en la rama que sea; y si la ronda usa construccion/2.2, el PR lleva los commits de la 1827 y la 1828. D65: los P1 de la revisión frenan la publicación. *Corrección:* antes del mié 19:00 la presidencia fija una de dos: la 1829 corre antes de la 1716, o la ronda va en rama propia desde `5ae745b` (HEAD de hoy) y su verificador comprueba que `git diff --stat` no toca `Guias/01-*`, `00-Temario/` ni `Ejemplos/01-Clean/`.

## P1

**H2 · 1830:L32 se contradice con L33 y con la 1825.** «Si su LEEME no dice 1.0, es BLOQUEO»; pero la aplicación de la 1825 (1825:L99) sube la versión si el cambio lo pide, como en la LG-06E (D64), y el paso 2 lo prevé. *Cambio:* «Si `${L}/` o `${P}/Aplicacion.md` no existen, es BLOQUEO (la 1825 no cerró). La versión vigente es la última fila del control de cambios: la guardás en `version-<vigente>/` y la tuya es la menor siguiente; donde este pedido dice 1.1 y 1.0, leé "la nueva" y "la vigente"».

**H3 · La 1829 y la 1830 leen el árbol de trabajo de RG sin mirar la rama** (1829:L24 y L39; 1830:L24), y la ronda puede dejarlo en otra: no verían la variante «D con EF» ni lo armado. *Cambio:* `args.rev` (el commit de la presidencia tras la 1828); el texto se lee con `git -C RG show <rev>:<ruta>`, la copia de los ejemplos sale de `git -C RG archive <rev> Ejemplos/01-Clean/<ej> Directory.Packages.props global.json .config | tar -x -C <copia>`, y la lista de archivos de `git diff --name-only 5ae745b <rev>` (no contra origin/main, que la 1716 mueve). Sin `args.rev` y con otra rama: BLOQUEO.

**H4 · EJ-N2.17 no tiene pruebas.** Sólo tiene `src/EJ-N2.17.Contraste/` (un programa; `ls`: sin `tests/`). 1827:L44 pide «las pruebas viejas en verde» y un rojo por cada «falla si…»; 1829:L39, «corrés las pruebas». *Cambio:* en 1826 §5, «EJ-N2.17 es un programa sin proyecto de pruebas: decidí si la variante nueva es un paso más del programa o un `tests/` nuevo»; en 1827 y 1829, «lo viejo sigue andando = el programa da la salida de SALIDA.md».

**H5 · SALIDA.md es pública y la orden real lleva lo privado.** 1827:L34 da la orden con `--label infra.dueno=workspace-dev-9d`, `infra.tarea=turno-N` y `correr-con-turno.sh`, y L44 pide copiar a SALIDA.md «los pasos con su orden» (D59). *Agregar a CONT:* «En SALIDA.md y README las órdenes van en la forma pública de EJ-N2.17/SALIDA.md L12-L20 (docker run sin etiquetas `infra.*`, sin el lanzador, con el nombre público `ej-n2-17-pg`), no como las corriste».

**H6 · Nadie comprueba que el turno esté activo ni que no quede nada encendido** (D61). La guarda deja pasar cualquier `turno-N` por la etiqueta y sólo avisa (`infra-guarda/docker` L24-L25). *Agregar a CONT (1827:L34) y 1829:L39:* «Antes de la base: `${IDB}/infra-db.sh -At -c "select estado from turno where id=N"` tiene que dar `activo`; si no, no la levantás». Y al integrador (1827:L70) y al final de la 1829: «`docker ps --filter name=ej-n2-` vacío; si no, `docker stop` de esos nombres y lo decís».

**H7 · 1828:L42 pide editar los `traces` del trazado, y en la guía 1 no se editan.** `Trazado.md` L422 es un marcador (`[U-N1.0 … U-N4.10, T-…, EJ-…]`) y `armar.py` L219-L238 los calcula de los encabezados `### T-N…` y de las líneas «Ejemplos:». Lo que sí falta y nadie hace: la lista de temas por capítulo del trazado §2 (L142, L154), que es la que lee el verificador de la LG-01 (LEEME L72: «41 capítulos, 37 unidades y 123 temas»), y **la LG-01 misma**: 1826 §6 la pide, 1827:L73 la deja a la cohesión y la 1828 no tiene agente que la cambie. *Cambio en L42:* «los traces no se tocan; sumás los temas a §2 del trazado y la línea de cobertura (L324); cada tema nuevo lleva su línea «Ejemplos:» y el EJ nuevo figura en ART (V6)». *Y* un agente «LG-01 al día» entre cohesión y armado (~60), o la decisión escrita de que la LG-01 no cambia y §2 tampoco.

**H8 · 1826:L44 da un escenario equivocado.** «El organismo que entrega una base existente, E7»: E7 es «Del problema a las tareas del equipo» (ART L175); E3 sí es QGIS (L171). *Cambio:* «(por ejemplo, QGIS que escribe en la base, E3; la base existente no tiene escenario hoy: decí a cuál se cuelga, sin crear uno)».

**H9 · El informe parcial de un redactor entra en la guía.** TOPE dice «al final de tu nota» (1827:L35) y la única salida del redactor es `${N}/<id>.md`, que el integrador inserta entero (L71). *Cambio en L54:* «tu informe parcial va en `${N}/<etiqueta>.parcial.md`, nunca en el archivo del tema».

**H10 · Fallas que la cadena no ve.** (a) 1827:L66: un redactor null o en BLOQUEO no entra en `bloqueo_de_cadena`; sin T-N2.7.6 la 1828 arma igual. *Cambio:* `if (!r1 || r1.estado !== 'HECHO') cadena.push('redactor-sql')`, lo mismo con r2, y sin ninguno de los dos no lanzar integrador ni anclaje. (b) L64 dice «no dio HECHO» pero sólo mira BLOQUEO: sumar PARCIAL. (c) Sin `args.turno` la 1827 gasta la fase entera en texto SIN CORRER: `if (!TURNO) return { bloqueo_de_cadena: ['sin turno'] }`. (d) La 1830 no comprueba que T-N2.7.6 exista (D59: sin tema no hay póster): en L32, «si `grep -c '^### T-N2.7.6' ${BR1}/U-N2.7.md` da 0, BLOQUEO».

**H11 · Archivos compartidos en la 1827.** Nada impide que los dos constructores editen a la vez `Directory.Packages.props`, `.config/dotnet-tools.json`, `Ejemplos/Ejemplos.sln` o `Ejemplos/README.md`. *Agregar a REPO (L33):* «No editás esos cuatro; si falta un paquete, lo declarás y es BLOQUEO de ese paso. `sql` escribe sólo en EJ-N2.17; `estrategias`, sólo en su ejemplo».

**H12 · Una unidad nueva se pierde.** 1826 §3 la permite, pero el integrador sólo toma archivos «T-N2» (1827:L71) y nadie escribe su apertura. *Cambio en 1826:L45:* «sin unidad nueva, salvo que sea imprescindible; entonces listás lo que arrastra (archivo, apertura, trazado §2, LG-01)».

## P2

- 1826:L80, «hoy: 440, 165, 90 y 125»: la 1830 está en 165 (D64).
- 1826: el diseñador no tiene `schema`; con EST se distingue un PARCIAL.
- 1827:L72: ART ya tiene una fila 2.2 (14/12): «otra fila 2.2, debajo, dentro de la tabla»; una sigla nueva va también a la tabla de siglas de ART §0.
- 1827:L86: «una revisión» no se ancla: los ejemplos aún no tienen commit. Los verificadores, con `--salida <tmp>` (D65: V7.json pisado); también 1829:L36.
- 1827: un turno para dos bases: pedirlo de 2 CPU, 2 GB y 4 h. El lanzador espera la cola: Bash con `timeout` 600000.
- 1828:L59: el catálogo sólo tiene EJ-N2.7, .11, .14 y .15: sin fila nueva (D65), anotado.
- 1828:L75: «o el ejemplo», pero la fase no corre contenedores: sólo README y SALIDA; el código, a la presidencia.
- 1828:L53: con la cohesión o el armado en BLOQUEO, no seguir.
- 1828 termina a las 19:00 y la ronda empieza a las 19:00: el commit va antes de la 1711.
- `args` sin definir: `typeof args !== 'undefined'`. Respaldos con `cp -n`.
- Instalar y citar la LG-01E no tiene fase (D62: «con la publicación»); el revisor de la 1830 es Opus y la mesa de D62 pide Fable.

## Tamaño

Todas las cartas llevan tope y parcial al 70 %. Sumas de topes: 1826 **240 contra 230** (subir a 240); 1827 430 de 440; 1828 165 sin corrector, **205 con él y ~265 con H7** (corto: 230 a 265); 1830 155 de 165; 1829 125 de 125, sin margen. El integrador (70) alcanza si inserta por script y no retipea los temas.
