"""Genera Plan-Ejecucion-Tradicional.csv (fase 1249, planificador tradicional).

Columnas según Jira.investigacion.md §3 y el instructivo: Work item ID, Work type,
Summary, Parent, Description, Labels, Labels, Story points.
Orden: épicas, después historias y tareas, al final las subtareas.
"""
import csv
import sys

filas = []  # (id, tipo, resumen, padre, descripcion, etiqueta1, etiqueta2, puntos)


def fila(tipo, resumen, padre, desc, e1, e2, puntos=""):
    filas.append([None, tipo, resumen, padre, desc, e1, e2, puntos])
    return len(filas)  # Work item ID secuencial = posición


# ---------------- Épicas ----------------
E1 = fila("Epic", "E1 · Del problema a la lista: relevamiento, análisis y plan", "",
          "Tareas 1 a 4 del plan, sin código. Cierra con el catálogo validado (encuentro 1, 16 h) y con el diseño y el plan aprobados (encuentro 2, 32 h).",
          "compromiso", "equipo")
E2 = fila("Epic", "E2 · Entorno y esqueleto de punta a punta", "",
          "Tarea 5 del plan: entorno con versiones fijas y un esqueleto que atraviesa todas las capas con una entidad de ejemplo, sin geometría. Primera integración aprobada a las 36 h.",
          "compromiso", "equipo")
E3 = fila("Epic", "E3 · La red: zonas, rutas y tramos con superficie", "",
          "Porción A (tarea 6). Consulta de zonas y rutas; alta, cambio y consulta del tramo sin geometría; carga inicial. A integra el tramo en modelo y base a las 39 h.",
          "compromiso", "porcion-a")
E4 = fila("Epic", "E4 · El inventario: catálogo y bacheo", "",
          "Porción B (tarea 6). B conduce el catálogo; patrón común para los elementos del tramo; el bacheo como primer tipo. B integra el bacheo a las 45 h.",
          "compromiso", "porcion-b")
E5 = fila("Epic", "E5 · Acceso y trazabilidad: niveles y autor", "",
          "Porción C (tarea 6). Niveles 1 (consulta) y 2 (carga) en el servidor; fecha y autor sin suplantación, primero en la entidad de ejemplo y el tramo, después en el bacheo.",
          "compromiso", "porcion-c")
E6 = fila("Epic", "E6 · El compromiso desde cero: base, datos y aceptación", "",
          "Tareas 7 y 8 del plan. Base versionada, datos iniciales y usuarios; el sistema levanta en otra computadora con contenedores; aceptación y usabilidad breve (46 a 49 h). Cierra en el encuentro 3 (51 h).",
          "compromiso", "equipo")
E7 = fila("Epic", "E7 · Documentación, traspaso y defensa", "",
          "Tareas 9 y 10 del plan (52 a 60 h). Cierra en el encuentro 4: demostración, exposición y defensa individual.",
          "compromiso", "equipo")
E8 = fila("Epic", "E8 · Bloque 1: geometría, mapa y QGIS", "",
          "Ampliación, después de las 60 h; no se evalúa. Geometría y ejemplo espacial; señal horizontal; bajas lógicas; cuentas de técnico y de consulta; corrección de geometría y autor desde QGIS; capas publicadas y mapa; respaldo. Sus historias se escriben al refinar.",
          "bloque-1", "horizonte")
E9 = fila("Epic", "E9 · Bloque 2: más tipos y alta desde QGIS", "",
          "Ampliación; no se evalúa. Tipos 3.º a 6.º y sus capas; control de tipos; tramo incompleto; alta de tramos desde QGIS con ruta y código; prueba exploratoria de KMZ. Sus historias se escriben al refinar.",
          "bloque-2", "horizonte")
E10 = fila("Epic", "E10 · Bloque 3: ficha del tramo, KMZ y zonas y rutas", "",
           "Ampliación; no se evalúa. Ficha del tramo; importación de KMZ, opcional; alta, baja y cambio de zonas y rutas, entre otros. Sus historias se escriben al refinar.",
           "bloque-3", "horizonte")

