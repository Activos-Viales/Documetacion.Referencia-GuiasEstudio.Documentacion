#!/usr/bin/env python3
"""Fase 1236, grupo G5 (U-N2.8, U-N2.4, U-N2.5, U-N2.6): ajuste de la carta 031 §1.

Uso: python3 -I ajuste.py <carpeta-G1>
Toca sólo el texto fuera de los bloques de código. Cada cambio se cuenta y se informa.
"""
import re
import sys
from pathlib import Path

G1 = Path(sys.argv[1])
CAPS = ["U-N2.4", "U-N2.5", "U-N2.6", "U-N2.8"]
cuenta = {}

def anota(cap, clave, n=1):
    cuenta.setdefault(cap, {}).setdefault(clave, 0)
    cuenta[cap][clave] += n

# ---------------------------------------------------------------- siglas (§1.4)
REMISION = (" Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia:"
            " [escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->.")
SIGLAS = {
    "U-N2.5": [("(escenarios E1 y E2)", "(escenarios E1 y E2: el alta del tramo y la del bacheo)")],
    "U-N2.6": [
        ("(anexos, L228; `ART` §5.1.3, ficha de U-N2.6)",
         "(anexos, L228; temario, ficha de U-N2.6<!-- etapa 6: `ART` §5.1.3 -->)"),
        ("(`DET` §3.6, «Metodología»: «B y C no difieren»). Con C, la especificación",
         "(temario, detalle del núcleo, «Metodología»: «B y C no difieren»<!-- etapa 6: `DET` §3.6 -->). Con C, la especificación"),
        ("(`DET` §3.6, «Metodología»: «B y C no difieren»). Con C, la comparación",
         "(temario, detalle del núcleo, «Metodología»<!-- etapa 6: `DET` §3.6 -->). Con C, la comparación"),
    ],
}

# ---------------------------------------------------------------- órdenes (§1.3)
ORDENES_N24 = '''**Cómo se corre** (los pasos 6, 7, 9 y 13 que pide «Qué deja», con las órdenes de `SALIDA.md`: «Qué se corrió» y la línea `$` de cada paso). Los tres contenedores, desde la raíz del repositorio de guías; la base deja los datos en memoria (se borran al pararla), y el usuario y la clave son ILUSTRATIVOS:

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-9-pg -e POSTGRES_PASSWORD=guias \\
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-9-pg -v "$PWD":/repo \\
  -w /repo/Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla \\
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \\
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \\
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# psql, con la misma imagen de la base, en su red (paso 13)
docker run --rm -it --network container:ej-n2-9-pg -v "$PWD":/repo \\
  -w /repo/Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla \\
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e PGPASSWORD=guias postgis/postgis:18-3.7 bash

# al terminar
docker stop ej-n2-9-pg
```

En el contenedor del SDK, en la carpeta del ejemplo:

```bash
dotnet tool restore
dotnet build EJ-N2.9-Catalogo-Y-Semilla.slnx
# pasos 6 y 7: la misma orden, dos veces
dotnet ef database update --project src/EJ-N2.9.Tramos.Infrastructure --startup-project src/EJ-N2.9.Tramos.WebAPI --no-build
dotnet ef database update --project src/EJ-N2.9.Tramos.Infrastructure --startup-project src/EJ-N2.9.Tramos.WebAPI --no-build
# paso 8: el script que aplica el paso 13
dotnet ef migrations script --idempotent --output idempotente.sql --project src/EJ-N2.9.Tramos.Infrastructure \\
  --startup-project src/EJ-N2.9.Tramos.WebAPI --no-build
# paso 9: las pruebas con base, con su salida
dotnet test tests/EJ-N2.9.Tramos.Infrastructure.Tests/EJ-N2.9.Tramos.Infrastructure.Tests.csproj --no-build \\
  --filter "Category=Base" --logger "console;verbosity=detailed"
```

En el contenedor de `psql` (paso 13): una base nueva, el script dos veces y el conteo después de cada una:

```bash
psql -h localhost -U postgres -c "CREATE DATABASE tramos_script"
psql -h localhost -U postgres -d tramos_script -v ON_ERROR_STOP=1 -q -f idempotente.sql
psql -h localhost -U postgres -d tramos_script -c 'SELECT (SELECT count(*) FROM "Superficies") AS superficies, (SELECT count(*) FROM "EstadosDeBacheo") AS estados, (SELECT count(*) FROM "TiposDeActivo") AS tipos, (SELECT count(*) FROM "Zonas") AS zonas, (SELECT count(*) FROM "Rutas") AS rutas, (SELECT count(*) FROM "Tramos") AS tramos, (SELECT count(*) FROM "__EFMigrationsHistory") AS migraciones'
psql -h localhost -U postgres -d tramos_script -v ON_ERROR_STOP=1 -q -f idempotente.sql
psql -h localhost -U postgres -d tramos_script -c 'SELECT (SELECT count(*) FROM "Superficies") AS superficies, (SELECT count(*) FROM "EstadosDeBacheo") AS estados, (SELECT count(*) FROM "TiposDeActivo") AS tipos, (SELECT count(*) FROM "Zonas") AS zonas, (SELECT count(*) FROM "Rutas") AS rutas, (SELECT count(*) FROM "Tramos") AS tramos, (SELECT count(*) FROM "__EFMigrationsHistory") AS migraciones'
```

'''

