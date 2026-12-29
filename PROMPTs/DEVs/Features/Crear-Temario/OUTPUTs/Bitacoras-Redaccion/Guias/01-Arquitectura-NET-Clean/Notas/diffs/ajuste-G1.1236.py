#!/usr/bin/env python3
"""Fase 1236, grupo G1 (U-N1.0, U-N1.9, U-N1.1): ajuste mecánico, pistas, órdenes y siglas.

Cada reemplazo es exacto y se exige que aparezca la cantidad de veces indicada.
Uso: ajuste.py <carpeta G1>
"""
import re
import sys
from pathlib import Path

G1 = Path(sys.argv[1])
MARCO = "[marco de referencia](#mr-escenarios)<!-- etapa 6 -->"
SIGLAS = f"los escenarios E1 a E7 y los contextos C1 a C5 están en el {MARCO}"


def P(texto):
    return f"\n  - *Pista:* {texto}"


def reemplazar(txt, viejo, nuevo, veces=1):
    n = txt.count(viejo)
    if n != veces:
        raise SystemExit(f"esperaba {veces} y hay {n}: {viejo[:90]!r}")
    return txt.replace(viejo, nuevo)


def en_tramo(txt, desde, hasta, patron, nuevo, veces):
    i = txt.index(desde)
    j = txt.index(hasta, i)
    tramo, n = re.subn(patron, nuevo, txt[i:j])
    if n != veces:
        raise SystemExit(f"esperaba {veces} y hay {n} en el tramo {desde!r}: {patron!r}")
    return txt[:i] + tramo + txt[j:]


# ---------------------------------------------------------------- U-N1.0
def u_n1_0(t):
    # siglas, la primera vez del capítulo
    t = reemplazar(t, "(E1, alcance C3). Conviene leerla",
                   f"(escenario E1, contexto C3; {SIGLAS}). Conviene leerla")
    t = reemplazar(t, "(`ART` §5.1.2, evaluación de U-N1.0:",
                   "(temario de las guías, `ART` §5.1.2, evaluación de U-N1.0:")
    # fuentes: la fecha queda en «Fuentes» de T-N1.0.2 (la apertura no tiene «Fuentes»: sus fechas quedan)
    t = en_tramo(t, '<a id="t-n1-0-2"></a>', "#### 5. Preguntas guía\n\n- En `CodigoDeTramo.Crear`",
                 r"\), consultado el 2026-12-09\)", "))", 11)
    t = reemplazar(t, "(https://www.nuget.org/packages/NUnit/4.3.2), consultado el 2026-12-09; la estable",
                   "(https://www.nuget.org/packages/NUnit/4.3.2); la estable")
    t = reemplazar(t, "Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (`ARQ`), L549, L993, L2739 y L2782;",
                   "`ARQ` (Lab-Documentos, revisión `19fa5b9`), L549, L993, L2739 y L2782; del mismo repositorio,")
    # órdenes: la copia y las corridas de los ejercicios (SALIDA-Ejercicios-CSharp.md, pasos 0, 3 y 4)
    t = reemplazar(t, "un salto de versión mayor que el caso no adoptó).\n\n**Ejercicio 1: excepción.**",
                   "un salto de versión mayor que el caso no adoptó).\n\n"
                   "La copia y las corridas, como las hizo la salida (pasos 0 y 3), desde la raíz del repositorio de guías y con el SDK de `global.json`. "
                   "La copia lleva `global.json` y `Directory.Packages.props`, de donde salen la versión del SDK y las de los paquetes:\n\n"
                   "```bash\n"
                   "mkdir -p /tmp/w/Ejemplos/01-Clean && cp global.json Directory.Packages.props /tmp/w/ \\\n"
                   "  && cp -r Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo /tmp/w/Ejemplos/01-Clean/\n"
                   "cd /tmp/w/Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo\n"
                   "dotnet test tests/EJ-N1.13.Tramos.Domain.Tests          # antes de escribir: 21 en verde\n"
                   "# con los dos archivos escritos: 23 en verde, cada una con su nombre\n"
                   "dotnet test tests/EJ-N1.13.Tramos.Domain.Tests --logger \"console;verbosity=normal\"\n"
                   "```\n\n"
                   "**Ejercicio 1: excepción.**")
    t = reemplazar(t, "cambiá `Is.EqualTo(1)` por `Is.EqualTo(2)` y corré `dotnet test`:",
                   "cambiá `Is.EqualTo(1)` por `Is.EqualTo(2)` y corré `dotnet test tests/EJ-N1.13.Tramos.Domain.Tests --filter \"FullyQualifiedName~IncompletosTests\"`:")
    # pistas T-N1.0.1
    q = "- ¿Qué concepto de C# necesita la unidad que sigue, y en qué línea del código del tramo lo vas a ver?"
    t = reemplazar(t, q, q + P("la tabla de [T-N1.0.1, parte 4](#t-n1-0-1), columnas «Qué unidad lo necesita» y «En el código del tramo»."))
    q = "pero que el constructor sea privado es una decisión de diseño."
    t = reemplazar(t, q, q + P("el «Qué no es» de [T-N1.0.1, parte 2](#t-n1-0-1); el constructor privado, en [T-N1.1.3, parte 2](#t-n1-1-3)."))
    q = "¿Cómo decidís si lo estudiás ahora o cuando aparezca?"
    t = reemplazar(t, q, q + P("el párrafo que sigue a la tabla de [T-N1.0.1, parte 4](#t-n1-0-1) y el «Qué no es» de la parte 2."))
    q = "Entonces la tabla te sirve sólo como mapa de dónde está cada cosa en el código del caso."
    t = reemplazar(t, q, q + P("la ficha de [T-N1.0.1, parte 7](#t-n1-0-1): un «lo escribo» en cada fila."))
    # pistas T-N1.0.2
    q = "- En `CodigoDeTramo.Crear`, ¿qué línea rechaza un código mal formado, y qué rasgo del lenguaje usa para avisarlo?"
    t = reemplazar(t, q, q + P("el primer bloque de [T-N1.0.2, parte 2](#t-n1-0-2); el archivo entero está en [T-N1.1.3, parte 4](#t-n1-1-3)."))
    q = "¿Qué línea de `Tramo.cs` lo frena, y por qué hace falta?"
    t = reemplazar(t, q, q + P("el bloque del `enum` en [T-N1.0.2, parte 2](#t-n1-0-2), con su «Qué no es»."))
    q = "- ¿Qué diferencia hay entre el `=>` de `LongitudKm` y el de `t => t.Id == id`?"
    t = reemplazar(t, q, q + P("el «Qué no es» del bloque de la lambda, en [T-N1.0.2, parte 2](#t-n1-0-2)."))
    q = "Se estudia cuando aparezca, con la plantilla del anexo."
    t = reemplazar(t, q, q + P("las filas «no aparecen» de [T-N1.0.1, parte 4](#t-n1-0-1) y la plantilla de [T-N1.0.2, parte 7](#t-n1-0-2)."))
    return t