# ---------------- Historias y tareas ----------------
# E1 · tareas 1 a 4
T11 = fila("Task", "Arranque y entrevistas: una por perfil (carga, técnico QGIS, consulta)", E1,
           "Tarea 1. Reunión de arranque; al menos una entrevista por perfil, con el guion revisado por la facultad; la primera, con un tutor presente. Entregable: minuta, guion y entrevistas.",
           "sprint-1", "equipo", 3)
T12 = fila("Task", "Proceso actual con la geometría y glosario verificado", E1,
           "Tarea 1. El proceso de hoy desde planillas y notas, cómo se trabaja la geometría, la consulta rápida, qué trae la exportación del sistema anterior frente a un archivo armado a mano. Entregable: proceso actual y glosario.",
           "sprint-1", "equipo", 3)
T13 = fila("Task", "Modelo de dominio e informe de fuentes de datos", E1,
           "Tarea 2. Red, zona, ruta, tramo, elemento, usuario y autoría; informe de fuentes (formato, sistema de referencia, cobertura, origen).",
           "sprint-1", "equipo", 3)
T14 = fila("Task", "Catálogo v1 en dos sesiones", E1,
           "Tarea 2; B conduce. Seis tipos con sus campos (bacheo, señal horizontal, señal vertical, banquina, alcantarilla, defensa); los demás, preliminares. Se valida en el encuentro 1.",
           "sprint-1", "porcion-b", 5)
T15 = fila("Task", "Historias «dado, cuando, entonces» del compromiso", E1,
           "Tarea 2. Completas para el compromiso y listadas para los bloques. Las historias HC-1 a HC-9 de este plan son el punto de partida: se ajustan o se reemplazan con lo que salga de las entrevistas.",
           "sprint-1", "equipo", 5)
T16 = fila("Task", "Arquitectura y ADR, con convenciones", E1,
           "Tarea 3. Capas: dominio, aplicación, infraestructura, API y panel, en contenedores; la plataforma justificada con fuentes oficiales. Cada uno escribe su sección.",
           "sprint-2", "equipo", 3)
T17 = fila("Task", "Diccionario de datos v1 y diagrama de entidades", E1,
           "Tarea 3; C lo conduce. Zona, ruta, tramo, bacheo y la trazabilidad (fecha y autor).",
           "sprint-2", "porcion-c", 3)
T18 = fila("Task", "Informe preliminar del estudio de factibilidad", E1,
           "Tarea 3. Cada uno, su sección. Se presenta en el encuentro 2.",
           "sprint-2", "equipo", 2)
T19 = fila("Task", "Lista priorizada, plan con orden de integración, riesgos y métricas", E1,
           "Tarea 4. Lista en compromiso, Bloques 1 a 3 y horizonte; tres incrementos; definición de terminado; riesgos; métricas de rendimiento, usabilidad y mantenibilidad.",
           "sprint-2", "equipo", 3)
T110 = fila("Task", "Matriz de permisos por cuenta", E1,
            "Tarea 4. Nivel 1 consulta y nivel 2 carga, por operación, igual para el panel y para la API. La revisa el tutor del organismo.",
            "sprint-2", "porcion-c", 2)
# E2 · tarea 5
T21 = fila("Task", "Entorno con versiones fijas", E2,
           "Tarea 5 (17 a 24 h). .NET 10, Visual Studio Code, Git, motor de contenedores, QGIS; secretos fuera del repositorio; licencia y autores desde el primer aporte.",
           "sprint-2", "equipo", 2)
T22 = fila("Task", "Esqueleto de punta a punta con una entidad de ejemplo", E2,
           "Tarea 5. Una entidad de ejemplo (por ejemplo, el catálogo de tipos de superficie) que atraviesa todas las capas, sin geometría, y levanta con contenedores.",
           "sprint-2", "equipo", 5)
T23 = fila("Task", "Presentaciones de referentes y primer cambio en pares", E2,
           "Tarea 5 (33 a 36 h). Cada referente presenta su tema; primer cambio hecho en pares; primera integración de cada uno aprobada por los dos compañeros.",
           "sprint-3", "equipo", 2)
