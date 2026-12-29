# Despacho de la fase 1219 (anexo de la carta 019) — G6-0, el ecosistema de IA local

- Pieza: 06-Capa-IA. TR = BR/Guias/06-Capa-IA/Trazado.md (TR-G6). Es la tanda 0 de la guía 6 (O4): se escribe antes que la guía, porque la guía 4 (fase 1220) corre sobre este servidor y remite a `#t-n12-3-5`. La 1154 completa U-N12.3 después, sin reescribir estas dos secciones.
- **Las indicaciones de quien pidió (9/12, 08:4x a 08:5x, literal por Mi-Claudia), que mandan en esta fase:**
  - «los muchachos tienen ryzen 5 con 16gb de ram, tarjeta grafica radeon, no tengo mas datos»;
  - «de modo generico, como una guia teorica, conceptualmente que modelos usas, y que servicios hay que montar, creo que podes armar un compose con todo, con esa guia ellos arman»;
  - «en esa guia habria que meter una sesión de configurar la api de copilot»; «vos simplemente hace una sesión como conectar copilot a la api del modelo ollama […] no necesitas un ejemplo concreto - ellos pueden que usen copilot o antigravity»;
  - «ellos van a montar su el ecosistema de su IA local, y puede que quieran configurar a copilot con esa api».

  El orden es: el pasante arma su ecosistema con el compose, lo prueba y, si quiere, conecta su editor a esa API.
- **La P-1 está aprobada** («P-1 ok», 08:5x): `ollama/ollama:0.40.11` con `qwen3.5:4b`, en un contenedor propio, en CPU y con turno, sin tocar ningún contenedor ajeno. El volumen del modelo se borra al cerrar la 1154.
- **Lo que se escribe**, en BR/Guias/06-Capa-IA/U-N12.3.md. Este archivo lleva sólo estas dos secciones, con sus encabezados de PL 0.4; la apertura y las demás secciones las escribe la 1154.
  1. **T-N12.3.5, «Montar tu ecosistema de IA local con Compose»** (el id del temario; el alcance crece por quien pidió):
     - qué modelo elegir según la máquina, con la del pasante como referencia: la CPU de base, la clase 4B, el contexto acotado y la memoria que ocupa cada cosa; la placa Radeon como opción, que se mide;
     - qué servicios se montan y para qué: el motor obligatorio, el gateway y la interfaz web opcionales, y la aplicación del caso, que llama al motor por su adaptador (T-N12.3.4, remisión);
     - el compose que levanta todo: el motor en una red interna, un único puerto publicado en la máquina del pasante (nunca hacia afuera: ART, «no es exponer el servidor fuera de la máquina del pasante») y las perillas del motor;
     - la prueba de vida y la medida (tokens por segundo en CPU);
     - los problemas frecuentes.

     La pregunta identificadora es la de ART: «¿Cómo sé que mi servidor Ollama local está listo antes de correr el ejemplo?».
  2. **T-N12.3.6, «Conectar el editor a tu servidor local (opcional)»** (id nuevo, por pedido de quien pidió; va como errata 2.1.3):
     - qué es la API compatible que usa el editor, y cómo se configura un editor (VS Code con Copilot; Antigravity) para que use el modelo de tu ecosistema, con su documentación oficial con fecha;
     - qué no es: el editor no es el motor de la aplicación ni sirve a otros (AJ-4);
     - los límites: el modelo local es más lento y más chico, y un pedido por vez.

     No hay un ejemplo de editor: el editor no se corre. Lo que se verifica es la API que el editor va a llamar. Lo que la documentación del editor no muestre va SIN VERIFICAR.
  3. **El concepto de la lámina del ecosistema** (no la lámina): en Notas/Lamina-Ecosistema.concepto.md, de 2.500 caracteres como máximo, con la forma de TR-G6 §6. Es genérica, sin nombrar nada de la casa, y va al circuito de pizarras.
