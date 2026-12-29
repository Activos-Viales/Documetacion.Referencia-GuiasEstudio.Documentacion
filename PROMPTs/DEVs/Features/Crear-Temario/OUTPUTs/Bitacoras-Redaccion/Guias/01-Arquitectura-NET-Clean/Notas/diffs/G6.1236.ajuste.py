#!/usr/bin/env python3
"""Fase 1236, grupo G6 (U-N2.9, U-N3.1, U-N3.2): ajuste mecánico, pistas, órdenes y siglas.
Cada reemplazo es exacto y declara cuántas veces aparece; si no coincide, aborta sin escribir."""
import sys, re, pathlib
G1 = pathlib.Path(sys.argv[1])

def P(texto):  # una pista, en la línea siguiente a la pregunta
    return "  *Pista:* " + texto

MR_EC = "los define el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->, [contextos](#mr-contextos)<!-- etapa 6 -->"

EJ_N2_17_CONTENEDORES = '''```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-17-pg -e POSTGRES_PASSWORD=guias -e POSTGRES_DB=contraste \\
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-17-pg -v "$PWD":/repo \\
  -w /repo/Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo \\
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\
  -e "ConnectionStrings__Contraste=Host=localhost;Port=5432;Database=contraste;Username=postgres;Password=guias" \\
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n2-17-pg
```

Adentro del SDK, desde la carpeta del ejemplo:

```bash
dotnet build EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo.slnx
dotnet run --no-build --project src/EJ-N2.17.Contraste
```'''

EJ_N3_3_CONTENEDORES = '''```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n3-3-pg -e POSTGRES_PASSWORD=guias \\
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n3-3-pg -v "$PWD":/repo \\
  -w /repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo \\
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \\
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \\
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n3-3-pg
```

Adentro del SDK, desde la carpeta del ejemplo:'''

CAPS = {}