# E3 · porción A
HC1 = fila("Story", "HC-1 · Consultar zonas y rutas", E3,
           "Como persona de consulta, quiero ver las zonas y las rutas de cada una, para ubicar un tramo antes de cargarlo o de buscarlo. Criterio 1: dado el conjunto de ejemplo, cuando pido las rutas de la zona 1, entonces veo RN9999 y RN9998, y no veo RH0001. Criterio 2: dado cualquier usuario, cuando intenta crear, cambiar o borrar una zona o una ruta, entonces el sistema lo rechaza porque esa operación no existe en esta versión.",
           "sprint-3", "porcion-a", 2)
HC2 = fila("Story", "HC-2 · Dar de alta un tramo con su superficie", E3,
           "Como persona de carga, quiero registrar un tramo con su código, su superficie y sus progresivas, para que quede en la red y se pueda consultar. Criterio 1: dado que la ruta RN9999 existe y el código RN99990040 no está usado, cuando doy de alta ese tramo, pavimentado, de 20 a 31,5 km, entonces queda registrado y puedo consultarlo. Criterio 2: dado que RN99990040 ya existe, cuando intento darlo de alta otra vez, entonces el sistema lo rechaza y dice que el código ya existe. Criterio 3: dado un código que no respeta el formato, como RX12, cuando intento el alta, entonces el sistema lo rechaza y dice cuál es el formato esperado. Criterio 4: dada una progresiva de destino igual o menor que la de origen, cuando intento el alta, entonces el sistema la rechaza. Criterio 5: dado un pedido al que le falta un dato o con una superficie fuera del catálogo, cuando intento el alta, entonces el sistema lo rechaza sin guardar nada. Criterio 6: dado un código cuya ruta no existe, como RN12340010, cuando intento el alta, entonces el sistema lo rechaza.",
           "sprint-3", "porcion-a", 5)
HC3 = fila("Story", "HC-3 · Consultar un tramo y los tramos de una ruta", E3,
           "Como persona de consulta, quiero ver un tramo y la lista de los tramos de una ruta, para saber qué hay registrado. Criterio 1: dado el tramo RN99990020, cuando lo pido, entonces veo su identificador, su código, su superficie como palabra del catálogo y sus dos progresivas, y nada más. Criterio 2: dado un identificador que no existe, cuando lo pido, entonces el sistema responde que no lo encontró. Criterio 3: dada la ruta RN9999, cuando pido sus tramos, entonces veo RN99990020 y RN99990030.",
           "sprint-3", "porcion-a", 3)
HC4 = fila("Story", "HC-4 · Modificar un tramo", E3,
           "Como persona de carga, quiero corregir la superficie o las progresivas de un tramo, para que el registro siga al camino. Criterio 1: dado el tramo RN99990030, cuando cambio su superficie a pavimentada, entonces la consulta muestra la superficie nueva. Criterio 2: dado un cambio que rompe una regla, como un destino menor que el origen, cuando lo guardo, entonces el sistema lo rechaza y el tramo queda como estaba. Corregir el código o la ruta es del Bloque 2.",
           "sprint-3", "porcion-a", 3)
TA = fila("Task", "Carga inicial de la red, sin geometría", E3,
          "Porción A. Al menos una ruta con sus tramos, desde la exportación del sistema anterior o desde un archivo armado a mano, según lo acordado en el encuentro 1. Lo que exceda se propone para la Etapa 1.",
          "sprint-3", "porcion-a", 3)
# E4 · porción B
TB = fila("Task", "Patrón común para los elementos del tramo", E4,
          "Porción B. Lo que comparten todos los tipos del catálogo (el tramo del que cuelgan, la progresiva, el estado), para que el bacheo sea el primero y los demás tipos sigan el mismo molde.",
          "sprint-3", "porcion-b", 3)
HC5 = fila("Story", "HC-5 · Dar de alta un bacheo sobre un tramo", E4,
           "Como persona de carga, quiero registrar un bacheo sobre un tramo que ya existe, con su progresiva y su área, para que quede en el inventario de ese tramo. Criterio 1: dado el tramo RN99990020, de 0 a 12,5 km, cuando doy de alta un bacheo en el km 3,25 con 1,80 m², entonces queda registrado como detectado y colgado de ese tramo. Criterio 2: dada una progresiva fuera del tramo, como el km 13, cuando intento el alta, entonces el sistema la rechaza y dice entre qué progresivas tiene que estar. Criterio 3: dada un área de cero o negativa, cuando intento el alta, entonces el sistema la rechaza. Criterio 4: dado un tramo que no existe, cuando intento el alta, entonces el sistema la rechaza.",
           "sprint-3", "porcion-b", 5)