ORDENES_N25 = '''
**Cómo se corre** (los pasos 3, 7 y 8 que pide «Qué deja», con las órdenes de `SALIDA.md`: «Qué se corrió» y la línea `$` de cada paso). Los dos contenedores, desde la raíz del repositorio de guías; la base deja los datos en memoria (se borran al pararla), y el usuario y la clave son ILUSTRATIVOS:

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-11-pg -e POSTGRES_PASSWORD=guias \\
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-11-pg -v "$PWD":/repo \\
  -w /repo/Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja \\
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \\
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \\
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n2-11-pg
```

En el contenedor del SDK, en la carpeta del ejemplo. `SALIDA.md` muestra las órdenes sin las comillas del filtro y del registrador; se escriben con ellas:

```bash
dotnet tool restore
dotnet build
# paso 3: el SQL de Trazabilidad, leído antes de aplicarlo
dotnet ef migrations script Inicial Trazabilidad --project src/EJ-N2.11.Tramos.Infrastructure \\
  --startup-project src/EJ-N2.11.Tramos.WebAPI --no-build
# paso 7: las pruebas de Infrastructure que no piden base, con su salida
dotnet test tests/EJ-N2.11.Tramos.Infrastructure.Tests --no-build --filter "FullyQualifiedName~Migracion" \\
  --logger "console;verbosity=detailed" -nologo
# paso 8: las pruebas de la trazabilidad, con base y con su salida
dotnet test tests/EJ-N2.11.Tramos.Infrastructure.Tests --no-build --filter "FullyQualifiedName~TrazabilidadTests" \\
  --logger "console;verbosity=detailed" -nologo
```

La base `tramos` de las precondiciones se crea y se migra con `dotnet ef database update --project src/EJ-N2.11.Tramos.Infrastructure --startup-project src/EJ-N2.11.Tramos.WebAPI` (paso 5, orden del `README.md` del ejemplo); las pruebas del paso 8 no la usan: cada una crea y borra `tramos_pruebas`.
'''

INSERCIONES = {
    "U-N2.4": ("antes", "El ejemplo no usa `UseSeeding` ni `UseAsyncSeeding`, y no midió", ORDENES_N24),
    "U-N2.5": ("despues", "**EJ-N2.11, la trazabilidad (AC; ver la apertura).**", ORDENES_N25),
}

# ---------------------------------------------------------------- pistas (§1.2)
def P(sec, texto):
    return sec, texto

