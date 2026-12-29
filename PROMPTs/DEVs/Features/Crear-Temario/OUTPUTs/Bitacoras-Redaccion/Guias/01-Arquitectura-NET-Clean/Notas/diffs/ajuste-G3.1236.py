#!/usr/bin/env python3
"""Fase 1236, grupo G3: ajuste mecánico, pistas, órdenes y siglas (carta 031 §1).
Uso: falta_g3.py <dir G1> <dir RG> [--aplicar]. Sin --aplicar sólo comprueba."""
import sys, re, pathlib
G1 = pathlib.Path(sys.argv[1]); RG = pathlib.Path(sys.argv[2]); APLICAR = '--aplicar' in sys.argv

REM = ("Los escenarios E1 a E7 y los contextos C1 a C5 de estas tablas son los del marco de referencia "
       "([escenarios](#mr-escenarios) y [contextos](#mr-contextos)): E1, el alta del tramo; E2, el alta del bacheo; "
       "E3, la edición desde QGIS; E4, la demostración en otra computadora; E5, el relevamiento sin señal; "
       "E6, la revisión en oficina; E7, del problema a las tareas. C1 es el método, tradicional (B) o SDD (C) "
       "([las tres líneas](#mr-lineas)); C2, el cliente; C3, el alcance; C4, la superficie del tramo; "
       "C5, el estado de carga del dato.\n\n")
P3 = "#### 3. Aplicación por escenario\n\n"

def salida(ej, desde, hasta):
    """Devuelve las líneas de SALIDA.md entre dos marcas (para copiar el archivo que muestra `cat`)."""
    t = (RG / 'Ejemplos/01-Clean' / ej / 'SALIDA.md').read_text(encoding='utf-8').split('\n')
    i = t.index(desde) + 1
    out = []
    for l in t[i:]:
        if l.startswith('[rc='): break
        out.append(l)
    return '\n'.join(out).rstrip('\n')

ATAJO_INFRA = None; ATAJO_CONTR = None
def cargar_atajos():
    global ATAJO_INFRA, ATAJO_CONTR
    s = (RG / 'Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md').read_text(encoding='utf-8')
    bloques = re.findall(r'\$ cat src/EJ-N1\.11\.Tramos\.Domain/Atajo\.cs\n(.*?)\n\[rc=0\]', s, re.S)
    assert len(bloques) == 2, len(bloques)
    ATAJO_INFRA, ATAJO_CONTR = bloques
    assert 'Infrastructure.Capa' in ATAJO_INFRA and 'Contracts.Capa' in ATAJO_CONTR

cargar_atajos()
DOCKER_11 = ('docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.11-Esqueleto \\\n'
             '  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\\n'
             '  mcr.microsoft.com/dotnet/sdk:10.0.403 bash')
DOCKER_15 = ('docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.15-ADR-Capas/alternativa-carpetas \\\n'
             '  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \\\n'
             '  mcr.microsoft.com/dotnet/sdk:10.0.403 bash')
for ej, d in (('EJ-N1.11-Esqueleto', DOCKER_11), ('EJ-N1.15-ADR-Capas', DOCKER_15)):
    assert d in (RG / 'Ejemplos/01-Clean' / ej / 'SALIDA.md').read_text(encoding='utf-8'), ej
