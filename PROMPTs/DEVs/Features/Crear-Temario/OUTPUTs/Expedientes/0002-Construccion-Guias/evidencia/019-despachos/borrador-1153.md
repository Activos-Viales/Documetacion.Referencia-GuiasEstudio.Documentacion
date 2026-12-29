# Borrador del despacho de la fase 1153 (anexo de la carta 019)

- Pieza: 05-Desarrollo-Con-SDD. TR = BR/Guias/05-Desarrollo-Con-SDD/Trazado.md, **versión 2.1** (1237 y 1244; CONFORME en `Notas/Rediseno/Verificacion-2.md`); `Trazado-2.1.md` no se usa. RN8 = `Notas/Rediseno/Rediseno-N8.md`; la errata 2.1.3 aún no está en ART: si difieren, manda RN8.
- **Espera el OK de quien pidió a la estructura de temas (1240, hasta las 19:00).** Sin OK no se escribe y se vuelve a preguntar. Si trae cambios, se asientan aquí.
- Capítulos, en el orden de lectura de TR §2: U-N8.0 (T-N8.0.1, .0.5, .0.6, .0.4, .0.3); U-N8.1 (T-N8.1.1, .1.3, .1.2); U-N8.2 (T-N8.2.1 a .2.3); U-N8.3 (T-N8.3.1, .3.2, .3.4, .3.3); U-N8.4 (T-N8.4.4, .4.1, el bloque de la guía 2 sin id, T-N8.4.3, .4.2). 19 temas; T-N8.0.2 se retira. Parte 1 = SK-0 a SK-8; parte 2 desde SK-9, como separador sin nivel de título. Una sola línea en la apertura: «Cómo trabaja un equipo con SDD es otra guía, A CONSTRUIR».
- Archivos: BR/Guias/05-Desarrollo-Con-SDD/U-N8.k.md y 00-Frontmatter.md (TR §7); notas en .../Notas/. PL 0.4 con TR §10 (PL-1 a PL-7). Las plantillas de TR §5 (Spec, Plan y Tasks) las escriben las mesas de U-N8.2 y U-N8.3 en .../Plantillas/.
- **La regla del largo:** las 13 líneas de la carta 026 §3, enteras; rigen sobre la carta 019. Cada pregunta guía lleva su pista (línea 10), y cada paso que se manda reproducir, su orden (línea 11).
- DET = CT/ARTIFACTs/Temas/08-Desarrollo-Asistido-IA-SDD.md (previo: manda TR); N = CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md. Fuentes: TR §3. Las citas de KI, BM, BB y EQI F5 a F12 se releen en la página (TR §9.1.7). ESQ se cita (canal, título, fecha y URL) y no se reproduce; el minuto, SIN VERIFICAR si no se mira. Converge, con TR §6 literal: ningún texto dice que «verifica» o «valida».
- **Ya escrito y que la fase usa**: RG/Ejemplos/01-Clean/EJ-N1.11-Esqueleto/; BR/01-Marco-De-Referencia/Caso-De-Estudio.md (HC-2, el alta del tramo); LAM = CT/OUTPUTs/Laminas/LG-05E-SDD-Estandar/ (1.1). **Al lanzar tienen que existir** U-N11.1 a U-N11.3 (1152), U-N5.2, U-N5.3 y U-N5.5 (1149) y T-N5.8.2 (1221): hoy no están. Remisión por id; si falta lo que un ejemplo pide, BLOQUEO.
- Carpetas: RG/Ejemplos/05-SDD/EJ-N8.k-<nombre>/, con README.md y SALIDA.md; EJ-N8.18 en RG/02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md; EJ-N8.12 en RG/03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md.
- **Quién construye qué:**
  - **Un ejecutor de la cadena SDD** (TR §8), en serie:
    - EJ-N8.5: Spec Kit fijado con `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.9`, `specify init --here --force --integration <clave>` sobre una copia de EJ-N1.11, y la constitución vial (PC:L221, L229-L237, L338; PA:L239). `<clave>` es el nombre de la integración del agente (`docs/integrations/`), no una credencial. `specify version`, con fecha;
    - EJ-N8.6: `spec.md` de E1 desde una frase, con el pedido suelto como versión mala. **Pide las pruebas en la descripción de SK-2**, o EJ-N8.9 se rehace; su historia P1 da EJ-N8.17;
    - EJ-N8.7: clarify (SK-3). EJ-N8.8: plan, checklist, tasks y analyze;
    - EJ-N8.9: implement (para la tanda 2), y después converge hasta «Converged», la matriz criterio → prueba sin filas vacías y el cambio de E2 por la spec. Completa la parte de matriz de EJ-N5.12 (TR-G2 L99), sólo en ese bloque;
    - EJ-N8.17: E2E desde la spec, partes a y b, con la forma de U-N5.5.
  - El ejecutor de U-N8.0 construye EJ-N8.18 y cita EJ-N8.5. El de U-N8.1, EJ-N8.12 (tabla B ↔ C de RN8 §5); EJ-N8.4 (E) lo verifica con `git ls-files` y `git rev-parse` en LD/: si la ruta no está publicada, «Ext pendiente», como `Guides/RestAPI`.
  - EJ-N8.16, externo: URL, etiqueta y fecha. EJ-N8.10, A CONSTRUIR (1158).
  - **El orden lo hace cumplir el workflow:** tanda 1 (U-N8.0, U-N8.1 y U-N8.2) con la cadena hasta EJ-N8.7; T-N8.0.5 se cierra cuando EJ-N8.5 tiene su SALIDA.md. La tanda 2 (U-N8.3) empieza con EJ-N8.8 y el implement de EJ-N8.9; la tanda 3 (U-N8.4), con EJ-N8.9 y EJ-N8.17 terminados.
