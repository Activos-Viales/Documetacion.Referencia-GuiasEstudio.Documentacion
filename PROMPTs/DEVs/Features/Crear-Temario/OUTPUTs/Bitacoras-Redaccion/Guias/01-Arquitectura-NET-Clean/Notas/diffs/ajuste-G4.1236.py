#!/usr/bin/env python3
"""Fase 1236, grupo G4: ajuste mecánico, pistas, órdenes y siglas en U-N2.1, U-N2.7, U-N2.2 y U-N2.3.
Parte de las copias *.orig (el estado de la 1234) y escribe en G1. Cada reemplazo exige su número exacto de apariciones."""
import sys, subprocess, pathlib

G1 = pathlib.Path('/vm_ext/workspaces/workspace-dev/GROUPs/Activo-Viales/Documentacion-Referencia/'
                  'Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/'
                  'OUTPUTs/Bitacoras-Redaccion/Guias/01-Arquitectura-NET-Clean')
AQUI = pathlib.Path(__file__).parent
MR = ('Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia '
      '([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).')
ART = '`ART` es el temario de las guías (ver el [marco de referencia](#mr-fuentes)<!-- etapa 6 -->)'
ML = 'https://learn.microsoft.com/en-us/ef/core/'
LAB = 'https://github.com/hdcm-dev/Lab-Documentos'
ARQ_LARGA = (f'[hdcm-dev/Lab-Documentos]({LAB}), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` '
             '(versión 2.5.0, revisión `19fa5b9`, consultado el 2026-12-09)')


def bloque(intro, lineas):
    return intro + '\n\n```bash\n' + '\n'.join(lineas) + '\n```'


# ---------------------------------------------------------------- órdenes
N27_TEST = ('dotnet test tests/EJ-N2.7.Tramos.Infrastructure.Tests/EJ-N2.7.Tramos.Infrastructure.Tests.csproj '
            '--no-build --filter "Category=Base" --logger "console;verbosity=detailed"')
ORD_N21_3 = bloque(
    'Cómo se reproduce el paso 17, cuando ya están el proveedor ([T-N2.2.1](#t-n2-2-1)) y la migración '
    '([T-N2.3.1](#t-n2-3-1)): desde la carpeta del ejemplo, adentro del contenedor del SDK (cómo se abren la base '
    'y el SDK está en `SALIDA.md`, «Segunda parte · Qué se corrió»):',
    ['dotnet build EJ-N2.7-Esquema-Desde-Diccionario.slnx', N27_TEST])
ORD_N21_5 = bloque('La orden del paso 17, la misma de [T-N2.1.3](#t-n2-1-3), desde la carpeta del ejemplo:',
                   ['dotnet build EJ-N2.7-Esquema-Desde-Diccionario.slnx', N27_TEST])

P10 = '--project src/EJ-N2.10.Tramos.Infrastructure --startup-project src/EJ-N2.10.Tramos.WebAPI'
ORD_N22 = bloque(
    'Cómo se reproducen los pasos 3, 4, 6 y 9, desde la carpeta del ejemplo, adentro del contenedor del SDK '
    '(cómo se abren la base y el SDK está en `SALIDA.md`, «Qué se corrió»; allí las órdenes salen sin las '
    'comillas con que se escriben):',
    ['dotnet build EJ-N2.10-Geometria-Tramo.slnx                                   # paso 1',
     'dotnet tool restore                                                         # paso 3',
     'cat src/EJ-N2.10.Tramos.Infrastructure/Persistence/Migrations/*_Geometria.cs',
     f'dotnet ef migrations script Inicial Geometria {P10} --no-build   # paso 4',
     'dotnet test tests/EJ-N2.10.Tramos.Infrastructure.Tests --no-build --filter "FullyQualifiedName~GeometriaSinBaseTests" --logger "console;verbosity=detailed"   # paso 6',
     f'dotnet ef database update {P10} --no-build   # paso 8: la base, con Inicial y Geometria',
     'dotnet test tests/EJ-N2.10.Tramos.Infrastructure.Tests --no-build --filter "Category=Base&FullyQualifiedName~GeometriaTests" --logger "console;verbosity=detailed"   # paso 9, con la sonda'])

INS9 = ('docker exec -i tramos-pg psql -U postgres -d tramos -c "INSERT INTO \\"Zonas\\" VALUES (1, \'Zona Norte\'), '
        '(2, \'Zona Sur\'); INSERT INTO \\"Rutas\\" (\\"Codigo\\", \\"Nombre\\", \\"ZonaId\\") VALUES (\'RN9999\', '
        '\'Ruta de ejemplo\', 1), (\'RN9998\', \'Ruta del puerto\', 1), (\'RH0001\', \'Ruta del sur\', 2); INSERT INTO '
        '\\"Tramos\\" (\\"Id\\", \\"Codigo\\", \\"ProgresivaOrigenKm\\", \\"ProgresivaDestinoKm\\", \\"RutaCodigo\\") '
        'VALUES (gen_random_uuid(), \'RN99990020\', 0, 12.5, \'RN9999\'), (gen_random_uuid(), \'RN99990030\', 12.5, 20, '
        '\'RN9999\');"')