D11 = 'src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj'
ORD = {
 'f2': f'dotnet add {D11} reference src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj\ndotnet build EJ-N1.11-Esqueleto.slnx',
 'f2x': f'dotnet remove {D11} reference src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj\nrm src/EJ-N1.11.Tramos.Domain/Atajo.cs',
 'f3': f'dotnet add {D11} reference src/EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj\ndotnet build EJ-N1.11-Esqueleto.slnx\ndotnet test tests/EJ-N1.11.Tramos.Domain.Tests/EJ-N1.11.Tramos.Domain.Tests.csproj --no-build',
 'f3x': f'dotnet remove {D11} reference src/EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj\nrm src/EJ-N1.11.Tramos.Domain/Atajo.cs\ndotnet test EJ-N1.11-Esqueleto.slnx',
 '15a': 'dotnet build EJ-N1.15-Alternativa-Carpetas.slnx\ndotnet test EJ-N1.15-Alternativa-Carpetas.slnx --no-build',
 '15b': 'rm src/EJ-N1.15.Tramos.Carpetas/Domain/TramoQueSeGuarda.cs\ncp -r ../../EJ-N1.11-Esqueleto /tmp/EJ-N1.11-copia && rm -rf /tmp/EJ-N1.11-copia/src/*/bin /tmp/EJ-N1.11-copia/src/*/obj\ndotnet build /tmp/EJ-N1.11-copia/src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj',
}
s11 = (RG / 'Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md').read_text(encoding='utf-8')
s15 = (RG / 'Ejemplos/01-Clean/EJ-N1.15-ADR-Capas/SALIDA.md').read_text(encoding='utf-8')
for k, v in ORD.items():
    fuente = s15 if k.startswith('15') else s11
    for linea in v.split('\n'):
        assert ('$ ' + linea) in fuente, (k, linea)
def bash(t): return '```bash\n' + t + '\n```'
def cs(t): return '```csharp\n' + t + '\n```'

