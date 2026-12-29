#!/usr/bin/env python3
"""Fase 1236, grupo G2 (U-N1.10, U-N1.2, U-N1.3): lo que le falta a la guía 1 (carta 031 §1).

Uso: python3 -I ajuste.py <carpeta G1> [--escribir]
Sin --escribir sólo informa. Lee cada capítulo, aplica:
  1. ajuste mecánico: fechas de consulta fuera de «Fuentes», sigla desde la segunda «Fuentes»
     del capítulo, fórmula «En C1 no hay diferencia» sin otra cosa;
  2. pistas de las preguntas guía (parte 5);
  3. órdenes que faltan, copiadas de la SALIDA.md del ejemplo;
  4. anclas de la bitácora (PC:, PA:, PG:, ART) a comentarios <!-- etapa 6 -->, y la remisión
     de E1-E7 y C1-C5 al marco.
Los bloques de código y las salidas no se tocan (salvo los bloques nuevos de §3).
"""
import re, sys, pathlib

G = pathlib.Path(sys.argv[1])
ESCRIBIR = '--escribir' in sys.argv
FECHA = r'\d{4}-\d{2}-\d{2}'

# ---------------------------------------------------------------- utilidades
def partes(lineas):
    """Marca cada línea: 'code' dentro de un bloque ```, 'fuentes' en un bloque «Fuentes», 'texto' si no."""
    tipo, en_code, en_fuentes = [], False, False
    for l in lineas:
        if l.lstrip().startswith('```'):
            tipo.append('code'); en_code = not en_code; continue
        if en_code:
            tipo.append('code'); continue
        if l.startswith('**Fuentes.**'):
            en_fuentes = (l.strip() == '**Fuentes.**'); tipo.append('fuentes'); continue
        if en_fuentes and l.startswith('- '):
            tipo.append('fuentes'); continue
        en_fuentes = False
        tipo.append('texto')
    return tipo

def etiqueta(ancla):  # t-n1-10-3 -> T-N1.10.3
    p = ancla.split('-'); return f"T-{p[1].upper()}." + '.'.join(p[2:])

# ---------------------------------------------------------------- §1.1 fechas en el texto
FECHAS_TEXTO = [
    (re.compile(r', actualizada el ' + FECHA + r', consultada el ' + FECHA + r'(?=(?:<!--.*?-->)?\))'), ''),
    (re.compile(r', consultada el ' + FECHA + r'(?=(?:<!--.*?-->)?\))'), ''),
    (re.compile(r'(\(\*[^*()]+\*(?:, [^,()]*«[^»]+»)?), ' + FECHA + r'\)'), r'\1)'),
    (re.compile(r'(\(\[\*[^*]+\*\]\([^)\s]+\)), ' + FECHA + r'\)'), r'\1)'),
    (re.compile(r', consultado el ' + FECHA + r'; es público\.'), '; es público.'),
    # U-N1.10, T-N1.10.4: la fecha pasa a «Fuentes» (ver FUENTES_EXTRA)
    (re.compile(r' \(consultada el 2026-12-09, según el propio `Directory\.Packages\.props`\)'), ''),
    # U-N1.10, T-N1.10.6: segunda mención de la página; la URL visible ya está en T-N1.10.3
    (re.compile(r'(«Register groups of services with extension methods»), https://learn\.microsoft\.com/en-us/aspnet/core/fundamentals/dependency-injection\?view=aspnetcore-10\.0\)'), r'\1)'),
]
FUENTES_EXTRA = {
    'U-N1.10': [('/Microsoft.Extensions.DependencyInjection.Abstractions/10.0.12 (publicada el 2026-09-08)',
                 '/Microsoft.Extensions.DependencyInjection.Abstractions/10.0.12 (publicada el 2026-09-08; consultada el 2026-12-09, según `Directory.Packages.props`)')],
}