ORD_N23_1 = bloque(
    'Las órdenes de `psql` de los pasos 9, 12 y 14 corren en otra terminal, en el host, desde la raíz del '
    'repositorio; después de corregir la migración (paso 13), los pasos 14 y 15 vuelven al contenedor del SDK '
    '(las órdenes, de `SALIDA.md`):',
    ['# en el host: paso 9, los datos que ya estaban',
     INS9,
     '# en el host: pasos 12 y 14, el historial y los tramos',
     'docker exec -i tramos-pg psql -U postgres -d tramos -c \'SELECT "MigrationId", "ProductVersion" FROM "__EFMigrationsHistory"\'',
     'docker exec -i tramos-pg psql -U postgres -d tramos -c \'SELECT "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm" FROM "Tramos" ORDER BY 1\'',
     '# en el contenedor del SDK: paso 14, la migración corregida; paso 15, otra vez y la compuerta',
     'dotnet ef database update $P',
     'dotnet ef database update $P',
     'dotnet ef migrations has-pending-model-changes $P'])
INS17 = ('docker exec -i tramos-pg psql -U postgres -d tramos_script -c "INSERT INTO \\"Zonas\\" VALUES (1, \'Zona Norte\'); '
         'INSERT INTO \\"Rutas\\" (\\"Codigo\\", \\"Nombre\\", \\"ZonaId\\") VALUES (\'RN9999\', \'Ruta de ejemplo\', 1); '
         'INSERT INTO \\"Tramos\\" (\\"Id\\", \\"Codigo\\", \\"ProgresivaOrigenKm\\", \\"ProgresivaDestinoKm\\", '
         '\\"RutaCodigo\\") VALUES (gen_random_uuid(), \'RN99990020\', 0, 12.5, \'RN9999\'), (gen_random_uuid(), '
         '\'RN99990030\', 12.5, 20, \'RN9999\');"')
ORD_N23_2 = bloque(
    'Cómo se prepara `tramos_script` (paso 17), con `$P` como en [T-N2.3.1](#t-n2-3-1):',
    ['# en el contenedor del SDK: la base, sólo con Inicial',
     'dotnet ef database update Inicial $P --connection "Host=localhost;Port=5432;Database=tramos_script;Username=postgres;Password=guias"',
     '# en el host, desde la raíz del repositorio: los mismos dos tramos',
     INS17])

