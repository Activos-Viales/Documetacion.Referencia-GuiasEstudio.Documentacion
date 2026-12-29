#!/usr/bin/env python3
"""Ajuste de la fase 1236 para el grupo G9 (U-N3.5, U-N3.6, U-N3.7, U-N4.2).

Cada reemplazo es exacto y tiene que aparecer las veces declaradas (1 por defecto):
si no, el script se detiene sin escribir nada. No toca bloques de código.
Uso: ajuste_g9.py <carpeta G1>
"""
import sys, os, re

G = sys.argv[1]
OLD_SDK = 'mcr.microsoft.com/dotnet/sdk:10.0.403'

E = {}  # capítulo -> lista de (viejo, nuevo, veces)

# ---------------------------------------------------------------- U-N3.5
MR_EC = '([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 --> del marco de referencia)'
E['U-N3.5'] = [
    # siglas y anclas de la bitácora
    ('Marca PPS: esencial (la cadena de conexión: «Contraseñas fuera del repo», `PA:L262`) ·',
     'Marca PPS: esencial (la cadena de conexión: «Contraseñas fuera del repo»<!-- etapa 6: PA:L262 -->) ·', 1),
    ('están definidos en el marco de referencia (`MR` §2 y §3).',
     'están definidos en el marco de referencia ' + MR_EC.replace(' del marco de referencia', '') + '.', 1),
    ('y el sistema levanta desde cero» (`PA:L239`). Aquí, con las dos pruebas de los secretos de EJ-N3.14 en verde y los pasos 7.4 y 7.5 de su `SALIDA.md` repetidos ante un compañero.',
     'y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->. Aquí, con las dos pruebas de los secretos de EJ-N3.14 en verde y los pasos 7.4 y 7.5 de su `SALIDA.md` repetidos ante un compañero (sus órdenes, en [T-N3.5.2, parte 4](#t-n3-5-2)).', 1),
    ('«Contraseñas fuera del repo» (`PA:L262`), sea algo',
     '«Contraseñas fuera del repo»<!-- etapa 6: PA:L262 -->, sea algo', 1),
    ('el punto 4 de la definición de terminado (`PA:L239`; criterio de esta guía).',
     'el punto 4 de la definición de terminado (criterio de esta guía)<!-- etapa 6: PA:L239 -->.', 1),
    ('librería de mapa» (`PC:L221`).', 'librería de mapa»<!-- etapa 6: PC:L221 -->.', 1),
    ('Marca PPS: la cadena de conexión, esencial (`PA:L262`); la clase',
     'Marca PPS: la cadena de conexión, esencial<!-- etapa 6: PA:L262 -->; la clase', 1),
    # fuentes: completa la primera vez, después la sigla; la consulta, sólo en «Fuentes»
    ('([Microsoft Learn, *Options pattern - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options), consultada el 2026-12-09). En la API',
     '([Microsoft Learn, *Options pattern - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options), actualizada el 2026-12-02; en adelante, *Options pattern*). En la API', 1),
    ('aspnetcore-10.0), actualizada el 2026-12-04, consultada el 2026-12-09; en adelante, *App secrets*)',
     'aspnetcore-10.0), actualizada el 2026-12-04; en adelante, *App secrets*)', 1),
    ('#section-3.5), febrero de 2020, consultado el 2026-12-09). HS256',
     '#section-3.5), febrero de 2020). HS256', 1),
    ('([Spring Boot 4.2.0, *Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html), consultada el 2026-12-09). `application.properties`',
     '([Spring Boot 4.2.0, *Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html); en adelante, *Externalized Configuration*). `application.properties`', 1),
    ('([Microsoft Learn, *Options pattern - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options), actualizada el 2026-12-02, consultada el 2026-12-09; en adelante, *Options pattern*). La clase',
     '([*Options pattern*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options)). La clase', 1),
    ('([Spring Boot 4.2.0, *Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html), «Type-safe Configuration Properties», consultada el 2026-12-09).',
     '([*Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html), «Type-safe Configuration Properties»).', 1),
    ('aspnetcore-10.0), actualizada el 2026-12-03, consultada el 2026-12-09). En `Development`',
     'aspnetcore-10.0), actualizada el 2026-12-03). En `Development`', 1),
    # «Fuentes» de T-N3.5.2: App secrets ya está completa en T-N3.5.1
    ('**Fuentes.** [Microsoft Learn, *Safe storage of app secrets in development*](https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [Spring Boot 4.2.0',
     '**Fuentes.** [*App secrets*](https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets?view=aspnetcore-10.0) (ver [T-N3.5.1](#t-n3-5-1)); [Spring Boot 4.2.0', 1),
    # «Fuentes» de T-N3.5.3: Spring ya está completa en T-N3.5.2
    ('aspnetcore-10.0) (actualizada el 2026-12-03; consultada el 2026-12-09); [Spring Boot 4.2.0, *Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html) (consultada el 2026-12-09);',
     'aspnetcore-10.0) (actualizada el 2026-12-03; consultada el 2026-12-09); [*Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html) (ver [T-N3.5.2](#t-n3-5-2));', 1),
    # la ruta del repositorio de guías, sin la sigla interna RG/
    ('`RG/Ejemplos/', '`Ejemplos/', 5),
    # la orden que faltaba: la base y el SDK, copiadas de «Qué se corrió»
    ('La base corre en un contenedor con la misma contraseña (`-e POSTGRES_PASSWORD="$CLAVE_BASE"`), como en EJ-N3.9; la orden completa está en «Qué se corrió» de `SALIDA.md`.',
     'La base corre en un contenedor con la misma contraseña (`-e POSTGRES_PASSWORD="$CLAVE_BASE"`), como en EJ-N3.9, y el SDK en otro, en la misma red y abierto en la carpeta del ejemplo. Las dos órdenes, desde la raíz del repositorio de guías, copiadas de «Qué se corrió» de `SALIDA.md` (la `CLAVE_BASE` es la misma de arriba; donde va `\'…\'`, la clave del administrador):\n\n'
     '```bash\n'
     'CLAVE_BASE=$(openssl rand -base64 18)     # fuera del repositorio\n'
     'docker run -d --rm --name ej-n3-14-pg -e POSTGRES_PASSWORD="$CLAVE_BASE" \\\n'
     '  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7\n'
     '\n'
     'docker run --rm -it --network container:ej-n3-14-pg -v "$PWD":/repo \\\n'
     '  -w /repo/Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo \\\n'
     '  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\\n'
     '  -e CLAVE_BASE="$CLAVE_BASE" -e CLAVE_ADMIN=\'…\' \\\n'
     '  ' + OLD_SDK + ' bash\n'
     '\n'
     'docker stop ej-n3-14-pg   # al terminar\n'
     '```\n', 1),
]