HC6 = fila("Story", "HC-6 · Modificar un bacheo", E4,
           "Como persona de carga, quiero corregir el área de un bacheo y marcarlo reparado, para que el inventario diga su estado. Criterio 1: dado el bacheo del conjunto de ejemplo, cuando corrijo su área a 2,10 m², entonces la consulta muestra el área nueva. Criterio 2: dado un bacheo detectado, cuando lo marco reparado, entonces su estado pasa a reparado. Criterio 3: dado un bacheo ya reparado, cuando intento marcarlo reparado otra vez, entonces el sistema lo rechaza.",
           "sprint-3", "porcion-b", 3)
# E5 · porción C
HC7 = fila("Story", "HC-7 · Quien consulta ve todo y no modifica", E5,
           "Como organismo, quiero que un usuario de consulta pueda leer toda la información y no pueda cambiar nada, ni desde el panel ni llamando a la API, para que los datos sólo los cargue quien tiene ese permiso. Criterio 1: dado un usuario de nivel 1, cuando consulta un tramo, entonces lo ve. Criterio 2: dado un usuario de nivel 1, cuando intenta dar de alta un tramo o un bacheo por la API, entonces el sistema responde que no tiene permiso. Criterio 3: dado un usuario de nivel 1 en el panel, cuando intenta la misma operación, entonces recibe la misma negativa, porque el panel pasa por la API. Criterio 4: dado alguien que no se identificó, cuando intenta cualquier operación, entonces el sistema le pide que se identifique.",
           "sprint-3", "porcion-c", 5)
HC8 = fila("Story", "HC-8 · Fecha y autor sin suplantación", E5,
           "Como organismo, quiero saber quién dio de alta y quién modificó por última vez cada tramo y cada bacheo, y cuándo, sin que nadie pueda registrar a nombre de otro. Criterio 1: dado un usuario de carga identificado, cuando da de alta un tramo, entonces el tramo guarda su nombre de cuenta como autor del alta y la fecha del servidor. Criterio 2: dado un pedido de alta que trae en el cuerpo otro autor, cuando se guarda, entonces el autor que queda es el de la identidad. Criterio 3: dado un tramo modificado, cuando lo consulto con sesión, entonces veo la fecha y el autor de la última modificación. Criterio 4: dado un usuario de carga identificado, cuando da de alta o modifica un bacheo, entonces el bacheo guarda su nombre de cuenta y la fecha del servidor, y un autor que venga en el cuerpo no cuenta.",
           "sprint-3", "porcion-c", 5)
# E6 · tareas 7 y 8, y HC-9
TC = fila("Task", "Base versionada, datos iniciales y alta de usuarios", E6,
          "Tarea 7; C, con A y B. La estructura de la base según el diccionario, con migraciones; los datos iniciales sin geometría; los usuarios de nivel 1 y 2.",
          "sprint-3", "porcion-c", 3)
HC9 = fila("Story", "HC-9 · Levantar el sistema desde cero en otra computadora", E6,
           "Como tutor, quiero ver el sistema funcionando en una computadora que nunca lo tuvo, sólo con contenedores, para comprobar que no depende de la máquina de nadie. Criterio 1: dado un clon limpio del repositorio y una computadora con contenedores y sin datos previos, cuando sigo los pasos del README, entonces la base se crea, se migra y se siembra con el conjunto de ejemplo, sin pasos a mano. Criterio 2: dado el sistema recién levantado, cuando consulto las rutas de la zona 1, doy de alta un tramo, lo modifico y lo consulto, entonces todo funciona como en HC-1 a HC-4. Criterio 3: dado el sistema recién levantado, cuando corro las pruebas de integración, entonces cada escritura de tramo y de bacheo se prueba contra PostgreSQL con PostGIS real.",
           "sprint-3", "equipo", 5)
T8 = fila("Task", "Aceptación, usabilidad breve y defectos", E6,
          "Tarea 8 (46 a 49 h). Se recorren los criterios del compromiso; una prueba breve de usabilidad; los defectos quedan como incidencias. Prepara el encuentro 3.",
          "sprint-3", "equipo", 3)