# ---------------------------------------------------------------- reemplazos
R = {
 'U-N2.1': [
  ('el bacheo cuelga de la fila del tramo.\n', f'el bacheo cuelga de la fila del tramo. {MR}\n', 1),
  ('pantalla» (`PA:L239`), en la parte', 'pantalla»<!-- etapa 6: PA:L239 -->, en la parte', 1),
  ('diccionario» (`PA:L206`), y con dos', 'diccionario»<!-- etapa 6: PA:L206 -->, y con dos', 1),
  ('(`ART` §5.1.3, ficha de U-N2.1)', f'(`ART` §5.1.3, ficha de U-N2.1; {ART})', 1),
  (', medido en nuget.org el 2026-12-08)', ')', 1),
  ('«relaciones declaradas» (`PA:L260`)', '«relaciones declaradas»<!-- etapa 6: PA:L260 -->', 1),
  ('Resuelve el «rechazo de datos inválidos según el diccionario» (`PA:L206`) para',
   'Resuelve el «rechazo de datos inválidos según el diccionario» que pide el Plan de Trabajo de la PPS<!-- etapa 6: PA:L206 --> para', 1),
  (f'modeling/indexes), consultado el 2026-12-09)', 'modeling/indexes))', 1),
  (f'([Microsoft Learn, *Indexes*]({ML}modeling/indexes), 2026-12-09)', f'([*Indexes*]({ML}modeling/indexes))', 1),
  (f'[Microsoft Learn, *Indexes*]({ML}modeling/indexes), 2026-12-09):', f'[*Indexes*]({ML}modeling/indexes)):', 1),
  ('(versión 2.5.0, revisión `19fa5b9`, consultado el 2026-12-09); `ARQ:L1731` es su línea',
   '(versión 2.5.0, revisión `19fa5b9`); `ARQ:L1731` es su línea', 1),
  ('value-conversions), consultado el 2026-12-09)', 'value-conversions))', 1),
  (f'value-conversions) y [*Indexes*]({ML}modeling/indexes), consultados el 2026-12-09;',
   f'value-conversions), consultado el 2026-12-09; [*Indexes*]({ML}modeling/indexes);', 1),
  ('core-concepts.html), consultado el 2026-12-09)', 'core-concepts.html))', 1),
  (f'y §5.3, en {ARQ_LARGA}, con las capturas', f'y §5.3, en [`ARQ`]({LAB}) (revisión `19fa5b9`), con las capturas', 1),
  ('saving/transactions), consultado el 2026-12-09)', 'saving/transactions))', 1),
  (f'([Microsoft Learn, *Transactions*]({ML}saving/transactions), 2026-12-09)', f'([*Transactions*]({ML}saving/transactions))', 1),
  (f'§5.5, en {ARQ_LARGA}, con las capturas `capturas/L18', f'§5.5, en [`ARQ`]({LAB}) (revisión `19fa5b9`), con las capturas `capturas/L18', 1),
  ('iniciales» (`PC:L178`)', 'iniciales»<!-- etapa 6: PC:L178 -->', 1),
  ('querying/tracking), consultado el 2026-12-09). **', 'querying/tracking)). **', 1),
  (f'`ARQ` §5.5, en {ARQ_LARGA}, con la captura', f'[`ARQ`]({LAB}) §5.5 (revisión `19fa5b9`), con la captura', 1),
  ('\nDónde: EJ-N2.7, `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`, `SALIDA.md`, pasos 4 y 17,',
   f'\n{ORD_N21_3}\n\nDónde: EJ-N2.7, `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`, `SALIDA.md`, pasos 4 y 17,', 1),
  ('cómo se levanta la base está en `SALIDA.md`, «Segunda parte · Qué se corrió».\n',
   f'cómo se levanta la base está en `SALIDA.md`, «Segunda parte · Qué se corrió».\n\n{ORD_N21_5}\n', 1),
 ],
 'U-N2.7': [
  ('cambia cómo se pide la evidencia, no el código.\n', f'cambia cómo se pide la evidencia, no el código. {MR}\n', 1),
  ('change-tracking/), consultada el 2026-12-09)', 'change-tracking/))', 1),
  ('(*Change Tracking*, 2026-12-09)', '(*Change Tracking*)', 3),
  ('modeling/relationships), consultada el 2026-12-09)', 'modeling/relationships))', 1),
  ('(*Introduction to relationships*, «Find out more», consultada el 2026-12-09)', '(*Introduction to relationships*, «Find out more»)', 1),
  ('(*Introduction to relationships*, «Using relationships», 2026-12-09)', '(*Introduction to relationships*, «Using relationships»)', 1),
  ('modeling/inheritance), consultada el 2026-12-09)', 'modeling/inheritance))', 1),
  ('modeling/complex-types), consultada el 2026-12-09)', 'modeling/complex-types))', 1),
  ('ef-core-11.0/whatsnew), consultada el 2026-12-09)', 'ef-core-11.0/whatsnew))', 1),
  (f'change-tracking/), consultada el 2026-12-09.\n- Repositorio de guías, revisión `883da15`: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (`src/',
   f'change-tracking/).\n- Repositorio de guías, revisión `883da15`: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (`src/', 1),
 ],
 'U-N2.2': [
  ('prepara el Bloque 1 (contexto C3).\n', f'prepara el Bloque 1 (contexto C3). {MR}\n', 1),
  ('(`ART` §5.1.3, ficha de U-N2.2)', f'(`ART` §5.1.3, ficha de U-N2.2; {ART})', 1),
  ('(Microsoft Learn, *NuGet Package Dependency Resolution*, consultada el 2026-12-09)', '(Microsoft Learn, *NuGet Package Dependency Resolution*)', 1),
  ('*GRANT*, consultada el 2026-12-09;', '*GRANT*;', 1),
  ('(*INSERT*, versión 19, consultada el 2026-12-09)', '(*INSERT*, versión 19)', 1),
  ('*PostgreSQL Error Codes*, consultado el 2026-12-09)', '*PostgreSQL Error Codes*)', 1),
  ('(*Spatial Mapping with NetTopologySuite*, consultada el 2026-12-09)', '(*Spatial Mapping with NetTopologySuite*)', 1),
  ('(*ST_Length*, consultada el 2026-12-09)', '(*ST_Length*)', 1),
  ('publicada el 2025-03-12 y consultada el 2026-12-09', 'publicada el 2025-03-12', 1),
  ('spatialreference.org, consultados el 2026-12-09)', 'spatialreference.org)', 1),
  ('otras vías que llegan a la misma base sin pasar por el código.\n\n**Temas.**',
   f'otras vías que llegan a la misma base sin pasar por el código.\n\n{ORD_N22}\n\n**Temas.**', 1),
 ],
 'U-N2.3': [
  ('cómo se pide la evidencia, no la migración.\n', f'cómo se pide la evidencia, no la migración. {MR}\n', 1),
  ('managing-schemas/migrations/), consultada el 2026-12-09)', 'managing-schemas/migrations/))', 1),
  ('managing-schemas/migrations/applying), consultada el 2026-12-09)', 'managing-schemas/migrations/applying))', 1),
  ('data-initialization.html), consultada el 2026-12-09)', 'data-initialization.html))', 1),
  ('managing-schemas/migrations/), consultadas el 2026-12-09.\n- Lab-Documentos (repositorio público), revisión `19fa5b9`: `…/60',
   'managing-schemas/migrations/).\n- Lab-Documentos (repositorio público), revisión `19fa5b9`: `…/60', 1),
  ('managing-schemas/migrations/applying), consultada el 2026-12-09.\n', 'managing-schemas/migrations/applying).\n', 2),
  ('\nLo que salió (`SALIDA.md`, pasos 4, 7, 11 y 12):', f'\n{ORD_N23_1}\n\nLo que salió (`SALIDA.md`, pasos 4, 7, 11 y 12):', 1),
  ('y una tercera, `tramos_bundle`, que no existe.\n', f'y una tercera, `tramos_bundle`, que no existe.\n\n{ORD_N23_2}\n', 1),
 ],
}
# U-N2.7: la misma línea de «Fuentes» está en T-N2.7.3 (primera mención de *Introduction to relationships*) y en T-N2.7.5
REL_CT = (f'[*Introduction to relationships*]({ML}modeling/relationships) y [*Change Tracking - EF Core*]({ML}change-tracking/), '
          'consultadas el 2026-12-09.')