# ---------------------------------------------------------------- U-N3.6
E['U-N3.6'] = [
    ('están definidos en el marco de referencia (`Marco-De-Referencia.md`, secciones 2 y 3); los usuarios del caso, consulta (nivel 1) y carga (nivel 2), en su sección 4.',
     'están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->); los usuarios del caso, consulta (nivel 1) y carga (nivel 2), en sus [actores](#mr-actores)<!-- etapa 6 -->.', 1),
]

# ---------------------------------------------------------------- U-N3.7
U37 = 'U-N3.7'
E[U37] = [
    ('no nombra ninguno de estos mecanismos (`PC:L178`) y ninguna unidad de la guía la tiene como prerrequisito (`TR-G1` §1, L39-L40). No tiene escenario propio: ninguno de los escenarios E1 a E7 usa estos mecanismos,',
     'no nombra ninguno de estos mecanismos<!-- etapa 6: PC:L178 --> y ninguna unidad de la guía la tiene como prerrequisito<!-- etapa 6: TR-G1 §1, L39-L40 -->. No tiene escenario propio: ninguno de los escenarios E1 a E7 del marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->) usa estos mecanismos,', 1),
    ('(`ART` §5.1.4 no le asigna temas)', '(el temario no le asigna temas<!-- etapa 6: ART §5.1.4 -->)', 1),
    ('«en el servidor» (`PC:L232`); y el compromiso de 60 h entrega «niveles 1 y 2 y fecha y autor desde la aplicación» (`PC:L178`).',
     '«en el servidor»<!-- etapa 6: PC:L232 -->; y el compromiso de 60 h entrega «niveles 1 y 2 y fecha y autor desde la aplicación»<!-- etapa 6: PC:L178 -->.', 1),
    ('El Plan sólo nombra al panel y a la API, con usuarios del sistema de identidad de la plataforma (`PC:L232`).',
     'El Plan sólo nombra al panel y a la API, con usuarios del sistema de identidad de la plataforma<!-- etapa 6: PC:L232 -->.', 1),
    ('«con el sistema de identidad de la plataforma» (`PC:L232`), sin una cuenta',
     '«con el sistema de identidad de la plataforma»<!-- etapa 6: PC:L232 -->, sin una cuenta', 1),
    ('el navegador sólo mantiene la conexión (`PC:L231`).', 'el navegador sólo mantiene la conexión<!-- etapa 6: PC:L231 -->.', 1),
    ('necesitará otro cliente» (`PC:L231`)', 'necesitará otro cliente»<!-- etapa 6: PC:L231 -->', 1),
    ('al final de la hoja de ruta del Plan (`PC:L177`), fuera de las 60 h (`PC:L178`).',
     'al final de la hoja de ruta del Plan<!-- etapa 6: PC:L177 -->, fuera de las 60 h<!-- etapa 6: PC:L178 -->.', 1),
    ('- Plan de Trabajo de la PPS: cuerpo, `PC:L177`, `L178`, `L231` y `L232`, citados arriba.',
     '- Plan de Trabajo de la PPS: el cuerpo (la hoja de ruta, el compromiso de 60 h y la seguridad), citado textual arriba.<!-- etapa 6: PC:L177, L178, L231, L232 -->', 1),
    # pistas
    ('- (Identificación) Elegí una fila y escribí el problema que resuelve sin nombrar el mecanismo; después, decí si el Plan plantea ese problema.\n',
     '- (Identificación) Elegí una fila y escribí el problema que resuelve sin nombrar el mecanismo; después, decí si el Plan plantea ese problema.\n'
     '  *Pista:* la columna «Qué problema resuelve» de «La tabla de reconocimiento» ([U-N3.7](#u-n3-7)), y para el Plan, «El criterio que ordena la tabla».\n', 1),
    ('Si no podés escribir la frase, el mecanismo es sobreingeniería en este caso.\n',
     'Si no podés escribir la frase, el mecanismo es sobreingeniería en este caso.\n'
     '  *Pista:* las columnas «Frase del Plan que haría falta» y «Por qué en el caso todavía no» de la tabla, con el criterio del párrafo que la ordena.\n', 1),
    ('decí en qué fila cae y por qué no es un proveedor de identidad.\n',
     'decí en qué fila cae y por qué no es un proveedor de identidad.\n'
     '  *Pista:* «Dónde cae EJ-N3.7», separando su forma de su protocolo, y la fila del servidor de autenticación independiente.\n', 1),
    ('si el panel llama a la API con una API key o con Client Credentials?\n',
     'si el panel llama a la API con una API key o con Client Credentials?\n'
     '  *Pista:* la columna «Qué no es» de las filas API key y Servicio a servicio, y de dónde sale el autor en [U-N3.6](#u-n3-6).\n', 1),
    ('con el problema observado y la alternativa descartada.\n\n**Cómo se nota',
     'con el problema observado y la alternativa descartada.\n'
     '  *Pista:* la fila «Autenticación en MAUI» y el párrafo que sigue a la tabla, sobre las filas de la misma familia.\n\n**Cómo se nota', 1),
]

