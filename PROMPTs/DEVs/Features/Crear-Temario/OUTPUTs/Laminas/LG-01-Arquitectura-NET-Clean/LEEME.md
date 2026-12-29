# LG-01 · Guía 1 · Arquitectura .NET Clean — la pizarra (2.2.4)

## Índice

1. [Qué es](#qué-es)
2. [El molde](#el-molde)
3. [Zonas](#zonas)
4. [Cobertura](#cobertura)
5. [Cómo se genera](#cómo-se-genera)
6. [Verificación](#verificación)
7. [Decisiones](#decisiones)
8. [Control de cambios](#control-de-cambios)

## Qué es

Es una sola hoja que reúne **todos los capítulos y todos los temas** de la guía 1, con el lenguaje del mapa-simple. Quien la recorre de arriba abajo ve el arco de la guía, del alta de un tramo escrita en el esquema clásico a la aplicación .NET 10 en capas Clean, con su base, su API y su panel. Ve también cada paso con su pregunta, el artefacto que deja, un ejemplo del caso vial y lo que no es cada concepto.

La versión 1.1, un resumen del recorrido en nueve preguntas, pasó entera a `version-1.1/`: la definición, el generador, el verificador, el SVG, los PNG, los recortes, la revisión y la aplicación. La 2.0 la rehace como pizarra, según el pedido de quien pidió del 2026-12-08 a las 20:41 (carta `EXP2/evidencia/018-carta-laminas-como-pizarra.md`). Quien pidió aprobó las pizarras el 2026-12-09 a las 10:55. La 2.1 corrige el stack para que diga lo que hace el código: el Panel depende de `Contracts`, no de `Application` (K-I.1; errata 2.1.3, fila de LG-01; carta `EXP2/evidencia/035`, §2). La definición, el SVG, los generadores y el LEEME de la 2.0 están en `version-2.0/`.

- **Archivos:**
  - `LG-01.def.json`: la definición, fuente única;
  - `LG-01.svg`: generado;
  - `LG-01.png`: impresión, 3.600 × 36.726 px. **Límite conocido:** pasa el alto máximo de `magick` (32.000 px), que no la abre («Image height exceeds user limit»); no se recorta con la regla 5. Es el mismo SVG que la de pantalla, y los detalles se miran en ésta;
  - `LG-01-pantalla.png`: pantalla, 2.400 × 24.484 px;
  - `Generadores/lg01.py` y `Generadores/verificar_lg01.py`;
  - `recortes/`: los detalles que se miraron al componer (`cmp-*`), al revisar (`rev-*`) y al aplicar (`apl-*`);
  - `Revision.md` y `Aplicacion.md`: la revisión de la 2.0 y su aplicación.
- **Fuentes del contenido:**
  - el trazado, `BR/Guias/01-Arquitectura-NET-Clean/Trazado.md`: §2 (capítulos, temas y preguntas), §3 (ejemplos, estado y marca), §4 (remisiones) y §6 (pregunta de apertura y textos 12 a 20 del stack);
  - `ART` §4 (el ciclo U-N2.5 ↔ U-N3.6) y §5.1 (cada «qué es · qué no es», cada criterio de malo y bueno, y las ramas);
  - el molde, `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`.

## El molde

Lo que la carta 018 §1 pide y dónde está en la pizarra:

| # | Rasgo del mapa-simple | En la LG-01 |
| --- | --- | --- |
| 1 | La frase del arco, arriba | Bajo el título: «cómo se pasa del alta de un tramo escrita en el esquema que ya conocés… sabiendo en qué capa va cada pieza y por qué», y la pregunta de apertura del trazado §6 |
| 2 | Descenso vertical por pasos | 41 pasos, uno por capítulo, en el orden de §2. A la izquierda, «Paso n: \<nombre\>» con su pregunta y, en los nueve pasos del hilo, el recuadro «Hilo de la guía · n · pregunta → artefacto» (trazado §6). Al centro, la caja gris monoespaciada del artefacto, con flecha al paso siguiente (la espina). A la derecha, el ejemplo entre comillas, con ILUSTRATIVO o con su fuente |
| 3 | Todos los temas en su paso | Los 123, cada uno con el id en chico (mono, gris), el título en negrita y una línea de qué es o qué no es, sacada de `ART` §5.1 |
| 4 | Ramas | En 9 pasos: las cuatro problemáticas (2); los ciclos de vida (6); las preguntas que ubican cada pieza (10); TPH, TPT y TPC (18); los tres lugares para la atomicidad (24); controladores y Minimal APIs (25); el contrato en B y en C (26); cookie y Bearer (29); las tres maneras de medir (40) |
| 5 | Notas al costado con «qué no es» | 18 recuadros, como el del hito: el esquema clásico, el host, el `DbContext`, la baja lógica, ocultar un botón y otros. Dos más cierran las partes: el anexo de mapeos («No enseña») y H-1 («No cuenta como unidad») |
| 6 | Malo frente a bueno | 15 pasos, todos con un criterio de `ART`, por ejemplo: «Malo: devolver la entidad · Bueno: un Response propio» |
| 7 | Lo que contiene un artefacto | La lista dentro de cada caja: el árbol de proyectos, los cinco estados, la matriz nivel × operación, las cuatro zonas de la página |
| 8 | Ciclos que se realimentan | Una vuelta «se realimenta» y dos «vuelve» (ver Decisiones, D5) |
| 9 | Remisiones | 23 etiquetas chicas «→ guía n, id», del trazado §4 |

**Estilo:**
- fondo blanco, texto negro y cajas `#EEEEEE`;
- líneas finas y sin color;
- DejaVu Sans y DejaVu Sans Mono, con el artefacto siempre en monoespaciado;
- cuerpo de 22 px o más en la pantalla: los temas a 22 y 24, los pasos a 29, las bandas a 36.

## Zonas

El lienzo mide 2.400 px de ancho, con el alto que haga falta (24.484 px). Las columnas, en px:

| Zona | x | Qué muestra |
| --- | --- | --- |
| Cabecera | 40–1280 y 1360–2360 | Suprarrótulo, título, arco, pregunta de apertura y cuentas; a la derecha, «Cómo leer esta pizarra» |
| Estratos | 40–2360 | El stack en estratos (P3). Arriba, Panel, WebAPI e Infrastructure lado a lado. Debajo, Contracts (bajo el Panel) y Application (de la WebAPI a la derecha); abajo, Domain. Las flechas son las referencias del código (2.1): Panel → Contracts; WebAPI → Contracts, → Application y → Infrastructure («arranque»); Infrastructure → Application; Application → Domain. Cada capa con su nombre en negrita, su rótulo debajo (los textos 12 a 16 del trazado §6, sin el «·» que quedaba colgado) y sus pasos y su número del hilo, sacados del campo «Capa» de cada paso. Las banquinas de Entorno y Mapas a los costados; los textos 17 a 20, tal cual |
| Bandas | 40–2360 | Tres bandas, una por parte de la guía: Parte 1 (N1, pasos 1 a 13), Parte 2 (N2, pasos 14 a 24, con sus tres secciones) y Parte 3 (N3 y N4, pasos 25 a 41). Cada una con su regla gruesa, su título y sus cuentas |
| Izquierda | 40–880 | En cada paso: id de unidad y capítulo, «Paso n: nombre», pregunta, capa y los temas |
| Centro | 920–1480 | El artefacto, en caja gris monoespaciada: el EJ, su estado y su contenido. La espina pasa en x = 1200. Bajo la caja de origen de una vuelta, su rótulo |
| Carriles | 900, 1510, 1540 | Las tres vueltas. V2 va por la izquierda (x = 900) porque se cruza a medias con V3 |
| Derecha | 1590–2360 | El ejemplo con su barra gris; luego ramas, notas, malo y bueno, y remisiones |
| Pie | 40–2360 | Leyenda, siglas y rótulo |

## Cobertura

El verificador lee la §2 del trazado y compara capítulo por capítulo, en orden: el número, la unidad y la lista de temas de cada paso. En la 2.2.2 encontró **41 capítulos, 37 unidades y 127 temas**; desde la 2.2.3 suma los temas que el temario tiene y el trazado no (T-N4.1.3, del temario 2.4): **128 temas**: N1, 38; N2, 34; N3, 22; N4, 33. Esto coincide con la cobertura que declara el trazado en §3. Desde la 2.2.4, con el temario 2.5, suma T-N1.7.4 en el paso 12 (U-N1.7): **129 temas**, N1 con 39. No falta ninguno y no sobra ninguno.

Las tres unidades partidas (U-N1.9, U-N1.10 y U-N2.7) y U-N2.1 en dos bloques aparecen dos veces, como en §2, con «apertura», «núcleo», «continuación» o «cierre». Las dos unidades sin temas (U-N1.8 y U-N3.7) llevan su tabla de reconocimiento como artefacto.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg01.py                     # LG-01.def.json -> LG-01.svg
LG01_PRIVADOS="<términos>" python3 Generadores/verificar_lg01.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-01.svg --export-type=png --export-filename=LG-01-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-01.svg --export-type=png --export-filename=LG-01.png --export-width=3600
```

- **Las correcciones** van en `LG-01.def.json`. Cada paso define:
  - `u`, `nombre`, `preg`, `capa`;
  - `art`, con título, estado y líneas;
  - `ejemplo`, con `ilus` o `fuente`;
  - `temas`, como `[id, título, línea]`;
  - si los tiene, `ramas`, `notas`, `mb` y `rem`.
  
  Las vueltas van en `vueltas`, con su paso de origen, su destino y el carril en x. El hilo va en `hilo`, en el paso de su artefacto, y los pasos de cada capa, en `estratos`, campo `pasos`.
- **`LG01_PRIVADOS`:** los términos van separados por comas. Son lo privado de la carta 018 §2 (los productos y el repositorio de conocimientos que nombra) y los nombres de host del entorno de quien corre el verificador. No se escriben en ningún archivo del repo, porque el repo puede publicarse. Con la variable vacía, el control 11 da rojo.
- **El compositor** usa sólo la biblioteca estándar. Parte los renglones con la tabla de anchos de DejaVu de LC-00 (`lc00.py`), con su margen del 3 %. Respeta la sangría de las líneas monoespaciadas.
- **Los renders,** con `timeout 60 taskset -c 23`: pantalla, 10,8 s; impresión, 15,3 s (en la 2.0 aplicada: 4,4 s y 8,1 s). No hubo BLOQUEO.

## Verificación

`verificar_lg01.py` usa la misma maquetación que dibuja y hace trece controles:
1. cobertura contra la §2 del trazado;
2. molde: «Paso n:», pregunta, caja gris, artefacto y ejemplo marcado, y al menos una vuelta «se realimenta»;
3. texto dentro de su ancho y de su caja;
4. renglones que no se pisan;
5. espina y vueltas que tocan sus cajas;
6. ninguna línea sobre un renglón;
7. nada bajo 22 px;
8. contraste WCAG de 4,5:1 o más, con la fórmula de LC-00;
9. sólo DejaVu Sans y Mono, con el artefacto en mono;
10. el rótulo exacto;
11. nada privado: IP, rutas, URL, «de la casa», siglas `KB-` y los términos de `LG01_PRIVADOS`, que no se escriben en el archivo. Si la variable está vacía, da rojo;
12. desde la 2.1, **el stack contra el código:** las flechas que se dibujan son, una por una, las `<ProjectReference>` entre las seis capas de EJ-N1.11 y de EJ-N3.16, el primer y el último paso de la cadena. Si sobra o falta una, o si los dos pasos no coinciden, da rojo.
13. **sin el trazado:** ni los valores de la definición ni el SVG citan el trazado, que el lector no tiene; citan la guía o el complemento publicado. Si alguno lo cita, da rojo.

**Resultado de la 2.0 aplicada: verde** en los once controles, con nueve términos en la variable. Son 41 pasos, 1.495 renglones, 131 cajas y 242 trazos.

**Prueba aislada del verificador,** con nueve definiciones malas. Las nueve dieron rojo y salida 1:
- falta un tema;
- dos pasos en otro orden;
- un renglón de artefacto demasiado largo;
- un ejemplo sin marca;
- un término privado;
- el cuerpo a 18 px;
- un gris a 2,3:1;
- una vuelta por un carril que cruza texto;
- otro rótulo.

En la aplicación se sumaron dos casos más, los dos en rojo con salida 1: la variable vacía y un ejemplo que nombra un término privado.

**Resultado de la 2.1: verde** en los doce controles, con diez términos en la variable. Son 1.499 renglones, 132 cajas y 244 trazos; el código da seis referencias, y las seis están dibujadas. **Prueba aislada del control 12** (copias de la definición, fuera de la carpeta), las cuatro en rojo con salida 1: el Panel de vuelta a Application, que es la 2.0 (dos fallas); sin la flecha de arranque; el Panel a Contracts y a Application; y sin la caja Contracts (cuatro fallas).

**Resultado de la 2.2.2 (17/12/2026): verde** en los trece controles, salida 0, con 26 términos en la variable. Son 41 pasos, 37 unidades, 127 temas, 1.524 renglones, 132 cajas y 244 trazos; el código da seis referencias, y las seis están dibujadas.

El ejemplo sin marca primero hacía caer el compositor. Se corrigió para que dibuje «SIN MARCA» y el verificador dé rojo.

## Decisiones

| # | Qué | Motivo |
| --- | --- | --- |
| D1 | Tres bandas, una por **parte** de la guía, en lugar de cuatro, una por capa | La carta permite cuatro bandas (N1 a N4), pero manda el orden de §2. La parte 3 intercala N3 y N4 (U-N3.1, U-N3.2, U-N4.1, U-N4.9, U-N3.3…), y partirla en dos bandas rompería el orden de lectura. Cada paso dice su unidad y su capa |
| D2 | El stack en estratos (P3) arriba de todo, no en cada paso | Es el dibujo que comparten las láminas 1 y 2. Cada paso lo nombra en «Capa: …». Las flechas van todas hacia el núcleo, y Application no queda encima de Infrastructure |
| D3 | El artefacto se dibuja igual en los 41 pasos (P5): caja gris, título mono en negrita con el EJ y un nombre corto en castellano, estado en gris y contenido mono | Es la caja central del mapa-simple, que nombra el artefacto. El nombre corto sale de la carpeta o del contenido del trazado §3 (por ejemplo, «EJ-N2.11 fecha, autor y baja»). Los nombres de carpeta de `01-Clean/` no se dibujan tal cual: están en el trazado §3 |
| D4 | Los ejemplos de la derecha sin fuente van ILUSTRATIVO. Los que salen del temario dicen su fuente: la pregunta de la guía de N1, la consulta literal del pedido, el caso del ADR, la cuenta App, «cuelgan del tramo», los niveles del Plan, la pregunta de T-N2.9.2 y la de T-N4.3.4, y el toque de T-N4.8.3 | Regla 1 de la carta 002 |
| D5 | Vueltas: V1, **se realimenta**, de la migración (paso 19) al modelo (paso 14): cada cambio del modelo pide una migración nueva. V2, **vuelve**, del paso 32 al 22: es el corte del ciclo U-N2.5 ↔ U-N3.6 (con la identidad de N3 se completa la prueba de autor por vía de U-N2.5). V3, **vuelve**: EJ-N1.20, el `Program.cs` del alta, se escribe al cerrar U-N3.1 y cierra U-N1.10 (paso 7) | `ART:L471` dice que el ciclo U-N2.5 ↔ U-N3.6 «Se corta en tres pasos», y `ART:L717` lo trata como «corte del ciclo, §4.3»: no se realimenta (revisión, H2). V1 es el lazo real de modelo y migración (U-N2.3, T-N2.3.1, `ART:L733`): la revisión lo aceptó y queda como el único «se realimenta». V3 es una vuelta de orden, no un ciclo |
| D6 | Las ramas de los ciclos de vida (paso 6) dicen «uno para toda la aplicación», «uno por pedido; el DbContext va acá» y «uno nuevo cada vez que se pide» | Es la explicación corta del tema T-N1.3.3. La revisión la contrastó con <https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-lifetimes> (consultada el 2026-12-08): «a *scoped* lifetime indicates that services are created once per client request (connection)», «AddDbContext […] registers `DbContext` types with a scoped lifetime by default» y «A service with a *transient* lifetime is created each time it's requested». La URL de `MS-DIN` hoy lleva a `/overview`, que ya no trae los ciclos de vida |
| D7 | Los ids de los temas van a 22 px, en mono gris, junto a un título de 24 px en negrita | La carta pide el id «en chico» y el cuerpo a 22 px o más. Lo chico se logra con el gris y el mono, no bajando de 22 |
| D8 | «Cómo leer esta pizarra» y la leyenda | El novato no conoce el molde. No agregan temas ni cifras |
| D9 | Siglas, que se expanden en el pie: ADR, API, DAL, DTO, EJ, JWT, ORM, SRC, B, C, PPS, ABM, BEM, CLI, LTS, MVVM y SDD | PPS se expande con `ART:L130`; las demás, con su uso en `ART` §5.1. «AC» no se usa en la pizarra: se escribe «A CONSTRUIR» |
| D10 | Nada privado: los conocimientos privados que el temario cita (`KB-…`) no aparecen. Lo que el ejemplo existente no tiene (`SurfaceState` sin «sin permiso») se nombra por su ejemplo, no por su origen | Carta 018 §2 |
| D11 | El hilo de nueve preguntas del trazado §6 vuelve como recuadros «Hilo de la guía · n · pregunta → artefacto» en el paso de su artefacto (pasos 2, 5, 4, 8, 9, 12, 19, 26 y 34), y en cada capa del stack, con su número | Revisión, H3: en 41 pasos el novato perdía el hilo. El texto es el de la tabla del §6; el paréntesis del artefacto se acorta a sus ids. El 1 cae en el paso 5 y el 2 en el 4, porque la tabla del §6 no sigue el orden de §2 en esos dos: se respeta el número del trazado |
| D12 | La leyenda suma «vuelve», «recuadro», «ramas» y «Hilo n» | Revisión, H9 |
| D13 | El stack dibuja las seis referencias del código (2.1): Contracts entra como caja, debajo del Panel; la WebAPI llega a Contracts en codo y a Infrastructure por debajo de las cajas, con el rótulo «arranque». El título pasa a «ninguna dependencia sale del núcleo», porque Panel → Contracts no apunta al núcleo | K-I.1; errata 2.1.3, fila de LG-01. El código: `EJ-N1.11-Esqueleto` y `EJ-N3.16-DTO-Y-Mapeo`, `src/*/*.csproj`. El capítulo: la tabla de U-N1.6 («`Tramos.Panel` (cliente remoto) · `Contracts`») y el diagrama de U-N1.2, que dibuja `WebAPI -->|arranque| Infrastructure`. El trazado §6 (L369) todavía dice «Panel → Application»: es la errata; su «Ninguna flecha sale del núcleo hacia afuera» sigue valiendo |

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición: el concepto del trazado §6, en A3, con nueve preguntas y el corte (en `version-1.1/`) |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Revisión aplicada (en `version-1.1/`) |
| 2.0-borrador | 2026-12-08 | compositor (carta 018, §3) | La lámina se rehace como pizarra con el molde del mapa-simple: 41 pasos, 37 unidades y 123 temas, el stack en estratos (P3), el artefacto igual en todos (P5), ramas, notas, malo y bueno, vueltas y remisiones. Generador y verificador nuevos, con control de cobertura contra la §2 del trazado. Verificador verde en sus once controles, probado con nueve casos malos |
| 2.0 | 2026-12-08 | aplicador (carta 018, §3) | Revisión de la 2.0 aplicada: los diez hallazgos (`Aplicacion.md`). Nombre corto en 18 cajas; V2 pasa a «vuelve»; el hilo de §6 y los pasos de cada capa; el control 11 da rojo con la variable vacía; el límite de alto de la impresión declarado; capas sin «·» colgado; la remisión a T-N8.2.1; jerga y siglas; leyenda; la cita de `ART:L885` sin la frase que no está. Verificador verde |
| 2.1 | 2026-12-09 | constructor (carta 035, §2; fase 1325) | El stack como el código: Contracts nuevo; Panel → Contracts en lugar de Panel → Application; WebAPI → Contracts y WebAPI → Infrastructure («arranque»); título «ninguna dependencia sale del núcleo»; rótulo 2.1. En el generador, la segunda fila con Contracts y el campo `hacia` de cada capa; en el verificador, el control 12. Verde en los doce. El alto no cambia (24.484 px). Renders: pantalla e impresión, 12,6 s juntos. Recorte `recortes/a13-estratos-contracts.png` |
| 2.2 | 2026-12-12 | compositor de las marcas (D45) | Las 30 cajas de artefacto cuyo ejemplo ya tiene su `SALIDA.md` en `Ejemplos/` pasan de «A CONSTRUIR» a «existente» (o «existentes», si la caja nombra más de uno), la forma de las cajas vecinas y de la leyenda; lo que seguía a la marca se conserva («existente · 3 versiones»). Pasos 2, 4 a 9, 12, 14, 15, 17 a 26, 28 a 32, 34 a 36, 39 y 40. Quedan seis marcas, sin ejemplo construido: el material de C# (paso 1 y T-N1.0.2), EJ-N1.18 (paso 10), EJ-N4.17 (paso 41), el cierre desde cero (I5) y la leyenda. Rótulo 2.2. En el verificador, el rótulo nuevo. Verde en los trece controles y en el de las marcas; el alto no cambia (24.583 px) |
| 2.2.1 | 2026-12-12 | arreglos antes de publicar (D52) | Seis cajas que decían «existente» de ejemplos sin carpeta en `Ejemplos/`: los que existen en un laboratorio público lo nombran (EJ-N1.6, EJ-N2.2, EJ-N2.3 y EJ-N2.6 en Lab-Documentos; EJ-N1.8, EJ-N3.5 y EJ-N3.8 en Lab-E2E.WebBlazor); EJ-N3.4 queda dentro de EJ-N3.6, que muestra el esquema Bearer y Scalar; EJ-N3.7 y EJ-N3.13, que la guía publicada no trae, vuelven a «A CONSTRUIR». Pasos 11, 16, 17, 26, 29 y 31. Rótulo 2.2.1, también en el verificador; el alto no cambia (24.583 px) |
| 2.2.2 | 2026-12-16 | ampliación de EF Core en la guía 1 | La guía 1 suma tres temas y la lámina sigue a la §2 del trazado: el paso 18 suma T-N2.7.6 (SQL propio desde EF Core: consultas, funciones y procedimientos); el 20, T-N2.8.4 (tres estrategias para el esquema) y T-N2.8.5 (la línea base), y su pregunta, la del trazado, «¿y quién manda en el esquema?». La caja de artefacto del paso 20 nombra EJ-N2.19 (existente) con dos renglones de la línea base. La cabecera dice 127 temas (decía 123, sin T-N2.9.4). Rótulo 2.2.2; en el verificador, el rótulo nuevo y 127 temas. Verde en los trece controles; con la variable vacía, rojo. Alto: 24.970 px (antes 24.583) |
| 2.2.3 | 2026-12-21 | temario 2.4 (T-N4.1.3) | El paso 27 (U-N4.1) suma T-N4.1.3 «Interactive Server frente a WebAssembly», complementario, con la forma de los otros dos: «Complementario: dónde corre y cómo llega a los datos · no es EF Core en el navegador». El tema está en el temario 2.4 y no en la §2 del trazado: el verificador suma a cada unidad los temas que el temario tiene y el trazado no (`sumar_temario`, segundo argumento opcional: la ruta del temario) y espera 37 unidades y 128 temas. Cabecera: 128 temas. Rótulo 2.2.3. Rojo visto contra el temario 2.3 (127 temas; el paso 27 tiene uno de más) y contra la definición 2.2.2 (falta T-N4.1.3; rótulo viejo); verde con el 2.4 en los trece controles; con la variable vacía, rojo. Alto: 25.069 px (antes 24.970). La caja de artefacto del paso 27 no cambia: EJ-N4.22 lo nombra la guía |
| 2.2.4 | 2026-12-21 | láminas del temario 2.5 | El paso 12 (U-N1.7) suma T-N1.7.4 «Leer un ADR heredado y aceptarlo o reemplazarlo», complementario, con la forma de los otros: «Complementario: se sigue, o se reemplaza con un ADR nuevo · no es editar el ADR aceptado.» La caja del paso ya nombra `Plantilla-ADR.md`. La cabecera y la banda N1 dicen 129 y 39 temas; el verificador espera 37 unidades y 129 temas (`sumar_temario` toma el tema del temario) y el rótulo 2.2.4. Verde en los trece; rojo con el temario 2.4 (2 fallas), con la definición 2.2.3 (3) y con la lista vacía. El alto no cambia (25.168 px): el tema entra en el lugar libre de la columna izquierda del paso. Render 4,0 y 7,8 s. Recorte `recortes/a224-paso12-adr-heredado.png` |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. La rama «Controladores» dice «por decisión del proyecto».

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). El paso 24 suma T-N2.9.4 «Niveles de aislamiento» (errata 2.1.3, `Cohesion/Cierre.errata.md` §3); el verificador espera 124 temas. SVG y PNG regenerados.
