# Despacho de la fase 1148 (anexo de la carta 019)

- Pieza: Complemento-Entorno. TR = BR/Guias/Complemento-Entorno/Trazado.md. Esta fase es la parte 2 del complemento (TR §8): U-N6.4 y U-N6.5 con la ficha H-2, en paralelo. La parte 1 (U-N6.1 a U-N6.3) se escribió en la 1143.
- Archivos: BR/Guias/Complemento-Entorno/U-N6.4.md y U-N6.5.md (H-2 va al cierre de U-N6.5, con la forma de ficha de hueco de PL 0.4). Notas en BR/Guias/Complemento-Entorno/Notas/.
- Plantilla: PL 0.4 (fase 1216), con las reglas de la carta 019 §5.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Rigen sobre la carta 019 donde choquen. Cada pregunta guía lleva su pista (línea 10), y cada paso que se manda reproducir, su orden (línea 11).
- DET = CT/ARTIFACTs/Temas/06-Entorno-Contenedores-Git-CICD.md; N = CT/OUTPUTs/Bitacoras/Nucleos/06-Entorno-Contenedores-Git-CICD.md.
- El caso dado: BR/01-Marco-De-Referencia/Caso-De-Estudio.md (CDE 0.2.0). La parte 3 usa los escenarios del marco y los remite por id (carta 026, línea 9).
- **Lo que la guía 1 ya dejó escrito y esta fase usa** (TR §8: «espera U-N1.6, U-N2.2 a U-N2.4, U-N2.6, U-N3.1 y U-N4.1 escritos»): están en BR/Guias/01-Arquitectura-NET-Clean/. Leé, al menos, U-N2.6 (volcado y restauración, EJ-N2.12, dueño de la evidencia de PA:L228), U-N3.1 y U-N4.1. U-N6.2 y EJ-N6.6 (el volumen nombrado) son de la 1143.
- **EJ-N6.10 (AC, U-N6.4): la imagen de la API y la del panel.** Por P-CENT.2 (TR §9), empaqueta los puntuales de la guía 1 por ruta relativa, sin copiar código: la API y el panel del último paso de la cadena, EJ-N3.16 (RG/Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/, con Panel → Contracts).
  - Lleva un Dockerfile multietapa por aplicación: `mcr.microsoft.com/dotnet/sdk:10.0.403` para compilar y `mcr.microsoft.com/dotnet/aspnet:10.0.14` para correr. Es el runtime que trae ese SDK (`dotnet --list-runtimes`: Microsoft.AspNetCore.App 10.0.14), con digest `sha256:1a48394b6f29d3a32c79d9edecd4abda0ecbe8776d567dbfc4590ed6979c740c`, traída a i9dev el 9/12 con turno. EJ-N6.9 usa `sdk:10.0.404` y `aspnet:10.0.15`: el texto lo señala como la diferencia de versión entre la fuente y la guía. No se trae ninguna otra imagen; si falta una, escribís BLOQUEO.
  - Lleva un `.dockerignore`, y la clave va por variable, nunca en la imagen: T-N6.4.2, con EJ-N6.9 como contraejemplo.
  - La identidad (la 1214) no entra aquí: llega con ID-1 en la etapa 4.
  - Carpeta: RG/Ejemplos/Complementos/Entorno/EJ-N6.10/.
- **EJ-N6.11 (AC, integración; U-N6.5): la primera parte.**
  - RG/Integracion/ID-1-Compromiso-Desde-Cero/compose.yaml con tres servicios: `db` (postgis/postgis:18-3.7, volumen nombrado `guias-…` montado en /var/lib/postgresql y nunca en …/data, healthcheck con `pg_isready`, esquema y cuentas), y `api` y `panel` desde las imágenes de EJ-N6.10, con `depends_on: condition: service_healthy` (T-N6.5.2).
  - Su `SALIDA.md` y la guía de instalación (T-N6.5.4).
  - Si la API o el panel no levantan, el compose queda con `db` solo, y la falla se escribe como BLOQUEO en las notas.
  - El cierre de ID-1 es de la etapa 4 (1157), que lo reusa y no lo reescribe: la identidad (etiqueta I4) y «desde cero en otra máquina» (I5). La línea de estado del ejemplo lo dice (carta 026, línea 8).
- **Compose con turno (INFRA):** un solo turno para el compose entero.
  1. `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '60 minutes','1148 EJ-N6.11 compose')`, con Infra/Infra/herramientas/infra-db/infra-db.sh.
  2. `docker compose -p guias-id1 up -d`, las pruebas y la captura.
  3. `docker compose -p guias-id1 down` (con `-v` sólo si el ejemplo enseña a borrar el volumen).
  4. `infra.cerrar_turno(<id>)`.

  Los `docker build` y `docker run` sueltos van con Gestion/herramientas/infra-db/correr-con-turno.sh. Al terminar no queda nada encendido.
- **EJ-N6.12 (AC, T-N6.5.3):** acotado a lo que suma Compose: restaurar sobre el servicio y el volumen de EJ-N6.11. La evidencia de PA:L228 es de EJ-N2.12, y EJ-N6.12 la remite sin duplicarla. Carpeta: RG/Ejemplos/Complementos/Entorno/EJ-N6.12/.
- **EJ-N6.9 (E\*):** `TSD/Dockerfile` y `TSD/compose.yaml`. Se citan con su revisión, sin copiar; `TSD/compose.yaml:L10` es el contraejemplo de la clave en claro.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-). En SALIDA.md, la orden se escribe como la correría el lector, y el turno va en las notas. Ningún secreto en RG/: las claves de ejemplo van en un `.env` fuera del repo, con `.env.example` (lo que enseñó U-N6.1).
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza. Mira además el ensayo de E4 entre pares (TR §3: otro practicante levanta el sistema con la guía de instalación) como pregunta de la parte 5.
- Las fuentes privadas no se nombran (carta 019 §1, regla 5; PLAN §5.7). Antes de citar un repo, mirás VIS.
- Cotejo con TR §3 y §8 (presidencia, 9/12 08:1x). Ejemplos por capítulo:
  - U-N6.4: EJ-N6.9 (E\*, TSD), EJ-N6.10 (AC, esta fase);
  - U-N6.5: EJ-N6.11 (AC, integración: la primera parte en esta fase y el cierre en la 1157), EJ-N6.9 (E\*, por `TSD/compose.yaml:L1-L15`), EJ-N6.12 (AC, esta fase) y H-2 (ficha de hueco, A CONSTRUIR en I5).
- **Al terminar no queda nada encendido.** Cada ejecutor, antes de su texto final, corre `docker ps --filter name=guias-` y frena lo que haya levantado (`docker stop`, `docker compose down`). Su nota lo dice en una línea. Una base que necesita otra fase no queda prendida: la otra fase la levanta de nuevo desde el ejemplo.