# ---------------------------------------------------------------- U-N2.9
CAPS["U-N2.9"] = dict(
  reemplazos=[
    # siglas
    ("`ART` §5.1.3, ficha de U-N2.9)", "el temario de las guías (`ART`), §5.1.3, ficha de U-N2.9)", 1, True),
    ("y este capítulo es el contraste que explica qué hace EF por vos.",
     "y este capítulo es el contraste que explica qué hace EF por vos. E1 a E7 son los escenarios del caso y C1 a C5, los contextos que cambian la respuesta; " + MR_EC + ").", 1, False),
    ("» (`PA:L239`), en la parte", "»<!-- etapa 6: PA:L239 -->, en la parte", 1, False),
    ("(`PLAN`, decisión 4: «EF Core en los ejemplos»)", "(decisión 4 del plan de la construcción de las guías: «EF Core en los ejemplos»<!-- etapa 6: PLAN, decisión 4 -->)", 1, False),
    # fuentes
    ("Las cinco páginas son de PostgreSQL 18, consultadas el 2026-12-09.", "Las cinco páginas son de PostgreSQL 18.", 1, False),
    ("**Fuentes.** [PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html), consultado el 2026-12-09; [PostgreSQL 18, *Transaction Isolation*]",
     "**Fuentes.** [PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html); [PostgreSQL 18, *Transaction Isolation*]", 1, False),
    ("`Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/SALIDA.md`, variantes B, B-1 y B-2, revisión `264647b`.",
     "EJ-N2.17, `SALIDA.md`, variantes B, B-1 y B-2.", 1, False),
    ("`Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/SALIDA.md` y `src/EJ-N2.17.Contraste/Base/esquema.sql`, revisión `264647b`;",
     "EJ-N2.17, `SALIDA.md` y `src/EJ-N2.17.Contraste/Base/esquema.sql`;", 1, False),
    # órdenes
    ("revisión `264647b`. Cómo se levantan la base y el SDK en contenedores está en la misma `SALIDA.md`, «Qué se corrió».",
     "revisión `264647b`.\n\nPara correrlo (`SALIDA.md`, «Qué se corrió»), desde la raíz del repo de guías se abren dos contenedores, la base y el SDK; las órdenes que siguen al primer bloque se escriben adentro del segundo. El programa corre las siete variantes, cada una con el código libre y con el repetido:\n\n" + EJ_N2_17_CONTENEDORES, 1, False),
  ],
  # fechas de consulta en el cuerpo: «Fuentes» ya las trae
  fechas_en_cuerpo=", consultado el 2026-12-09",
  pistas={
    "- ¿Qué tres trabajos hace EF Core": "[T-N2.9.1, parte 4](#t-n2-9-1), el párrafo que sigue a los dos DAO; y, en la parte 2, qué hace un ORM y qué deja de hacer el DAO.",
    "- ¿Por qué la variante A deja el bacheo": "la segunda pregunta de la [parte 2](#t-n2-9-1), con su cita de PostgreSQL, y el resultado de la variante A al final de la parte 4.",
    "- Si cambiás el orden de las dos escrituras": "no está corrido en la guía: se razona con la segunda pregunta de la [parte 2](#t-n2-9-1) y el servicio de la variante A de la parte 4, y se responde con la corrida de EJ-N2.17 con las dos llamadas de `AltasConDao.cs` invertidas.",
    "- ¿Qué diferencia hay entre `TramoDao` e `ITramoRepository`": "el «Qué no es» de la primera pregunta de la [parte 2](#t-n2-9-1) y la primera fila de la tabla de la parte 6.",
    "- ¿Cuándo no aplica? Cuando el proyecto usa EF Core, como el caso de estudio: el DAO es el contraste": "la fila E1 de la [parte 3](#t-n2-9-1) y la segunda pregunta de la parte 2.",
    "- ¿Quién confirma si el servicio olvida pasar la transacción?": "el resultado con el código repetido y el párrafo que lo sigue, en la [parte 4](#t-n2-9-2); y la tercera pregunta de la parte 2.",
    "- ¿Qué cambia en la firma de cada método": "las dos firmas están en `BacheoDao`, en [T-N2.9.1, parte 4](#t-n2-9-1); qué significa recibir la transacción, en el párrafo que lee la firma, en la [parte 4](#t-n2-9-2).",
    "- Dada la firma `Task CompletarAsync": "el párrafo que lee la firma de `InsertarAsync`, en la [parte 4](#t-n2-9-2): se aplica igual a esta.",
    "- ¿Por qué el servicio, y no un DAO,": "la primera pregunta de la [parte 2](#t-n2-9-2), y lo que la parte 2 de [T-N2.9.1](#t-n2-9-1) dice que el DAO no sabe.",
    "- ¿Qué tiene que conocer la capa de aplicación": "la segunda pregunta de la [parte 2](#t-n2-9-2), con los `using` de `AltasConDao.cs`, y la regla de dependencia de [T-N1.1.2](#t-n1-1-2)<!-- etapa 6 -->.",
    "- ¿Cuándo no aplica? Cuando el alta escribe una sola vez, y cuando el acceso a datos es EF Core": "la fila E1 de la [parte 3](#t-n2-9-2) y la primera de las tres filas de [T-N2.9.3, parte 2](#t-n2-9-3).",
    "- Para el alta del bacheo del caso de estudio": "los «Puntos clave» de la [parte 6](#t-n2-9-3); la línea del caso de uso, en [T-N2.1.3](#t-n2-1-3).",
    "- ¿Qué tienen en común A, B-2 y C-1": "la tabla de las siete variantes, al final de la [parte 4](#t-n2-9-3), columna «Dónde vive la garantía».",
    "- Si QGIS también completara tramos": "la fila E3 de la [parte 3](#t-n2-9-3) y el «Qué no es» de la parte 2; el costo, en el párrafo que sigue al resultado de D, en la parte 4.",
    "- ¿Qué regla queda escrita dos veces en la variante D": "el párrafo que sigue al resultado de D, en la [parte 4](#t-n2-9-3), y `Bacheo.Crear` y `Tramo.Completar`, en [T-N2.9.1, parte 4](#t-n2-9-1).",
    "- Mirando sólo el registro de C": "el párrafo que sigue al resultado de C y C-1 con el código repetido, en la [parte 4](#t-n2-9-3), y la última fila de la tabla de la parte 6.",
    "- ¿Cuándo no aplica? Cuando el alta escribe una sola vez: cualquier lugar da lo mismo.": "la fila E1 de la [parte 3](#t-n2-9-3) y el «Qué no es» de la parte 2.",
  })