NTH = {'U-N2.7': [(REL_CT, [
    f'[*Introduction to relationships*]({ML}modeling/relationships), consultada el 2026-12-09, y [*Change Tracking - EF Core*]({ML}change-tracking/).',
    f'[*Introduction to relationships*]({ML}modeling/relationships) y [*Change Tracking - EF Core*]({ML}change-tracking/).'])]}

# ---------------------------------------------------------------- pistas (comienzo único de la pregunta -> pista)
def p(t):
    return '  - *Pista:* ' + t

PISTAS = {
 'U-N2.1': [
  ('¿De qué tabla cuelga el tramo', 'la clave foránea, en [T-N2.1.4, parte 2](#t-n2-1-4) («Del diccionario a la tabla»), y el SQL del paso 12, en la parte 4.'),
  ('¿Qué restricción impide una superficie', 'el segundo concepto de [T-N2.1.4, parte 2](#t-n2-1-4) («¿Qué valor inválido rechaza la base…?») y la fila E3 de la parte 3.'),
  ('Te dan una fila nueva del diccionario', 'la plantilla de la traducción, en [T-N2.1.4, parte 7](#t-n2-1-4), campo por campo; quién llena una columna que la clase no tiene, en la propiedad en la sombra de la parte 2.'),
  ('¿Por qué `RutaCodigo` no es una propiedad', 'la propiedad en la sombra, en [T-N2.1.4, parte 2](#t-n2-1-4), y el adaptador escrito a mano de [T-N2.1.2, parte 4](#t-n2-1-2).'),
  ('¿Dónde se escribe el mapeo del tramo', 'los dos primeros conceptos de [T-N2.1.1, parte 2](#t-n2-1-1) y los cuatro archivos de EJ-N2.7 en la parte 4.'),
  ('Si mañana la columna `Codigo`', 'el primer concepto de [T-N2.1.1, parte 2](#t-n2-1-1) y la configuración del tramo en la parte 4.'),
  ('¿Qué pasaría con la regla de dependencia', '[T-N2.1.1, parte 4](#t-n2-1-1), «La falla provocada: el mapeo dentro de la entidad» (paso 6).'),
  ('Una consulta de tramos falla por el formato', '[T-N2.1.1, parte 4](#t-n2-1-1), «Un límite del conversor», y «Lo que la base no rechaza», al final de [T-N2.1.4, parte 4](#t-n2-1-4).'),
  ('¿Qué regla no puede vivir en el repositorio', 'el «Qué no es» del primer concepto de [T-N2.1.2, parte 2](#t-n2-1-2) y el comentario del adaptador en la parte 4; las reglas del tramo, en [U-N1.4](#u-n1-4)<!-- etapa 6 --> y [U-N1.5](#u-n1-5)<!-- etapa 6 -->.'),
  ('Te piden guardar los tramos en otro motor', 'los dos conceptos de [T-N2.1.2, parte 2](#t-n2-1-2) y, en la parte 4, EJ-N2.1 y las órdenes de la huella de EJ-N2.7.'),
  ('¿Por qué la huella de tu corrida', 'el «Qué no es» del segundo concepto de [T-N2.1.2, parte 2](#t-n2-1-2) y el párrafo que sigue a las órdenes de la parte 4.'),
  ('¿Quién llena `RutaCodigo`', 'el adaptador de [T-N2.1.2, parte 4](#t-n2-1-2); qué pasa si falta, en la clave foránea de [T-N2.1.4, parte 2](#t-n2-1-4).'),
  ('¿Qué pasa si nadie confirma', 'EJ-N2.2, en [T-N2.1.3, parte 4](#t-n2-1-3), y el primer concepto de la parte 2.'),
  ('¿Cuándo la confirmación sube', 'el segundo concepto de [T-N2.1.3, parte 2](#t-n2-1-3) y EJ-N2.3 en la parte 4.'),
  ('El alta del bacheo guarda el bacheo', 'el segundo concepto de [T-N2.1.3, parte 2](#t-n2-1-3); en la parte 4, EJ-N2.3 y «Transacción explícita (opcional)».'),
  ('¿Por qué el repositorio y la unidad de trabajo', 'el párrafo que sigue a `UnidadDeTrabajo`, en [T-N2.1.3, parte 4](#t-n2-1-3), y el primer concepto de [T-N2.7.1, parte 2](#t-n2-7-1).'),
  ('¿Qué método del repositorio sólo lee', 'la regla de esta guía, al final de [T-N2.1.5, parte 4](#t-n2-1-5), y `TramoRepository` en [T-N2.1.2, parte 4](#t-n2-1-2).'),
  ('¿Qué devuelve la lectura si en la misma unidad', 'el segundo concepto de [T-N2.1.5, parte 2](#t-n2-1-5).'),
  ('Un usuario dice que corrigió el nombre', '[T-N2.1.5, parte 4](#t-n2-1-5), «La falla provocada» y «El contraste».'),
  ('¿Por qué dos lecturas sin seguimiento', 'la línea «¿La misma ruta, leída dos veces, es el mismo objeto?» de la salida de [T-N2.1.5, parte 4](#t-n2-1-5) y la respuesta del primer concepto de la parte 2; cuándo importa, pensalo con la falla provocada de la parte 4.'),
 ],
 'U-N2.7': [
  ('En tu alta de bacheo, ¿en qué línea nace', 'el segundo concepto de [T-N2.7.1, parte 2](#t-n2-7-1) y, en la parte 4, el `await using var db = Nuevo();` de las pruebas con base.'),
  ('Te pasan un servicio registrado con `AddSingleton`', 'las dos pruebas de la vida del contexto (`ConValidacion`), en [T-N2.7.1, parte 4](#t-n2-7-1), con las órdenes para correrlas.'),
  ('Un repositorio crea su propio contexto', 'la cita del primer concepto de [T-N2.7.1, parte 2](#t-n2-7-1) y el párrafo que sigue a `UnidadDeTrabajo`, en [T-N2.1.3, parte 4](#t-n2-1-3).'),
  ('Para tu alta de bacheo, ¿qué estado', 'la tabla de estados de [T-N2.7.2, parte 2](#t-n2-7-2), «El alta» en la parte 4 y la plantilla de la parte 7; las órdenes, en [T-N2.7.1, parte 4](#t-n2-7-1).'),
  ('¿Qué estado tiene el tramo si sólo cambié', 'la salida de «La edición: dos cambios de la misma propiedad», en [T-N2.7.2, parte 4](#t-n2-7-2): mirá la línea del tramo.'),
  ('¿Qué SQL sale si cambio dos veces', 'el primer concepto de [T-N2.7.2, parte 2](#t-n2-7-2) y «La edición: dos cambios de la misma propiedad», en la parte 4.'),
  ('`SaveChangesAsync` devolvió 0', 'la tabla de estados de [T-N2.7.2, parte 2](#t-n2-7-2) y «La falla provocada: el `Add` olvidado», en la parte 4; otras dos causas, en la falla provocada de [T-N2.1.5, parte 4](#t-n2-1-5) y en la cita del primer concepto de [T-N2.7.1, parte 2](#t-n2-7-1).'),
  ('En una relación uno a muchos', 'el primer concepto de [T-N2.7.3, parte 2](#t-n2-7-3) y la configuración del bacheo de EJ-N2.14, en la parte 4.'),
  ('¿Qué pasa si borrás un tramo con bacheos', 'el segundo concepto de [T-N2.7.3, parte 2](#t-n2-7-3) y la salida registrada de «La falla provocada: borrar un tramo con bacheos», en la parte 4.'),
  ('¿Le agregás al tramo una lista de bacheos', '«Fila 1, uno a muchos con la lista en los dos lados», de EJ-N2.15, en [T-N2.7.3, parte 4](#t-n2-7-3).'),
  ('QGIS borra un tramo con bacheos', 'el segundo concepto de [T-N2.7.3, parte 2](#t-n2-7-3) y la fila E3 de la parte 3.'),
  ('¿Quién más escribe en esas tablas', 'los conceptos de TPH, TPT y TPC en [T-N2.7.4, parte 2](#t-n2-7-4): mirá cuál deja una tabla común a la que apuntar con una clave foránea; y la fila E3 de la parte 3.'),
  ('¿Qué consulta es la más frecuente', 'el SQL de las filas 5 a 7 de EJ-N2.15, en [T-N2.7.4, parte 4](#t-n2-7-4).'),
  ('¿Cuántas columnas quedan en null en TPH', '«Fila 5, TPH», en [T-N2.7.4, parte 4](#t-n2-7-4), y lo que el Plan pide para las capas de QGIS, al final de la parte 2.'),
  ('Con EF Core 10, ¿cómo comprobás', '«El límite de la versión, medido», en [T-N2.7.4, parte 2](#t-n2-7-4), y «La falla provocada: TPT y TPC con un objeto de valor», en la parte 4.'),
  ('La pantalla muestra el código del tramo', 'el SQL de «`Include`» y el de «La proyección», en [T-N2.7.5, parte 4](#t-n2-7-5), y la comparación que sigue a la proyección.'),
  ('Después de tu consulta, ¿qué sigue el contexto', 'los «Estados después…» de cada salida de [T-N2.7.5, parte 4](#t-n2-7-5); por qué no seguir lo que no se cambia, en [T-N2.1.5, parte 2](#t-n2-1-5).'),
  ('Una navegación funciona en una prueba', '«La falla provocada: la navegación sin `Include`», en [T-N2.7.5, parte 4](#t-n2-7-5).'),
  ('¿Qué devuelve tu proyección para un tramo sin bacheos', 'la guía no lo corrió (SIN VERIFICAR, en la parte 4): el `LEFT JOIN` de «La proyección», en [T-N2.7.5, parte 4](#t-n2-7-5), dice qué esperar; se responde con tu corrida de EJ-N2.14, con las órdenes de [T-N2.7.1, parte 4](#t-n2-7-1).'),
 ],
 'U-N2.2': [
  ('¿Qué pieza le enseña a EF Core', 'el primer concepto de [T-N2.2.1, parte 2](#t-n2-2-1); qué hay debajo del proveedor, en la salida del paso 9, en la parte 4.'),
  ('Te piden pasar EJ-N2.7 de PostgreSQL', 'la salida del paso 9 de EJ-N2.7, en [T-N2.2.1, parte 4](#t-n2-2-1): paquetes por proyecto y la única línea que nombra el motor.'),
  ('¿Qué capa no se entera del cambio de motor', 'la salida del paso 9, proyecto por proyecto, en [T-N2.2.1, parte 4](#t-n2-2-1).'),
  ('En una revisión, alguien sube', '«La versión que se fija, con su excepción» y «Una trampa de versiones que se ve en el paso 9», en [T-N2.2.1, parte 4](#t-n2-2-1).'),
  ('La cadena de conexión de un compañero', 'el segundo concepto de [T-N2.2.1, parte 2](#t-n2-2-1).'),
  ('¿Qué no puede la cuenta de la aplicación', 'la tabla de cuentas del Plan, en [T-N2.2.2, parte 2](#t-n2-2-2), y la fila «Aplicación» de la tabla vía × permiso, en la parte 4.'),
  ('¿Qué tabla ve QGIS', 'la fila «Técnico (QGIS)» de la tabla vía × permiso, en [T-N2.2.2, parte 4](#t-n2-2-2), y el primer concepto de la parte 2.'),
  ('Le das a la cuenta de la aplicación', 'la cita de *GRANT* del segundo concepto de [T-N2.2.2, parte 2](#t-n2-2-2) y el primer intento de la sonda, en la parte 4; la orden de la sonda (paso 9), en la apertura de [U-N2.2](#u-n2-2).'),
  ('Una persona de nivel 1', 'la tabla de cuentas del Plan, en [T-N2.2.2, parte 2](#t-n2-2-2) (la fila «App»); quién es la persona lo enseña [U-N3.3](#u-n3-3)<!-- etapa 6 -->.'),
  ('¿Qué paquete y qué llamada suman la geometría', '«Paso 1» y «Falla provocada: sin `UseNetTopologySuite`», en [T-N2.2.3, parte 4](#t-n2-2-3).'),
  ('¿Quién calcula el largo en metros', '«Paso 6: el largo, medido de tres maneras», en [T-N2.2.3, parte 4](#t-n2-2-3).'),
  ('**¿Por qué el largo de mi tramo dio 0,05?**', 'el segundo concepto de [T-N2.2.3, parte 2](#t-n2-2-3) y el «Paso 6» de la parte 4.'),
  ('Revisás una migración que agrega `geometry`', '«Paso 3: la columna con tipo y sistema de referencia» y «Paso 7: lo que la columna rechaza», en [T-N2.2.3, parte 4](#t-n2-2-3).'),
  ('QGIS manda una línea sin SRID', '«Paso 7: lo que la columna rechaza», en [T-N2.2.3, parte 4](#t-n2-2-3).'),
 ],
 'U-N2.3': [
  ('¿Qué busco en la migración antes de aceptarla?', 'la falla del paso 11 y su corrección, en [T-N2.3.1, parte 4](#t-n2-3-1), y la lista de verificación de la parte 7.'),
  ('Agregás al tramo una columna obligatoria', 'lo que la herramienta le puso a la superficie en EJ-N2.8 (pasos 7 y 11) y quién da el valor en la corrección, en [T-N2.3.1, parte 4](#t-n2-3-1).'),
  ('En un pedido de revisión viene una migración nueva', 'el segundo concepto de [T-N2.3.1, parte 2](#t-n2-3-1).'),
  ('Te piden «arreglar la migración que falló', 'el párrafo de la corrección (paso 13), en [T-N2.3.1, parte 4](#t-n2-3-1): mirá dónde estaba aplicada la migración cuando se editó; y el primer concepto de [T-N2.3.2, parte 2](#t-n2-3-2).'),
  ('¿Qué dejo archivado para que otro aplique', 'el script idempotente de EJ-N2.8, pasos 16 a 18, en [T-N2.3.2, parte 4](#t-n2-3-2).'),
  ('¿Qué pierdo si uso el *bundle*', 'el tercer concepto de [T-N2.3.2, parte 2](#t-n2-3-2) y EJ-N2.5, en la parte 4.'),
  ('Te dan una base y no sabés en qué migración', 'los dos primeros conceptos de [T-N2.3.2, parte 2](#t-n2-3-2); la orden que lista las migraciones, en las órdenes de [T-N2.3.1, parte 4](#t-n2-3-1).'),
  ('¿Qué cuenta de la base aplica el script', 'la fila de la migración en la tabla vía × permiso de [T-N2.2.2, parte 4](#t-n2-2-2).'),
  ('¿Por qué el laboratorio usa `EnsureCreated`', 'EJ-N2.4, en [T-N2.3.3, parte 4](#t-n2-3-3), y el primer concepto de la parte 2.'),
  ('Encontrás `Database.EnsureCreated()`', 'el primer concepto de [T-N2.3.3, parte 2](#t-n2-3-3) y EJ-N2.13, en la parte 4.'),
  ('¿Qué avisa que cambié el modelo', 'el tercer concepto de [T-N2.3.3, parte 2](#t-n2-3-3).'),
  ('El equipo despliega dos instancias', 'el segundo concepto de [T-N2.3.3, parte 2](#t-n2-3-3) y la fila de la migración en la tabla vía × permiso de [T-N2.2.2, parte 4](#t-n2-2-2).'),
  ('¿Qué dice una migración que no se puede volver?', 'el segundo concepto de [T-N2.3.4, parte 2](#t-n2-3-4) y el boceto de la parte 4.'),
  ('¿Qué recupera la reversión', 'la cita de *Applying Migrations* del segundo concepto de [T-N2.3.4, parte 2](#t-n2-3-4).'),
  ('¿Quién escribe el número de esquema', 'el primer concepto de [T-N2.3.4, parte 2](#t-n2-3-4) y el boceto de la parte 4.'),
 ],
}