PISTAS = {
 "U-N2.4": [
  ("¿Qué pasa si aplico dos veces las migraciones con la semilla?",
   "*Pista:* «Aplicar dos veces, por las tres vías», en [T-N2.4.1, parte 4](#t-n2-4-1), y el segundo bloque de la parte 2 (quién decide qué se aplica). Lo de la fila borrada del historial no se corrió: se razona con el SQL de «Leer antes de aplicar»."),
  ("¿Por qué la semilla no va en `UseSeeding` si aplico con script?",
   "*Pista:* «Criterio de esta guía, y una diferencia con Microsoft», en [T-N2.4.1, parte 2](#t-n2-4-1), y el script idempotente de la parte 4."),
  ("En una revisión llega una migración con un `InsertData` de 5.000 filas",
   "*Pista:* el límite de Microsoft que cierra el segundo bloque de [T-N2.4.1, parte 2](#t-n2-4-1); qué guarda la instantánea, en [T-N2.3.1](#t-n2-3-1)."),
  ("Corregiste a mano, en la base, la descripción de un valor sembrado.",
   "*Pista:* el mismo límite de [T-N2.4.1, parte 2](#t-n2-4-1), y «Contraste: cambiar la descripción» en [T-N2.4.2, parte 4](#t-n2-4-2) (paso 11)."),
  ("¿Cuándo no aplica? Cuando los datos dependen de la base o los genera ella",
   "*Pista:* «Criterio de esta guía, y una diferencia con Microsoft», en [T-N2.4.1, parte 2](#t-n2-4-1)."),
  ("¿Qué valor del bacheo rechaza la base, y dónde está escrito?",
   "*Pista:* «Falla provocada 1», en [T-N2.4.2, parte 4](#t-n2-4-2) (paso 9), y el primer bloque de la parte 2."),
  ("¿Qué pasa con los datos si cambio el código de un valor?",
   "*Pista:* el segundo bloque de [T-N2.4.2, parte 2](#t-n2-4-2) y «Falla provocada 2» en la parte 4 (paso 10). La migración que traduce códigos no está en la guía: se razona con esa falla."),
  ("El organismo pide llamar «Bacheado» a «Reparado».",
   "*Pista:* el párrafo del `enum` en [T-N2.4.2, parte 2](#t-n2-4-2) y los puntos clave de la parte 6 (pasos 11 y 15)."),
  ("Un compañero propone guardar el estado como texto",
   "*Pista:* «El contraste: guardar el texto en vez del código», en [T-N2.4.2, parte 2](#t-n2-4-2), y EJ-N2.15 en la parte 4."),
  ("¿Cuándo no aplica? Cuando la lista no es cerrada",
   "*Pista:* el primer bloque de [T-N2.4.2, parte 2](#t-n2-4-2) y el límite de Microsoft en [T-N2.4.1, parte 2](#t-n2-4-1)."),
  ("¿De dónde sale la primera ruta?",
   "*Pista:* el primer bloque de [T-N2.4.3, parte 2](#t-n2-4-3)."),
  ("¿Qué dato sintético reemplaza al real en la guía",
   "*Pista:* el segundo bloque de [T-N2.4.3, parte 2](#t-n2-4-3) y lo que la parte 3 dice de C5."),
  ("Llega la exportación real: 40 rutas y 900 tramos.",
   "*Pista:* no tiene respuesta medida en la guía: se razona con el límite y el «Criterio» de [T-N2.4.1, parte 2](#t-n2-4-1), y con el script de [T-N2.3.2](#t-n2-3-2)."),
  ("Una prueba nueva carga la zona 1 y falla con una clave repetida.",
   "*Pista:* «La semilla choca con los datos de prueba», en [T-N2.4.3, parte 4](#t-n2-4-3), y la tabla de la parte 6."),
  ("¿Cuándo no aplica? Cuando la red ya existe",
   "*Pista:* lo que [T-N2.4.3, parte 3](#t-n2-4-3) dice de C5, y el primer bloque de la parte 2."),
 ],
 "U-N2.5": [
  ("¿Qué fecha vale, la del cliente o la del servidor?",
   "*Pista:* el segundo bloque de [T-N2.5.1, parte 2](#t-n2-5-1) y la prueba de QGIS de la parte 4 (paso 8)."),
  ("¿Qué prueba muestra que nadie firma por otro?",
   "*Pista:* «4. Las pruebas, una por vía» y «Las fallas provocadas», en [T-N2.5.1, parte 4](#t-n2-5-1) (paso 8)."),
  ("Te pasan una base donde la aplicación se conecta como `postgres`.",
   "*Pista:* el aviso ⚠ «El superusuario cuenta como la aplicación», en [T-N2.5.1, parte 4](#t-n2-5-1), y la fila de administración del anexo (parte 7)."),
  ("Un compañero agrega un caso de uso nuevo que modifica tramos.",
   "*Pista:* el último bloque de [T-N2.5.1, parte 2](#t-n2-5-1) (el interceptor) y «Límite: una escritura sin `SaveChanges`» en la parte 4 (paso 13)."),
  ("¿Cuándo no aplica? Cuando a la tabla le escribe una sola vía",
   "*Pista:* el primer bloque de [T-N2.5.1, parte 2](#t-n2-5-1), la parte 3 y los puntos clave de la parte 6."),
  ("¿Qué consulta todavía ve el tramo dado de baja, y por qué?",
   "*Pista:* el segundo bloque de [T-N2.5.2, parte 2](#t-n2-5-2), «La baja contra la base» (parte 4, paso 8) y el anexo de [T-N2.5.1](#t-n2-5-1) para QGIS."),
  ("¿Qué cuenta no puede borrar físicamente",
   "*Pista:* «Falla provocada: la aplicación intenta borrar», en [T-N2.5.2, parte 4](#t-n2-5-2), y la columna «¿Puede borrar?» del anexo de [T-N2.5.1](#t-n2-5-1)."),
  ("Agregás una consulta «tramos de una ruta»",
   "*Pista:* la lista de consultas del anexo de [T-N2.5.2](#t-n2-5-2) (parte 7) y el comentario de `IgnoreQueryFilters` en la parte 4."),
  ("Un tramo se dio de baja por error.",
   "*Pista:* la guía no construye la vuelta atrás: se razona con el dominio de «EJ-N2.11, la baja» ([T-N2.5.2, parte 4](#t-n2-5-2)) y la columna «¿Puede revertir la baja?» del anexo de [T-N2.5.1](#t-n2-5-1)."),
  ("¿Cuándo no aplica? Cuando el dato no tiene valor después de retirado",
   "*Pista:* el primer bloque de [T-N2.5.2, parte 2](#t-n2-5-2) y la parte 3."),
 ],
 "U-N2.6": [
  ("¿Qué trae el volcado que la migración no trae?",
   "*Pista:* el paso 0 y «Qué trae el volcado de texto» (paso 1.7), en [T-N2.6.1, parte 4](#t-n2-6-1), leídos con el tercer bloque de la parte 2."),
  ("¿Cómo sé que el respaldo sirve sin restaurarlo?",
   "*Pista:* «Leer el volcado personalizado sin restaurarlo», en [T-N2.6.1, parte 4](#t-n2-6-1) (paso 1.8), y el segundo bloque de [T-N2.6.2, parte 2](#t-n2-6-2)."),
  ("Un compañero te pasa `tramos.dump`",
   "*Pista:* el tercer bloque de [T-N2.6.1, parte 2](#t-n2-6-1) y «Las cuentas, aparte» en la parte 4 (paso 1.9)."),
  ("¿Cuándo no aplica? Cuando la base no tiene nada que no se pueda volver a crear",
   "*Pista:* la parte 3 de [T-N2.6.1](#t-n2-6-1) y el primer bloque de [T-N2.4.1, parte 2](#t-n2-4-1)."),
  ("¿Qué cuenta necesito para restaurar?",
   "*Pista:* «Con las cuentas creadas antes» y «¿Por qué pudo restaurar la dueña, sin ser superusuario?», en [T-N2.6.2, parte 4](#t-n2-6-2)."),
  ("¿Con qué herramienta restauro cada formato",
   "*Pista:* el segundo bloque de [T-N2.6.2, parte 2](#t-n2-6-2) y «El otro formato» en la parte 4 (paso 3.5)."),
  ("Una restauración terminó con 0.",
   "*Pista:* el segundo bloque de [T-N2.6.2, parte 2](#t-n2-6-2) y la comparación de «Con las cuentas creadas antes», en la parte 4."),
  ("Un compañero restauró sin crear las cuentas",
   "*Pista:* «La falla provocada: sin las cuentas», en [T-N2.6.2, parte 4](#t-n2-6-2) (pasos 2.3 y 2.4), y la comparación del guion 3."),
  ("¿Cuándo no aplica? Cuando la base se puede volver a crear entera",
   "*Pista:* la parte 3 de [T-N2.6.2](#t-n2-6-2) y «Migrar, sembrar y levantar» de EJ-N2.I, en la parte 4."),
 ],
 "U-N2.8": [
  ("¿Qué pasa si corrés `dotnet ef` con otro proyecto de inicio",
   "*Pista:* el segundo bloque de [T-N2.8.1, parte 2](#t-n2-8-1) y «Pasos 3 y 4: dos fallas provocadas» en la parte 4."),
  ("Te pasan un repositorio en el que `dotnet ef --version` da 10.0.16",
   "*Pista:* el primer bloque de [T-N2.8.1, parte 2](#t-n2-8-1), «El manifiesto» y «Paso 1» en la parte 4."),
  ("Una orden terminó con código 0 y una línea `fail:`",
   "*Pista:* «Paso 5: la orden correcta, con una trampa», en [T-N2.8.1, parte 4](#t-n2-8-1)."),
  ("¿Por qué `migrations add` con el modelo sin cambios no da error",
   "*Pista:* «Paso 6: una migración sin cambios», en [T-N2.8.1, parte 4](#t-n2-8-1)."),
  ("¿Cuándo no aplica? Cuando el proyecto no usa migraciones",
   "*Pista:* la parte 3 de [T-N2.8.1](#t-n2-8-1) y [T-N2.3.2](#t-n2-3-2)."),
  ("¿Qué perdés si editás una clase del *scaffold*",
   "*Pista:* el segundo bloque de [T-N2.8.2, parte 2](#t-n2-8-2) y «La falla provocada (paso 10)» en la parte 4."),
  ("Comparás el *scaffold* con tu modelo y en la base hay una columna",
   "*Pista:* el primer bloque de [T-N2.8.2, parte 2](#t-n2-8-2) y «La comparación» en la parte 4 (paso 9)."),
  ("¿Qué tres cosas del modelo del tramo no podés recuperar",
   "*Pista:* «La comparación» en [T-N2.8.2, parte 4](#t-n2-8-2) (paso 9) y el párrafo que la sigue."),
  ("¿Cómo escribís la orden para que la clave de la base no quede",
   "*Pista:* la orden del *scaffold* en [T-N2.8.2, parte 4](#t-n2-8-2) (paso 8) y el párrafo que explica sus argumentos."),
  ("¿Cuándo no aplica? Cuando la base la crean sólo tus migraciones",
   "*Pista:* la parte 3 de [T-N2.8.2](#t-n2-8-2) y el párrafo de lo que la base no guarda, en la parte 4."),
  ("¿Qué SQL mandó EF cuando guardé el bacheo",
   "*Pista:* «El bacheo», al final de [T-N2.8.3, parte 4](#t-n2-8-3), que lleva a la salida de EJ-N2.14 en [T-N2.7.2](#t-n2-7-2)."),
  ("Antes de aprobar una migración o un cambio del caso de uso",
   "*Pista:* el primer bloque de [T-N2.8.3, parte 2](#t-n2-8-3) y «1. `LogTo`, sin los valores» en la parte 4 (paso 12)."),
  ("Un compañero sube `EnableSensitiveDataLogging()` sin condición",
   "*Pista:* el segundo bloque de [T-N2.8.3, parte 2](#t-n2-8-3) y el comentario del código de «2. `LogTo` con `EnableSensitiveDataLogging`», en la parte 4."),
  ("¿Por qué el mensaje del choque de zonas no trae el número",
   "*Pista:* «4. Los datos tampoco van en los errores (sin base)», en [T-N2.8.3, parte 4](#t-n2-8-3), y el segundo bloque de la parte 2."),
  ("¿Cuándo no aplica? Cuando lo que querés saber es quién cambió una fila",
   "*Pista:* la parte 3 de [T-N2.8.3](#t-n2-8-3) y [T-N2.5.1](#t-n2-5-1)."),
 ],
}