# (viejo, nuevo, veces)
R = {}
R['U-N1.4.md'] = [
 ("(Plan de Trabajo de la PPS, cuerpo, `01_PLAN-CUERPO.md:L178`: ", "(Plan de Trabajo de la PPS, cuerpo<!-- etapa 6: 01_PLAN-CUERPO.md:L178 -->: ", 1),
 ("(anexos, `02_PLAN-ANEXOS.md:L239`)", "(anexos<!-- etapa 6: 02_PLAN-ANEXOS.md:L239 -->)", 1),
 ("(«diccionario v1», cuerpo, `01_PLAN-CUERPO.md:L339`)", "(«diccionario v1», cuerpo<!-- etapa 6: 01_PLAN-CUERPO.md:L339 -->)", 1),
 ("anexos, `02_PLAN-ANEXOS.md:L206`, en la fila", "anexos<!-- etapa 6: 02_PLAN-ANEXOS.md:L206 -->, en la fila", 1),
 ("(glosario, `05_GLOSARIO-Y-REFERENCIAS.md:L81`)", "(glosario<!-- etapa 6: 05_GLOSARIO-Y-REFERENCIAS.md:L81 -->)", 1),
 ("se completa» (`L83`).", "se completa»<!-- etapa 6: 05_GLOSARIO-Y-REFERENCIAS.md:L83 -->.", 1),
 ("(cuerpo, `01_PLAN-CUERPO.md:L237`)", "(cuerpo<!-- etapa 6: 01_PLAN-CUERPO.md:L237 -->)", 1),
 ("floating-point-numeric-types), consultado el 2026-12-09)", "floating-point-numeric-types))", 1),
 ("datatype-numeric.html), consultado el 2026-12-09)", "datatype-numeric.html))", 1),
 ("- Lab-Documentos (repositorio público, https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`: [`ARQ`]", "- Lab-Documentos, revisión `19fa5b9`: [`ARQ`]", 2),
 ("repositorio público Lab-Documentos (https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9` (corrida el 2026-09-21", "repositorio público Lab-Documentos, revisión `19fa5b9` (corrida el 2026-09-21", 1),
 ("\nEn C1 no hay diferencia: con B o con C, la base tiene las mismas restricciones.\n", "", 1),
]
R['U-N1.5.md'] = [
 ("pruebas unitarias» (`PA:L239`). Ver la prueba", "pruebas unitarias»<!-- etapa 6: PA:L239 -->. Ver la prueba", 1),
 ("compartidas por panel y API» (`PC:L230`).", "compartidas por panel y API»<!-- etapa 6: PC:L230 -->.", 1),
 ("(Plan de Trabajo de la PPS, `PA:L239`)", "(Plan de Trabajo de la PPS<!-- etapa 6: PA:L239 -->)", 1),
 ("(`PC:L237`; guía 2, ", "(Plan de Trabajo de la PPS<!-- etapa 6: PC:L237 -->; guía 2, ", 1),
 ("(`ART` §3.2)", "(el temario de las guías, `ART` §3.2)", 1),
 ("clean-architecture.html), consultado el 2026-12-09)", "clean-architecture.html))", 2),
 ("repository.html), consultado el 2026-12-09)", "repository.html))", 1),
 ("unitOfWork.html), consultado el 2026-12-09)", "unitOfWork.html))", 1),
 ("repositories.html), consultado el 2026-12-09)", "repositories.html))", 1),
 ("«Unit testing terminology», consultado el 2026-12-09)", "«Unit testing terminology»)", 1),
 ("[Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09), revisión `19fa5b9`: `ARQ` §2.1", "[Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`: `ARQ` §2.1", 1),
 ("[Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09): `ARQ`", "[Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos): `ARQ`", 2),
 ("Martin, R. C., [*The Clean Architecture*](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) (2012), consultado el 2026-12-09. Repositorio de guías: `01-Marco", "Martin, [*The Clean Architecture*](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) (2012). Repositorio de guías: `01-Marco", 1),
 ("revisión `203ebd7`, SDK 10.0.400), sus dos primeras escenas", "revisión `203ebd7`), sus dos primeras escenas", 1),
]
R['U-N1.6.md'] = [
 ("(decisión del temario, `ART` §4.4)", "(decisión del temario de las guías, `ART` §4.4)", 1),
 ("en el incremento I1 (E1, cliente web C2)", "en el incremento I1 (E1, el alta del tramo; C2, el cliente web)", 1),
 ("desde cero» (`PA:L239`).", "desde cero» (Plan de Trabajo de la PPS)<!-- etapa 6: PA:L239 -->.", 1),
 ("en cada integración» (`FPT:L623-L625`).", "en cada integración»<!-- etapa 6: FPT:L623-L625 -->.", 1),
 ("; Plan de Trabajo de la PPS, `FPT:L623-L625`.", "; Plan de Trabajo de la PPS<!-- etapa 6: FPT:L623-L625 -->.", 1),
 ("antes de su pantalla» (`PC:L232`);", "antes de su pantalla»<!-- etapa 6: PC:L232 -->;", 1),
 ("; Plan de Trabajo de la PPS, `PC:L232`.", "; Plan de Trabajo de la PPS<!-- etapa 6: PC:L232 -->.", 1),
 ("actualizada el 2026-11-19, consultada el 2026-12-09). La guía", "actualizada el 2026-11-19). La guía", 1),
 ("versión 3.2.1, consultada el 2026-12-09)", "versión 3.2.1)", 1),
 ("`ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §8.2 (L2403-L2408), https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09;", "`ARQ`, revisión `19fa5b9`: §8.2 (L2403-L2408);", 1),
 ("`ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §8.3, nota 2 (L2424), y §8.5 (L2446-L2450), https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09;", "`ARQ`, revisión `19fa5b9`: §8.3, nota 2 (L2424), y §8.5 (L2446-L2450);", 1),
 # órdenes (§1.3): pasos 5, 6 y 7 de EJ-N1.11, que «Qué deja» manda reproducir
 ("; las órdenes y cómo abrir el contenedor están en `SALIDA.md`. Dónde:", "; las órdenes de cada falla van con ella, y el contenedor se abre como abajo. Dónde:", 1),
 ("pasos 5 a 8 (SDK 10.0.403, 2026-12-09).\n\nLa prueba de `Domain`",
  "pasos 5 a 8 (SDK 10.0.403, 2026-12-09).\n\nSin el SDK instalado, el contenedor se abre desde la raíz del repositorio de guías, y las órdenes de cada falla se escriben adentro (`SALIDA.md`, «Qué se corrió»):\n\n" + bash(DOCKER_11) + "\n\nLa prueba de `Domain`", 1),
 ("alcanza para que el compilador tenga que encontrarlo). Resultado registrado: código de salida 1 y",
  "alcanza para que el compilador tenga que encontrarlo). El archivo, `src/EJ-N1.11.Tramos.Domain/Atajo.cs`, tal como lo muestra `SALIDA.md`, y la orden:\n\n" + cs(ATAJO_INFRA) + "\n\n" + bash('dotnet build EJ-N1.11-Esqueleto.slnx') + "\n\nResultado registrado: código de salida 1 y", 1),
 ("Se «arregla» con `dotnet add src/EJ-N1.11.Tramos.Domain/… reference src/EJ-N1.11.Tramos.Infrastructure/…`. La orden responde",
  "Se «arregla» con la referencia, y se vuelve a compilar:\n\n" + bash(ORD['f2']) + "\n\n`dotnet add` responde", 1),
 ("Se busca la referencia nueva, no el proyecto que nombra el mensaje.\n",
  "Se busca la referencia nueva, no el proyecto que nombra el mensaje.\n\nAntes de la falla 3 se deshace la 2 (`SALIDA.md`, paso 6):\n\n" + bash(ORD['f2x']) + "\n", 1),
 ("Se agrega `Domain → Contracts` y `Atajo.cs` usa `typeof(Tramos.Contracts.Capa)`. Resultado registrado:",
  "Se agrega `Domain → Contracts` y `Atajo.cs` usa `typeof(Tramos.Contracts.Capa)`. El archivo, tal como lo muestra `SALIDA.md`, y las órdenes:\n\n" + cs(ATAJO_CONTR) + "\n\n" + bash(ORD['f3']) + "\n\nResultado registrado:", 1),
 ("Al deshacer los cambios, las 5 pruebas vuelven a verde (paso 8). **El límite",
  "Al deshacer los cambios, las 5 pruebas vuelven a verde (pasos 7 y 8):\n\n" + bash(ORD['f3x']) + "\n\n**El límite", 1),
 (" (Pista: la falla 2.)", "", 1),
]
R['U-N1.7.md'] = [
 ("Plan de Trabajo de la PPS, `PA:L386`; las versiones fijadas, en la tarea 5, `PC:L341`)", "Plan de Trabajo de la PPS<!-- etapa 6: PA:L386 -->; las versiones fijadas, en la tarea 5<!-- etapa 6: PC:L341 -->)", 1),
 ("y ADR» (`PC:L339`).", "y ADR»<!-- etapa 6: PC:L339 -->.", 1),
 ("(`ART` §4.3.3, fila de U-N1.7;", "(el temario de las guías, `ART` §4.3.3, fila de U-N1.7;", 1),
 ("desde cero» (`PA:L239`), en su parte", "desde cero» (Plan de Trabajo de la PPS)<!-- etapa 6: PA:L239 -->, en su parte", 1),
 ("QGIS escribe directo en la base (`PC:L115`):", "QGIS escribe directo en la base (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L115 -->:", 1),
 ("«necesitará otro cliente» (`PC:L231`):", "«necesitará otro cliente» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L231 -->:", 1),
 ("reglas «probadas sin base ni pantalla» (`PC:L230`);", "reglas «probadas sin base ni pantalla»<!-- etapa 6: PC:L230 -->;", 1),
 ("Reglas «compartidas por panel y API» (`PC:L230`), y «cada caso de uso se expone y se prueba antes de su pantalla» (`PC:L232`).", "Reglas «compartidas por panel y API» y «cada caso de uso se expone y se prueba antes de su pantalla» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L230, PC:L232 -->.", 1),
 ("conexión directa a la base» (`PC:L115`)", "conexión directa a la base» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L115 -->", 1),
 ("no se discute en la escalera (`PG:L65`).", "no se discute en la escalera (Plan de Trabajo de la PPS)<!-- etapa 6: PG:L65 -->.", 1),
 ("reglas probadas sin base (`PC:L230`) y un segundo", "reglas probadas sin base<!-- etapa 6: PC:L230 --> y un segundo", 1),
 ("a las 32 horas (`PA:L386`).", "a las 32 horas<!-- etapa 6: PA:L386 -->.", 1),
 ("por el organismo» (`PG:L65`).**", "por el organismo»<!-- etapa 6: PG:L65 -->.**", 1),
 ("la fija el Plan (`PC:L229`) y no lleva ADR", "la fija el Plan<!-- etapa 6: PC:L229 --> y no lleva ADR", 1),
 ("(punto 4 de la definición de terminado, `PA:L239`)", "(punto 4 de la definición de terminado del Plan<!-- etapa 6: PA:L239 -->)", 1),
 ("la que pide el compromiso (`PC:L159`);", "la que pide el compromiso del Plan<!-- etapa 6: PC:L159 -->;", 1),
 ("la fija el organismo (`PG:L65`), y", "la fija el organismo<!-- etapa 6: PG:L65 -->, y", 1),
 ("lo fija el Plan (`PC:L229`): no lleva ADR", "lo fija el Plan<!-- etapa 6: PC:L229 -->: no lleva ADR", 1),
 ("en la tarea 5 (`PC:L341`).", "en la tarea 5<!-- etapa 6: PC:L341 -->.", 1),
 ("librería de mapa» (`PC:L221`), no para", "librería de mapa»<!-- etapa 6: PC:L221 -->, no para", 1),
 ("con la ficha (`PC:L229`);", "con la ficha<!-- etapa 6: PC:L229 -->;", 1),
 ("(OSI, consultada el 2026-12-09)", "(OSI)", 1),
 ("actualizada el 2026-03-03, consultada el 2026-12-09). El repositorio", "actualizada el 2026-03-03). El repositorio", 1),
 ("- `ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §8.3 (L2409-L2424). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md#L2424, consultada el 2026-12-09.", "- `ARQ`, revisión `19fa5b9`: §8.3 (L2409-L2424).", 1),
 ("- `ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §9.4 (L2500-L2525) y anexo C (L2713-L2724). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md#L2500, consultada el 2026-12-09.", "- `ARQ`, revisión `19fa5b9`: §9.4 (L2500-L2525) y anexo C (L2713-L2724).", 1),
 # órdenes (§1.3): pasos 3 a 5 de EJ-N1.15, que «Qué deja» manda reproducir
 ("Desde `alternativa-carpetas/`, con `dotnet build EJ-N1.15-Alternativa-Carpetas.slnx` y `dotnet test EJ-N1.15-Alternativa-Carpetas.slnx --no-build`, la salida registrada da:",
  "Las órdenes, copiadas de `SALIDA.md`. El contenedor se abre desde la raíz del repositorio de guías, ya en `alternativa-carpetas/`:\n\n" + bash(DOCKER_15) +
  "\n\nAdentro, los pasos 3 y 4, cada uno con su `TramoQueSeGuarda.cs` escrito:\n\n" + bash(ORD['15a']) +
  "\n\nPara el paso 5 se borra ese archivo, se copia EJ-N1.11 en `/tmp` del contenedor y, con el archivo del contraste escrito en la copia, se compila su `Domain`:\n\n" + bash(ORD['15b']) +
  "\n\nLa salida registrada da:", 1),
]
R['U-N1.8.md'] = [
 ("(`ART` §5.1.2) y ninguna unidad de la guía la tiene como prerrequisito (`TR-G1` §1, L37; `DET`, U-N1.8, «Nivel»).", "(el temario de las guías, `ART` §5.1.2) y ninguna unidad de la guía la tiene como prerrequisito<!-- etapa 6: TR-G1 §1, L37; DET, U-N1.8, «Nivel» -->.", 1),
 ("(Plan de Trabajo de la PPS, `PC:L230`)", "(Plan de Trabajo de la PPS<!-- etapa 6: PC:L230 -->)", 1),
 ("«las etapas se suman como módulos» (`PC:L230`):", "«las etapas se suman como módulos»<!-- etapa 6: PC:L230 -->:", 1),
]
REMISION = {'U-N1.4.md', 'U-N1.5.md', 'U-N1.6.md', 'U-N1.7.md'}