# ---------------------------------------------------------------- §1.1 sigla desde la segunda «Fuentes»
URL = re.compile(r'https?://[^\s<>()]+?(?=[.,;]?(?:\s|$))')
def ajustar_fuentes(lineas, tipo, cambios):
    vistas, ancla, arq_visto = {}, None, False
    for i, l in enumerate(lineas):
        m = re.match(r'<a id="(t-n[\d-]+)"></a>', l)
        if m: ancla = m.group(1)
        if tipo[i] != 'fuentes': continue
        nuevo = l
        # ARQ: completo la primera vez; después, la sigla con sus líneas
        if '`ARQ`' in nuevo:
            if arq_visto:
                nuevo = re.sub(r'`ARQ`, (?:`Guides/[^`]+` del )?repositorio público Lab-Documentos, revisión `19fa5b9` ', '`ARQ` ', nuevo)
            arq_visto = True
        pos = 0
        while True:
            m = URL.search(nuevo, pos)
            if not m: break
            u = m.group(0)
            if nuevo[max(0, m.start()-2):m.start()] == '](':
                pos = m.end(); continue
            if u not in vistas:
                vistas[u] = ancla; pos = m.end(); continue
            ref = f"([{etiqueta(vistas[u])}]({'#' + vistas[u]}))"
            antes = nuevo[:m.start()]
            despues = nuevo[m.end():]
            if re.search(r'\*[^*]+\*(?: [\d.]+)?, $', antes):           # «Editor, *Título*, URL (fechas)»
                antes = antes[:-2]
                extra = re.match(r'(, «[^»]+»(?: y «[^»]+»)?)?( \([^()]*(?:consultad|actualizad|publicad)[^()]*\))?', despues)
                cola = (extra.group(1) or '')
                despues = cola + ' ' + ref + despues[extra.end():]
                nuevo = antes + despues
                pos = len(antes) + len(cola)
            else:                                                       # lista de archivos de un repositorio
                corto = '`…/' + '/'.join(u.rstrip('/').split('/')[-2:]) + '` ' + ref
                nuevo = antes + corto + despues
                pos = len(antes) + len(corto)
        if nuevo != l:
            cambios.append(('fuente', i + 1)); lineas[i] = nuevo

# ---------------------------------------------------------------- §1.1 fórmula «En C1»
C1_SOLA = {
    'En C1 no hay diferencia: con el método tradicional o con SDD, el host es el mismo.',
    'En C1 no hay diferencia de contenido.',
    'En C1 no hay diferencia: los dos métodos construyen la misma arquitectura.',
    'En C1 no hay diferencia de contenido: el registro y su prueba son los mismos con B y con C.',
}

