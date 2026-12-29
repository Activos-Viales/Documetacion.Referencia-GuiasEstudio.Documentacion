# Refutación final del temario (WF3)

## Índice
1. [Cabecera](#1-cabecera)
2. [Método y medidas](#2-método-y-medidas)
3. [Hallazgos](#3-hallazgos)
4. [Lo que no se pudo refutar](#4-lo-que-no-se-pudo-refutar)

## 1. Cabecera

| Campo | Valor |
| --- | --- |
| Objeto | `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` v1.0, 840 líneas (`ART:Ln`) |
| Carta | `evidencia/017-carta-refutador-final.md` |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice (`grep -n '^#'`), L11 (versión), §2.1 renglón 2 (L144), §3.3; `Rule-Escalas-De-Juicio.md` §3.3 y §3.4 |
| Insumos | `001` entero; `002` §1–§5; `005` §4; `006` §4–§5; `COH` §3.2, §6, §7; N1, N3, N5, N6, N9 por fila; Plan (`PM`, `PC`, `PA`, `FPT`) por línea |
| Siglas | Las de `ART` §0. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` |

## 2. Método y medidas

- **Anclas (E2):** abrí 44 líneas o rangos citados por el artefacto (y 4 más de contraste); 40 sostienen lo afirmado y 4 no (H-INT.2 y H-INT.10).
- **Rutas (E1):** `ls` de las 33 rutas de ejemplos existentes de `ART` §6, con las siglas resueltas en el §0 de cada núcleo. 31 existen y 2 no (H-INT.4). `git cat-file -t 1f02f40` en `LE/` da `commit`, en `origin/main`.
- **Recuentos (E1):** 60 unidades (`grep -c '^| U-N'`: 9, 6, 7, 8, 8, 6, 7, 4 y 5) y 191 temas; recuento manual de §6, que da 41 E, 19 E\*, 3 Er, 1 Ext y 62 AC, en total 126.
- **Desvío declarado:** además de `ls`, `grep`, `sed` y `wc` usé `awk` y `cut` para contar, `find` para ubicar dos rutas rotas y `git cat-file`/`git branch` para el commit remoto. Sólo leen: no compilan, no ejecutan ejemplos ni usan docker.

```mermaid
flowchart LR
  T3[T3 · 32 h] --> T4[T4] --> T5[T5 · 36 h] --> T67[T6–T7 · 51 h]
  U17[U-N1.7 en T3] -. pide .-> U16[U-N1.6 en T5]
  U56[U-N5.6 en T4] -. pide .-> U51[U-N5.1 en T5]
  U35[U-N3.5 en T5] -. pide .-> U33[U-N3.3 en T6–T7]
  U25[U-N2.5] <-. ciclo .-> U36[U-N3.6]
```

## 3. Hallazgos

### H-INT.1 · P1 · E2 — El orden de §4.3 rompe prerrequisitos que el propio §5 declara
- **Ancla:**
  - U-N1.7 está en T3 (`ART:L278`) y pide U-N1.6 (`L323`), que está en T5 (`L280`);
  - U-N5.6 está en T4 (`L279`) y pide U-N5.1 (`L580`), en T5;
  - U-N3.5 está en T5 (`L280`) y pide U-N3.3 (`L408`), en T6–T7 (`L281`);
  - T-N9.3.1 y T-N9.3.2 están en T3 (`L278`), pero U-N9.3 pide T-N2.2.2 y U-N6.2 (`L661`), que van en T6–T7 y T5;
  - U-N2.5 pide U-N3.6 (`L369`) y U-N3.6 pide U-N2.5 (`L409`): es un ciclo, que viene de `COH:L96` y `L98`, marcado «Nueva»;
  - la Ruta C (`L285`) omite U-N1.6, U-N3.2 y U-N5.3, que piden U-N8.2 y U-N8.4 (`L497`, `L499`).
- **Impacto:** el pedido exige que la integración «resuelva dependencias» (`001:L85`) [E4, F18]. Cada autor de la segunda instancia elegiría un orden distinto.
- **Corrección:** armar una tabla «prerrequisito → tramo» y lograr que no haya ninguna fila hacia adelante:
  - o se parte la unidad (el ADR de U-N1.7 sobre U-N1.2, y la ficha de paquete después de U-N1.6);
  - o se corrige el prerrequisito (U-N3.5 sin U-N3.3, si sólo trata la cadena de conexión);
  - el ciclo se corta en tres pasos: columnas (N2) → identidad (N3) → prueba de autor.

### H-INT.2 · P2 · E2 — K-I.1 fija una decisión que el Plan deja al ADR del proyecto
- **Ancla:**
  - la T3 pide «justificar la plataforma con fuentes oficiales y ADR» (`PC:L339`);
  - `PC:L230` dice «compartidas por panel y API», no «el panel consume la API»;
  - `006:L65` dejaba K-N1.a para elevar, y el artefacto la da por cerrada (`ART:L296`).
- **Impacto:** suben a esencial cosas que en N1 no tenían fuente: `Contracts` (`L350`) y la propagación de identidad.
- **Solución más chica:** enseñar el criterio de `ARQ:L2424` como pregunta del ADR en U-N1.7, con las dos variantes; `Contracts` sigue el nivel que fije el ADR. Si no, va a §10 como pregunta.

### H-INT.3 · P2 · E2 — Contenido de JWT, «sin fuente», dentro de unidades esenciales
- **Ancla:**
  - U-N3.3 dice «JWT de la API sin fuente» (`L406`) y T-N3.3.2, «Bearer sin fuente» (`L422`);
  - pero T-N3.5.3 «`JwtOptions`, `ValidateOnStart`» es esencial (`L431`), igual que T-N3.5.1 «permite fabricar tokens» (`L429`);
  - EJ-N3.4 y EJ-N3.7 perdieron la marca de N3 «nivel: sin fuente hasta K-N1.a» (`N3:L305`, `L308`) y figuran como E de unidades esenciales (`L405`, `L406`, `L711`).
- **Impacto:** el novel estudia como esencial la gestión de una clave de firma que no necesita.
- **Corrección:**
  - el ejemplo esencial de U-N3.5 es la cadena de conexión;
  - `JwtOptions` pasa a «sin fuente»;
  - se restituyen las marcas de EJ-N3.4 y EJ-N3.7.

### H-INT.4 · P2 · E1 — Rutas rotas y condiciones de ejemplos que se perdieron en §6
- **Ancla:**
  - `ls JWT/RestApiJwt.Auth` da «no existe»: la ruta real es `JWT/src/RestApiJwt.Auth/` (`N3:L308`; `find`);
  - `TUS` nombra un archivo en N4 (`Home.razor`) y una carpeta en N6 (`Demos/`). Con la primera lectura, `TUS/Dockerfile` (`L714`) no existe; con la segunda, sí;
  - EJ-N1.10 perdió «archivado […] Sólo lectura conceptual; no se copia» (`N1:L311`). Es el único existente de la esencial U-N1.2 (`L318`) y está en .NET 8, cuando K-I.5 fija «.NET 10 LTS en todo ejemplo» (`COH` §6);
  - EJ-N1.8 perdió «contraste» (`N1:L309`);
  - Q4 dice «64 existentes con su ruta» (`L781`), y 4 de ellos (Ext y Er) no están en el clon.
- **Corrección:**
  - rutas completas;
  - un solo significado por sigla;
  - copiar el estado y el rol del núcleo;
  - Q4 cuenta 60 locales y 4 sin ruta local.

### H-INT.5 · P2 · E2 — K-I.2 declara esencial una prueba que ningún tema enseña
- **Ancla:**
  - T-N1.6.2 dice «Sólo las referencias entre proyectos hacen cumplir la regla» (`L349`), mientras K-I.2 sostiene que esas referencias «no impiden que alguien agregue una referencia prohibida» (`COH` §6);
  - el único ejemplo, EJ-N5.14, es Er y figura en U-N5.7, que trata de usabilidad y defectos (`L581`). En N1 ese mismo archivo es un contraste (`N1:L231`);
  - `FPT:L623-L625` define una métrica, no una unidad.
- **Impacto:** algo esencial queda sin pregunta identificadora, sin evaluación y sin un ejemplo local.
- **Corrección:** un tema explícito, con pregunta, nivel y ejemplo AC en .NET 10. Su nivel se declara como lectura de `FPT`, y se corrige la frase de T-N1.6.2.

### H-INT.6 · P2 · E1 y E3 — F7: preguntas que no identifican su concepto
- **Ancla:**
  - 25 de los 191 temas no traen pregunta propia: «ídem», «(la de …)», «(propia, N4 §4.x)» o «—» (`awk` sobre `^| T-N`);
  - entre ellos está T-N1.2.2, «el estándar de Microsoft» (`L334`), que es el foco A del pedido;
  - Q5 afirma «Cada tema de §5 trae su pregunta identificadora con el vecino que descarta» (`L783`), y las tablas no tienen columna de vecino.
- **Contraejemplo:** la pregunta de T-N2.2.2 (`L380`) la responden igual T-N3.6.2 (`L433`) y T-N9.3.2 (`L676`). Son tres temas de tres núcleos para un mismo concepto, así que falla la condición 2 de `ART:L126`, y el solapamiento no está declarado.
- **Corrección:**
  - copiar la pregunta del núcleo, o marcar «sin pregunta propia» para que G1 la detecte;
  - dar un dueño al tema de las cuentas por vía; los otros dos lo citan;
  - corregir Q5.

### H-INT.7 · P2 · E2 — El orden se apoya en el corte T-22 sin la marca que el propio L-5 exige
- **Ancla:**
  - `PM:L13-L14` («Vigencia, leer antes de usar»): T-22 tiene 10 tareas y T-24, 12 tareas y 6 fases;
  - §4.3 y §7 se anclan a T1–T10 y a 16, 32, 36, 39, 45, 51, 92 y 128/136 h (`L270-L283`, `L739-L747`);
  - L-5 recomienda la marca «corte T-22» en las anclas afectadas (`L806`), y sólo `L571` la lleva.
- **Corrección:** poner la marca en §4.3 y §7, y declarar que, si rige T-24, el orden se rehace.

### H-INT.8 · P2 · E2 — Lo que la presidencia tenía que decidir figura como cerrado
- **Ancla:** `005:L59` asigna H-N2.5 a «Presidencia, en la integración». El artefacto afirma «sin ficha de excepción (`COH` §7, P-6)» (`L361`) y cita al integrador, sin un acto de la presidencia. `ESQ` es un conocimiento que nombró quien pidió (`001`, F13).
- **Corrección:** citar el folio de la presidencia o marcarlo «pendiente de la presidencia», y avisar en §9 que `ESQ` se usa sólo como contraste.

### H-INT.9 · P2 · E2 — T-N1.7.3 cambia lo que dice su fuente
- **Ancla:**
  - el artefacto dice «MediatR 13 y AutoMapper 15 dejan de ser abiertos» (`L353`), y la fuente dice «desde 13.0.0 RPL-1.5 o comercial» (`ARQ:L2722-L2723`, vía `N1:L247`). Si RPL-1.5 es una licencia abierta: SIN VERIFICAR;
  - la frase «el Plan exige código abierto» generaliza: `PC:L221` limita «Sin excepciones» a «lenguaje, marco de trabajo y librería de mapa».
- **Impacto:** el caso que enseña a evaluar licencias enseña una regla mal citada.
- **Corrección:**
  - citar la licencia literal;
  - dar como motivo la licencia comunitaria «No disponible para agencias de gobierno» (`ARQ:L2724`);
  - acotar la regla del Plan a lo que dice.

### H-INT.10 · P3 · E2 — Anclas que no sostienen lo afirmado
- «hasta 136 h (`PC:L179`)» (`L158`): 136 está en `PC:L57` y `L306`, con la variante del perfil C a 140 h.
- «Leaflet 1.9.4 (`PC:L341`)» (`L300`): L341 sólo dice «versiones fijadas»; la versión sale de `LF-REF` (`N9:L79`).
- `KB-MESA:L290` (`L752`) es el filtro de peritaje entre observadores. Usarlo para el diseño didáctico traslada la regla a otro caso.
- U-N5.8 figura «sin fuente» en `L290` y «complementario» en `L582`.
- **Corrección:** reanclar y dejar un solo nivel para U-N5.8.

### H-INT.11 · P2 · E2 — Dos entregables de 60 h sin ficha
- **Ancla:** la guía de usuario por nivel (`PC:L345`) y el manual técnico (`PA:L392`) son de la T9, dentro del compromiso. En §5 no tienen unidad, pregunta ni nivel: sólo aparecen como menciones (`L283`, `L565`, `L649`, `L777`).
- **Solución más chica, sin contenido nuevo:** una fila «A CONSTRUIR, esencial (`PC:L345`)» en la tabla de N4 y otra en la de N6.

### H-INT.12 · P3 · C — ¿Cabe el tramo T3 en un novel?
En 16 h (`L278`) el tramo T3 suma U-N1.1 a U-N1.4, U-N7.4, U-N1.7, U-N2.1 y cuatro temas de N9, con el C# «esencial» en paralelo. `PC:L229` fija el lenguaje, no que se enseñe C# (T-N1.0.2: «`ARQ` excluye C# desde cero»).
- **Pregunta para el piloto:** ¿qué parte de U-N1.0 trae ya el practicante?

## 4. Lo que no se pudo refutar

- **Anclas que sostienen:**
  - Plan: `PM:L44-L45`, `L91`; `PC:L100`, `L178`, `L229`, `L232`, `L236`, `L338`, `L340`, `L344`, `L345`; `PA:L205-L207`, `L228`, `L239`, `L262`, `L386`, `L392`; `FPT:L623-L625`;
  - SigmaVial: `S:README` L3 y L31; `03_DOMINIO` L51-L56;
  - pedido: `001` L15, L29, L36, L38, L40, L53 y L85;
  - otras: `ARQ:L2424`, `KB-PANEL:L149`, `IDEA:L21-L22`, Profile L23-L35.
- **Recuentos:**
  - las 60 unidades y los 126 ejemplos coinciden;
  - la lista de los 62 AC suma 62.
- **Marcas:** SIN VERIFICAR, ILUSTRATIVO y A CONSTRUIR se conservan en las muestras de N1, N2, N6, N8 y N9. Las pérdidas están en H-INT.3 y H-INT.4.
- **Preguntas abiertas:** todas las de `005` §4 y `006` §5 llegan al artefacto, como K-I.1 a K-I.5, P-6, P-7, L-1 a L-5 o un tema.

Sigue: aplicación final · aplicador final
