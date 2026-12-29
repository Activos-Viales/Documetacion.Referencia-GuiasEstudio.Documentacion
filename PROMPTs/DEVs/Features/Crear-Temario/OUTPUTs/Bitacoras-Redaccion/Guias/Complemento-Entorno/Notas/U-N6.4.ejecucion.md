Método: ejecutor del capítulo (carta 019 §2.2), fase 1148
Fecha-hora: 2026-12-09T10:08-03:00
Quién: ejecutor de U-N6.4

# U-N6.4 · ejecución

| Ejemplo | Tema | Estado | Salida | Turno |
| --- | --- | --- | --- | --- |
| EJ-N6.10 (AC) | T-N6.4.1, T-N6.4.2 | **construido y corrido, rc 0** | `RG/Ejemplos/Complementos/Entorno/EJ-N6.10/SALIDA.md` | 1154 y 1156 (prioritario, 2 CPU, 4 GB; «terminado»; la 1.ª, 75 s) |
| EJ-N6.9 (E\*) | T-N6.4.1; contraejemplo de T-N6.4.2 | no corrido: **BLOQUEO** | — | — |

**EJ-N6.10.** `api/Dockerfile` y `panel/Dockerfile` (sdk:10.0.403 → aspnet:10.0.14, `USER $APP_UID`, 8080) con su `Dockerfile.dockerignore`, `.env.example`, `correr.sh`, `README.md`, `SALIDA.md`. Contexto = raíz de `RG/`; empaqueta `EJ-N3.16/src` por ruta, sin copiar (P-CENT.2). Imágenes que quedan en el motor para EJ-N6.11: `tramos-api:0.1.0` (352 MB) y `tramos-panel:0.1.0` (342 MB). Medido: sin SDK en la final (`dotnet build` → «No .NET SDKs were found», rc 155); sin la variable, `/capas` 200 y `/api/tramos` 500 con «Falta la cadena de conexión «Tramos»…»; con `--env-file`, `Name or service not known` (no hay base); variable en el contenedor (1), no en la imagen (0); panel 200 «Hello, world!». Contexto: 100,63 kB transferidos contra ~300 MB del repo sin `.git`.

**EJ-N6.9.** `TSD/` = `LD/Guides/Media-File/Tus-Service/Demos/` en `LD@19fa5b9b4edd788e3c94485f5fa160e2df16af5d` (`git rev-parse HEAD`, al día con `origin/main`, sin cambios locales en `Tus-Service/`); último commit sobre `Dockerfile` y `compose.yaml`: `95a96df` (2026-11-27). BLOQUEO de la corrida: pide `sdk:10.0.404` y `aspnet:10.0.15`, que no están en el motor, y el despacho prohíbe traer otra imagen. Sigue E\* sin salida (`TR` §9). Para la escritura: `TSD/compose.yaml:L10` (clave en claro), `L13` (`Development` en Docker), y `TSD/.dockerignore` es lista de exclusión (`bin/ obj/ datos/`), contraste con la de permitidos de EJ-N6.10.

**Decisiones técnicas (se avisan):**
1. **Turno de los `docker build`:** `correr-con-turno.sh` sólo lanza `docker run`, así que el build y las pruebas fueron con el turno a mano del despacho (`pedir_turno_perfil` … `cerrar_turno`), con las etiquetas `infra.dueno`/`infra.tarea` en cada `docker run`.
2. **`Dockerfile.dockerignore` en vez de `.dockerignore`:** el contexto es la raíz; el archivo por Dockerfile le gana al de la raíz (docs.docker.com/build/concepts/context, abierta el 9/12). No se tocó la raíz de `RG/`.
3. **Sin `--user`:** la imagen ya corre como `app` (uid 1654) y no hay montajes.
4. **Primera corrida** con espera insuficiente (curl 56); se agregó la espera a «Now listening». La salida declara de qué corrida sale cada paso.

Para la mesa: el panel advierte claves de DataProtection efímeras y sin puerto HTTPS (no bloquea).

Al cerrar: `docker ps --filter name=guias-` no muestra nada mío (`guias-ej-n6-10-*` borrados); los `guias-g*` que aparecen son de otras fases y no se tocaron. `EJ-N6.10/` queda sin commit, para la presidencia.
