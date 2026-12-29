Método: mesa de revisión (carta 019 §2.4; despacho 1148; carta 026 §3), fase 1148 · Fecha: 2026-12-09 · Voces: revisor V-OPS que no escribió, V-EDL, V-NOV

# U-N6.4 · Revisión

**Contrastado con:** `TR` §2, §3 (fila de U-N6.4), §4, §8, §9; `ART:L1308`, `L1327-L1328`; `EJ-N6.10/SALIDA.md` y `correr.sh`; `EJ-N3.16/src` (`DependencyInjection.cs:L23`, Panel); `EJ-N3.14/…/Program.cs:L26` (`ValidateOnStart`); `LD@19fa5b9` (`TSD/Dockerfile`, `compose.yaml`, `.dockerignore`, `GEN:L1359`; último cambio `95a96df`); `PC:L178`, `L236` y `PA:L239`, citas literales; `VIS` (LD público); `PL` §4, §5, §7, §9. Las tres páginas oficiales, abiertas hoy, coinciden literalmente. Medido (`wc -m`): apertura 4.741 · T-N6.4.1 26.154 · T-N6.4.2 16.513.

**Sin P0:** ninguna fuente privada nombrada, ninguna salida predicha, ningún ejemplo dado por corrido sin salida (EJ-N6.9 dice que no se corrió). Se acepta `Dockerfile.dockerignore` en lugar de `.dockerignore`: lo sostiene la cita de *Build context*.

## Hallazgos

**H1 · P1 · G2 · L32, L288, L366.** EJ-N6.9 (E\*) sin `SALIDA.md`: G2 «No queda ningún AC ni E\* puntual sin construir y capturar» queda abierta (`TR` §9: «cuenta como A CONSTRUIR hasta G2»). BLOQUEO legítimo: el despacho no deja traer `sdk:10.0.404` ni `aspnet:10.0.15`. **Dirección:** presidencia: traer las dos imágenes con turno y correrlo, o decidir que EJ-N6.9 es lectura de archivos (como EJ-N6.8 en U-N6.3) y anotarlo.

**H2 · P2 · L239-L246, L211.** «las cuatro capas de arriba, las que agrega este Dockerfile (las de abajo son de la imagen `aspnet`)» es inexacto: la quinta, `WORKDIR /app` (8,19 kB, `SALIDA.md` paso 4), también es de este Dockerfile, y L211 lo cuenta como paso de la etapa final. **Dirección:** «las cinco de arriba» y sumar la línea al tramo.

**H3 · P2 · 026 línea 11 · L438-L445, L461-L466, L278-L284.** Los bloques de los pasos 6, 7 y 8 no traen la espera que trae `correr.sh` (`esperar`, L11-L13): quien copia el bloque cae en `curl: (56)`, como la primera corrida. En el paso 8, la orden (`curl -s … | grep -o '<h1>…'`) no es la de `SALIDA.md` y no muestra el 200 ni el `<title>` que el texto da por resultado. **Dirección:** poner en cada bloque la orden de espera y, en el 8, las órdenes de `SALIDA.md` (`curl -o … -w "HTTP %{http_code}"` y el `grep` de título y h1).

**H4 · P2 · M5 · L194, L211, L300.** «sin caché»: la primera construcción ya trae `WORKDIR /src CACHED` (`SALIDA.md`, #5). «En la segunda corrida … todos los pasos dicen `CACHED`» no tiene captura (la salida completa trae los pasos 1-2 de la primera), y «si cambia sólo un `.cs`, Docker reusa las capas hasta el `restore`» no se corrió ni tiene cita. La pregunta 2 se apoya en eso. **Dirección:** «de la primera corrida»; capturar la segunda construcción y una con un `.cs` tocado (pendiente de corrida), o citar la página oficial de caché de Docker; mientras tanto, SIN VERIFICAR.

**H5 · P2 · L17, L284, L478.** El prerrequisito dice que U-N4.1 da «el panel Blazor que se empaqueta», pero se empaqueta el Panel de EJ-N3.16, que es la plantilla (`Home.razor`, «Hello, world!»). El novato busca la página de U-N4.1. **Dirección:** U-N4.1 enseña el panel; aquí va el proyecto Panel de EJ-N3.16 (sólo `Contracts`, todavía de plantilla). Que más adelante se empaquete un panel de la cadena EJ-N4.x lo decide la presidencia.

**H6 · P3 · PL §7 (calificativos) · L248.** «un usuario que no es `root` necesita uno que no lo sea» omite «in some environments» de la fuente («Running as a non-root user requires the use of a non-privileged port in some environments»). **Dirección:** «en algunos entornos».

**H7 · P3 · V-NOV · L187-L276, L429-L458.** Los pasos van 1, 2, 3, 4, 5, 8 en T-N6.4.1 y 0, 6, 7 en T-N6.4.2, y el «paso 0» de la guía (copiar el `.env`) no es el paso 0 de `SALIDA.md` (el motor). **Dirección:** una línea en la apertura: «los números son los de `SALIDA.md`»; a la copia del `.env`, otro nombre («antes del paso 6»).

**H8 · P3 · 026 línea 4 · L265-L271.** El tramo de `dotnet build` corta las cuatro líneas finales del mensaje y pega `[rc 155]` como si siguiera. **Dirección:** marcar el corte con `…`.

**H9 · P3 · G2 · L509, L546.** «`Development` … muestra la traza de los errores a quien llame» sale del comentario de `TSD/compose.yaml:L12`, no de una fuente oficial, y no lleva ancla. **Dirección:** anclar a `L12` como «el laboratorio avisa», o SIN VERIFICAR hasta citar la documentación de ASP.NET Core.

**H10 · P3 · G4 (lectura crítica, umbral PROPUESTA, PP-2; no aprueba ni rechaza) · L56, L390.** Con el concepto oculto, la 3.ª pregunta de T-N6.4.1 pide dos conceptos a la vez (contexto y `.dockerignore`) y «construcción» adelanta «contexto de construcción»; la 3.ª de T-N6.4.2 («¿quién puede leer el valor…?») no lleva a un concepto con nombre sino a una propiedad. **Dirección:** partir la primera, o preguntar por el límite («¿qué carpeta ve `COPY`…?»); reformular la segunda hacia el concepto (alcance de la variable o almacén de secretos como vecino).

**H11 · P3 · E4 entre pares (`TR` §3) · L295-L308, L482-L495.** Ninguna pregunta pone a un compañero a construir la imagen desde su clon, sin SDK, como pide E4 (L76). **Dirección:** una pregunta de producción: «un compañero clona el repositorio en otra computadora sin SDK: ¿qué necesita (Docker, red hacia nuget.org, las dos imágenes base) y con qué tres órdenes comprueba que su imagen es la tuya?», *Pista:* apertura, precondiciones; parte 4, pasos 1, 3 y 5.

**H12 · P3 · 026 línea 5; PL §5.2, parte 4 · L548, L24.** En las Fuentes de T-N6.4.2, Lab-Documentos y *Build context* vuelven completos, con URL y fecha; van por sigla. «Dónde» de EJ-N6.10 no tiene revisión: el ejemplo está sin commit (`RG@822ea31`). **Dirección:** acortar; la revisión la pone la presidencia al hacer el commit.

**Largo (026, líneas 12 y 13):** H2, H3, H8 y H11 suman ≈ 900 caracteres. T-N6.4.1 queda en ≈ 26.600, por encima del P90; el motivo es M4, que la escritura ya declaró. No pasa de 30.000.