def L(t, p, a): return f"[{t}, parte {p}](#{a})"
PISTAS = {
'U-N1.4.md': [
 [f"{L('T-N1.4.1',4,'t-n1-4-1')}: el `Tramo` de EJ-N1.12 y «La falla provocada», con los dos errores del compilador.",
  f"{L('T-N1.4.1',2,'t-n1-4-1')}, el bloque «¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía?», y la primera fila de la parte 6.",
  f"{L('T-N1.4.1',2,'t-n1-4-1')}: los bloques de la entidad y del objeto de valor, y cómo se compara cada uno.",
  f"{L('T-N1.4.1',2,'t-n1-4-1')}, el bloque de la invariante y sus tres condiciones."],
 [f"la tabla «Del diccionario al código», en {L('T-N1.4.2',2,'t-n1-4-2')}, y la salida del paso 3 en la parte 4.",
  f"el primer bloque de {L('T-N1.4.1',2,'t-n1-4-1')} (las vías que pasan por la aplicación) y el «Qué no es» de {L('T-N1.4.2',2,'t-n1-4-2')}.",
  f"las filas «Código» y «Superficie» de la tabla de {L('T-N1.4.2',2,'t-n1-4-2')}: qué hace cada una con lo que llega y quién rechaza.",
  f"el bloque de la regla de negocio («prueba del papel») de {L('T-N1.4.1',2,'t-n1-4-1')}, y la precisión 9,3 de {L('T-N1.4.2',2,'t-n1-4-2')}."],
 [f"{L('T-N1.4.3',4,'t-n1-4-3')}: el SQL de EJ-N2.7 y su falla provocada; y la tabla de reglas por vía de la parte 7.",
  f"la apertura de [T-N1.4.3](#t-n1-4-3), con el tramo incompleto del Plan, y el primer bloque de su parte 2.",
  f"{L('T-N1.4.3',2,'t-n1-4-3')}: los términos de apoyo (`CHECK`, migración) y el final del bloque «¿Quién frena una fila que entra a la tabla sin pasar por la aplicación?».",
  f"{L('T-N1.4.3',2,'t-n1-4-3')}, el bloque «¿Quién frena una fila…?» y el diagrama de las dos vías."],
 [f"{L('T-N1.4.4',2,'t-n1-4-4')}: la pregunta 2 de la tabla y el «Criterio de esta guía» que la sigue.",
  f"{L('T-N1.4.4',4,'t-n1-4-4')}: EJ-N3.3, adónde llega la excepción y qué responde el controlador; y el «Qué no es» de la parte 2.",
  f"{L('T-N1.4.4',4,'t-n1-4-4')}, el «Cómo leerla» de la variante que devuelve un resultado.",
  f"{L('T-N1.4.4',2,'t-n1-4-4')}: la cita de Fowler y su salvedad."],
],
'U-N1.5.md': [
 [f"{L('T-N1.5.1',2,'t-n1-5-1')}, el párrafo «Qué regla va en el handler», y la tabla «Del diccionario al código» de [T-N1.4.2](#t-n1-4-2). Los criterios de HC-2 están en `Caso-De-Estudio.md` §3.2.",
  f"{L('T-N1.5.1',2,'t-n1-5-1')}, el bloque «¿El pedido cambia algo, o sólo pide datos?», y el command de la parte 4.",
  f"la segunda fila de {L('T-N1.5.1',6,'t-n1-5-1')}, y el bloque de la invariante en {L('T-N1.4.1',2,'t-n1-4-1')}.",
  f"{L('T-N1.5.1',2,'t-n1-5-1')}, el bloque del handler, y la señal «Una capa sólo reenvía» de {L('T-N1.7.1',4,'t-n1-7-1')}."],
 [f"los dos puertos de {L('T-N1.5.2',4,'t-n1-5-2')} y el handler de {L('T-N1.5.1',4,'t-n1-5-1')}.",
  f"{L('T-N1.5.2',2,'t-n1-5-2')}, el párrafo «No todo puerto es un repositorio».",
  f"la plantilla de un puerto, en {L('T-N1.5.2',7,'t-n1-5-2')}, y la primera fila de la parte 6.",
  f"{L('T-N1.5.2',2,'t-n1-5-2')}, «La salvedad (opcional)» y su cierre sobre el ADR."],
 [f"la guía corrió sólo la falla del código repetido: la de la ruta se responde con la corrida de EJ-N1.13, con las órdenes del paso 3 de {L('T-N1.5.3',4,'t-n1-5-3')} aplicadas a la regla de la ruta. Para anticiparla, las siete pruebas de esa parte.",
  f"la prueba del código repetido, en {L('T-N1.5.3',4,'t-n1-5-3')}: qué hace antes del alta que se rechaza.",
  f"{L('T-N1.5.3',2,'t-n1-5-3')}, el bloque «¿Cómo sé que la regla vale sin levantar base ni pantalla?» y su «Qué no es».",
  f"{L('T-N1.4.3',2,'t-n1-4-3')}, el bloque «¿Quién frena una fila que entra a la tabla sin pasar por la aplicación?»."],
 [f"{L('T-N1.5.4',2,'t-n1-5-4')}, el reparto de reglas en tres puntos. Los criterios de HC-5 están en `Caso-De-Estudio.md` §3.2.",
  f"{L('T-N1.5.4',2,'t-n1-5-4')}, el segundo punto del reparto, y la plantilla de la parte 7.",
  f"{L('T-N1.5.4',4,'t-n1-5-4')}: `RegistrarPedido` y el «Cómo leerla» de su salida.",
  f"el primer punto del reparto de {L('T-N1.5.4',2,'t-n1-5-4')}, y lo que frena la base en {L('T-N1.4.3',2,'t-n1-4-3')}."],
],
'U-N1.6.md': [
 [f"la fila de `Tramos.Application` en la tabla de {L('T-N1.6.1',2,'t-n1-6-1')}, y el campo «Nota» de la plantilla de la parte 7.",
  f"{L('T-N1.6.1',2,'t-n1-6-1')}, el bloque «¿Por qué la WebAPI puede usar tipos de `Domain` sin referenciarlo?», y el resultado del paso 4 en la parte 4.",
  f"la salida del paso 2 en {L('T-N1.6.1',4,'t-n1-6-1')}, contra la tabla de la parte 2.",
  f"{L('T-N1.6.1',2,'t-n1-6-1')}, el bloque «¿Qué dice la carpeta de primer nivel de una solución?»."],
 [f"la falla 3 de {L('T-N1.6.2',4,'t-n1-6-2')}, y la fila de `Tramos.Domain` en la tabla de [T-N1.6.1](#t-n1-6-1).",
  f"la «Trampa» de {L('T-N1.6.2',4,'t-n1-6-2')} y la lista de verificación de la parte 7.",
  f"«El límite de esta prueba», al final de {L('T-N1.6.2',4,'t-n1-6-2')}.",
  f"la falla 2 de {L('T-N1.6.2',4,'t-n1-6-2')}, y la tabla de lo que frena cada cosa en la parte 2.",
  f"EJ-N1.8 y «El contraste», en {L('T-N1.6.2',4,'t-n1-6-2')}."],
 [f"la fila E5 de {L('T-N1.6.3',3,'t-n1-6-3')} y la plantilla de la fila de un cliente, en la parte 7.",
  f"la fila de `Tramos.Panel` en la tabla de {L('T-N1.6.1',2,'t-n1-6-1')}, y la parte 6 de [T-N1.6.3](#t-n1-6-3).",
  f"{L('T-N1.6.3',2,'t-n1-6-3')}, el «Qué no es» del primer bloque.",
  f"{L('T-N1.6.3',2,'t-n1-6-3')}, el bloque «¿Qué decide si el panel usa los casos de uso directamente o pasa por la API?»."],
],
'U-N1.7.md': [
 [f"la tabla de señales de {L('T-N1.7.1',4,'t-n1-7-1')}, y la tabla de referencias de [T-N1.6.1](#t-n1-6-1).",
  f"{L('T-N1.7.1',2,'t-n1-7-1')}, el final del bloque «¿Qué hecho del caso obliga a agregar una pieza?».",
  f"la fila «Otra aplicación necesita los mismos datos» de {L('T-N1.7.1',4,'t-n1-7-1')}, y el segundo bloque de {L('T-N1.6.3',2,'t-n1-6-3')}.",
  f"{L('T-N1.7.2',2,'t-n1-7-2')}, la definición del Plan y su «Qué no es»."],
 [f"{L('T-N1.7.2',2,'t-n1-7-2')}, el «Qué no es» del primer bloque.",
  f"{L('T-N1.7.2',4,'t-n1-7-2')}: «La corrida que descarta la alternativa A» y «Lo que demuestra para el ADR».",
  f"la sección «Deja de valer si» del ADR 0001, en {L('T-N1.7.2',4,'t-n1-7-2')}, y la escalera de [T-N1.7.1](#t-n1-7-1).",
  f"«El ADR que escribe el practicante en la tarea 3», en {L('T-N1.7.2',4,'t-n1-7-2')}, y la plantilla de la parte 7.",
  f"{L('T-N1.7.2',2,'t-n1-7-2')}, la respuesta del primer bloque."],
 [f"{L('T-N1.7.3',2,'t-n1-7-3')}, el primer bloque, y EJ-N1.9 en la parte 4.",
  f"el bloque de las licencias en {L('T-N1.7.3',2,'t-n1-7-3')}, que trae el caso de MediatR, y la ficha de la parte 7; la alternativa nativa, en {L('T-N1.5.1',2,'t-n1-5-1')}.",
  f"«Cómo se lee», en {L('T-N1.7.3',4,'t-n1-7-3')}, y el bloque «¿Qué pide el Plan sobre las licencias, y hasta dónde llega?» de la parte 2.",
  f"«Cómo se lee», en {L('T-N1.7.3',4,'t-n1-7-3')}.",
  f"{L('T-N1.7.2',2,'t-n1-7-2')}, el «Qué no es» del primer bloque."],
],
'U-N1.8.md': [
 ["la columna «Señal que lo justificaría» de [la tabla de reconocimiento](#u-n1-8), y la escalera de [T-N1.7.1](#t-n1-7-1).",
  f"la columna «Por qué en el caso todavía no» de [la tabla](#u-n1-8), y la señal «Una capa sólo reenvía» de {L('T-N1.7.1',4,'t-n1-7-1')}.",
  f"la plantilla del ADR, en {L('T-N1.7.2',7,'t-n1-7-2')}."],
],
}