def main():
    for cap in ['U-N2.1', 'U-N2.7', 'U-N2.2', 'U-N2.3']:
        txt = (AQUI / f'{cap}.md.orig').read_text(encoding='utf-8')
        for old, new, n in R[cap]:
            c = txt.count(old)
            assert c == n, (cap, old[:70], c, n)
            txt = txt.replace(old, new)
        for old, news in NTH.get(cap, []):
            assert txt.count(old) == len(news), (cap, old[:60])
            for new in news:
                txt = txt.replace(old, new, 1)
        lines = txt.split('\n')
        sin_usar = []
        for pre, pista in PISTAS[cap]:
            idx = [i for i, l in enumerate(lines) if l.startswith('- ' + pre)]
            assert len(idx) == 1, (cap, pre, idx)
            i = idx[0]
            assert not lines[i + 1].startswith('  - *Pista:*'), (cap, pre)
            lines.insert(i + 1, p(pista))
        txt = '\n'.join(lines)
        dest = G1 / f'{cap}.md'
        dest.write_text(txt, encoding='utf-8')
        diff = subprocess.run(['diff', '-u', '--label', f'a/{cap}.md', '--label', f'b/{cap}.md',
                               str(AQUI / f'{cap}.md.orig'), str(dest)], capture_output=True, text=True).stdout
        (G1 / 'Notas' / 'diffs' / f'{cap}.1236.diff').write_text(diff, encoding='utf-8')
        print(cap, 'ok', len(PISTAS[cap]), 'pistas')