- **La fuente del patrón:** BR/Guias/06-Capa-IA/Notas/Ecosistema-Referencia.md, que leés entero. Es un resumen sin valores de un ecosistema de la casa: no lo nombrás, no buscás su original y no copiás ningún valor. El texto trae lo que medís vos y lo que dicen las fuentes oficiales (documentación de Ollama, de Docker Compose, de nginx y del editor, con fecha).
- **El ejemplo:** RG/Ejemplos/06-Capa-IA/EJ-N12.25-Tres-Proveedores/servidor-local/. Lleva `compose.yaml`, la configuración del gateway, `.env.example` (sin secretos), `README.md` y `SALIDA.md`. La parte de los tres proveedores de EJ-N12.25 es de la 1154: no la escribís.
- **Imágenes, todas ya en i9dev:**
  - `ollama/ollama:0.40.11` (`sha256:dea72d1e22270fe095b68fdf756d2b489d615643c5a2eaebbc5f569181e322d8`, traída el 9/12 con turno);
  - `nginx:1.27.5-alpine` (`sha256:65645c7bb6a0661892a8b03b89d0743208a18dd2f3f17a54ef4b76fb8e2f2a10`);
  - `ghcr.io/open-webui/open-webui:v0.10.2` (`sha256:9fcea9c6e32ab60b0498f3986c6cdf651ddbe61db48d2213a3d28048ddd673d4`), **sólo si** BR/Guias/06-Capa-IA/Notas/P-6.estado.md dice APROBADA cuando el ejecutor la necesita. Si no, la interfaz web va en el compose como servicio opcional (con un perfil de Compose), se valida con `docker compose config` y queda SIN VERIFICAR.

  No se trae ninguna otra imagen. Los nombres de contenedor, de red y de volumen llevan el prefijo `guias-ia-`. Ningún contenedor, red ni volumen ajeno se toca: en i9dev hay otros servidores de IA, que no son tuyos.
- **El cómputo** (carta 019 §2.2):
  - el compose va con un solo turno: `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,4,8,now()+interval '75 minutes','1219 G6-0 compose del ecosistema')`, después `docker compose -p guias-ia up -d`, y al final `docker compose -p guias-ia down` y `infra.cerrar_turno(<id>)`;
  - el modelo se descarga una vez, dentro del motor (`ollama pull qwen3.5:4b`), en el volumen nombrado `guias-ia-modelos`, que **queda** para la 1220 y la 1154 y se borra al cerrar la 1154;
  - el motor corre con 4 CPU y 8 GB, como aproximación de la máquina de referencia. La medida declara esos límites, y que no es la máquina del pasante;
  - lo que se mide: la prueba de vida (`/api/tags`, `/v1/models`), una respuesta con su velocidad (tokens por segundo, de `eval_count` y `eval_duration`), un pedido por `/v1/chat/completions`, que es lo que llama un editor, y el log del gateway con su timeout.

  **Al terminar no queda nada encendido:** cada ejecutor corre `docker ps --filter name=guias-` y frena lo suyo. El volumen del modelo queda.
- **Una sola unidad de trabajo:** las dos secciones van al mismo archivo, así que las hace un solo ejecutor, un solo escritor, un revisor y un aplicador (carta 019 §1, regla 1). El ejecutor hace, en el mismo turno y en este orden, lo de T-N12.3.5 (montar, probar, medir) y después lo de T-N12.3.6 (los endpoints que usa el editor).
- **La regla del largo:** las 13 líneas de la carta 026 §3, que leés entera. Cada pregunta guía lleva su pista, y cada paso que se manda reproducir, su orden.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/AJ-). En SALIDA.md, la orden se escribe como la correría el lector, y el turno va en las notas. Ningún secreto ni clave en RG/. Para la IA se dice «servidor Ollama local» o «tu ecosistema de IA local»; nunca un host, un servidor ni un contenedor de la casa.
- Plantilla: PL 0.4. La revisión aplica G4 como lectura crítica (PP-2).
- Cotejo con TR §3 y §8 (presidencia, 9/12 08:5x): U-N12.3 en TR §3 lleva EJ-N12.25 AC (T-N12.3.4 y T-N12.3.5). Esta fase hace la parte del servidor; la 1154, la de los tres proveedores. T-N12.3.6 es nuevo (errata 2.1.3) y no lleva ejemplo propio: usa el servidor de EJ-N12.25.