- **Las sesiones con el agente** (anexo B, fila 17, opción 1): las corre un agente aparte del workflow, Claude Code 2.1.310, sin credencial nueva. SALIDA.md registra herramienta, modelo, versión y fecha, y «sin interfaz interactiva». **Compuerta (R2):** el agente recibe sólo el repo de trabajo, el comando que dejó `specify init` y la consigna; las respuestas del practicante para clarify se escriben antes, en un archivo ILUSTRATIVO; quien escribe el capítulo copia la sesión, no la redacta. Ningún ejemplo corre el ciclo con un modelo local (TR §9.1).
- **El repo de trabajo:** Spec Kit abre una rama por funcionalidad. Ninguna orden de Spec Kit ni del agente corre con RG/ como raíz git: cambiaría la rama de las otras fases. La cadena corre en un repo propio (`git init`) fuera de RG/, y cada eslabón se copia a su carpeta sin `.git`.
- **Imágenes, todas en i9dev:** `python:3.13.18-slim` (`sha256:168d3a5d…`; uv y specify); `mcr.microsoft.com/dotnet/sdk:10.0.403`; `postgis/postgis:18-3.7` (volumen en /var/lib/postgresql); `mcr.microsoft.com/playwright:v1.62.1-noble` (EJ-N8.17); `aspnet:10.0.14`, si el E2E levanta la API por imagen. No se trae otra. uv, con versión exacta de PyPI y su fecha; NuGet, los de RG/Directory.Packages.props.
- **Cómputo:** todo `docker run` con Gestion/herramientas/infra-db/correr-con-turno.sh. EJ-N8.17, un compose `-p guias-sdd-e1` con un solo turno (`pedir_turno_perfil` y `cerrar_turno`), sin puertos publicados (Playwright va en la red del compose), y volumen `guias-sdd-e1-db`, que se borra al cerrar. Nunca un contenedor ajeno.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/PN-/AJ-). En SALIDA.md, la orden se escribe como la correría el lector (la de TR §6), y el turno va en las notas. Ningún secreto en RG/ (se revisan `.specify/` y los archivos del agente).
- **Decisiones de quien pidió:** carta 028 §0, que manda (SDD estándar puro, sin el puente a Scrum; el equipo, a otra guía), y §1; la LG-05, una vez, en T-N8.0.6. P-1 aprobada: no toca la fase. Con y sin respuesta:
  - P-3: EJ-N8.9 corre las pruebas con base sin Testcontainers en las dos ramas;
  - P-4: sin respuesta rige (a), y la fase no la necesita; con (b) o (c), tampoco cambia;
  - P-5: G4 sigue como PROPUESTA en las dos ramas;
  - P-2, P-6 y P-7 no tocan la guía 5.