# ---------------------------------------------------------------- pistas de «¿Cuándo no aplica?» (por orden de aparición)
NO_APLICA = {
 'U-N2.1': ['la pregunta «¿Cuándo no aplica?» de [T-N2.1.1, parte 5](#t-n2-1-1), con el modelo de persistencia aparte.',
            'las «Fuentes» de [T-N2.1.1, parte 7](#t-n2-1-1), donde está `ARQ`.',
            'la consulta que va directo al contexto, en [T-N2.1.5, parte 4](#t-n2-1-5).',
            'EJ-N2.2, en [T-N2.1.3, parte 4](#t-n2-1-3): el repositorio que confirma en cada `AddAsync`.',
            'la regla de esta guía, al final de [T-N2.1.5, parte 4](#t-n2-1-5), y la proyección de [T-N2.7.5, parte 2](#t-n2-7-5).'],
 'U-N2.7': ['el `await using` de las pruebas con base, en [T-N2.7.1, parte 4](#t-n2-7-1), y el DAO de [U-N2.9](#u-n2-9).',
            '[T-N2.1.5, parte 2](#t-n2-1-5) y el segundo concepto de [T-N2.7.5, parte 2](#t-n2-7-5).',
            'la conversión del estado, en [T-N2.4.2](#t-n2-4-2), y el primer concepto de [T-N2.7.4, parte 2](#t-n2-7-4).',
            'el primer concepto de [T-N2.7.4, parte 2](#t-n2-7-4) y la fila E2 de la parte 3.',
            'los conceptos de [T-N2.7.2, parte 2](#t-n2-7-2) y la consulta de rutas de [T-N2.1.5, parte 4](#t-n2-1-5).'],
 'U-N2.2': ['las pruebas que no piden base, paso 10 de EJ-N2.7 (`SALIDA.md`), y el DAO de [U-N2.9](#u-n2-9).',
            '«Una advertencia sobre los ejemplos» y la fila de la migración de la tabla vía × permiso, en [T-N2.2.2, parte 4](#t-n2-2-2); la identidad, en [U-N3.3](#u-n3-3)<!-- etapa 6 -->.',
            'el compromiso «sin geometría», en [T-N2.2.3, parte 1](#t-n2-2-3).'],
 'U-N2.3': ['EJ-N2.4, en [T-N2.3.3, parte 4](#t-n2-3-3).',
            'la tabla de vías de [T-N2.3.2, parte 7](#t-n2-3-2), fila «Desarrollo».',
            'EJ-N2.4 y EJ-N2.13, en [T-N2.3.3, parte 4](#t-n2-3-3).',
            'el boceto de [T-N2.3.4, parte 4](#t-n2-3-4) y la marca del tema, en su cabecera.'],
}