# ---------------------------------------------------------------- U-N3.1
CAPS["U-N3.1"] = dict(
  reemplazos=[
    ("y quien prueba la API ([U-N5.3](#u-n5-3)<!-- etapa 6 -->, guía 2).\n",
     "y quien prueba la API ([U-N5.3](#u-n5-3)<!-- etapa 6 -->, guía 2). E1 a E7 son los escenarios del caso; C1 a C5, los contextos que cambian la respuesta, e I0 a I7, los incrementos en que se construye; " + MR_EC + " e [incrementos](#mr-incrementos)<!-- etapa 6 -->). `ART`, que citan algunas filas, es el temario de las guías.\n", 1, False),
    ("» (`PA:L239`), con las pruebas", "»<!-- etapa 6: PA:L239 -->, con las pruebas", 1, False),
    ("(la API expone el caso de uso, `PA:L239`, punto 3)", "(la API expone el caso de uso, punto 3 de la definición de terminado del Plan de Trabajo<!-- etapa 6: PA:L239 -->)", 1, False),
    # fuentes repetidas en el capítulo: sigla, sin URL ni fecha
    ("IETF, *RFC 9110* (2022), §15.5.1, §15.5.5, §15.5.6, §15.5.21 y §15.6.1, https://www.rfc-editor.org/rfc/rfc9110.html, consultada el 2026-12-09.",
     "IETF, *RFC 9110*, §15.5.1, §15.5.5, §15.5.6, §15.5.21 y §15.6.1.", 1, False),
    ("Microsoft Learn, *Create web APIs with ASP.NET Core*, https://learn.microsoft.com/en-us/aspnet/core/web-api/?view=aspnetcore-10.0, consultada el 2026-12-09.",
     "Microsoft Learn, *Create web APIs with ASP.NET Core*.", 1, False),
    ("`TMIN`, *Minimal APIs y controllers*, Lab-Documentos (público), revisión `19fa5b9`, L38-L40 y L216-L276, https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Minimal-APIs-y-Controllers.md, consultada el 2026-12-09.",
     "`TMIN`, L38-L40 y L216-L276.", 1, False),
    ("`ARQ`, *Guía de arquitectura .NET*, Lab-Documentos (público), revisión `19fa5b9`, L1036, L1155, L2157, L2163 y §7.2 d (L2165-L2176), https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09.",
     "`ARQ`, L1036, L1155, L2157, L2163 y §7.2 d (L2165-L2176).", 1, False),
    # órdenes
    ("Las órdenes, desde la carpeta del ejemplo (cómo levantar la base y el SDK en contenedores está en su `SALIDA.md`, «Qué se corrió»):",
     "Las órdenes. Primero los dos contenedores, desde la raíz del repositorio (`SALIDA.md`, «Qué se corrió»); las que siguen al primer bloque se escriben adentro del segundo:\n\n" + EJ_N3_3_CONTENEDORES, 1, False),
    ("(`dotnet ef database update`, paso 5 de `SALIDA.md`)",
     "(`dotnet ef database update --project src/EJ-N3.3.Tramos.Infrastructure --startup-project src/EJ-N3.3.Tramos.WebAPI --no-build`, paso 5 de `SALIDA.md`)", 1, False),
  ],
  fechas_en_cuerpo=None,
  pistas={
    "- ¿Qué verbo y qué dirección corresponden": "la tercera pregunta de la [parte 2](#t-n3-1-1), en el párrafo que arma el ABM del tramo.",
    "- En un pedido capturado, ¿qué parte nombra": "el pedido de EJ-N3.3 y su «Cómo se lee», en la [parte 4](#t-n3-1-1); el dato, en la cuarta pregunta de la parte 2.",
    "- Te proponen `GET /api/tramos/borrar/7`": "las dos propiedades que cierran la tercera pregunta de la [parte 2](#t-n3-1-1).",
    "- ¿Cuándo no aplica? Cuando los dos lados son el mismo programa": "el «Qué no es» de la primera pregunta de la [parte 2](#t-n3-1-1) y la última pregunta, la del estilo REST.",
    "- ¿Qué parte del código cambia si mañana el panel": "la primera pregunta de la [parte 2](#t-n3-1-2) y su «Qué no es»; y la fila E5 de la parte 3.",
    "- En `LocalidadesController` (EJ-N3.2)": "EJ-N3.2, en la [parte 4](#t-n3-1-2): lo que dice «Para leer, no para copiar».",
    "- Te pasan un controlador con un `if`": "el «Qué no es» de la primera pregunta de la [parte 2](#t-n3-1-2) y la tercera pregunta, con la prueba sin base de [U-N1.5](#u-n1-5)<!-- etapa 6 -->.",
    "- Sin correr nada: si se borra": "«Lo que se provocó», en EJ-N1.20, [parte 4](#t-n3-1-2), y el párrafo «Por qué arranca, si en EJ-N1.22 no arrancaba».",
    "- ¿Cuándo no aplica? Cuando no hay otro programa que llame": "[T-N1.6.3](#t-n1-6-3)<!-- etapa 6 --> para el cliente en el mismo proceso, y la tabla de [T-N3.1.4, parte 2](#t-n3-1-4) para la otra forma.",
    "- ¿Qué devuelve el alta si el tramo ya existe?": "la tabla de rechazos de EJ-N3.3, en la [parte 4](#t-n3-1-3); la segunda mitad, en «Lo que este ejemplo no mide», que la deja SIN VERIFICAR.",
    "- Para cada fila del diccionario del tramo": "la tabla de EJ-N3.3 contra el diccionario, al comienzo de la [parte 4](#t-n3-1-3), y la plantilla de la parte 7.",
    "- Te llega un 500 en una prueba de alta": "la quinta pregunta de la [parte 2](#t-n3-1-3), la falla provocada de EJ-N3.3 en la parte 4 y la última «Trampa» de [T-N3.1.2, parte 4](#t-n3-1-2).",
    "- ¿Por qué un cliente no tendría que decidir nada": "la primera pregunta de la [parte 2](#t-n3-1-3) y los «Antipatrones» de la parte 6.",
    "- ¿Cuándo un rechazo es regla de negocio?": "la segunda y la tercera pregunta de la [parte 2](#t-n3-1-3), y «Por qué el código vacío da 422 y no 400», en la parte 4.",
    "- ¿Cuándo no aplica? Una operación que no puede fallar por el pedido": "la quinta pregunta de la [parte 2](#t-n3-1-3).",
    "- Leé `TMIN:L216-L276`": "el último párrafo de la [parte 4](#t-n3-1-4), que dice qué mirar en `TMIN`, y la tabla de la parte 2.",
    "- Si el alta del tramo se escribiera con `app.MapPost`": "la fila «De dónde salen las dependencias» de la tabla de la [parte 2](#t-n3-1-4), y `GET /capas` en la parte 4.",
    "- ¿Cuándo elegirías Minimal APIs aquí?": "la recomendación de Microsoft y la página que dice cuándo considerar controladores, en la [parte 2](#t-n3-1-4).",
    "- ¿Cuándo no aplica? Cuando el proyecto ya fijó controladores": "el párrafo de C1 de la [parte 3](#t-n3-1-4) y `GET /capas`, en la parte 4.",
    "- ¿Qué llega al cliente si agrego una columna": "el paso 8 de las fallas provocadas, al final de la [parte 4](#t-n3-1-5), y la cuarta pregunta de la parte 2.",
    "- ¿Qué campo del Request decide el usuario": "la segunda pregunta de la [parte 2](#t-n3-1-5) y `AltaDeTramoRequest`, en [T-N3.1.2, parte 4](#t-n3-1-2).",
    "- Para cada campo de `TramoResponse`": "la primera pregunta de la [parte 2](#t-n3-1-5), con la cita de HC-3, y el párrafo de C1 de la parte 3.",
    "- ¿Por qué la compuerta compara el tipo": "el «Qué no es» de la cuarta pregunta de la [parte 2](#t-n3-1-5) y las fallas provocadas de la parte 4.",
    "- ¿Cuándo proyectarías en la consulta": "la tercera pregunta de la [parte 2](#t-n3-1-5) y «Las dos lecturas, en SQL», en la parte 4.",
    "- ¿Cuándo no aplica? Cuando no hay un cliente fuera del proceso": "la primera y la segunda pregunta de la [parte 2](#t-n3-1-5).",
  })