# ---------------------------------------------------------------- U-N1.1
def u_n1_1(t):
    t = reemplazar(t, "(E1, alcance C3), con C# básico",
                   f"(escenario E1, contexto C3; {SIGLAS}), con C# básico")
    t = reemplazar(t, "de [T-N1.1.2](#t-n1-1-2) (`ART` §5.1.2).",
                   "de [T-N1.1.2](#t-n1-1-2) (temario de las guías, `ART` §5.1.2).")
    t = reemplazar(t, "se usa con una sola orden, `dotnet`, desde la terminal (`ARQ` §1.1).",
                   "se usa con una sola orden, `dotnet`, desde la terminal (la guía de arquitectura .NET de Lab-Documentos, `ARQ`, §1.1).")
    # fuentes: fecha sólo en «Fuentes»; después de la primera, la forma corta
    t = reemplazar(t, "(https://learn.microsoft.com/en-us/dotnet/core/tools/global-json), consultado el 2026-12-09)",
                   "(https://learn.microsoft.com/en-us/dotnet/core/tools/global-json))")
    t = reemplazar(t, "(https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core), consultada el 2026-12-09)",
                   "(https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core))")
    t = reemplazar(t, "(Microsoft Learn, *global.json overview*, 2026-12-09)", "(*global.json overview*)", 3)
    t = reemplazar(t, "(las cuatro citas, Microsoft Learn, *global.json overview*, 2026-12-09)",
                   "(las cuatro citas, *global.json overview*)")
    t = reemplazar(t, "comments», Microsoft Learn, *global.json overview*, 2026-12-09)",
                   "comments», *global.json overview*)")
    t = reemplazar(t, "(https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive), consultado el 2026-12-08)",
                   "(https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive))")
    t = reemplazar(t, "([Microsoft Learn, *The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive), 2026-12-08)",
                   "([*The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive))")
    t = reemplazar(t, "(https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated), 2026-12-08)",
                   "(https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated))")
    t = en_tramo(t, '<a id="t-n1-1-3"></a>', "#### 3. Aplicación por escenario",
                 r"\), consultado el 2026-12-09\)", "))", 4)
    t = reemplazar(t, "`ARQ` §1.1 a §1.6, en [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (versión 2.5.0, revisión `19fa5b9`), con las capturas",
                   "`ARQ` §1.1 a §1.6 ([hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`), con las capturas")
    t = reemplazar(t, "`ARQ` §3.1 y Anexo D, en [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (versión 2.5.0, revisión `19fa5b9`);",
                   "`ARQ` §3.1 y Anexo D ([hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`);")
    # versión y entorno: forma corta después de la primera del capítulo
    t = reemplazar(t, "(EJ-N1.12, paso 4, SDK 10.0.403)", "(EJ-N1.12, paso 4)")
    # órdenes: el docker run de EJ-N1.1 (SALIDA.md, «Cómo se corre»)
    t = reemplazar(t, "(la orden `docker run` está en la `SALIDA.md` de EJ-N1.1)",
                   "(la orden `docker run` está en [T-N1.1.2, parte 4](#t-n1-1-2))")
    t = reemplazar(t, "desde EJ-N1.11, el código de la guía usa el formato del diccionario.\n\n```bash\ndotnet --version",
                   "desde EJ-N1.11, el código de la guía usa el formato del diccionario.\n\n"
                   "Sin el SDK instalado, la corrida entera se reproduce con la orden de la `SALIDA.md`, desde la raíz del repositorio de guías, "
                   "con el guion de la corrida 2 guardado como `ej-n1-1.sh` (está en la misma `SALIDA.md`, «El guion de la corrida 2»); el repositorio se monta sólo para leer:\n\n"
                   "```bash\n"
                   "docker run --rm -v \"$PWD\":/src:ro -w /tmp \\\n"
                   "  --user \"$(id -u):$(id -g)\" -e HOME=/tmp \\\n"
                   "  mcr.microsoft.com/dotnet/sdk:10.0.403 \\\n"
                   "  bash -c \"$(cat ej-n1-1.sh)\"\n"
                   "```\n\n"
                   "Paso a paso, con el SDK instalado:\n\n"
                   "```bash\ndotnet --version")
    # pistas T-N1.1.1
    q = "¿qué dos órdenes le pedís que corra en la raíz del repositorio, y qué tienen que mostrar?"
    t = reemplazar(t, q, q + P("el resultado esperado de [T-N1.1.1, parte 4](#t-n1-1-1) y el párrafo que lo sigue."))
    q = "¿qué SDK va a usar cada integrante, y qué queda fijo?"
    t = reemplazar(t, q, q + P("el campo `rollForward` en [T-N1.1.1, parte 4](#t-n1-1-1) y los antipatrones de la parte 6."))
    q = "- ¿Qué página y qué fecha mirás antes de proponer pasar a otra versión de .NET?"
    t = reemplazar(t, q, q + P("la primera pregunta de [T-N1.1.1, parte 2](#t-n1-1-1) y su «Qué no es»."))
    q = "you typically want to specify an acceptable range for the SDK version» (*global.json overview*)."
    t = reemplazar(t, q, q + P("la fila E4 de [T-N1.1.1, parte 3](#t-n1-1-1)."))
    # pistas T-N1.1.2
    q = "- ¿Qué proyecto se compila primero, y cómo lo ves en la salida de `dotnet build`?"
    t = reemplazar(t, q, q + P("el resultado esperado de [T-N1.1.2, parte 4](#t-n1-1-2)."))
    q = "¿qué archivo abrís primero, y qué buscás en él?"
    t = reemplazar(t, q, q + P("«La falla provocada» de [T-N1.1.2, parte 4](#t-n1-1-2) y la tercera pregunta de la parte 2."))
    q = "- ¿Por qué una orden que terminó con código 0 puede no haber hecho lo que pediste?"
    t = reemplazar(t, q, q + P("la «Trampa» de [T-N1.1.2, parte 4](#t-n1-1-2)."))
    q = "si no hay nada que impedir, no aporta (`ARQ` §1.6)."
    t = reemplazar(t, q, q + P("la fila E7 de [T-N1.1.2, parte 3](#t-n1-1-2)."))
    # pistas T-N1.1.3
    q = "¿dónde buscás el código que de verdad guarda un bacheo?"
    t = reemplazar(t, q, q + P("el comentario de `ITramoRepository` en [T-N1.1.3, parte 4](#t-n1-1-3) y la interfaz de la parte 2."))
    q = "¿qué te dice eso de cómo está declarado su tipo?"
    t = reemplazar(t, q, q + P("el segundo bloque de [T-N1.1.3, parte 2](#t-n1-1-3) y la prueba de `CodigoDeTramo` en la parte 4."))
    q = "¿qué camino abre, y qué regla deja de estar garantizada?"
    t = reemplazar(t, q, q + P("el tercer bloque de [T-N1.1.3, parte 2](#t-n1-1-3); las reglas de `Crear`, en [U-N1.4](#u-n1-4)."))
    q = "se escribe como clase o `record` simple (criterio de esta guía)."
    t = reemplazar(t, q, q + P("las preguntas de la plantilla de [T-N1.1.3, parte 7](#t-n1-1-3)."))
    return t