# ---------------------------------------------------------------- §1.4 anclas de la bitácora y siglas
ANCLAS = {
    'U-N1.2': [
        ('Marca PPS: esencial (`PC:L230`); ', 'Marca PPS: esencial<!-- etapa 6: PC:L230 -->; '),
        ('pruebas unitarias» (`PA:L239`): ', 'pruebas unitarias»<!-- etapa 6: PA:L239 -->: '),
        ('compartidas por panel y API» (`PC:L230`). Robert', 'compartidas por panel y API»<!-- etapa 6: PC:L230 -->. Robert'),
        ('restricción, y se verifica igual (`ART` §5.1.2, «Metodología»).', 'restricción, y se verifica igual<!-- etapa 6: ART §5.1.2, «Metodología» -->.'),
        ('Plan de Trabajo de la PPS: `PC:L230`, `PA:L239`.', 'Plan de Trabajo de la PPS, fila de estructura y definición de terminado<!-- etapa 6: PC:L230, PA:L239 -->.'),
        ('"Arquitectura limpia"» (`PG:L198`), en su fila de estructura (`PC:L230`).', '"Arquitectura limpia"»<!-- etapa 6: PG:L198 -->, en su fila de estructura<!-- etapa 6: PC:L230 -->.'),
        ('API, panel)» (`PC:L339`).', 'API, panel)»<!-- etapa 6: PC:L339 -->.'),
        ('Plan de Trabajo de la PPS: `PC:L230`, `PC:L339`, `PG:L198`.', 'Plan de Trabajo de la PPS, fila de estructura, tarea 3 y referencia [7]<!-- etapa 6: PC:L230, PC:L339, PG:L198 -->.'),
        ('no la necesita (`PC:L178`), pero', 'no la necesita<!-- etapa 6: PC:L178 -->, pero'),
        ('Plan de Trabajo de la PPS: `PC:L178`.', 'Plan de Trabajo de la PPS, alcance del compromiso<!-- etapa 6: PC:L178 -->.'),
        # primera mención de ARQ en el capítulo: se nombra
        ('existe solo en sus referencias» (`ARQ:L260`).', 'existe solo en sus referencias» (guía de arquitectura de Lab-Documentos, `ARQ:L260`).'),
        # siglas del marco
        ('y con el panel o con otro cliente (C2).', 'y con el panel o con otro cliente (C2). E1 a E7 son los escenarios del caso; C1 a C5, sus contextos, y N1 a N4, los núcleos de esta guía: los define el [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->, [núcleos](#mr-lectura)<!-- etapa 6 -->); en C1, B es el método tradicional y C, SDD.'),
    ],
    'U-N1.3': [
        ('Marca PPS: esencial (`PC:L230`)', 'Marca PPS: esencial<!-- etapa 6: PC:L230 -->'),
        ('explica el síntoma (`ART` §5.1.2, fila de U-N1.3).', 'explica el síntoma<!-- etapa 6: ART §5.1.2, fila de U-N1.3 -->.'),
        ('compartidas por panel y API» (`PC:L230`).', 'compartidas por panel y API»<!-- etapa 6: PC:L230 -->.'),
        ('La interfaz es la misma (`ART` §5.1.2, «Metodología»).', 'La interfaz es la misma<!-- etapa 6: ART §5.1.2, «Metodología» -->.'),
        ('leyendo `Program.cs` (`ART` §5.1.2, U-N1.10, «Metodología»).', 'leyendo `Program.cs`<!-- etapa 6: ART §5.1.2, U-N1.10, «Metodología» -->.'),
        ('esta unidad dice cuál.', 'esta unidad dice cuál. E1 a E7 son los escenarios del caso; C1 a C5, sus contextos; N1, el primer núcleo de esta guía, e I1, un incremento: los define el [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->, [núcleos](#mr-lectura)<!-- etapa 6 -->, [incrementos](#mr-incrementos)<!-- etapa 6 -->); en C1, B es el método tradicional y C, SDD.'),
    ],
    'U-N1.10': [
        ('desde el esqueleto de I1 hasta el final.', 'desde el esqueleto de I1 hasta el final. E1 a E7 son los escenarios del caso; C1 a C5, sus contextos; I1, un incremento, y N2, el segundo núcleo de esta guía: los define el [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->, [núcleos](#mr-lectura)<!-- etapa 6 -->, [incrementos](#mr-incrementos)<!-- etapa 6 -->); en C1, B es el método tradicional y C, SDD.'),
    ],
}

