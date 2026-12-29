Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T20:45-03:00
Quién: presidencia de la mesa

# Carta — las láminas de las guías como pizarra (fase 1187, la 0d-bis)

**El pedido de quien pidió** (2026-12-08 a las 20:41, por Mi-Claudia), literal:
> «no importa el tamaño, la idea es que queden como uan pizarra que reuna de forma todos los conceptos como hice con esa imagen que te di sobre metologias tradicionales».

La imagen es su mapa-simple. Las láminas 1.1 de la fase 1139 son un resumen del recorrido, de 8 a 12 preguntas, y no cumplen ese criterio. Esta fase las rehace como **pizarra**: cada lámina reúne **todos los capítulos y todos los temas** de su guía, con el lenguaje del mapa-simple, y sin límite de tamaño.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3, salvo la regla 5. Rigen el método y la regla de render de `EXP2/evidencia/014-carta-laminas-de-las-guias.md` §2, con los cambios de abajo. `LAM/` = `CT/OUTPUTs/Laminas/`. Las piezas, sus trazados y sus carpetas son los de la carta 014 §1.

## 1. El molde: el mapa-simple

Antes de componer, mirás con Read `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png` y, si hace falta, recortes con `magick`. Esto es lo que lo hace una pizarra, y lo que tu lámina tiene que tener:
1. **Arriba, una frase que dice el arco de la guía,** como «cómo se desciende desde una necesidad del negocio hasta las tareas que implementa el equipo».
2. **Un descenso vertical por pasos.** Cada **capítulo** (unidad) es un paso, en el orden de la §2 del trazado:
   - **a la izquierda,** «Paso n: \<nombre\>» y su pregunta identificadora;
   - **en el centro,** el artefacto que deja: caja gris, texto monoespaciado y flecha al paso siguiente;
   - **a la derecha,** un ejemplo concreto del caso vial, entre comillas y marcado ILUSTRATIVO cuando no sale de una fuente.
3. **Todos los temas del capítulo,** dentro de su paso, como conceptos. Cada uno lleva su título con el id en chico (por ejemplo, «T-N1.1.2») y una línea de qué es o qué no es, sacada de `ART`.
4. **Ramas donde el concepto se abre,** como «Análisis funcional» y «Análisis técnico» en el mapa-simple, con su explicación corta.
5. **Notas al costado** para los conceptos que no son pasos, con «qué no es», como el recuadro del hito: «No es trabajo · No tiene duración».
6. **Malo frente a bueno,** donde `ART` o el trazado dan el criterio. Por ejemplo: «Malo: Login, API, Base de datos · Bueno: El ciudadano podrá registrar un reclamo».
7. **Lo que contiene un artefacto,** en una lista dentro de su caja, como el Product Backlog del mapa-simple.
8. **Los ciclos que se realimentan,** con su flecha de vuelta y la palabra «se realimenta» cuando la guía los tiene.
9. **Remisiones** a otras guías, como etiquetas chicas («→ guía 2, U-N5.4»), sin explicarlas.

**El estilo es el del mapa-simple:**
- fondo blanco, texto negro y cajas gris claro;
- monoespaciado para los artefactos, líneas finas y casi sin color;
- DejaVu Sans y DejaVu Sans Mono.

Es denso pero legible al 100 %: el cuerpo, de 22 px como mínimo en la versión de pantalla.

**El tamaño es libre:** 2.400 px de ancho en pantalla, con el alto que haga falta. La de impresión va a 3.600 px de ancho; si su render pasa de 60 s, queda sólo la de pantalla y escribís «BLOQUEO: render». En la guía 1 (37 capítulos y 123 temas) podés usar cuatro bandas, una por capa (N1, N2, N3 y N4), dentro de la misma lámina.

## 2. Lo que decidió quien pidió y rige acá

- **P3:** el stack de las guías 1 y 2 va en estratos, si aparece.
- **P4:** en la lámina 3, la banda lleva sólo las disciplinas, no las etapas.
- **P5:** el artefacto se muestra igual en todas las láminas. En la pizarra, eso es la caja central monoespaciada.
- **La rama SDD de la lámina 5** sale de «la historia elegida» del Sprint Backlog: «cada historia elegida baja a una spec» (`ART` §5.3.1).
- **Lo privado:** ni hosts, ni MyAI, ni PushDispatch, ni `IA.Knowledge.Base`. Para la IA, «servidor Ollama local».

## 3. Los roles (uno de cada uno por lámina)

**Compositor.**
- Primero mueve los archivos 1.1 de su carpeta a `<carpeta>/version-1.1/`.
- Después compone la pizarra con el método de LC-00: `<Id>.def.json`, que es la fuente, el generador `Generadores/<id>.py` y el verificador.
- El verificador suma un control de **cobertura**: cada id de unidad y de tema de la §2 del trazado tiene que estar en la definición. Si falta uno, da rojo.
- Renderiza con la regla 5, mira la imagen con Read (y recortes) y corrige en la definición.
- El `LEEME.md` es el de la 2.0: qué es, molde, zonas, cobertura, cómo se genera y las decisiones.
- El rótulo dice: «LG-nn 2.0 · pizarra · borrador para la revisión de quien pidió · 2026-12-08».
- Su texto final tiene 3 líneas como máximo.

**Revisor.** Corre el verificador y mira la imagen entera y por recortes. Busca:
- lo que falta frente a la §2 del trazado y a `ART`;
- lo que no se parece al mapa-simple (pasos, pregunta, artefacto, ejemplo, notas y realimentación);
- lo ilegible;
- lo inventado;
- lo privado.

Contesta: si un novato que recorre la pizarra de arriba abajo, ¿entiende de qué se trata la guía entera?

Escribe `Revision.md` (reemplazando la de la 1.1, que pasa a `version-1.1/`), de 6.000 caracteres como máximo, con hasta 10 hallazgos. Su texto final tiene 3 líneas como máximo.

**Aplicador.** Aplica o rechaza cada hallazgo con motivo, regenera, renderiza, verifica, y suma la fila 2.0 al «Control de cambios» del `LEEME.md`. Escribe `Aplicacion.md`, de 4.000 caracteres como máximo. Su texto final tiene 3 líneas como máximo.

**Autorización, para los tres:**
- escribir en la carpeta de su lámina;
- mover lo de la 1.1 a `version-1.1/`;
- renderizar con la regla 5.

Nada más.