# ---------------------------------------------------------------- U-N1.9
def u_n1_9(t):
    # siglas: la apertura y el cierre se leen como dos capítulos (2 y 10)
    t = reemplazar(t, "para el panel web (C2). También quien llega",
                   f"para el panel web (C2; {SIGLAS}). También quien llega")
    t = reemplazar(t, "Viene de [U-N1.9](#u-n1-9); se lee después de [U-N1.5](#u-n1-5).",
                   f"Viene de [U-N1.9](#u-n1-9); se lee después de [U-N1.5](#u-n1-5). Los escenarios E1 a E7 y los contextos C1 a C5 están en el {MARCO}.")
    # fuentes: cita completa la primera vez de cada capítulo; fecha sólo en «Fuentes»
    t = reemplazar(t, "(Microsoft, `MS`, «What are layers?»)",
                   "(Microsoft Learn, *Common web application architectures*, `MS`, «What are layers?»)")
    t = reemplazar(t, "(`MS`, «Infrastructure»)",
                   "(Microsoft Learn, *Common web application architectures*, `MS`, «Infrastructure»)")
    t = reemplazar(t, "(https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html), consultado el 2026-12-09)",
                   "(https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html))")
    t = reemplazar(t, "(https://martinfowler.com/eaaCatalog/transactionScript.html), consultado el 2026-12-09)",
                   "(https://martinfowler.com/eaaCatalog/transactionScript.html))")
    t = reemplazar(t, "(https://martinfowler.com/eaaCatalog/domainModel.html), consultado el 2026-12-09)",
                   "(https://martinfowler.com/eaaCatalog/domainModel.html))")
    t = reemplazar(t, "**Fuentes.** Microsoft Learn, [*Common web application architectures*](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures) (`MS`), apartados «All-in-one applications» y «Traditional \"N-Layer\" architecture applications», consultado el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09): [`ARQ`]",
                   "**Fuentes.** [`MS`](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures), apartados «All-in-one applications» y «Traditional \"N-Layer\" architecture applications». [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos): [`ARQ`]")
    t = reemplazar(t, "consultados el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09), revisión `19fa5b9`: [`ARQ`]",
                   "consultados el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`: [`ARQ`]")
    # versión y entorno
    t = reemplazar(t, "El de la corrida del 2026-12-09, con el SDK 10.0.403 y la base `postgis/postgis:18-3.7` (su huella, el *digest*, es",
                   "El de la corrida del 2026-12-09, con el SDK y la base de las precondiciones (la huella de la base, el *digest*, es")
    # órdenes: pasos 3 a 7 de EJ-N1.17 (SALIDA.md, tabla y líneas «$»)
    t = reemplazar(t, "Se comprueba reproduciendo los pasos 5 y 7 de su `SALIDA.md`, o leyéndolos allí,",
                   "Se comprueba reproduciendo los pasos 5 y 7 de su `SALIDA.md` (las órdenes, en [T-N1.9.2, parte 4](#t-n1-9-2)), o leyéndolos allí,")
    cn = "ConnectionStrings__TramosPruebas=\"Host=localhost;Port=5433;Database=tramos_pruebas;Username=postgres;Password=guias\" \\\n"
    t = reemplazar(t, "\n\nPaso 3, las siete reglas contra PostgreSQL (las líneas que escribe cada prueba):",
                   "\n\nLas órdenes de los pasos 3 a 7 son las de `SALIDA.md`. Se escriben dentro del contenedor del SDK, abierto como en la apertura pero con `bash` al final en lugar de `dotnet test …` "
                   "(`SALIDA.md`, «Cómo se abren los contenedores»), con la base lista y el ejemplo compilado (paso 1, `dotnet build EJ-N1.17-Alta-Esquema-Clasico.slnx`):\n\n"
                   "```bash\n"
                   "# paso 3: las siete reglas, contra PostgreSQL\n"
                   "dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --no-build --filter \"FullyQualifiedName~ReglasDelAltaConBaseTests\" --logger \"console;verbosity=detailed\"\n"
                   "# paso 4: el listado en JSON\n"
                   "dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --no-build --filter \"FullyQualifiedName~PantallaConBaseTests\" --logger \"console;verbosity=detailed\"\n"
                   "# paso 5: la misma conexión, en el puerto 5433, donde no hay base\n"
                   + cn +
                   "  dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --no-build --filter \"FullyQualifiedName~ReglasDelAltaConBaseTests\"\n"
                   "# paso 6: las siete de EJ-N1.13, con la misma conexión apagada\n"
                   + cn +
                   "  dotnet test ../EJ-N1.13-Alta-De-Tramo/EJ-N1.13-Alta-De-Tramo.slnx --filter \"FullyQualifiedName~AltaDeTramoHandlerTests\"\n"
                   "# paso 7: con public string? NotaInterna { get; set; } sumada al final de Models/Tramo.cs\n"
                   "dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --filter \"FullyQualifiedName~PantallaConBaseTests\" --logger \"console;verbosity=detailed\"\n"
                   "```\n\n"
                   "Después del paso 7, la propiedad se quita, como en la salida.\n\n"
                   "Paso 3, las siete reglas contra PostgreSQL (las líneas que escribe cada prueba):")
    # pistas T-N1.9.1
    t = reemplazar(t, "¿cómo sabés a qué capa pertenece una clase sin mirar en qué carpeta está? (Mirá qué recibe en su constructor y a quién llama.)",
                   "¿cómo sabés a qué capa pertenece una clase sin mirar en qué carpeta está?"
                   + P("mirá qué recibe en su constructor y a quién llama; el primer bloque y el diagrama de [T-N1.9.1, parte 2](#t-n1-9-1)."))
    q = "¿qué archivos de EJ-N1.17 tenés que tocar, y en qué capa está cada uno?"
    t = reemplazar(t, q, q + P("«Qué anotar», punto 3, en [T-N1.9.1, parte 4](#t-n1-9-1)."))
    t = reemplazar(t, "no pudiera usar `TramosContext` directamente? (La respuesta empieza en [T-N1.1.2](#t-n1-1-2).)",
                   "no pudiera usar `TramosContext` directamente?"
                   + P("la referencia de proyecto, en [T-N1.1.2, parte 2](#t-n1-1-2), y el segundo bloque de [T-N1.9.1, parte 2](#t-n1-9-1)."))
    q = "el esquema no es un problema que haya que resolver ([T-N1.7.1](#t-n1-7-1))."
    t = reemplazar(t, q, q + P("las filas «No aplica» de [T-N1.9.1, parte 3](#t-n1-9-1)."))
    # pistas T-N1.9.2 (la primera daba las líneas: pasan a la pista, que dice dónde están)
    t = reemplazar(t, "sacaras la referencia a la capa de datos? (En EJ-N1.17: L10, L22, L26 y L34 de `TramoService.cs`.)",
                   "sacaras la referencia a la capa de datos?"
                   + P("la fila P1 de la tabla de [T-N1.9.2, parte 2](#t-n1-9-2), y lo que pasa en L07, en la parte 4."))
    q = "¿Qué campo de la tabla aparece hoy en la pantalla sin que nadie lo haya decidido, y cuál de ellos no debería salir sin sesión?"
    t = reemplazar(t, q, q + P("el bloque P3 de [T-N1.9.2, parte 2](#t-n1-9-2) y el listado de los pasos 4 y 7, en la parte 4."))
    q = "¿Qué tenés que levantar en EJ-N1.17, y qué en EJ-N1.13?"
    t = reemplazar(t, q, q + P("el bloque P2 de [T-N1.9.2, parte 2](#t-n1-9-2) y los pasos 5 y 6, en la parte 4."))
    q = "¿Por qué caminos de entrada se cumple y por cuáles no?"
    t = reemplazar(t, q, q + P("el bloque P4 de [T-N1.9.2, parte 2](#t-n1-9-2) y su lista."))
    q = "las cuatro problemáticas existen, pero su costo todavía no aparece (`ARQ` §7.6; [T-N1.7.1](#t-n1-7-1))."
    t = reemplazar(t, q, q + P("«Qué no son: problemas de siempre», en [T-N1.9.2, parte 2](#t-n1-9-2)."))
    # pistas T-N1.9.3 (la cuarta daba la respuesta: pasa a la pista)
    q = "¿Qué pregunta harías para decidir si sobra una?"
    t = reemplazar(t, q, q + P("el command y el request de [T-N1.9.3, parte 4](#t-n1-9-3), con la tabla de la parte 2."))
    q = "Nombrá uno por fila de la tabla."
    t = reemplazar(t, q, q + P("la tabla de EJ-N1.17 en [T-N1.9.3, parte 4](#t-n1-9-3)."))
    q = "¿Qué pregunta le hacés, y qué dice el caso de estudio de ese dato?"
    t = reemplazar(t, q, q + P("la fila «¿Qué se le promete al consumidor?» de [T-N1.9.3, parte 2](#t-n1-9-3) y el bloque P3 de [T-N1.9.2, parte 2](#t-n1-9-2)."))
    t = reemplazar(t, "si para saberlo hay que preguntarle a la base? (La respuesta está en [T-N1.5.2](#t-n1-5-2): la pregunta es del caso de uso; la consulta, de un puerto.)",
                   "si para saberlo hay que preguntarle a la base?"
                   + P("[T-N1.5.2](#t-n1-5-2), y «Los puertos», en [T-N1.9.3, parte 2](#t-n1-9-3)."))
    q = "una sola clase responde bien las preguntas que existen, y separar sería ceremonia (`ARQ` §7.6)."
    t = reemplazar(t, q, q + P("las filas «No aplica» de [T-N1.9.3, parte 3](#t-n1-9-3) y [T-N1.7.1](#t-n1-7-1)."))
    # pistas T-N1.9.4
    q = "¿Qué pregunta le hacés, y a qué clase va?"
    t = reemplazar(t, q, q + P("la fila del código en la tabla «El ejercicio» de [T-N1.9.4, parte 4](#t-n1-9-4); las preguntas, en [T-N1.9.3, parte 2](#t-n1-9-3)."))
    q = "¿Dónde vive eso en EJ-N1.13, y por qué ahí?"
    t = reemplazar(t, q, q + P("el handler de [T-N1.9.4, parte 4](#t-n1-9-4) y `CodigoDeTramo` en [T-N1.1.3, parte 4](#t-n1-1-3)."))
    q = "¿Cuántos casos de uso salen, y qué regla preguntarías primero si vale siempre o sólo en la baja?"
    t = reemplazar(t, q, q + P("el primer bloque de [T-N1.9.4, parte 2](#t-n1-9-4) y los cuatro pasos de EJ-N1.18, en la parte 7."))
    q = "¿Qué le pedís que muestre?"
    t = reemplazar(t, q, q + P("el «Qué no es» del primer bloque de [T-N1.9.4, parte 2](#t-n1-9-4) y el diagrama de la parte 4."))
    q = "el *Transaction Script* es la organización correcta, y traducirlo sería ceremonia (`ARQ` §7.6; [T-N1.7.1](#t-n1-7-1))."
    t = reemplazar(t, q, q + P("el segundo bloque de [T-N1.9.4, parte 2](#t-n1-9-4)."))
    return t


for nombre, f in (("U-N1.0.md", u_n1_0), ("U-N1.1.md", u_n1_1), ("U-N1.9.md", u_n1_9)):
    p = G1 / nombre
    p.write_text(f(p.read_text(encoding="utf-8")), encoding="utf-8")
    print("ajustado", nombre)