# ---------------------------------------------------------------- U-N3.2
CAPS["U-N3.2"] = dict(
  reemplazos=[
    ("Marca PPS: esencial (`PC:L232`) ·", "Marca PPS: esencial<!-- etapa 6: PC:L232 --> ·", 1, False),
    ("» (`PA:L239`), y con lo que pide", "»<!-- etapa 6: PA:L239 -->, y con lo que pide", 1, False),
    ("«el documento lista cada operación» (`ART` §5.1.4)", "«el documento lista cada operación» (el temario de las guías, `ART` §5.1.4)", 1, False),
    ("y quien verifica el código contra la spec ([U-N8.4](#u-n8-4)<!-- etapa 6 -->, guía 5).\n",
     "y quien verifica el código contra la spec ([U-N8.4](#u-n8-4)<!-- etapa 6 -->, guía 5). E1 a E7 son los escenarios del caso; C1 a C5, los contextos que cambian la respuesta, e I0 a I7, los incrementos en que se construye; " + MR_EC + " e [incrementos](#mr-incrementos)<!-- etapa 6 -->).\n", 1, False),
    # fuentes
    ("publicadas el 2026-12-08 y consultadas el 2026-12-09 (", "publicadas el 2026-12-08 (", 1, False),
    ("OpenAPI Initiative, *OpenAPI Specification v3.1.1*, §4.8.30 «Security Requirement Object», https://spec.openapis.org/oas/v3.1.1.html#security-requirement-object, consultada el 2026-12-09.",
     "OpenAPI Initiative, *OpenAPI Specification v3.1.1*, §4.8.30 «Security Requirement Object».", 1, False),
    ("OpenAPI Initiative, *OpenAPI Specification v3.1.1*, https://spec.openapis.org/oas/v3.1.1.html, consultada el 2026-12-09.",
     "OpenAPI Initiative, *OpenAPI Specification v3.1.1*.", 1, False),
    ("OpenAPI Initiative, *OpenAPI Specification v3.1.1*, §4.8.27 «Security Scheme Object», https://spec.openapis.org/oas/v3.1.1.html#security-scheme-object, consultada el 2026-12-09. Microsoft Learn, *Customize OpenAPI documents* (ASP.NET Core 10.0), https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/customize-openapi?view=aspnetcore-10.0, consultada el 2026-12-09.",
     "OpenAPI Initiative, *OpenAPI Specification v3.1.1*, §4.8.27 «Security Scheme Object». Microsoft Learn, *Customize OpenAPI documents*.", 1, False),
    ("EJ-N3.6, `Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/SALIDA.md`, pasos 3, 4 y 8.", "EJ-N3.6, `SALIDA.md`, pasos 3, 4 y 8.", 1, False),
    ("EJ-N3.6, `Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/SALIDA.md` y `README.md`.", "EJ-N3.6, `SALIDA.md` y `README.md`.", 1, False),
    # la pregunta decía «no se midió»; la parte 2 y la parte 4 de T-N3.2.1 dan la medición (paso 12)
    ("(no se midió en EJ-N3.6)", "(medido en EJ-N3.6, paso 12 de `SALIDA.md`)", 1, False),
  ],
  fechas_en_cuerpo=None,
  pistas={
    "- ¿Lista el documento cada operación": "el documento que imprimió la prueba, en la [parte 4](#t-n3-2-1), contra los `ProducesResponseType` de `TramosController.cs`; y la tercera pregunta de la parte 2.",
    "- ¿Qué prueba falla si el documento deja de publicarse?": "la falla provocada de EJ-N3.6 y la de EJ-N3.5, al final de la [parte 4](#t-n3-2-1), y el «Qué no es» de la cuarta pregunta de la parte 2.",
    "- Agregaste una acción que devuelve 409": "la tercera pregunta de la [parte 2](#t-n3-2-1) y los atributos de `TramosController.cs`, en la parte 4.",
    "- ¿Cuándo no aplica? Cuando nadie fuera del proceso llama a la API": "[T-N1.6.3](#t-n1-6-3)<!-- etapa 6 --> y la tercera pregunta de [T-N3.2.3, parte 2](#t-n3-2-3).",
    "- ¿Qué operaciones del tramo declaran seguridad": "lo que el transformer deja en el documento y los tres pedidos sin token, en la [parte 4](#t-n3-2-2); y la fila E1 de la parte 3.",
    "- Si agregás una acción con `[AllowAnonymous]`": "la tercera pregunta de la [parte 2](#t-n3-2-2) y `SeguridadDeCadaOperacion.cs`, en la parte 4.",
    "- ¿Qué prueba se pone en rojo si alguien borra la política": "la falla provocada de la [parte 4](#t-n3-2-2) y la cuarta pregunta de la parte 2. Quitar el transformer no está corrido: se responde con la corrida de EJ-N3.6 sin `AddOperationTransformer`.",
    "- ¿Cuándo no aplica? Cuando la API no pide credencial a nadie": "EJ-N3.5, en [T-N3.2.1, parte 4](#t-n3-2-1), y la tercera pregunta de la [parte 2](#t-n3-2-2).",
    "- En tu proyecto, ¿qué nace primero?": "la primera pregunta de la [parte 2](#t-n3-2-3) y el párrafo de C1 de la parte 3.",
    "- ¿Qué se rompe si el código cambia y el contrato no?": "la falla provocada del final de la [parte 4](#t-n3-2-3), con la salida de la comparación.",
    "- En B, ¿de dónde se genera el documento": "la primera pregunta de la [parte 2](#t-n3-2-3) y el párrafo de C1 de la parte 3.",
    "- El generado dice «admite null».": "la tercera pregunta de la [parte 2](#t-n3-2-3) y su «Qué no es»; la medición, en el párrafo sobre `DiferenciasSabidas`, [T-N3.2.1, parte 4](#t-n3-2-1).",
    "- ¿Cuándo no aplica? En B no hay spec previa": "el párrafo de C1 de la [parte 3](#t-n3-2-3) y la segunda pregunta de la parte 2.",
    "- ¿Qué responde la API sin token y con token?": "las salidas de `ConYSinTokenTests.cs` y de la página de Scalar, al final de la [parte 4](#t-n3-2-4), con su «Cómo se lee».",
    "- ¿Qué transformer declara el esquema": "`EsquemaBearer.cs` y lo que deja en el documento, en la [parte 4](#t-n3-2-4). Sin registrarlo no está corrido: se responde con la corrida de EJ-N3.6 sin `AddDocumentTransformer<EsquemaBearer>()`.",
    "- ¿Dónde vive la clave del token en tu proyecto?": "la tercera pregunta de la [parte 2](#t-n3-2-4) y la fila E4 de la parte 3; el tema entero, en [U-N3.5](#u-n3-5).",
    "- ¿Cuándo no aplica? Si la API no tiene clientes con token": "la fila E1 de la [parte 3](#t-n3-2-4) y la seguridad declarada de [T-N3.2.2](#t-n3-2-2).",
  })