# ---------------------------------------------------------------- §1.2 pistas (debajo de cada pregunta)
P = lambda s: '  - *Pista:* ' + s
PISTAS = {
 'U-N1.2': [
  ('¿Qué flecha agregarías para que `Domain` guarde', P('la flecha punteada del diagrama de [T-N1.2.1, parte 2](#t-n1-2-1) y la «Falla provocada 2» de la parte 4.')),
  ('Te pasan el diagrama de referencias de una solución con seis', P('la regla y el diagrama de [T-N1.2.1, parte 2](#t-n1-2-1); lo que se pierde, en la tabla del balance de [T-N1.2.4, parte 2](#t-n1-2-4).')),
  ('El build falla con `MSB4006` y nombra', P('la «Trampa» que sigue a la «Falla provocada 2», en [T-N1.2.1, parte 4](#t-n1-2-1).')),
  ('¿Por qué la `WebAPI` puede referenciar `Infrastructure` y `Application` no?', P('las dos flechas «que piden una palabra», en [T-N1.2.1, parte 2](#t-n1-2-1), y el composition root de [T-N1.3.2, parte 2](#t-n1-3-2).')),
  ('¿Cuándo no aplica? Cuando hay una sola aplicación con pocas reglas', P('lo que se paga, en la tabla del balance de [T-N1.2.4, parte 2](#t-n1-2-4).')),
  ('¿Qué podés afirmar citando la página de Microsoft', P('la respuesta y el «Qué no es» de [T-N1.2.2, parte 2](#t-n1-2-2).')),
  ('Un compañero escribe en el ADR: «Usamos el estándar de Microsoft', P('el párrafo «Por eso, en un ADR…» de [T-N1.2.2, parte 2](#t-n1-2-2) y la frase comentada de la parte 7.')),
  ('¿Qué fila de la tabla de correspondencia es la menos segura', P('el párrafo que sigue a la tabla de correspondencia, en [T-N1.2.2, parte 2](#t-n1-2-2), y el `.csproj` de eShopOnWeb en la parte 4.')),
  ('¿Cuándo no aplica? Cuando las reglas son pocas y no hay casos de uso', P('el centro único de Microsoft, en [T-N1.2.2, parte 2](#t-n1-2-2), y la escalera de [T-N1.7.1](#t-n1-7-1).')),
  ('Un artículo dice «puertos y adaptadores».', P('el final del primer párrafo de [T-N1.2.3, parte 2](#t-n1-2-3) y la primera respuesta de [T-N1.3.1, parte 2](#t-n1-3-1).')),
  ('¿Qué tendrías que leer para afirmar en qué se diferencian', P('la guía no lo responde: [T-N1.2.3, parte 4](#t-n1-2-3) dice por qué la diferencia quedó SIN VERIFICAR; se empieza por las fuentes que cita la parte 2.')),
  ('¿Cuándo no aplica? Cuando no hace falta leer bibliografía externa', P('el párrafo de entrada de [T-N1.2.3](#t-n1-2-3), que dice por qué la sección es opcional.')),
  ('¿Qué flecha prohibida de tu solución compila igual', P('«Lo que el compilador no ve», en [T-N1.2.4, parte 2](#t-n1-2-4), y el paso 7 de la parte 4.')),
  ('En el balance de tu solución, ¿qué fila de «se paga» pesa más', P('la tabla del balance de [T-N1.2.4, parte 2](#t-n1-2-4); la señal, en la escalera de [T-N1.7.1](#t-n1-7-1).')),
  ('Una referencia en el `.csproj` que ningún tipo usa', P('el final de «Lo que el compilador no ve», en [T-N1.2.4, parte 2](#t-n1-2-4), y el paso 9 de [T-N1.6.2, parte 4](#t-n1-6-2).')),
  ('¿Cuándo no aplica? Cuando el problema no tiene reglas que proteger', P('el «Qué no es» de [T-N1.2.4, parte 2](#t-n1-2-4).')),
 ],
 'U-N1.3': [
  ('`Domain` necesita guardar un tramo. ¿Qué escribís en `Domain`', P('la primera respuesta de [T-N1.3.1, parte 2](#t-n1-3-1) y los dos archivos de la parte 4.')),
  ('Te pasan un caso de uso con `new RepositorioSql(...)`', P('la segunda respuesta de [T-N1.3.1, parte 2](#t-n1-3-1) y la regla de [T-N1.2.1, parte 2](#t-n1-2-1).')),
  ('En `Paso1` de EJ-N1.2 no hay contenedor.', P('los dos «Qué no es» de [T-N1.3.1, parte 2](#t-n1-3-1) y EJ-N1.2 en la parte 4.')),
  ('¿Por qué el mismo `AltaDeTramoHandler` funciona', P('las flechas del diagrama de [T-N1.3.1, parte 2](#t-n1-3-1); la prueba con un repositorio falso es de [T-N1.5.3](#t-n1-5-3).')),
  ('¿Cuándo no aplica? Cuando el código de adentro no necesita nada de afuera', P('el «¿Cuándo no aplica?» de [T-N1.2.1](#t-n1-2-1), para la regla en general.')),
  ('Abrís una solución que no conocés. ¿Cómo encontrás el composition root', P('la respuesta de [T-N1.3.2, parte 2](#t-n1-3-2) y la búsqueda de la palabra `Infrastructure` en EJ-N1.3, parte 4.')),
  ('La `WebAPI` referencia a `Infrastructure`. ¿Rompe la regla de dependencia?', P('el segundo «Qué no es» de [T-N1.3.2, parte 2](#t-n1-3-2).')),
  ('Querés cambiar el repositorio en memoria por uno con EF Core.', P('la fila E1 de [T-N1.3.2, parte 3](#t-n1-3-2) y el comentario de EJ-N1.3 en la parte 4.')),
  ('¿Dónde vive el registro si hay dos puntos de entrada', P('el párrafo bajo el diagrama de [T-N1.3.2, parte 2](#t-n1-3-2) y EJ-N1.7 en la parte 4.')),
  ('¿Cuándo no aplica? En un programa sin contenedor y con dos o tres piezas', P('la definición de Seemann en [T-N1.3.2, parte 2](#t-n1-3-2) y `Paso1` de EJ-N1.2 en [T-N1.3.1, parte 4](#t-n1-3-1).')),
  ('¿Qué pasa con el `DbContext` si el handler es Singleton?', P('la falla provocada de [T-N1.3.3, parte 4](#t-n1-3-3) y el dibujo de la parte 2.')),
  ('Para cada servicio de `AddInfrastructure`, ¿qué pasaría', P('la tabla de «Qué vive cuánto» y las cuatro pruebas, en [T-N1.3.3, parte 4](#t-n1-3-3).')),
  ('Te pasan un registro con un servicio Singleton que recibe uno Transient.', P('la segunda respuesta de [T-N1.3.3, parte 2](#t-n1-3-3) y la columna del porqué en la tabla de la parte 4.')),
  ('La aplicación arrancó y las altas se guardan.', P('la prueba decisiva y la «Trampa», en [T-N1.3.3, parte 4](#t-n1-3-3).')),
  ('¿Cuándo no aplica? Cuando el servicio no guarda estado', P('la tabla de [T-N1.3.3, parte 4](#t-n1-3-3) y la consola de EJ-N1.2 en [T-N1.10.3, parte 4](#t-n1-10-3).')),
 ],
 'U-N1.10': [
  ('Corrés la API en otra computadora y no responde.', P('lo que el host escribe al arrancar, en [T-N1.10.1, parte 4](#t-n1-10-1), y la primera fila de la parte 6.')),
  ('En `Program.cs` de la versión 1, ¿qué líneas corren una sola vez', P('los comentarios del `Program.cs` de la versión 1, en [T-N1.10.1, parte 4](#t-n1-10-1), y el «Qué no es» de [T-N1.10.2, parte 2](#t-n1-10-2).')),
  ('Te muestran un `Program.cs` con una clase `Startup`', P('el «Qué no es» de la segunda respuesta de [T-N1.10.1, parte 2](#t-n1-10-1) y la página que cita, en «Fuentes».')),
  ('¿Cuándo no aplica? En un programa de consola que hace su trabajo y termina', P('la definición del host en [T-N1.10.1, parte 2](#t-n1-10-1).')),
  ('En el `Program.cs` de EJ-N1.3, ¿qué línea moverías', P('la columna «¿Importa el orden?» de la tabla de EJ-N1.3, en [T-N1.10.2, parte 4](#t-n1-10-2).')),
  ('Agregás un registro nuevo después de `builder.Build()`.', P('la primera respuesta de [T-N1.10.2, parte 2](#t-n1-10-2). Qué hace .NET con ese registro al correr no se midió en la guía.')),
  ('Un compañero dice que `Program.cs` «corre en cada pedido».', P('el 422 del segundo alta, en [T-N1.10.2, parte 4](#t-n1-10-2).')),
  ('¿Cuándo no aplica? En un programa de consola sin host, como el `Paso2`', P('`Paso2` de EJ-N1.2, en [T-N1.10.3, parte 4](#t-n1-10-3).')),
  ('Tu clase nueva pide en su constructor un `string`', P('la segunda respuesta de [T-N1.10.3, parte 2](#t-n1-10-3) y su «Qué no es».')),
  ('En la versión 2, ¿qué cambiaría en las respuestas si `TramosEnMemoria` fuera Scoped?', P('el resultado de la versión 2, en [T-N1.10.3, parte 4](#t-n1-10-3).')),
  ("Leés `Unable to resolve service for type 'X'", P('la falla provocada de EJ-N1.2, en [T-N1.10.3, parte 4](#t-n1-10-3), y «Cómo leer el error», en [T-N1.10.7, parte 4](#t-n1-10-7).')),
  ('¿Qué pasa si dos `Add…` registran la misma clase?', P('la tercera respuesta de [T-N1.10.3, parte 2](#t-n1-10-3) y la cita que la sigue.')),
  ('¿Cuándo no aplica? Cuando las piezas son dos o tres y no cambian', P('la tabla de [T-N1.10.8, parte 2](#t-n1-10-8).')),
  ('Leés una clase con un constructor vacío y, adentro de un método', P('el «Qué no es» de la primera respuesta de [T-N1.10.5, parte 2](#t-n1-10-5).')),
  ('En la versión 2, ¿cuántos objetos `AltaDeTramo` se crean', P('el ciclo de vida de cada registro, en [T-N1.10.3, parte 4](#t-n1-10-3), y los seis pedidos de `pedidos.sh` en la apertura. La corrida no cuenta objetos: se razona.')),
  ('Necesitás una tarea que cada hora limpie algo de la base.', P('«Tarea de fondo», en [T-N1.10.5, parte 2](#t-n1-10-5).')),
  ('¿Cuándo no aplica? En el arranque, para algo que corre una vez', P('el último «Qué no es» de [T-N1.10.5, parte 2](#t-n1-10-5) y EJ-N1.3 en la parte 4.')),
  ('La API levanta en el servidor pero rechaza todas las rutas.', P('el orden de las fuentes, en la primera respuesta de [T-N1.10.6, parte 2](#t-n1-10-6), y el paso 6 de la parte 4.')),
  ('¿Qué valor de tu `appsettings.json` no tendría que estar', P('la fila de la cadena de conexión en [T-N1.10.6, parte 6](#t-n1-10-6) y [U-N3.5](#u-n3-5)<!-- etapa 6 -->.')),
  ('Corriste la API desde Visual Studio Code y dice', P('la segunda respuesta de [T-N1.10.6, parte 2](#t-n1-10-6) y «El entorno, medido», en la parte 4.')),
  ('¿Cuándo no aplica? Un valor que no cambia nunca entre computadoras', P('la primera respuesta de [T-N1.10.6, parte 2](#t-n1-10-6).')),
  ('Completá la tabla de la parte 2 para `ConsultaDeTramos`.', P('la tabla de [T-N1.10.8, parte 2](#t-n1-10-8) y el registro de `ConsultaDeTramos` en la versión 2 ([T-N1.10.3, parte 4](#t-n1-10-3)).')),
  ('Un compañero que viene de Spring busca', P('el «Qué no es» de la segunda respuesta de [T-N1.10.8, parte 2](#t-n1-10-8).')),
  ('¿Qué tendrías que cambiar en la versión 1 si `AltaDeTramo` pidiera', P('la última fila de la tabla de [T-N1.10.8, parte 2](#t-n1-10-8) y el resumen de [T-N1.10.3](#t-n1-10-3).')),
  ('¿Cuándo no aplica? Si nunca usaste Spring', P('el «¿Cuándo no aplica?» de [T-N1.10.3](#t-n1-10-3).')),
  ('Sumás un `RepositorioDeBacheos : IBacheoRepository`', P('la segunda respuesta de [T-N1.10.4, parte 2](#t-n1-10-4) y `AddInfrastructure` en la versión 3 (parte 4).')),
  ('¿Qué pasa si dos `Add…` de capas distintas registran la misma interfaz?', P('el orden de las llamadas en el `Program.cs` de la versión 3, en [T-N1.10.4, parte 4](#t-n1-10-4).')),
  ('La WebAPI referencia a Infrastructure. ¿Rompe la regla de dependencia?', P('el segundo «Qué no es» de [T-N1.3.2, parte 2](#t-n1-3-2).')),
  ('¿Cuándo no hace falta un `Add…` por proyecto?', P('la escalera de [T-N1.7.1](#t-n1-7-1).')),
  ('Sin correr nada: si se borra `builder.Services.AddSingleton(new RutasConocidas', P('«Falla 1» y «Cómo leer el error», en [T-N1.10.7, parte 4](#t-n1-10-7); quién pide `RutasConocidas`, en [T-N1.10.5, parte 2](#t-n1-10-5).')),
  ('La API arranca en el servidor y un usuario reporta', P('«Falla 2», en [T-N1.10.7, parte 4](#t-n1-10-7), y la primera respuesta de la parte 2.')),
  ('¿Por qué EJ-N1.7 arranca en Development sin `AddApplication`', P('la segunda respuesta de [T-N1.10.7, parte 2](#t-n1-10-7) y la falla provocada de EJ-N1.7, en [T-N1.10.4, parte 4](#t-n1-10-4).')),
  ('¿Qué parte de la definición de terminado deja sin comprobar', P('el «Qué no es» de [T-N1.10.7, parte 2](#t-n1-10-7) y la fila E4 de la parte 3.')),
  ('¿Cuándo no aplica? En un programa sin host ni contenedor, como la versión 1', P('la falla provocada de EJ-N1.2, en [T-N1.10.3, parte 4](#t-n1-10-3).')),
 ],
}

