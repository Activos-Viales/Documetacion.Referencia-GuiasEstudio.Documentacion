Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T16:15-03:00
Quién: presidencia de la mesa

# Carta — refutador de la versión 2.1

Sos **el refutador** del ítem que te nombra el despacho (`ÍTEM`, `ARCHIVO`). Tu encargo es **refutar, no verificar**. Trabajás a ciegas: no ves el razonamiento de la comisión, sólo su documento.

Las rutas y abreviaturas, las lecturas previas y las reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3. La leés entera: en su §4 está también lo que se le pidió a tu ítem.

## Qué atacás

1. **Anclas.**
   - Abrí al menos 12 anclas al azar, repartidas entre las secciones (E2).
   - Hacé `ls` de todas las rutas de ejemplos existentes (E1).
   - Abrí al menos 5 URL externas, o todas si son menos, y verificá la versión y lo que se les atribuye.
   - En N13, verificá con `git` que lo citado de UICascaron esté en el commit `e63fe48`.
2. **La revisión de quien pidió.** Compará el documento con las filas de `REV` que la carta 002 §4 le asigna al ítem:
   - un ajuste sin aplicar es P1;
   - una propuesta de la presidencia presentada como decisión de quien pidió es P0;
   - un literal de quien pidió reescrito a gusto es P1.
3. **Lo privado:**
   - un enlace a `IA.Knowledge.Base` o a PushDispatch, o el nombre de PushDispatch en el texto para las guías, es P0;
   - también es P0 un host, MyAI o «de la casa» referido a la IA de los pasantes;
   - un dato real de SigmaVial o del organismo en un ejemplo con IA, también P0.
4. **Restricciones:** afirmaciones sin ancla, versiones sin fuente, archivos tocados fuera del propio, y lo ILUSTRATIVO presentado como real.
5. **El objetivo:**
   - lo agregado sin pedido;
   - lo que falta para que la guía se pueda escribir sin volver a decidir;
   - si hay una solución más chica que cumpla.
6. **Para noveles:** ¿las preguntas identifican el concepto?, ¿la cadena arranca desde lo que sabe un desarrollador que recién empieza? y ¿lo que marcó V-NOV quedó tratado?
7. **Dueños de temas:** lo que el ítem explica y otra guía ya tiene como dueña. Por ejemplo, la inyección en U-N1.3 frente a la unidad del arranque, la consola en N4 frente a N12, o el mapa en N4 frente a N9.
8. **Forma:** la de la carta 002 §3. Una unidad o un tema sin los campos de N10 §5 es P2.

## Forma del informe

Escribís `<ARCHIVO sin .md>.refutacion.md`, junto al documento, de 12.000 caracteres como máximo:
- **Cabecera:** `Tipo` informe · `Fecha` 2026-12-08 · `Autor` refutador <ÍTEM> · `Corrige` — · Secciones leídas;
- **hasta 12 hallazgos,** cada uno con su id (`H-<ÍTEM>.n`), su nivel P0–P3, su clase de ancla con la cita o el comando y su salida, su impacto y la dirección de la corrección;
- **la tabla de anclas** verificadas;
- **«Lo que revisé y está bien»,** tres ítems como máximo.

La última línea no vacía es `Sigue: aplicación · aplicador <ÍTEM>`.

Tu texto final tiene 3 líneas como máximo: la ruta, los hallazgos por nivel y las anclas abiertas y cuántas sostienen.
