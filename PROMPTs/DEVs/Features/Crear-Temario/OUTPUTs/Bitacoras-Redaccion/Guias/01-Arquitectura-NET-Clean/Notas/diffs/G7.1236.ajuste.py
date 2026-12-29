#!/usr/bin/env python3
"""Fase 1236, grupo G7 (U-N4.1, U-N4.9): ajuste mecánico, pistas y siglas internas.

Cada cambio es un reemplazo literal con la cantidad de apariciones esperada; si no
coincide, el script se detiene sin escribir. Los bloques de código no se tocan: el
script comprueba que el texto de todos los bloques ``` quede igual.
Uso: ajuste.py <carpeta G1>
"""
import re
import sys
from pathlib import Path

MR_SIGLAS = (
    " Los escenarios (E1 a E7) y los contextos (C1 a C5; C1 es el método, tradicional, B, "
    "o con SDD, C) son los del [marco de referencia](#mr-escenarios)<!-- etapa 6 --> "
    "([contextos](#mr-contextos)<!-- etapa 6 -->)."
)

U41 = [
    # siglas internas: anclas de la bitácora a comentario
    ("Marca PPS: esencial (`PC:L231`)",
     "Marca PPS: esencial (Plan de Trabajo de la PPS, §2.4, «Panel web»)<!-- etapa 6: PC:L231 -->", 1),
    ("no funciona sin conexión» (`PC:L231`). Esta unidad",
     "no funciona sin conexión» (§2.4)<!-- etapa 6: PC:L231 -->. Esta unidad", 1),
    ("en el cliente web (C2). Es la primera unidad del panel",
     "en el cliente web (C2)." + MR_SIGLAS + " Es la primera unidad del panel", 1),
    ("levanta desde cero» (`PA:L239`): EJ-N4.1",
     "levanta desde cero» (Anexo B)<!-- etapa 6: PA:L239 -->: EJ-N4.1", 1),
    ("(la fila de la unidad pide «DoD 4», `ART:L842`)",
     "(la fila de la unidad en el temario pide «DoD 4»<!-- etapa 6: ART:L842 -->)", 1),
    ("«una prueba de identificación» (`ART:L234`):",
     "«una prueba de identificación»<!-- etapa 6: ART:L234 -->:", 1),
    ("el Plan lo dice del panel, «no funciona sin conexión» (`PC:L231`);",
     "el Plan lo dice del panel, «no funciona sin conexión» (§2.4)<!-- etapa 6: PC:L231 -->;", 1),
    ("el panel «no funciona sin conexión» (`PC:L231`), y la captura",
     "el panel «no funciona sin conexión» (Plan, §2.4)<!-- etapa 6: PC:L231 -->, y la captura", 1),
    ("responde la pregunta de `DOC-UX:L389`, «En Blazor Server, ¿está definido qué ve el usuario y qué conserva ante una caída del circuito?»,",
     "responde la pregunta de la guía de UX de Lab-Documentos, «En Blazor Server, ¿está definido qué ve el usuario y qué conserva ante una caída del circuito?»<!-- etapa 6: DOC-UX:L389 -->,", 1),
    ("El binding, el tercer elemento del tema (`ART:L857`),",
     "El binding, el tercer elemento que el temario le da al tema<!-- etapa 6: ART:L857 -->,", 1),
    ("y el componente sólo existe dentro de otro (`ART` §5.1.5, T-N4.1.2).",
     "y el componente sólo existe dentro de otro (lo dice el temario<!-- etapa 6: ART §5.1.5, T-N4.1.2 -->).", 1),
    # versión y entorno: forma corta después de la primera
    ("que genera la plantilla del SDK 10.0.403 (la copia",
     "que genera la plantilla del SDK (la copia", 1),
    ("en el `blazor.web.js` que sirve el SDK 10.0.403 (200.645 bytes",
     "en el `blazor.web.js` que sirve el SDK (200.645 bytes", 1),
    # fuentes: la segunda vez del capítulo, por sigla
    ("- Microsoft Learn, *ASP.NET Core Blazor render modes* (`MS-RM`), https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Render mode propagation», «Render mode inheritance», «Apply a render mode to a component definition».",
     "- `MS-RM` (cita completa en [T-N4.1.1](#t-n4-1-1), «Fuentes»): «Render mode propagation», «Render mode inheritance», «Apply a render mode to a component definition».", 1),
    ("- `Ejemplos/01-Clean/EJ-N4.1-Pagina-Interactive-Server/SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).",
     "- `SALIDA.md` de EJ-N4.1 (ver [T-N4.1.1](#t-n4-1-1), «Fuentes»).", 1),
    # pistas, T-N4.1.1
    ("¿qué buscás en el HTML que manda el servidor y qué línea mirás primero en la página y en `App.razor`?\n",
     "¿qué buscás en el HTML que manda el servidor y qué línea mirás primero en la página y en `App.razor`?\n"
     "  *Pista:* [T-N4.1.1, parte 4](#t-n4-1-1): la marca que deja el servidor y la falla provocada 1 de EJ-N4.1; para `App.razor`, la falla 1 de EJ-N4.2.\n", 1),
    ("¿cómo sabés por el mensaje cuál de las dos mitades de `Program.cs` falta?\n",
     "¿cómo sabés por el mensaje cuál de las dos mitades de `Program.cs` falta?\n"
     "  *Pista:* [T-N4.1.1, parte 4](#t-n4-1-1): la falla 2 de EJ-N4.1, la falla 3 de EJ-N4.2 y el párrafo que compara sus dos mensajes.\n", 1),
    ("- ¿Dónde se declara el modo para toda la aplicación, y por qué no en `App`?\n",
     "- ¿Dónde se declara el modo para toda la aplicación, y por qué no en `App`?\n"
     "  *Pista:* [T-N4.1.1, parte 2](#t-n4-1-1), la tercera pregunta y su «qué no es».\n", 1),
    ("qué ve la persona si el servidor se reinició mientras tanto (`DOC-UX:L389`)?\n",
     "qué ve la persona si el servidor se reinició mientras tanto?<!-- etapa 6: DOC-UX:L389 -->\n"
     "  *Pista:* [T-N4.1.1, parte 2](#t-n4-1-1), la cuarta pregunta, y la corrida de EJ-N4.4 en un navegador, al final de la parte 4.\n", 1),
    # pistas, T-N4.1.2
    ("¿Quién decide qué pasa con ese evento?\n",
     "¿Quién decide qué pasa con ese evento?\n"
     "  *Pista:* [T-N4.1.2, parte 2](#t-n4-1-2), la primera pregunta y su «qué no es»; la fila del tramo de la parte 4 es el modelo.\n", 1),
    ("si lo usan dos páginas distintas, y cómo lo cambiás?\n",
     "si lo usan dos páginas distintas, y cómo lo cambiás?\n"
     "  *Pista:* [T-N4.1.2, parte 2](#t-n4-1-2), «Un componente que decide», y la primera fila de la parte 6.\n", 1),
    ("- ¿Qué layout envuelve a la página de los tramos, y en qué archivo se declara su ruta?\n",
     "- ¿Qué layout envuelve a la página de los tramos, y en qué archivo se declara su ruta?\n"
     "  *Pista:* [T-N4.1.2, parte 2](#t-n4-1-2), el término «Layout»; la ruta, en la página de EJ-N4.1 ([T-N4.1.1, parte 4](#t-n4-1-1)).\n", 1),
]