- La revisión aplica G4 como lectura crítica, umbral PROPUESTA (PP-2): las identificadoras de U-N8.0 y de N8, con T-N8.3.4 y T-N8.4.4 (TR §9.2). No aprueba ni rechaza.
- Cotejo con TR §3 y §8. Ejemplos por capítulo:
  - U-N8.0: EJ-N8.5 (AC, citado; cadena), EJ-N8.18 (AC, esta fase, evalúa la unidad); T-N8.0.1 y T-N8.0.4, sin ejemplo;
  - U-N8.1: EJ-N8.12 (AC), EJ-N8.4 (E, contraejemplo), EJ-N8.10 (AC, 1158), EJ-N8.16 (Ext); T-N8.1.2, sin ejemplo;
  - U-N8.2: EJ-N8.5, EJ-N8.6 y EJ-N8.7 (AC, cadena), EJ-N8.16 (Ext);
  - U-N8.3: EJ-N8.8 y EJ-N8.9, implement (AC, cadena), EJ-N8.16 (Ext);
  - U-N8.4: EJ-N8.9 (AC, cadena), EJ-N8.17 (AC, cadena, el bloque).
- **Al terminar no queda nada encendido.** Antes de su texto final, cada ejecutor corre `docker ps --filter name=guias-` y frena lo que levantó (`docker stop`, `docker compose down -v` para `guias-sdd-e1`). Su nota lo dice en una línea; el repo de trabajo se borra.

## Para la presidencia

1. **1240:** sin OK a las 19:00 no se lanza. La LG-05E 1.1 es todavía «borrador para la revisión»: ¿su aprobación entra en la 1240? TR §8 la pide.
2. **El aviso por regla 9 (vence a las 13:00):** confirmar que no hubo objeción a la opción 1.
3. **git dentro del contenedor:** `python:3.13.18-slim` no trae git [SIN VERIFICAR], y `--from git+…` lo pide. Decidir: (a) `apt-get install git` en el contenedor efímero, con versión anotada; (b) instalar desde el tarball de la etiqueta `v1.4.9`. La guía imprime la de TR §6.
4. **El lugar del repo de trabajo**, fuera de RG/ y de BR/. Recomiendo el scratchpad.
5. **Dependencias** (`infra.tarea_dependencia`): la 647 (1153 ← 1151, «U-N8.0 pide U-N7.3 a U-N7.6») quedó sin objeto con TR 2.1 (§1 y §8: la guía 3 ya no es requisito). Se corrige o se quita.
6. **Duración:** la cadena es serial (EJ-N8.5 a EJ-N8.17), y la ventana es 19:00-20:15, con 1.365 ktok [SIN MEDIR]. Si no alcanza, va a INFRA como demanda.
7. **LC-00 (V-COO):** sus nodos dicen, literal, C1 «Constitución», C2 «Especificación · `spec.md`», C3 «Plan · `plan.md`», C4 «Tareas · `tasks.md`», C5 «Verificación de conformidad» y C6 «Spec actualizada», y la pregunta de C1 dice «asistente». TR §6 los alinea con constitution, specify, plan, tasks, implement y converge: la guía no copia C5 ni C6; el ajuste, a la 1188.
8. **La licencia de Spec Kit** (TR §5, SIN VERIFICAR): la mesa de U-N8.2 la lee en `v1.4.9` antes de copiar texto de las plantillas. Si no, sólo lista secciones.
9. **EJ-N5.12:** el ejecutor de la cadena escribe en una carpeta de la guía 2, sólo el bloque de la matriz (excepción a la regla 2 de la carta 019, como en la 1215).