def bloques_de_preguntas(lineas):
    """Devuelve, por cada bloque de preguntas guía, los índices de sus ítems."""
    res = []; i = 0
    while i < len(lineas):
        if lineas[i].strip() in ('#### 5. Preguntas guía', '**Preguntas guía**'):
            j = i + 1; items = []
            while j < len(lineas) and (lineas[j].strip() == '' or lineas[j].startswith('- ')):
                if lineas[j].startswith('- '): items.append(j)
                if lineas[j].strip() == '' and items: break
                j += 1
            res.append(items); i = j
        else: i += 1
    return res

informe = []
for nombre in ['U-N1.4.md', 'U-N1.5.md', 'U-N1.6.md', 'U-N1.7.md', 'U-N1.8.md']:
    p = G1 / nombre; t = p.read_text(encoding='utf-8'); t0 = t
    for viejo, nuevo, veces in R[nombre]:
        n = t.count(viejo)
        assert n == veces, (nombre, viejo[:70], n, veces)
        t = t.replace(viejo, nuevo)
    if nombre in REMISION:
        assert P3 in t; t = t.replace(P3, P3 + REM, 1)
    lineas = t.split('\n')
    bl = bloques_de_preguntas(lineas)
    ps = PISTAS[nombre]
    assert len(bl) == len(ps), (nombre, len(bl), len(ps))
    for items, pist in zip(bl, ps):
        assert len(items) == len(pist), (nombre, lineas[items[0]][:50], len(items), len(pist))
    for items, pist in reversed(list(zip(bl, ps))):
        for idx, texto in reversed(list(zip(items, pist))):
            lineas.insert(idx + 1, '  - *Pista:* ' + texto[0].upper() + texto[1:])
    t = '\n'.join(lineas)
    informe.append((nombre, len(t0), len(t), sum(len(x) for x in ps)))
    if APLICAR: p.write_text(t, encoding='utf-8')
for x in informe: print(*x)
print('APLICADO' if APLICAR else 'SOLO COMPROBACIÓN')