# ---------------------------------------------------------------- §1.3 órdenes que faltan (de la SALIDA.md)
ORDENES = {
 'U-N1.2': [(
  'Para volver al estado inicial, se quita la referencia con la ruta del `.csproj` y se borra `Atajo.cs` (`SALIDA.md`, paso 6, últimas órdenes). ',
  'Para volver al estado inicial, se quita la referencia con la ruta del `.csproj` y se borra `Atajo.cs` (`SALIDA.md`, paso 6, últimas órdenes):\n\n'
  '```bash\n'
  'dotnet remove src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj\n'
  'rm src/EJ-N1.11.Tramos.Domain/Atajo.cs\n'
  '```\n\n')],
 'U-N1.3': [(
  '**La corrección** (`SALIDA.md`, paso 5): se vuelve a `AddScoped<AltaDeTramoHandler>()` y `dotnet test` da las 36 pruebas en verde.',
  '**La corrección** (`SALIDA.md`, paso 5): se vuelve a `AddScoped<AltaDeTramoHandler>()` y `dotnet test` da las 36 pruebas en verde.\n\n'
  '```bash\n'
  "sed -i 's/services.AddSingleton<AltaDeTramoHandler>();/services.AddScoped<AltaDeTramoHandler>();/' src/EJ-N1.14.Tramos.Application/DependencyInjection.cs\n"
  'dotnet test EJ-N1.14-Ciclos-De-Vida.slnx\n'
  '```')],
 'U-N1.10': [
  ('**Falla 1: servicio sin registrar.** Se comenta la línea de `AddSingleton<TramosEnMemoria>()`, que `AltaDeTramo` y `ConsultaDeTramos` piden. Compila con 0 errores.',
   '**Falla 1: servicio sin registrar.** Se comenta la línea de `AddSingleton<TramosEnMemoria>()`, que `AltaDeTramo` y `ConsultaDeTramos` piden, se compila y se corre como arriba, una vez con `Development` y otra con `Production` (`SALIDA.md`, paso 3):\n\n'
   '```bash\n'
   "sed -i 's|^builder.Services.AddSingleton<TramosEnMemoria>();|// builder.Services.AddSingleton<TramosEnMemoria>();|' src/EJ-N1.22.Arranque/Program.cs\n"
   'dotnet build EJ-N1.22-Errores-De-Arranque.slnx -v q -clp:NoSummary\n'
   'cd src/EJ-N1.22.Arranque && ASPNETCORE_ENVIRONMENT=Production dotnet run --no-build --urls http://localhost:5000\n'
   '```\n\n'
   'Compila con 0 errores.'),
  ('**Falla 2: Scoped dentro de Singleton.** `AltaDeTramo` pasa de `AddScoped` a `AddSingleton`, y sigue pidiendo `UsuarioActual`, que es Scoped. Compila con 0 errores.',
   '**Falla 2: Scoped dentro de Singleton.** `AltaDeTramo` pasa de `AddScoped` a `AddSingleton`, y sigue pidiendo `UsuarioActual`, que es Scoped. Se compila y se corre como en la falla 1 (`SALIDA.md`, paso 4):\n\n'
   '```bash\n'
   "sed -i 's|^builder.Services.AddScoped<AltaDeTramo>();|builder.Services.AddSingleton<AltaDeTramo>();|' src/EJ-N1.22.Arranque/Program.cs\n"
   '```\n\n'
   'Compila con 0 errores.'),
 ],
}