U49 = [
    # siglas internas
    ("Marca PPS: esencial (`PC:L178`; `PC:L231`)",
     "Marca PPS: esencial (Plan de Trabajo de la PPS, §2.3, «Compromiso», y §2.4, «Panel web»)<!-- etapa 6: PC:L178; PC:L231 -->", 1),
    ("«API y panel en contenedores con pruebas contra base real», `PC:L178`)",
     "«API y panel en contenedores con pruebas contra base real», §2.3<!-- etapa 6: PC:L178 -->)", 1),
    ("conectado al navegador» (`PC:L231`):",
     "conectado al navegador» (§2.4)<!-- etapa 6: PC:L231 -->:", 1),
    ("(C2) y necesita un lugar donde poner cada pantalla nueva antes de escribirla.",
     "(C2) y necesita un lugar donde poner cada pantalla nueva antes de escribirla." + MR_SIGLAS, 1),
    ("y el sistema levanta desde cero» (`PA:L239`).",
     "y el sistema levanta desde cero» (Anexo B)<!-- etapa 6: PA:L239 -->.", 1),
    ("como en el esqueleto de punta a punta de I1.",
     "como en el esqueleto de punta a punta del incremento I1 ([incrementos](#mr-incrementos)<!-- etapa 6 -->).", 1),
    ("«el menú horizontal abre por clic y por foco, nunca sólo por hover» (`ART` §5.1, T-N4.9.1).",
     "«el menú horizontal abre por clic y por foco, nunca sólo por hover»<!-- etapa 6: ART §5.1.5, T-N4.9.1 -->.", 1),
    ("«lo pasa una página con `style=\"color:#c00\"`» (`ART` §5.1, U-N4.9).",
     "«lo pasa una página con `style=\"color:#c00\"`»<!-- etapa 6: ART §5.1.5, U-N4.9 -->.", 1),
    ("el foco visible (`ART` §5.1, U-N4.9, R2).",
     "el foco visible<!-- etapa 6: ART §5.1.5, U-N4.9, R2 -->.", 1),
    # fecha de consulta: una sola vez, en «Fuentes»
    ("«Keyboard Users», actualizada el 13 de abril de 2026, consultada el 2026-12-09).",
     "«Keyboard Users», actualizada el 13 de abril de 2026).", 1),
    ("actualizada el 10 de noviembre de 2026, consultada el 2026-12-09).",
     "actualizada el 10 de noviembre de 2026).", 1),
    # versión y entorno: forma corta
    ("y el SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`.",
     "y el SDK o la imagen de las precondiciones de EJ-N4.19 ([apertura](#u-n4-9)).", 1),
    # fuentes: la segunda vez, por sigla
    ("- Microsoft Learn, *ASP.NET Core Blazor navigation*, https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Enhanced navigation and form handling».",
     "- Microsoft Learn, *ASP.NET Core Blazor navigation* (`MS-NAV`), https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Enhanced navigation and form handling».", 1),
    ("- Microsoft Learn, *ASP.NET Core Blazor navigation*, https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «NavLink component».",
     "- `MS-NAV` (cita completa en [T-N4.9.1](#t-n4-9-1), «Fuentes»): «NavLink component».", 1),
    ("- `Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/README.md` y `SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).\n\n<a id=\"t-n4-9-3\">",
     "- `README.md` y `SALIDA.md` de EJ-N4.19 (ver [T-N4.9.1](#t-n4-9-1), «Fuentes»).\n\n<a id=\"t-n4-9-3\">", 1),
    ("- `Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/README.md` y `SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).\n- `Directory.Packages.props`",
     "- `README.md` y `SALIDA.md` de EJ-N4.19 (ver [T-N4.9.1](#t-n4-9-1), «Fuentes»).\n- `Directory.Packages.props`", 1),
    # pistas, T-N4.9.1
    ("Si una acción sólo sirve en «Tramos», ¿dónde va?\n",
     "Si una acción sólo sirve en «Tramos», ¿dónde va?\n"
     "  *Pista:* [T-N4.9.1, parte 2](#t-n4-9-1), la primera pregunta y su «qué no es»; la cabecera, en [T-N4.9.3, parte 2](#t-n4-9-3).\n", 1),
    ("decí qué parte de `Navegacion.razor` lo hace y qué prueba lo sostiene.\n",
     "decí qué parte de `Navegacion.razor` lo hace y qué prueba lo sostiene.\n"
     "  *Pista:* [T-N4.9.1, parte 2](#t-n4-9-1), la segunda pregunta, y las pruebas `El_menu_horizontal_…` de `NavegacionTests.cs` (parte 4). El recorrido con Tab se responde con la corrida de EJ-N4.19 en un navegador (`SALIDA.md`, «En un navegador», bloque 2).\n", 1),
    ("¿Qué cambiás, y qué prueba muestra que el cambio alcanza?\n",
     "¿Qué cambiás, y qué prueba muestra que el cambio alcanza?\n"
     "  *Pista:* [T-N4.9.1, parte 2](#t-n4-9-1), la segunda pregunta y su «qué no es»; la prueba, en `NavegacionTests.cs` (parte 4).\n", 1),
    ("¿Qué pasaría con el tema si se cargara en `OnAfterRenderAsync`?\n",
     "¿Qué pasaría con el tema si se cargara en `OnAfterRenderAsync`?\n"
     "  *Pista:* [T-N4.9.1, parte 4](#t-n4-9-1), el párrafo de `tema.js` y la falla provocada; el orden del `<head>`, en la cuarta pregunta de la parte 2.\n", 1),
    # pistas, T-N4.9.2
    ("y por qué «Inicio» sí lo lleva?\n",
     "y por qué «Inicio» sí lo lleva?\n"
     "  *Pista:* [T-N4.9.2, parte 2](#t-n4-9-2), la primera pregunta (las dos comparaciones de `NavLink`), y la falla provocada de la parte 4; «Inicio», en `Navegacion.razor` ([T-N4.9.1, parte 4](#t-n4-9-1)).\n", 1),
    ("¿Qué parte de tu respuesta sale de una regla de CSS y qué parte comprobaste en una pantalla?\n",
     "¿Qué parte de tu respuesta sale de una regla de CSS y qué parte comprobaste en una pantalla?\n"
     "  *Pista:* [T-N4.9.2, parte 2](#t-n4-9-2), la tercera pregunta, y las reglas de `panel.css` al final de la parte 4. Lo que se ve en pantalla se responde con la corrida de EJ-N4.19 en un navegador (`SALIDA.md`, «En un navegador», bloques 6 y 7).\n", 1),
    ("¿qué archivo tocás, y en qué tres lugares del panel aparece?\n",
     "¿qué archivo tocás, y en qué tres lugares del panel aparece?\n"
     "  *Pista:* [T-N4.9.2, parte 2](#t-n4-9-2), la segunda pregunta, y `MapaDeNavegacion.cs` en la parte 4.\n", 1),
    ("¿Qué prueba de EJ-N4.19 lo atrapa?\n",
     "¿Qué prueba de EJ-N4.19 lo atrapa?\n"
     "  *Pista:* [T-N4.9.2, parte 4](#t-n4-9-2), `CascaronTests.cs` y la falla provocada; la primera fila de la parte 6.\n", 1),
    # pistas, T-N4.9.3
    ("¿qué faltaba en la hoja, y a quién se lo pedís?\n",
     "¿qué faltaba en la hoja, y a quién se lo pedís?\n"
     "  *Pista:* [T-N4.9.3, parte 2](#t-n4-9-3), las dos preguntas; `ListaDeTramos.razor` (parte 4) es el modelo, y `HojaTests.cs` lo mide con las órdenes de «Cómo se corre».\n", 1),
    ("¿Qué dos cosas más mirás antes de aceptarla, y con qué prueba?\n",
     "¿Qué dos cosas más mirás antes de aceptarla, y con qué prueba?\n"
     "  *Pista:* [T-N4.9.3, parte 2](#t-n4-9-3), la segunda pregunta, y la falla provocada del atributo `style` en la parte 4.\n", 1),
    ("y por qué está deshabilitado en EJ-N4.19?\n",
     "y por qué está deshabilitado en EJ-N4.19?\n"
     "  *Pista:* [T-N4.9.3, parte 2](#t-n4-9-3), la primera pregunta.\n", 1),
    ("En el detalle de un tramo que no existe, ¿qué cambia del patrón, y qué no?\n",
     "En el detalle de un tramo que no existe, ¿qué cambia del patrón, y qué no?\n"
     "  *Pista:* `TramoDetalle.razor` y las cuatro zonas de cada ruta, en [T-N4.9.3, parte 4](#t-n4-9-3); la fila E1 de la parte 3.\n", 1),
]


def bloques(t):
    return re.findall(r"^[ \t]*```.*?^[ \t]*```", t, flags=re.M | re.S)


def aplicar(ruta, cambios):
    t0 = ruta.read_text(encoding="utf-8")
    t = t0
    for viejo, nuevo, n in cambios:
        c = t.count(viejo)
        if c != n:
            sys.exit(f"{ruta.name}: se esperaban {n} y hay {c}: {viejo[:70]!r}")
        t = t.replace(viejo, nuevo)
    if bloques(t) != bloques(t0):
        sys.exit(f"{ruta.name}: cambió un bloque de código")
    ruta.write_text(t, encoding="utf-8")
    print(f"{ruta.name}: {len(t0)} -> {len(t)} caracteres ({len(t) - len(t0):+d})")


if __name__ == "__main__":
    g1 = Path(sys.argv[1])
    aplicar(g1 / "U-N4.1.md", U41)
    aplicar(g1 / "U-N4.9.md", U49)