def no_aplica(cap, txt):
    lines = txt.split('\n'); out = []; k = 0; parte5 = False
    for i, l in enumerate(lines):
        out.append(l)
        if l.startswith('#### '):
            parte5 = l.startswith('#### 5.')
        if parte5 and (l.startswith('- ¿Cuándo no aplica?') or l.startswith('- ¿Cuándo no conviene') or l.startswith('- ¿Cuándo no hacen falta')):
            out.append(p(NO_APLICA[cap][k])); k += 1
    assert k == len(NO_APLICA[cap]), (cap, k)
    return '\n'.join(out)


_main_viejo = main


def main():
    _main_viejo()
    for cap in NO_APLICA:
        dest = G1 / f'{cap}.md'
        txt = no_aplica(cap, dest.read_text(encoding='utf-8'))
        dest.write_text(txt, encoding='utf-8')
        diff = subprocess.run(['diff', '-u', '--label', f'a/{cap}.md', '--label', f'b/{cap}.md',
                               str(AQUI / f'{cap}.md.orig'), str(dest)], capture_output=True, text=True).stdout
        (G1 / 'Notas' / 'diffs' / f'{cap}.1236.diff').write_text(diff, encoding='utf-8')
        print(cap, 'no aplica:', len(NO_APLICA[cap]))


if __name__ == '__main__':
    main()