# ---------------------------------------------------------------- fuentes (§1.1)
INLINE_FECHA = [
    (re.compile(r", consultadas? el \d{4}-\d{2}-\d{2}(?=[);])"), "fecha de consulta en línea"),
    (re.compile(r"(\]\([^)\s]+\)), \d{4}-\d{2}-\d{2}(?=\))"), "fecha suelta en línea"),
    (re.compile(r", `updated_at` \d{4}-\d{2}-\d{2}(?=[,)])"), "updated_at en línea"),
    (re.compile(r"(\(PostgreSQL \d+, \*[^*]+\*(?:, [^()]*?)?), \d{4}-\d{2}-\d{2}(?=\))"), "fecha suelta en línea"),
]
URL = re.compile(r"https?://[^\s)>\]]+")

def procesar(cap):
    ruta = G1 / f"{cap}.md"
    lineas = ruta.read_text(encoding="utf-8").split("\n")
    seccion = None
    en_codigo = False
    en_fuentes = False
    urls_vistas = {}  # url -> sección donde va la cita completa
    for i, l in enumerate(lineas):
        if l.lstrip().startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo:
            continue
        m = re.match(r'<a id="(t-n\d+-\d+-\d+)"></a>', l)
        if m:
            seccion = m.group(1)
        if l.startswith("**Fuentes.**"):
            en_fuentes = True
            continue
        if en_fuentes and not l.startswith("- "):
            en_fuentes = False
        if en_fuentes:
            urls = URL.findall(l)
            if urls and all(u in urls_vistas for u in urls):
                nueva = l
                previa = urls_vistas[urls[0]]
                if re.search(r"\]\(https?://", l):
                    # el destino de un enlace no se toca: sale la fecha y el updated_at
                    nueva = re.sub(r" \(`updated_at` \d{4}-\d{2}-\d{2}\)", "", nueva)
                    nueva = re.sub(r", consultadas? el \d{4}-\d{2}-\d{2}", "", nueva)
                else:
                    # URL visible repetida: pasa a la forma corta, con remisión a la cita completa
                    nueva = re.sub(r": https?://\S+, consultadas? el \d{4}-\d{2}-\d{2}( \([^)]*\))?\.",
                                   f": cita completa en [{tid_de(previa)}](#{previa}), parte 7.", nueva)
                if nueva != l:
                    lineas[i] = nueva
                    anota(cap, "fuente repetida en «Fuentes», forma corta")
            for u in urls:
                urls_vistas.setdefault(u, seccion)
            continue
        if l.startswith("- ") or l.startswith("|"):
            continue
        nueva = l
        for rx, clave in INLINE_FECHA:
            nueva, n = rx.subn(r"\1" if rx.groups else "", nueva)
            if n:
                anota(cap, clave, n)
        lineas[i] = nueva
    texto = "\n".join(lineas)

    # siglas
    for viejo, nuevo in SIGLAS.get(cap, []):
        assert texto.count(viejo) == 1, (cap, viejo)
        texto = texto.replace(viejo, nuevo)
        anota(cap, "sigla interna explicada o llevada a comentario")
    lineas = texto.split("\n")
    i = next(k for k, l in enumerate(lineas) if l.startswith("**Para quién.**"))
    lineas[i] = lineas[i] + REMISION
    anota(cap, "remisión a E1-E7 y C1-C5 del marco")

    # órdenes
    if cap in INSERCIONES:
        modo, ancla, bloque = INSERCIONES[cap]
        k = [n for n, l in enumerate(lineas) if l.startswith(ancla)]
        assert len(k) == 1, (cap, ancla)
        k = k[0]
        nuevas = bloque.rstrip("\n").split("\n") if modo == "despues" else bloque.split("\n")[:-1]
        if modo == "antes":
            lineas[k:k] = nuevas
        else:
            lineas[k + 1:k + 1] = nuevas
        anota(cap, "bloque «Cómo se corre» sumado")

    # pistas
    for prefijo, pista in PISTAS.get(cap, []):
        k = [n for n, l in enumerate(lineas) if l.startswith("- " + prefijo)]
        assert len(k) == 1, (cap, prefijo, len(k))
        lineas.insert(k[0] + 1, "  - " + pista)
        anota(cap, "pista sumada")
    ruta.write_text("\n".join(lineas), encoding="utf-8")

def tid_de(ancla):
    # t-n2-6-1 -> T-N2.6.1
    p = ancla.split("-")
    return f"T-{p[1].upper()}.{p[2]}.{p[3]}"

for cap in CAPS:
    procesar(cap)
for cap in CAPS:
    print(cap, cuenta.get(cap))