# ---------------------------------------------------------------- U-N4.2
def P(t):
    return '\n  *Pista:* ' + t
E['U-N4.2'] = [
    ('Marca PPS: esencial (`ART:L844`)\n', 'Marca PPS: esencial<!-- etapa 6: ART:L844 -->\n', 1),
    ('para el alta del tramo (E1) y, con la misma forma, la del bacheo (E2), cuando un dato llega incompleto o fuera del diccionario (C5).',
     'para el alta del tramo (E1) y, con la misma forma, la del bacheo (E2), cuando un dato llega incompleto o fuera del diccionario (C5). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).', 1),
    ('«criterios de aceptación demostrados ante un compañero» (`PA:L239`; la fila de la unidad pide «DoD 1», `ART:L844`): un compañero',
     '«criterios de aceptación demostrados ante un compañero»<!-- etapa 6: PA:L239; la fila de la unidad pide «DoD 1», ART:L844 -->: un compañero', 1),
    # la orden de las pruebas del flujo, que el compañero corre (SALIDA.md, paso 4)
    ('15 de ellas recorren el flujo sin API, una por rama, y 7 lo recorren contra la API por loopback.',
     '15 de ellas recorren el flujo sin API, una por rama, y 7 lo recorren contra la API por loopback. Las 15 se corren con el SDK, desde la carpeta del ejemplo, sin base ni API: `dotnet test tests/EJ-N4.10.Tramos.Panel.Tests/EJ-N4.10.Tramos.Panel.Tests.csproj --filter "FullyQualifiedName~FlujoDelAlta" --logger "console;verbosity=detailed"` (`SALIDA.md`, paso 4, sin `--no-build` y sin el filtro de la salida).', 1),
    # «Fuentes»: Lab-Documentos, Lab-E2E y MS-FV completos la primera vez
    ('**Fuentes.**\n- Lab-Documentos (repositorio público), https://github.com/hdcm-dev/Lab-Documentos, revisión `19fa5b9`: la guía de UX (`DOC-UX`), `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`, L93, L103, L381; y el contexto `CTX-1`, en `Guides/',
     '**Fuentes.**\n- `DOC-UX` (completa en las «Fuentes» de [T-N4.2.1](#t-n4-2-1)): L93, L103, L381; y el contexto `CTX-1`, en Lab-Documentos, misma revisión, `Guides/', 1),
    ('**Fuentes.**\n- Lab-Documentos (repositorio público), https://github.com/hdcm-dev/Lab-Documentos, revisión `19fa5b9`: la guía de UX (`DOC-UX`), `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`, L105, L387.\n- Lab-E2E.WebBlazor (repositorio público), https://github.com/hdcm-dev/Lab-E2E.WebBlazor, revisión `1f02f40`: `src/',
     '**Fuentes.**\n- `DOC-UX` (completa en las «Fuentes» de [T-N4.2.1](#t-n4-2-1)): L105, L387.\n- Lab-E2E.WebBlazor, revisión `1f02f40` (completa en las «Fuentes» de [T-N4.2.2](#t-n4-2-2)): `src/', 1),
    ('- Microsoft Learn, *ASP.NET Core Blazor forms validation* (`MS-FV`), https://learn.microsoft.com/en-us/aspnet/core/blazor/forms/validation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «When validation runs»',
     '- `MS-FV` (completa en las «Fuentes» de [T-N4.2.2](#t-n4-2-2)): «When validation runs»', 1),
    # pistas de T-N4.2.1
    ('como lo haría el compañero del punto 1 del terminado.',
     'como lo haría el compañero del punto 1 del terminado.' + P('[T-N4.2.1, parte 4](#t-n4-2-1), el párrafo «Cómo se lee contra HC-2», y las pruebas del flujo, una por rama, en [T-N4.2.2, parte 4](#t-n4-2-2).'), 1),
    ('En el alta del tramo, ¿lo cargado se pierde? ¿Hace falta conservarlo?',
     'En el alta del tramo, ¿lo cargado se pierde? ¿Hace falta conservarlo?' + P('las cajas del flujo de la parte 4 dicen qué pasa con lo cargado mientras la página sigue abierta. Volver otro día no lo trata la guía: se decide con HC-2 en `Caso-De-Estudio.md`.'), 1),
    ('¿quien prueba sabe, sólo con el flujo, qué espera ver en cada rama?',
     '¿quien prueba sabe, sólo con el flujo, qué espera ver en cada rama?' + P('el párrafo de `FLU-03` sobre los casos de prueba (EJ-N4.9, parte 4) y la columna «Texto exacto» de la tabla de estados, en [T-N4.2.2, parte 4](#t-n4-2-2).'), 1),
    ('En `FLU-ALTA-TRAMO`, todavía no: ¿qué rama falta?',
     'En `FLU-ALTA-TRAMO`, todavía no: ¿qué rama falta?' + P('«Lo que este flujo no decide», al final de la parte 4, frente al `FLU-03` de EJ-N4.9.'), 1),
    ('el flujo tiene una sola rama y no aporta más que la lista de estados de [T-N4.2.2](#t-n4-2-2).',
     'el flujo tiene una sola rama y no aporta más que la lista de estados de [T-N4.2.2](#t-n4-2-2).' + P('la segunda pregunta de la parte 2: de dónde sale cada rama.'), 1),
    # pistas de T-N4.2.2
    ('Hacé la cuenta con la pantalla del bacheo antes de construirla.',
     'Hacé la cuenta con la pantalla del bacheo antes de construirla.' + P('la cita de `DOC-UX:L103` en la primera pregunta de la parte 2, la columna «Mínimo» de la parte 4 y la fila E2 de la parte 3.'), 1),
    ('¿Qué harías si tu pantalla tuviera que usar ese tipo?',
     '¿Qué harías si tu pantalla tuviera que usar ese tipo?' + P('la tabla de la parte 4 que pone lado a lado el mínimo, `SurfaceState` y `EstadoDelAlta`, y lo que midió la corrida de EJ-N4.3.'), 1),
    ('si las hay, ¿cuál es la combinación imposible?',
     'si las hay, ¿cuál es la combinación imposible?' + P('la segunda pregunta de la parte 2 y la primera fila de la parte 6.'), 1),
    ('Un estado sin salida es una pantalla trabada.',
     'Un estado sin salida es una pantalla trabada.' + P('la columna «Qué lo abandona» de la tabla de estados, en la parte 4, y su campo en la plantilla de la parte 7.'), 1),
    ('el inventario tiene una fila y no hace falta un tipo.',
     'el inventario tiene una fila y no hace falta un tipo.' + P('la primera pregunta de la parte 2: para qué pantallas pide el mínimo sus estados.'), 1),
    # pistas de T-N4.2.3
    ('¿«Progresiva de origen» es el nombre del diccionario del caso? ¿Y «Código»?',
     '¿«Progresiva de origen» es el nombre del diccionario del caso? ¿Y «Código»?' + P('la fila E7 de la parte 3 y las etiquetas de la pantalla en la parte 4; se responde contra el diccionario v1 de `Caso-De-Estudio.md`.'), 1),
    ('¿Qué texto muestra el alta del bacheo cuando el centro rechaza un valor de catálogo, y debajo de qué campo va?',
     '¿Qué texto muestra el alta del bacheo cuando el centro rechaza un valor de catálogo, y debajo de qué campo va?' + P('la fila E2 de la parte 3: se responde con EJ-N4.11, en [U-N4.3](#u-n4-3), y con la segunda pregunta de la parte 2.'), 1),
    ('Tapá la primera: ¿dice qué hacer?',
     'Tapá la primera: ¿dice qué hacer?' + P('la primera pregunta de la parte 2 (las dos mitades de un mensaje) y los textos del alta, en la parte 4.'), 1),
    ('¿Quién escribe el texto de una regla, y qué pasaría si el panel tuviera su propia copia?',
     '¿Quién escribe el texto de una regla, y qué pasaría si el panel tuviera su propia copia?' + P('la segunda pregunta de la parte 2 y «El 422 que nombra su campo», en la parte 4.'), 1),
    ('ahí no hay mensaje de error propio, y lo que falle es del servidor ([U-N4.1](#u-n4-1)).',
     'ahí no hay mensaje de error propio, y lo que falle es del servidor ([U-N4.1](#u-n4-1)).' + P('la primera pregunta de la parte 2: a quién le habla el mensaje y qué puede hacer.'), 1),
]


def fuera_de_codigo(texto, viejo):
    """Cuenta las apariciones de `viejo` fuera de bloques ``` (sin contar las de adentro)."""
    n, pos = 0, 0
    bloques = [(m.start(), m.end()) for m in re.finditer(r'(?ms)^```.*?^```', texto)]
    while True:
        i = texto.find(viejo, pos)
        if i < 0:
            return n
        if not any(a <= i < b for a, b in bloques):
            n += 1
        pos = i + 1


errores = []
nuevos = {}
for cap, reemplazos in E.items():
    ruta = os.path.join(G, cap + '.md')
    t = open(ruta, encoding='utf-8').read()
    for viejo, nuevo, veces in reemplazos:
        total = t.count(viejo)
        fuera = fuera_de_codigo(t, viejo)
        if total != veces or fuera != veces:
            errores.append(f'{cap}: esperaba {veces}, hay {total} ({fuera} fuera de código): {viejo[:90]!r}')
            continue
        t = t.replace(viejo, nuevo)
    nuevos[ruta] = t

if errores:
    print('\n'.join(errores))
    sys.exit(1)
for ruta, t in nuevos.items():
    open(ruta, 'w', encoding='utf-8').write(t)
print('ok:', ', '.join(sorted(E)))