# ---------------------------------------------------------------- principal
def procesar(cap):
    ruta = G / f'{cap}.md'
    lineas = ruta.read_text(encoding='utf-8').split('\n')
    cambios, faltan = [], []
    tipo = partes(lineas)
    # fechas en el texto
    for i, l in enumerate(lineas):
        if tipo[i] != 'texto': continue
        n = l
        for rx, rep in FECHAS_TEXTO: n = rx.sub(rep, n)
        if n != l: lineas[i] = n; cambios.append(('fecha', i + 1))
    for viejo, nuevo in FUENTES_EXTRA.get(cap, []):
        for i, l in enumerate(lineas):
            if tipo[i] == 'fuentes' and viejo in l:
                lineas[i] = l.replace(viejo, nuevo); cambios.append(('fecha-a-fuentes', i + 1))
    ajustar_fuentes(lineas, tipo, cambios)
    # anclas y siglas
    for viejo, nuevo in ANCLAS.get(cap, []):
        idx = [i for i, l in enumerate(lineas) if tipo[i] != 'code' and viejo in l]
        if len(idx) != 1: faltan.append(('ancla', viejo[:50], len(idx))); continue
        lineas[idx[0]] = lineas[idx[0]].replace(viejo, nuevo, 1); cambios.append(('ancla', idx[0] + 1))
    # órdenes
    for viejo, nuevo in ORDENES.get(cap, []):
        idx = [i for i, l in enumerate(lineas) if tipo[i] == 'texto' and viejo in l]
        if len(idx) != 1: faltan.append(('orden', viejo[:50], len(idx))); continue
        lineas[idx[0]] = lineas[idx[0]].replace(viejo, nuevo, 1); cambios.append(('orden', idx[0] + 1))
    # pistas
    salida, en5 = [], False
    usadas = set()
    for l in lineas:
        salida.append(l)
        if l.startswith('#### '):
            en5 = l.startswith('#### 5. Preguntas guía')
        if en5 and l.startswith('- '):
            hits = [k for k, (q, p) in enumerate(PISTAS.get(cap, [])) if q in l]
            if len(hits) == 1 and hits[0] not in usadas:
                usadas.add(hits[0]); salida.append(PISTAS[cap][hits[0]][1]); cambios.append(('pista', len(salida)))
            else:
                faltan.append(('pista', l[:60], len(hits)))
    for k, (q, p) in enumerate(PISTAS.get(cap, [])):
        if k not in usadas: faltan.append(('pista-sin-pregunta', q[:50], 0))
    # fórmula de C1: se quita la línea y la línea vacía que la sigue
    final, saltar = [], False
    for l in salida:
        if saltar and l.strip() == '': saltar = False; continue
        saltar = False
        if l.strip() in C1_SOLA: cambios.append(('c1', l.strip()[:40])); saltar = True; continue
        final.append(l)
    texto = '\n'.join(final)
    return ruta, texto, cambios, faltan

if __name__ == '__main__':
    for cap in ('U-N1.10', 'U-N1.2', 'U-N1.3'):
        ruta, texto, cambios, faltan = procesar(cap)
        resumen = {}
        for c in cambios: resumen[c[0]] = resumen.get(c[0], 0) + 1
        print(cap, resumen, 'FALTAN:' if faltan else '', faltan if faltan else '')
        if ESCRIBIR: ruta.write_text(texto, encoding='utf-8')