# E7 · tareas 9 y 10
T91 = fila("Task", "Manual y guía de usuario", E7,
           "Tarea 9. Cómo se instala y cómo se usa.", "sprint-4", "equipo", 3)
T92 = fila("Task", "Diccionario, ADR y catálogo finales", E7,
           "Tarea 9. Las versiones finales, con lo que cambió durante el incremento.", "sprint-4", "equipo", 2)
T93 = fila("Task", "Traspaso con horas reales y propuesta de Etapa 1", E7,
           "Tarea 9. Lo logrado, lo que falta y las horas reales; lo no logrado pasa a la Etapa 1; avisos de terceros.", "sprint-4", "equipo", 2)
T94 = fila("Task", "Versión final del estudio, con evidencia", E7,
           "Tarea 9. Cada uno, su sección.", "sprint-4", "equipo", 2)
T10 = fila("Task", "Demostración, exposición y defensa individual", E7,
           "Tarea 10 (58 a 60 h), encuentro 4. Cada uno defiende su porción y la de otro.", "sprint-4", "equipo", 3)

# ---------------- Subtareas por capa (en el orden de terminado) ----------------
def subtareas(padre, codigo, sprint, porcion, pasos):
    for resumen, desc in pasos:
        fila("Sub-task", f"{codigo} · {resumen}", padre, desc, sprint, porcion)


TERMINADO = ("Terminado: demostración, revisión e integración",
             "Criterios mostrados ante un compañero; revisión del compañero e integración; el sistema levanta desde cero; documentación y registro de avance al día (puntos 1, 4 y 6 de terminado).")

