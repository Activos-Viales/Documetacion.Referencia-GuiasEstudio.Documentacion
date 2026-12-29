Lector, guía 7, tramo 2 de 2 (U-N13.5, U-N13.6, U-N13.7) · fase 1163 · 2026-12-10 · sin editar
Antes: `TR` §1, §2 y §8; `PLAN` §4.2; `Aplicacion-Cruces.md`; `Pendientes-Presidencia-G7.md`.

| # | Tipo | archivo:L | Cita o dato | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | PEND/PAR | U-N13.6:L355-L918 | T-N13.6.3 tiene 39.996 caracteres (pendiente: 39.796). Trae enteros `EnviosDbContext`, `RegistroDeEnvios`, `Program`, `Contratos` (L631-L672, 1.967) y `ReceptorDePrueba` (L676-L740, 2.578), iguales a `RG/Ejemplos/07-Movil/EJ-N13.14-Envio-A-La-API/` | VIGENTE. `Contratos` y `ReceptorDePrueba` se cambian por un resumen de dos líneas y la ruta (unos 4.500 menos). El 401 se explica tres veces (L752, L754, L1223): queda una sola |
| 2 | REM | U-N13.6:L6, L289, L365, L754, L891; U-N13.7:L553 | `](#u-n13-8)`; `grep -rn 'id="u-n13-8"' --include='U-*.md' BR/Guias/` da 0 (es la parte 2, de la 1180) | Sin enlace y con «A CONSTRUIR» hasta la pasada propia (decisión 4) |
| 3 | NE | Línea «Ejemplos:» de cada sección (U-N13.5:L28, U-N13.6:L357, U-N13.7:L28…) | «(E\*: …)», «(AC: construido y corrido…)», «(E)»: en el tramo no se explican | La línea común de la apertura sobre E, E\*, Er, AC y Ext (decisión del crítico para todas las guías) |
| 4 | REP | U-N13.6:L373 | Define «idempotente» con RFC 9110 §9.2.2, igual que la guía 1 (U-N3.1:L53, T-N3.1.1) | Una línea y remitir a T-N3.1.1. La clave de idempotencia sigue acá |
| 5 | NE | U-N13.6:L535-L538, L773 | `JwtBearer`, el claim «sub» y `dotnet user-jwts` aparecen en T-N13.6.3; JWT se define recién en L1217 y user-jwts en L1194 | Una remisión adelante (T-N13.6.5) o a T-N3.3.2 en el punto 4 |
| 6 | NE | U-N13.6:L85, L92, L246, L415; U-N13.5:L640 | Marcas del framework en los comentarios: «P5», «D-04», «Folio 038, P4», «P2». U-N13.7:L424 y L541 sí aclaran P8, fw-ok y P2 | Una línea: son referencias internas del framework y no hace falta seguirlas. «Folio» se parece a la jerga de la bitácora: conviene que V1 no lo tome |
| 7 | VOC | U-N13.5:L94; U-N13.6:L6 | «el receptor que sirve el canal» y «un receptor que no duplica»: dos papeles, sin definir la primera vez que aparecen | Definirlo en U-N13.5:L94: el servidor de ensayo del framework, que sirve el canal y recibe los envíos; EJ-N13.14 es otro receptor |
| 8 | VOC | U-N13.6:L46, L57, L116, L148, L150, L993, L1087, L1245 | «el contenedor» a secas, en un capítulo que también usa el contenedor Docker (L17, L761) | Escribir siempre «contenedor nativo» (lo pide `TR` §2, U-N13.2) |
| 9 | VOC | U-N13.6:L48; U-N13.7:L139 | «cascarón» se define otra vez; ya estaba en U-N13.2:L6 y U-N13.4:L41 | Que vaya al glosario y se defina una sola vez (U-N13.2) |
| 10 | NE | U-N13.5:L711, L730 | «firmar para prod», «de dev a beta y a prod»: los canales no se definen | Una línea en T-N13.5.3, parte 7, con su fuente (`MFG`) |
| 11 | PEND | Pendientes «Para la 1163» | Sumar `UICascaron.Documentacion` a V2 | HECHO: despacho-1163:L83 |

Control: con `grep` de los términos de V1 y de V2 en el texto, sin contar los comentarios, se encontraron 0 coincidencias en los tres capítulos. El rodeo de la 0.1.3 está como lo decidió la presidencia (U-N13.5:L635). Ninguna sección pasa los 30.000 caracteres, salvo T-N13.6.3; la que sigue es T-N13.7.2, con 22.438. No hay contradicciones entre los tres capítulos sobre `current`/`previous`, «Listo» y las dos cargas (U-N13.5:L595 y U-N13.7:L541).

**Los tres más graves**
1. T-N13.6.3 pasa los 30.000 caracteres porque copia archivos enteros que ya están en `RG/` (fila 1).
2. Hay seis remisiones a U-N13.8, que todavía no existe: el armador las dejaría rotas (fila 2).
3. E, E\* y AC no se explican, y el pasante no los conoce (fila 3).