def aplicar(nombre, cfg, escribir):
    f = G1 / f"{nombre}.md"
    t = f.read_text(encoding="utf-8")
    antes = len(t)
    for viejo, nuevo, n, solo_primero in cfg["reemplazos"]:
        c = t.count(viejo)
        if (solo_primero and c < 1) or (not solo_primero and c != n):
            sys.exit(f"{nombre}: «{viejo[:60]}» aparece {c} veces, se esperaban {n}")
        t = t.replace(viejo, nuevo, 1 if solo_primero else n)
    n_fechas = 0
    if cfg["fechas_en_cuerpo"]:
        lineas = t.split("\n"); fuera = True
        for i, l in enumerate(lineas):
            if l.startswith("```"): fuera = not fuera; continue
            if fuera and not l.startswith("**Fuentes"):
                n_fechas += l.count(cfg["fechas_en_cuerpo"])
                lineas[i] = l.replace(cfg["fechas_en_cuerpo"], "")
        t = "\n".join(lineas)
    # pistas: una por pregunta de la parte 5, debajo de ella
    lineas = t.split("\n"); salida = []; en5 = False; usadas = set(); sin = []
    for l in lineas:
        if l.startswith("#### "): en5 = l.startswith("#### 5. ")
        salida.append(l)
        if en5 and l.startswith("- "):
            claves = [k for k in cfg["pistas"] if l.startswith(k)]
            if len(claves) != 1: sin.append(l[:80]); continue
            k = claves[0]
            if k in usadas: sys.exit(f"{nombre}: clave repetida {k}")
            usadas.add(k); salida.append(P(cfg["pistas"][k]))
    if sin: sys.exit(f"{nombre}: preguntas sin pista: {sin}")
    falta = set(cfg["pistas"]) - usadas
    if falta: sys.exit(f"{nombre}: pistas sin pregunta: {falta}")
    t = "\n".join(salida)
    print(f"{nombre}: antes {antes} caracteres, después {len(t)}; reemplazos {len(cfg['reemplazos'])}; fechas quitadas del cuerpo {n_fechas}; pistas {len(usadas)}")
    if escribir: f.write_text(t, encoding="utf-8")

escribir = "--escribir" in sys.argv
for nombre, cfg in CAPS.items():
    aplicar(nombre, cfg, escribir)