subtareas(T22, "Esqueleto", "sprint-2", "equipo", [
    ("Dominio y aplicación de la entidad de ejemplo", "Entidad y caso de uso de consulta, con una prueba unitaria."),
    ("Infraestructura: tabla y migración", "La entidad de ejemplo en PostgreSQL, con su migración."),
    ("API: endpoint de consulta", "Publicado con su documentación OpenAPI."),
    ("Panel: pantalla que llama a la API", "Una pantalla Blazor que muestra la entidad leyendo la API."),
    ("Contenedores: levanta de punta a punta", "API, panel y base levantan juntos con contenedores."),
])
subtareas(HC1, "HC-1", "sprint-3", "porcion-a", [
    ("Aplicación: consulta de zonas y rutas, con pruebas unitarias", "La consulta en la capa de aplicación (punto 2 de terminado)."),
    ("Infraestructura: lectura de zonas y rutas", "La consulta en el repositorio sobre la base."),
    ("API: endpoints de sólo lectura", "Publica la consulta; no publica alta, cambio ni baja de zonas y rutas (punto 3 de terminado)."),
    ("Panel: zonas y rutas de cada zona", "La pantalla lee la API."),
    TERMINADO,
])
subtareas(HC2, "HC-2", "sprint-3", "porcion-a", [
    ("Aplicación: reglas del alta y caso de uso, con pruebas unitarias", "Formato del código, código repetido, progresivas, superficie del catálogo y ruta existente, cada regla con su prueba (punto 2 de terminado)."),
    ("Infraestructura: tabla del tramo, migración y repositorio", "La ruta como clave foránea, segunda defensa."),
    ("API: endpoint de alta y prueba de integración contra PostGIS real", "Antes de la pantalla (punto 3 de terminado)."),
    ("Panel: formulario de alta del tramo", "Llama a la API y muestra los rechazos."),
    TERMINADO,
])
subtareas(HC3, "HC-3", "sprint-3", "porcion-a", [
    ("Aplicación: consulta del tramo y de los tramos de una ruta, con pruebas unitarias", "Punto 2 de terminado."),
    ("Infraestructura: lectura de tramos", "La consulta en el repositorio."),
    ("API: endpoints de consulta con contrato propio", "La API publica un contrato propio, no la entidad; responde que no encontró un identificador que no existe."),
    ("Panel: ficha simple y lista de tramos", "La pantalla lee la API."),
    TERMINADO,
])
subtareas(HC4, "HC-4", "sprint-3", "porcion-a", [
    ("Aplicación: reglas del cambio y caso de uso, con pruebas unitarias", "Superficie y progresivas; si rompe una regla, el tramo queda como estaba."),
    ("Infraestructura: actualización en el repositorio", "Guardar el cambio."),
    ("API: endpoint de cambio y prueba de integración contra PostGIS real", "Antes de la pantalla (punto 3 de terminado)."),
    ("Panel: formulario de cambio del tramo", "Llama a la API y muestra los rechazos."),
    TERMINADO,
])
subtareas(HC5, "HC-5", "sprint-3", "porcion-b", [
    ("Aplicación: reglas del alta del bacheo y caso de uso, con pruebas unitarias", "Progresiva dentro del tramo, área positiva y tramo existente; estado inicial detectado."),
    ("Infraestructura: tabla del bacheo, migración y repositorio", "Colgado del tramo."),
    ("API: endpoint de alta y prueba de integración contra PostGIS real", "Antes de la pantalla (punto 3 de terminado)."),
    ("Panel: formulario de alta del bacheo", "Llama a la API y muestra los rechazos."),
    TERMINADO,
])
subtareas(HC6, "HC-6", "sprint-3", "porcion-b", [
    ("Aplicación: corrección del área y paso a reparado, con pruebas unitarias", "Un bacheo reparado no se repara otra vez."),
    ("Infraestructura: actualización en el repositorio", "Guardar el cambio y el estado."),
    ("API: endpoint de cambio y prueba de integración contra PostGIS real", "Antes de la pantalla (punto 3 de terminado)."),
    ("Panel: corregir el área y marcar reparado", "Llama a la API y muestra los rechazos."),
    TERMINADO,
])
subtareas(HC7, "HC-7", "sprint-3", "porcion-c", [
    ("Servidor: niveles 1 y 2 como políticas", "La regla vive en el servidor, no en la pantalla."),
    ("API: una prueba por celda de la matriz", "Consulta permitida, escritura rechazada al nivel 1, pedido sin identificar rechazado."),
    ("Panel: la misma negativa que la API", "El panel pasa por la API; muestra el rechazo."),
    TERMINADO,
])
subtareas(HC8, "HC-8", "sprint-3", "porcion-c", [
    ("Aplicación: fecha y autor desde la identidad, con pruebas unitarias", "Un autor que venga en el cuerpo no cuenta; primero en la entidad de ejemplo y el tramo, después en el bacheo."),
    ("Infraestructura: columnas de alta y de última modificación, con migración", "Sólo la última modificación; los valores anteriores no se guardan."),
    ("API: prueba de integración de suplantación contra PostGIS real", "El autor guardado es el de la identidad (punto 5 de terminado)."),
    ("Panel: fecha y autor en la consulta", "Se ven con sesión iniciada."),
    TERMINADO,
])
subtareas(HC9, "HC-9", "sprint-3", "equipo", [
    ("Contenedores: crear, migrar y sembrar sin pasos a mano", "El conjunto de ejemplo entra solo al levantar."),
    ("README: los pasos desde cero", "Lo que hace falta en una computadora que nunca tuvo el sistema."),
    ("Pruebas de integración de todas las escrituras contra PostGIS real", "Alta y cambio de tramo y de bacheo."),
    ("Ensayo en otra computadora", "Se sigue el README al pie de la letra y se anota lo que faltó."),
])

# IDs secuenciales por fila
for i, f in enumerate(filas, start=1):
    f[0] = i

salida = sys.argv[1]
with open(salida, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writerow(["Work item ID", "Work type", "Summary", "Parent", "Description", "Labels", "Labels", "Story points"])
    for f in filas:
        w.writerow(f)

# Controles
ids = {f[0]: f for f in filas}
for f in filas:
    if f[3] != "":
        assert f[3] < f[0], f"padre después del hijo: {f[0]}"
        padre = ids[f[3]]
        if f[1] == "Sub-task":
            assert padre[1] in ("Story", "Task"), f
        else:
            assert padre[1] == "Epic", f
    assert "\n" not in f[4]
tipos = {}
for f in filas:
    tipos[f[1]] = tipos.get(f[1], 0) + 1
puntos = {}
for f in filas:
    if f[7] != "":
        puntos[f[5]] = puntos.get(f[5], 0) + f[7]
print(len(filas), tipos, puntos)
