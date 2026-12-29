<a id="u-n9-3"></a>
## U-N9.3 PostGIS y QGIS por los datos

Marca PPS: esencial (parte conceptual de [T-N9.3.1](#t-n9-3-1), [T-N9.3.2](#t-n9-3-2) y [T-N9.3.5](#t-n9-3-5)) · complementario (práctica, con [T-N9.3.3](#t-n9-3-3) y [T-N9.3.4](#t-n9-3-4))

**Qué es.** En el caso, el técnico del organismo no corrige el dibujo de un tramo en el panel: abre la base en QGIS, el programa de escritorio con que ya trabaja, y edita la línea ahí. QGIS no pasa por la API ni por ningún código del proyecto; escribe directo en las tablas de PostGIS. Esta unidad enseña lo que eso exige de la base: con qué cuenta entra cada persona y qué le deja hacer, cómo queda quién cambió qué y cuándo, qué capa abre quien sólo consulta y qué reglas frena la base aunque nadie las valide antes. Cierra con la sección del estudio de factibilidad que documenta ese trabajo.

**Para quién.** El practicante que en el Plan de Trabajo de la PPS (la práctica profesional supervisada de los primeros lectores) lleva el acceso y la trazabilidad, el perfil C del marco de referencia ([§4](#mr-actores)); y, para [T-N9.3.3](#t-n9-3-3), el perfil A (red, mapa y respaldo), al que el Plan le da el patrón de capa publicada.<!-- etapa 6: PC:L275 --> Le sirve en el escenario E3 del marco ([§2](#mr-escenarios)), la edición de geometría desde QGIS con cuenta propia, con el alcance C3 de los Bloques 1 y 2 ([§3](#mr-contextos)): el compromiso no trae datos espaciales. Los actores que aparecen son tres usuarios de los ejemplos: el técnico QGIS, la cuenta de consulta de la base y la aplicación, que escribe con su propia cuenta. En la ruta de la PPS, la tarea 3 del Plan pide sólo lo conceptual de T-N9.3.1, T-N9.3.2 y T-N9.3.5; la práctica entra con los Bloques. El compromiso y los Bloques están en el glosario del marco ([§9](#mr-glosario)); las tareas y los Encuentros que se nombran son los del Plan de Trabajo de la PPS, con su número.

**Qué deja.** QGIS conectado a PostGIS con dos cuentas, la del técnico y la de consulta; una edición del técnico con fecha y autor puestos por la base; la capa publicada sin bajas; la regla de la provincia en la base; la ficha de capa del tramo completa (empezada en [U-N9.2](#u-n9-2)); y la sección C del estudio de factibilidad, con forma de registro de decisión ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->). Se comprueba con cinco cláusulas del criterio de cierre de la etapa base del Plan (Anexo B), contadas en su orden, demostradas ante un compañero:<!-- etapa 6: FPT:L1506-L1524; PA:L220-L227 -->

| Cláusula del Anexo B | Qué muestra este capítulo | Qué no muestra |
| --- | --- | --- |
| 4 · El técnico, con su cuenta, completa en QGIS la geometría del tramo y corrige la de un elemento | EJ-N9.4: completa la línea de dos tramos ([T-N9.3.2](#t-n9-3-2)) | La geometría de un elemento: el bacheo de esta base todavía no tiene columna de geometría |
| 5 · Los dos cambios quedan con su fecha y su autor | EJ-N9.4: autor `tramos_tecnico`, hora del servidor; el autor del alta no cambia ([T-N9.3.2](#t-n9-3-2)) | Verlos en el panel: es de la guía 1 |
| 6 · Alta en QGIS pegando una línea de un KMZ; un tramo sin ruta ni código queda incompleto; corrección del código; código repetido rechazado | EJ-N9.3 pega la línea ([T-N9.2.4](#t-n9-2-4)); EJ-N9.5 marca incompleto el tramo sin código ni ruta ([T-N9.3.4](#t-n9-3-4)) | Completarlo en el panel, corregir el código desde QGIS y el rechazo del repetido: no se corrieron |
| 9 · Las capas publicadas en QGIS muestran lo mismo que el mapa, sin la baja; cruce por ubicación con una capa ajena | EJ-N9.5: la capa trae 3 tramos y la tabla 4 ([T-N9.3.3](#t-n9-3-3)) | El mapa es de [U-N9.4](#u-n9-4); el cruce con una capa ajena no se corrió |
| 11 · El técnico sólo cambia geometría, ruta y código; no borra ni firma por otro | EJ-N9.4: QGIS no ofrece borrar y la base rechaza la progresiva y la firma ajena ([T-N9.3.2](#t-n9-3-2)) | El alta: el técnico da de alta con permiso sobre la tabla entera, también la superficie y las progresivas (EJ-N9.5, paso 2; límite declarado en [T-N9.3.2](#t-n9-3-2)) |

**Qué hay que saber antes.**
- [U-N9.2](#u-n9-2), de este complemento: la geometría de un tramo, su SRC (sistema de referencia de coordenadas) y el KMZ; y la ficha de capa que empezaron [T-N9.2.1](#t-n9-2-1) y [T-N9.2.3](#t-n9-2-3).
- Para la práctica, de la guía 1: las cuentas de base por vía, [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->, cuya pregunta cita [T-N9.3.2](#t-n9-3-2); la geometría persistida, [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->; qué regla vive en la base, [T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->; la fecha, el autor y la baja lógica, [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 --> y [T-N2.5.2](#t-n2-5-2)<!-- etapa 6 -->; y el registro de decisión sobre el autor desde QGIS, [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->.
- Del complemento de Entorno: PostGIS en un contenedor, [T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->.
- Leer SQL simple y Python simple: se da por sabido. Los guiones de Python del capítulo llevan sus comentarios.
- El glosario del caso: tramo, progresiva, capa publicada (marco de referencia, [§9](#mr-glosario)).

```mermaid
flowchart LR
  T["QGIS · cuenta del técnico<br/>tramos_tecnico"] -->|"alta; línea, código y ruta"| B[("PostGIS<br/>tabla Tramos")]
  A["API · cuenta de la aplicación<br/>tramos_app"] -->|"alta, modificación y baja; no mueve la línea"| B
  B --> V["capa publicada<br/>vista capa_tramos, sin bajas"]
  C["QGIS · cuenta de consulta<br/>tramos_consulta"] -->|"sólo lee"| V
  R["en la base: permisos por columna,<br/>fecha y autor, regla de la provincia"] --- B
```

**Temas.** [T-N9.3.1 Integración por datos](#t-n9-3-1) · [T-N9.3.2 Cuentas y permisos](#t-n9-3-2) · [T-N9.3.5 Google Earth → KMZ → QGIS](#t-n9-3-5) · [T-N9.3.3 Capa publicada](#t-n9-3-3) · [T-N9.3.4 Reglas espaciales en la base](#t-n9-3-4)

El orden no es el de los ids: [T-N9.3.5](#t-n9-3-5) va después de [T-N9.3.2](#t-n9-3-2) porque se apoya sólo en ella, en [T-N9.3.1](#t-n9-3-1) y en [T-N9.2.4](#t-n9-2-4), y así las tres secciones esenciales en lo conceptual quedan juntas.

<a id="t-n9-3-1"></a>
### T-N9.3.1 Integración por datos

Marca PPS: esencial (parte conceptual) · complementario (práctica) · Escenarios: E3 · Ejemplos: EJ-N9.4 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A conectar QGIS a la base del caso sin escribir código, y a ver que lo que QGIS puede hacer con una capa no lo decide QGIS: lo decide la cuenta con que se conecta.

**Qué se necesita.** Docker y las imágenes `qgis/qgis:3.44.16-noble` (unos 3,8 GB) y `postgis/postgis:18-3.7`; la geometría del tramo de [U-N9.2](#u-n9-2); y PostGIS en un contenedor ([T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->).

El organismo ya trabaja con QGIS y no quiere otra herramienta para dibujar. El Plan de Trabajo de la PPS lo resuelve sin una línea de código: «QGIS no se integra con el sistema por código sino por los datos: se conecta directamente a la base PostgreSQL con PostGIS y abre sus tablas como capas» (Anexo C).<!-- etapa 6: FPT:L1598-L1599 --> Esa frase tiene una consecuencia que recorre todo el capítulo: si QGIS escribe en la tabla sin pasar por la aplicación, todo lo que tiene que valer para QGIS tiene que vivir en la base. Esta sección conecta QGIS con dos cuentas al mismo proyecto y muestra qué ofrece con cada una; lo que cada cuenta puede, y cómo se lo da la base, es de [T-N9.3.2](#t-n9-3-2).

#### 2. Definición

**¿Cómo hace QGIS para ver los tramos sin que nadie programe nada?**

**Respuesta: se conecta directo a PostGIS con una cuenta de la base y abre la tabla de tramos como una capa; ningún programa del proyecto queda en el medio.**

Resuelve que el técnico corrija la línea de un tramo con las herramientas que ya conoce, y que el proyecto no tenga que construir un editor. El Plan lo dice en su tecnología: QGIS «se integra con el sistema por los datos y no por código: se conecta directamente a la base (Anexo C), de modo que lo construido no depende de su versión» (§2.4).<!-- etapa 6: FPT:L356-L357 --> Y en la entrevista del organismo: «por eso, en principio, no valdría la pena programar herramientas de edición que QGIS ya tiene» (§2.1).<!-- etapa 6: FPT:L153-L154 --> En EJ-N9.4, la capa `Tramos` abre con el proveedor `postgres` de QGIS, la tabla del caso y su columna `Geometria`, sin nada instalado aparte de QGIS (parte 4, `armar-proyecto.py`). **Qué no es:** un complemento (*plugin*) de QGIS ni una API del proyecto. No se instala nada en QGIS ni se agrega nada a la solución: en [U-N9.1](#u-n9-1), la búsqueda de «QGIS» en los proyectos de código da vacía. Tampoco es la importación de un KMZ al sistema ([T-N9.2.5](#t-n9-2-5)), que sí sería código del proyecto.

**¿Quién decide qué puede hacer QGIS con una capa: el programa o la base?**

**Respuesta: la base. Al abrir la capa, QGIS consulta qué le permite la cuenta y ofrece sólo eso; lo que igual intenta, la base lo rechaza al guardar.**

Resuelve que una misma instalación de QGIS sirva para quien corrige y para quien sólo mira, sin configurar nada distinto en cada computadora. En EJ-N9.4, con el mismo proyecto, QGIS ofrece al técnico «Add Features, Change Attribute Values, … Change Geometries» y no ofrece borrar; a la cuenta de consulta no le ofrece ninguna edición, y cualquier intento termina en `layer not editable` (parte 4, pasos 3 y 4). Las listas salen de `capabilitiesString()`, la función de PyQGIS (la interfaz de Python de QGIS) que dice qué habilita la capa. **Qué no es:** un permiso que se configura en QGIS o en el proyecto `.qgs`; el archivo es el mismo para las dos cuentas. Tampoco es un control completo: QGIS ve si la cuenta puede cambiar atributos, pero no cuáles. Al técnico le ofrece cambiar atributos aunque la base sólo le deja tres columnas, y la diferencia aparece al guardar ([T-N9.3.2](#t-n9-3-2)).

**¿Dónde van el usuario y la clave con que QGIS se conecta?**

**Respuesta: fuera del proyecto y fuera del repositorio; el proyecto guarda sólo dónde está la base y qué tabla abre.**

Resuelve que el archivo del proyecto se pueda compartir y versionar sin entregar una cuenta, y que cada técnico entre con la suya. El Plan es explícito: «Las contraseñas no se guardan en el repositorio» (Anexo C).<!-- etapa 6: FPT:L1641-L1642 --> En EJ-N9.4, el usuario y la clave viajan en las variables de entorno `PGUSER` y `PGPASSWORD`, que el cliente de PostgreSQL que usa QGIS lee al conectarse, y el `.qgs` que dejó la corrida tiene cero datos de conexión con `user=` o `password=` (parte 4, paso 7). **Qué no es:** «guardar la clave en el proyecto para no escribirla cada vez». Un `.qgs` con la clave del técnico, subido al repositorio, deja que cualquiera edite con su nombre. Cómo pide QGIS de escritorio el usuario y la clave, y qué opciones de guardado muestra, no se capturó: SIN VERIFICAR.

Términos de apoyo: **proveedor de datos** (la parte de QGIS que sabe leer un formato o una base; aquí, `postgres`); **proyecto de QGIS** (el archivo `.qgs`: capas, estilos y orígenes de datos, sin los datos); **PyQGIS**; **sin pantalla** (QGIS corriendo sin ventana, con `QT_QPA_PLATFORM=offscreen`).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | El alta del tramo sigue por el panel; quien consulta puede abrir lo mismo en QGIS, con su cuenta ([T-N9.3.3](#t-n9-3-3)) | C3: QGIS entra con los Bloques 1 y 2; el compromiso no lo usa |
| E2 | No aplica: el bacheo se registra en el panel, y en esta base todavía no tiene geometría | — |
| E3 | Es el escenario del tema: el técnico abre la tabla como capa y edita con su cuenta | C5: completar la línea de un tramo que no la tenía es el caso más común |
| E4 | La base se levanta desde cero en un contenedor y QGIS se conecta después; el `.qgs` sin credenciales viaja con el repositorio | — |
| E5, E6 | No aplica: la cuadrilla y la revisión en oficina no usan QGIS ([U-N9.5](#u-n9-5)) | — |
| E7 | Al planificar, «el técnico edita en QGIS» no es una tarea de programación: las tareas son las cuentas, los permisos y las reglas de la base | — |

En C1 la diferencia está en dónde se escribe el criterio, no en la base: con el método tradicional, las cláusulas del Anexo B son los criterios de aceptación de la historia; con SDD, son criterios verificables de la especificación. Los dos terminan en la misma base y las mismas corridas.

#### 4. Ejemplos concretos

**EJ-N9.4 (AC).** Demuestra que QGIS se integra por los datos y que lo que puede hacer lo decide la cuenta: con la del técnico completa la línea de dos tramos y la base deja fecha y autor; con la de consulta, el mismo proyecto no ofrece ninguna edición. Fallas provocadas: el técnico intenta borrar, cambiar una progresiva y firmar por otra persona; consulta intenta mover y borrar; la aplicación intenta mover una línea. Precondiciones: bash, Docker Engine y las imágenes `qgis/qgis:3.44.16-noble` y `postgis/postgis:18-3.7`; no hace falta QGIS instalado, ni .NET, ni red. Resultado esperado: rc 0 en los dos contenedores de QGIS, la consulta de autor y fecha con las comprobaciones en verde, cero credenciales en el `.qgs` y ningún contenedor encendido al final. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.4-QGIS-Dos-Cuentas/` del repositorio de guías (`README.md`, `correr.sh`, `db/`, `src/`, `tests/`, `capturas/tramos-en-qgis.png`, `SALIDA.md`), revisión `372f648`; corrida del 2026-12-09 con `postgis/postgis:18-3.7`, digest `sha256:d15ce495…1269` (PostgreSQL 18.7, PostGIS 3.7.0), y `qgis/qgis:3.44.16-noble`, digest `sha256:6d433106…284c` (QGIS 3.44.16, GDAL 3.8.4, PROJ 9.4.0, Python 3.12.3), con Docker Engine 29.10.1. Desde aquí, «las de EJ-N9.4» nombra estas versiones. La 3.44.16 es la LTR (*Long Term Release*, la versión de soporte extendido) que fija este complemento ([T-N9.2.4](#t-n9-2-4)); la corrida la confirma.

Los tramos, las líneas, las cuentas, los autores (`ana.carga`, `beto.carga`) y el SRC EPSG:4326 son ILUSTRATIVOS: inventados para el ejemplo.

**La base, por su ruta.** EJ-N9.4 no copia la base del caso: la arma con los archivos de otros ejemplos, montados en la carpeta que la imagen de PostGIS corre al crear la base (`/docker-entrypoint-initdb.d/`), en orden:

| Paso | Archivo | De dónde |
| --- | --- | --- |
| 20 | `20-cuentas.sh`: la dueña de las tablas, la cuenta de la aplicación y los roles `tramos_aplicacion` y `tramos_qgis` | `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/` (guía 2) |
| 30 | `30-esquema.sh` y `esquema.sql`: las tablas del caso y el disparador de fecha y autor | ídem |
| 40 | `db/40-cuentas-qgis.sh` y `db/geometria-y-permisos.sql`: las cuentas del técnico y de consulta, la geometría y los permisos por columna ([T-N9.3.2](#t-n9-3-2)) | esta carpeta |
| 50 | `datos.sql`: zonas y rutas del conjunto de ejemplo | `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/sql/` (guía 1) |
| 60 | `db/60-tramos.sql`: dos tramos dados de alta por la aplicación, sin línea ([T-N9.3.2](#t-n9-3-2)) | esta carpeta |

La tabla es `"Tramos"`, la del caso, con las comillas que pone EF Core a los nombres con mayúscula; la tabla `tramo` de EJ-N9.2 y EJ-N9.3 era una versión reducida para mirar la geometría sola ([T-N9.2.1](#t-n9-2-1)).

**Cómo se corre.** Desde la carpeta del ejemplo. Las claves van en un archivo fuera del repositorio, copia de `.env.example`; sin ese archivo, `correr.sh` inventa claves para esa corrida y no las muestra:

```bash
cd Ejemplos/Complementos/Mapas/EJ-N9.4-QGIS-Dos-Cuentas
cp .env.example "$HOME/pruebas-mapas.env"     # fuera del repositorio; completá las claves
CLAVES="$HOME/pruebas-mapas.env" bash correr.sh
```

`$HOME` queda fuera de cualquier clon. Cuatro niveles arriba de la carpeta del ejemplo (`../../../../`) no alcanza: es la raíz del repositorio de guías. Lo que todavía protege un `.env` olvidado adentro es la segunda barrera, la línea `*.env` del `.gitignore` del repositorio, que hace que git no lo suba.

La corrida capturada fue `bash correr.sh`, sin `CLAVES`. `correr.sh` levanta la base sin red (`--network none`) y con los datos en memoria, y corre QGIS en un segundo contenedor que comparte la red de la base (`--network container:guias-ej-n9-4-pg`): QGIS sólo ve el `127.0.0.1` de la base y no sale a internet, así que no pide ninguna tesela de fondo. Cada contenedor de QGIS recibe la cuenta en `PGUSER` y `PGPASSWORD`, y corre `paso-qgis.sh tecnico` o `paso-qgis.sh consulta`. Si la corrida se corta antes del final, la base queda encendida y se para con `docker stop guias-ej-n9-4-pg`. `correr.sh` y `paso-qgis.sh` son el lanzador, y de ellos salen las salidas pegadas en esta sección y en [T-N9.3.2](#t-n9-3-2) (la función `como` del paso 6 y el `grep` del paso 7): van enteros en la parte 7.

**`src/comun.py`**, lo común a los guiones de PyQGIS (el archivo entero). La función que importa es `capa_postgis`: arma el origen de datos sin usuario ni clave:

```python
"""EJ-N9.4 · Lo común a los guiones de PyQGIS: arrancar QGIS sin pantalla, la capa de tramos y cómo intentar un cambio."""
import os

from qgis.core import (Qgis, QgsApplication, QgsDataSourceUri, QgsFeatureRequest, QgsVectorLayer, QgsWkbTypes)

PROYECTO = "/ej/src/tramos.qgs"
CAPA_TRAMOS = "Tramos"


def iniciar():
    """QGIS sin ventana: QT_QPA_PLATFORM=offscreen va en el entorno del contenedor."""
    app = QgsApplication([], True)
    app.initQgis()
    return app


def capa_postgis(tabla, nombre, clave="Id"):
    """Una tabla o vista de PostGIS como capa. Usuario y contraseña NO van en la capa: libpq los toma del entorno
    (PGUSER, PGPASSWORD). El mismo proyecto .qgs sirve para las dos cuentas y no guarda ninguna credencial."""
    uri = QgsDataSourceUri()
    uri.setConnection(os.environ["PGHOST"], os.environ.get("PGPORT", "5432"), os.environ["PGDATABASE"], "", "")
    uri.setDataSource("public", tabla, "Geometria", "", clave)
    uri.setSrid("4326")
    uri.setWkbType(Qgis.WkbType.LineString)
    return QgsVectorLayer(uri.uri(False), nombre, "postgres")


def describir(capa):
    return (f"{capa.name()} · proveedor {capa.providerType()} · válida {capa.isValid()} · "
            f"SRC {capa.crs().authid()} · tipo {QgsWkbTypes.displayString(capa.wkbType())} · "
            f"{capa.featureCount()} elementos")


def que_ofrece(capa):
    """Lo que QGIS habilita con la cuenta de la conexión: lo calcula al abrir la capa, preguntándole a la base."""
    return capa.dataProvider().capabilitiesString()


def tramo(capa, codigo):
    pedido = QgsFeatureRequest().setFilterExpression(f"\"Codigo\" = '{codigo}'")
    return next(capa.getFeatures(pedido))


def listar(capa):
    nombres = capa.fields().names()
    for f in sorted(capa.getFeatures(), key=lambda f: str(f["Codigo"])):
        dibujo = f.geometry().asWkt(5) if f.hasGeometry() else "(sin dibujo)"
        linea = f"  {f['Codigo']} · {dibujo}"
        if "AutorDelAlta" in nombres:
            linea += (f" · alta {f['AutorDelAlta']} · modificación {f['AutorDeLaModificacion']} "
                      f"{f['FechaDeModificacion'].toString('yyyy-MM-dd HH:mm:ss t')}")
        print(linea)


def intentar(capa, titulo, cambio):
    """Abre la edición, hace el cambio en la capa y guarda (commitChanges). Devuelve True sólo si el cambio entró
    en la capa y la base lo guardó. Si QGIS no acepta el cambio (la cuenta no tiene ese permiso, y QGIS no lo ofrece)
    o la base lo rechaza al guardar, lo deshace."""
    capa.startEditing()
    hecho = cambio()
    guardado = capa.commitChanges()
    print(f"{titulo}\n    QGIS acepta el cambio en la capa: {hecho} · commitChanges: {guardado}")
    for e in capa.commitErrors():
        print("    ", e)
    if not guardado:
        capa.rollBack()
    capa.reload()
    return hecho and guardado
```

**`src/armar-proyecto.py`**, que arma el proyecto con la capa de tramos (entero):

```python
"""EJ-N9.4 · Arma el proyecto tramos.qgs con la capa de tramos de PostGIS, sin credenciales."""
import sys

from qgis.core import QgsCoordinateReferenceSystem, QgsProject
from qgis.PyQt.QtGui import QColor

import comun

app = comun.iniciar()
proyecto = QgsProject.instance()
proyecto.setCrs(QgsCoordinateReferenceSystem("EPSG:4326"))
tramos = comun.capa_postgis("Tramos", comun.CAPA_TRAMOS)
tramos.renderer().symbol().setColor(QColor("#1f78b4"))
tramos.renderer().symbol().setWidth(1.4)
print(comun.describir(tramos))
proyecto.addMapLayer(tramos)
guardado = proyecto.write(comun.PROYECTO)
print("proyecto guardado:", guardado, comun.PROYECTO)
ok = tramos.isValid() and guardado
proyecto.clear()
app.exitQgis()
sys.exit(0 if ok else 1)
```

La versión de QGIS y el proyecto armado, con la cuenta del técnico (`SALIDA.md`, paso 3):

```text
######## qgis_process --version
QGIS 3.44.16-Solothurn 'Solothurn' (5a646c3dd81)
QGIS code revision 5a646c3dd81
Qt version 5.15.13
Python version 3.12.3
GDAL/OGR version 3.8.4
PROJ version 9.4.0
EPSG Registry database version v11.004 (2024-02-24)
GEOS version 3.12.1-CAPI-1.18.1
SQLite version 3.45.1
OS Ubuntu 24.04.5 LTS
rc: 0

######## python3 armar-proyecto.py
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-ubuntu'
Tramos · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 2 elementos
proyecto guardado: True /ej/src/tramos.qgs
rc: 0
```

La línea `QStandardPaths: XDG_RUNTIME_DIR not set` es un aviso de Qt (la biblioteca de ventanas de QGIS) por correr sin sesión gráfica; no cambia el resultado.

**`src/intentar-como-consulta.py`**, el mismo proyecto con la cuenta de consulta (entero):

```python
"""EJ-N9.4 · Con la cuenta de consulta: abre el mismo proyecto, ve lo que dibujó el técnico e intenta cambiar
y borrar."""
import os
import sys

from qgis.core import QgsGeometry, QgsProject

import comun

app = comun.iniciar()
proyecto = QgsProject.instance()
print("cuenta de la conexión (PGUSER):", os.environ["PGUSER"])
print("proyecto abierto:", proyecto.read(comun.PROYECTO), proyecto.fileName())
capa = proyecto.mapLayersByName(comun.CAPA_TRAMOS)[0]
print(comun.describir(capa))
print("lo que QGIS ofrece con esta cuenta:", comun.que_ofrece(capa))
comun.listar(capa)
print()
fid = lambda codigo: comun.tramo(capa, codigo).id()
mover = comun.intentar(capa, "5 · falla provocada: mover la línea de RN99990020",
                       lambda: capa.changeGeometry(fid("RN99990020"),
                                                   QgsGeometry.fromWkt("LINESTRING(-58.41 -34.6, -58.35 -34.62)")))
borrar = comun.intentar(capa, "6 · falla provocada: borrar RN99990020",
                        lambda: capa.deleteFeature(fid("RN99990020")))
print("después:")
comun.listar(capa)
esperado = capa.isValid() and capa.featureCount() == 2 and not (mover or borrar)
print("resultado de consulta:", "como se esperaba" if esperado else "DISTINTO de lo esperado")
proyecto.clear()
app.exitQgis()
sys.exit(0 if esperado else 1)
```

Su salida (`SALIDA.md`, paso 4). Compará la lista de lo que QGIS ofrece con la del técnico, en [T-N9.3.2](#t-n9-3-2): faltan «Add Features», «Change Attribute Values» y «Change Geometries»:

```text
######## python3 intentar-como-consulta.py
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-ubuntu'
cuenta de la conexión (PGUSER): tramos_consulta
proyecto abierto: True /ej/src/tramos.qgs
Tramos · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 2 elementos
lo que QGIS ofrece con esta cuenta: Fast Access to Features at ID, Presimplify Geometries, Presimplify Geometries with Validity Check, Transactions, Curved Geometries
  RN99990020 · LineString (-58.4 -34.6, -58.35 -34.62) · alta ana.carga · modificación tramos_tecnico 2026-12-09 16:03:30 UTC
  RN99990030 · LineString (-58.35 -34.62, -58.32 -34.635, -58.3 -34.65) · alta beto.carga · modificación tramos_tecnico 2026-12-09 16:03:30 UTC

5 · falla provocada: mover la línea de RN99990020
    QGIS acepta el cambio en la capa: False · commitChanges: False
     ERROR: layer not editable
6 · falla provocada: borrar RN99990020
    QGIS acepta el cambio en la capa: False · commitChanges: False
     ERROR: layer not editable
después:
  RN99990020 · LineString (-58.4 -34.6, -58.35 -34.62) · alta ana.carga · modificación tramos_tecnico 2026-12-09 16:03:30 UTC
  RN99990030 · LineString (-58.35 -34.62, -58.32 -34.635, -58.3 -34.65) · alta beto.carga · modificación tramos_tecnico 2026-12-09 16:03:30 UTC
resultado de consulta: como se esperaba
rc: 0
rc del contenedor de QGIS: 0
```

**El proyecto no guarda credenciales** (`SALIDA.md`, paso 7). `correr.sh` busca los orígenes de datos en el `.qgs` y cuenta los `user=` y `password=`:

```text
datasource>
datasource>
datasource>dbname='tramos' host=127.0.0.1 port=5432 key='Id' srid=4326 type=LineString checkPrimaryKeyUnicity='1' table="public"."Tramos" (Geometria)
datasource>
datos de conexión con password= o user=: 0
```

La conexión dice base, servidor, puerto, clave primaria, SRC, tipo y tabla con su columna de geometría. El servidor es `127.0.0.1` porque, en el ejemplo, QGIS comparte la red de la base; en una computadora de la oficina sería el nombre del servidor de la base, que este ejemplo no fija.

**En QGIS de escritorio**, el mismo recorrido es crear una conexión a PostgreSQL con la base, el servidor y el puerto, entrar con la cuenta propia, agregar la tabla `Tramos` como capa y mirar qué herramientas de edición quedan activas. Los nombres de los menús y del diálogo de conexión no se capturaron: SIN VERIFICAR.

#### 5. Preguntas guía

- Se actualiza QGIS de la 3.44 a una versión nueva: ¿qué parte del proyecto tenés que revisar, y qué parte no cambia?
  *Pista:* parte 2, primera pregunta (la cita de la §2.4 del Plan); en la parte 4, los guiones de PyQGIS (`src/comun.py` y los que lo importan) y el proyecto `.qgs`; y la etiqueta de la imagen de QGIS en `correr.sh` (parte 7). La tabla «La base, por su ruta» no nombra QGIS.
- ¿Qué no controla QGIS por el sistema, y dónde tiene que vivir ese control?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta; después, [T-N9.3.4](#t-n9-3-4), parte 2.
- Un compañero te pasa su `.qgs` y abre la base sin pedirte nada. ¿Qué buscás en el archivo, y qué le pedís que cambie?
  *Pista:* parte 2, tercera pregunta, y el paso 7 de la parte 4.
- Con la cuenta de consulta, ¿por qué QGIS ni siquiera ofrece editar, y quién le dijo que no?
  *Pista:* parte 2, segunda pregunta, y la lista de capacidades del paso 4.
- ¿Cuándo no aplica? Cuando la geometría no la escribe QGIS sino la aplicación: la opción 2 del registro de decisión sobre el autor, o la importación del KMZ. Entonces la vía es la API, con sus reglas y su autor desde la identidad.
  *Pista:* el registro de decisión de [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->, «Opciones»; y [T-N9.2.5](#t-n9-2-5), parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Hay que hacer un plugin para que QGIS vea los tramos» | «QGIS abre la tabla `Tramos` con el proveedor `postgres`; lo que hay que hacer está en la base» |
| Una cuenta `qgis` compartida por todos los técnicos | Una cuenta por técnico, con los permisos de su rol ([T-N9.3.2](#t-n9-3-2)) |
| El `.qgs` del repositorio con `user=… password=…` | El `.qgs` sin credenciales; cada técnico entra con la suya |
| «QGIS no deja borrar, así que la base está protegida» | «QGIS no ofrece borrar porque la base no le da permiso; si lo intenta por SQL, la base lo rechaza igual» |

**Antipatrones.** Validar en QGIS lo que la base no frena. Confiar en lo que QGIS ofrece en vez de en lo que la base permite. Guardar la clave en el proyecto. Pensar la integración como código del proyecto.

**Puntos clave.**
- QGIS habla con la base, no con la aplicación.
- Lo que QGIS puede hacer lo decide la cuenta de la conexión.
- El mismo proyecto sirve para todas las cuentas; la clave no va en el proyecto.
- Lo que tiene que valer para QGIS vive en la base.

#### 7. Anexo

**La conexión de una capa, comentada.** Es la línea `datasource` del proyecto, tal como la dejó EJ-N9.4:

```text
dbname='tramos' host=127.0.0.1 port=5432 key='Id' srid=4326 type=LineString checkPrimaryKeyUnicity='1' table="public"."Tramos" (Geometria)
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `dbname`, `host`, `port` | ¿Dónde está la base que comparten la aplicación y QGIS? |
| (sin `user` ni `password`) | ¿De dónde saca QGIS la cuenta, sin que quede escrita en el archivo? |
| `key` | ¿Qué columna distingue cada fila? En una tabla es su clave primaria; en una vista hay que declararla ([T-N9.3.3](#t-n9-3-3)) |
| `srid`, `type` | ¿Coinciden con lo que declara la columna, según la ficha de capa ([T-N9.2.3](#t-n9-2-3))? |
| `table` y la columna entre paréntesis | ¿Es la tabla que se edita o la capa publicada que se consulta? |

**Lista de verificación.**
- [ ] La capa abre con el proveedor `postgres` y es válida, con el SRC y el tipo de la ficha de capa.
- [ ] El `.qgs` no tiene `user=` ni `password=`.
- [ ] Con la cuenta del técnico, QGIS ofrece editar la geometría y no ofrece borrar.
- [ ] Con la cuenta de consulta, QGIS no ofrece ninguna edición.
- [ ] Ningún proyecto de código del caso nombra QGIS.

**El lanzador de EJ-N9.4.** `correr.sh`, en la carpeta del ejemplo (no se copia aquí), levanta la base por su ruta, corre los dos contenedores de QGIS, las consultas y las fallas por SQL, y deja todo apagado. Sus `echo "### …"` son los títulos de los pasos de `SALIDA.md`; la función `como` manda una orden con la cuenta de una vía y muestra su SQLSTATE (paso 6, en [T-N9.3.2](#t-n9-3-2)), y el paso 7 cuenta las credenciales del `.qgs`. La variable `LANZAR` es opcional: permite pasar los argumentos de `docker run` a otro lanzador; sin ella corre `docker run --rm`.

De ese archivo, las dos funciones que se usan en los pasos, `qgis()` y `como()`:

```bash
qgis() {  # $1 = cuenta, $2 = clave, $3 = paso
  PGPASSWORD=$2 lanzar --name "guias-ej-n9-4-qgis-$3" --network container:"$BASE" -v "$DIR":/ej \
    --ulimit core=0 --user "$(id -u):$(id -g)" -e HOME=/tmp -e QT_QPA_PLATFORM=offscreen -e PYTHONDONTWRITEBYTECODE=1 \
    -e PGHOST=127.0.0.1 -e PGPORT=5432 -e PGDATABASE=tramos -e PGUSER="$1" -e PGPASSWORD \
    "$QGIS_IMG" bash /ej/paso-qgis.sh "$3"
}
como() {  # $1 = cuenta, $2 = clave, $3 = orden SQL
  echo "--- $1: $3"
  printf '%s\n' "$3;" '\echo SQLSTATE: :SQLSTATE' |
    docker exec -i -e PGPASSWORD="$2" "$BASE" sh -c "psql -h 127.0.0.1 -U $1 -d tramos -q 2>&1"
}
```

**`paso-qgis.sh`**, en la misma carpeta, es lo que corre dentro de cada contenedor de QGIS; sus `######## …` son las cabeceras de las salidas de la parte 4.

**Fuentes.** Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.4-QGIS-Dos-Cuentas/` (`correr.sh`, `paso-qgis.sh`, `src/comun.py`, `src/armar-proyecto.py`, `src/intentar-como-consulta.py`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, §2.1, §2.4 y Anexo C («Cómo se integra QGIS», «Qué puede hacer cada cuenta»).

<a id="t-n9-3-2"></a>
### T-N9.3.2 Cuentas y permisos

Marca PPS: esencial (parte conceptual) · complementario (práctica) · Escenarios: E3 · Ejemplos: EJ-N9.4 (ver [T-N9.3.1](#t-n9-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A llevar a QGIS la tabla de cuentas del Plan: una cuenta individual por técnico, que da de alta tramos y cambia sólo la línea, la ruta y el código; una de consulta, que sólo lee; y la de la aplicación, que no toca la línea. Y a comprobar, con QGIS y con SQL, que cada una hace sólo lo suyo y que el autor de cada cambio lo pone la base.

**Qué se necesita.** EJ-N9.4 corriendo ([T-N9.3.1](#t-n9-3-1)); las cuentas por vía y el permiso por columna de la guía 1 ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->); la fecha y el autor de [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->.

Las cuentas por vía son de la guía 1, que diseña las tres y las prueba contra la base. Esta sección no las vuelve a diseñar: las conecta a QGIS y mira lo que pasa del otro lado. Ahí aparecen tres cosas que sólo se ven con QGIS: que el programa ofrece más de lo que la base deja guardar, que el autor no lo manda QGIS sino que lo pone la base, y que la aplicación, que no puede mover una línea, todavía puede darla de alta. Para la tarea 3 del Plan alcanza con la parte 2; la parte 4 es la práctica de los Bloques.

#### 2. Definición

**Pregunta: la de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->, «¿Con qué identidad escribe cada vía y qué no le dejo hacer?»**, aplicada a QGIS.

**Respuesta: cada técnico entra desde QGIS con su propia cuenta de la base, que puede dar de alta tramos y cambiar sólo su línea, su ruta y su código; la de consulta sólo lee; ninguna borra.**

Resuelve dos cosas a la vez: que un técnico no pueda tocar lo que es de la aplicación (la superficie, las progresivas, la baja), y que la base sepa qué persona hizo cada cambio. El Plan lo fija en su tabla de cuentas: el técnico, «individual, desde QGIS», puede «dar de alta tramos con su geometría, su ruta y su código; completar y corregir la geometría de tramos y elementos; corregir la ruta y el código de un tramo», y no puede «modificar otros datos; borrar registros; registrar una escritura a nombre de otra persona»; la cuenta de consulta no puede «modificar nada; leer las cuentas de la aplicación» (Anexo C).<!-- etapa 6: FPT:L1647-L1648 --> En EJ-N9.4, la tabla «qué puede cada cuenta», leída de la base, da eso en las modificaciones del tramo (parte 4, paso 2), con los permisos por columna de `db/geometria-y-permisos.sql`, porque el esquema de EJ-N5.8 da `UPDATE` sobre la tabla entera y no tiene columna `Geometria`; y la aplicación no mueve la línea: su `UPDATE` de `Geometria` sale con `42501` (parte 4, paso 6). En el alta, no: el rol `tramos_qgis` recibe `INSERT` sobre la tabla entera (`esquema.sql` de EJ-N5.8), así que el técnico da de alta un tramo con superficie y progresivas, y la base lo acepta (EJ-N9.5, paso 2, `00000`; [T-N9.3.4](#t-n9-3-4), parte 4), aunque el Plan diga que no puede «modificar otros datos». Es un límite declarado, como el de la aplicación (pregunta «¿Puede la aplicación dar de alta un tramo con línea, si no puede moverla?», más abajo). **Qué no es:** el nivel 2 del panel. Los niveles son de las personas que usan la aplicación, se comprueban en el servidor y no llegan a la base ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->); el técnico no es un usuario del panel con más permisos, es otra vía con otra cuenta.

**¿Cómo reciben los mismos permisos varios técnicos sin repetir los `GRANT` para cada uno?**

**Respuesta: los permisos se dan a un rol sin ingreso, `tramos_qgis`, y cada cuenta de técnico es miembro de ese rol.**

Un **rol** de PostgreSQL es un nombre al que se le dan permisos; si tiene permiso de ingreso (`LOGIN`) es una cuenta, y si no (`NOLOGIN`), es un grupo. Resuelve que sumar un técnico sea crear su cuenta y una línea, `GRANT tramos_qgis TO …`, sin tocar los permisos. El rol lo crea la base del caso desde la guía 2, en `20-cuentas.sh` de EJ-N5.8, «los de la vía de QGIS (aquí no escribe nadie con él)»; esta sección le da su primer miembro (parte 4, `40-cuentas-qgis.sh`). **Qué no es:** una cuenta compartida. Si todos los técnicos entraran con `tramos_qgis`, la base firmaría todos los cambios con el mismo nombre y se perdería quién corrigió qué; por eso el rol no tiene ingreso.

**¿Cómo queda el nombre del técnico en la fila, si QGIS no manda ningún autor?**

**Respuesta: lo pone la base, con un disparador que, para toda cuenta que no es la de la aplicación, escribe como autor el nombre de la cuenta que abrió la conexión.**

Un **disparador** (*trigger*) es una función que la base ejecuta sola en cada alta o modificación de una tabla, antes de guardar la fila. Resuelve el requisito del Plan: «El autor se registra con el nombre de su cuenta, que se lee desde QGIS sin consultar las cuentas de la aplicación», y «La fecha la pone el servidor» (Anexo C).<!-- etapa 6: FPT:L1627; FPT:L1632 --> El disparador del caso viene de la guía 1 (EJ-N3.15) y está en `esquema.sql` de EJ-N5.8 (parte 4): para la aplicación, que escribe con una sola cuenta por todas las personas, acepta el autor que trae la fila; para cualquier otra cuenta, lo pisa con `session_user`. La documentación de PostgreSQL distingue: «The `session_user` is normally the user who initiated the current database connection»; en cambio, `current_user` «can be changed with SET ROLE» y «also changes during the execution of functions with the attribute `SECURITY DEFINER`» (PostgreSQL 18, *System Information Functions*, la versión de la corrida). Por eso el autor sale de `session_user`: un técnico que cambie de rol dentro de la sesión sigue firmando con su cuenta. EJ-N9.5 lo corre (`tests/cambio-de-rol.sql`, paso 3c de su `SALIDA.md`): con `SET ROLE tramos_qgis`, `current_user` pasa a `tramos_qgis` y `session_user` sigue en `tramos_tecnico`, y la línea que corrige deja como autor de la modificación `tramos_tecnico`, no el rol. A un rol del que no es miembro no puede pasar: `SET ROLE tramos_aplicacion` sale con `permission denied to set role "tramos_aplicacion"` y `42501`. Es el mecanismo «la base los pone» del registro de decisión abierto de la guía 1 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), y aquí es ILUSTRATIVO: esta sección comprueba el autor, no elige el mecanismo. **Qué no es:** un dato que QGIS completa. El técnico no escribe el autor, y si lo intenta, la base lo rechaza antes de llegar al disparador: la columna no está entre sus permisos (paso 3, falla 4).

**¿Puede la aplicación dar de alta un tramo con línea, si no puede moverla?**

**Respuesta: en esta base, sí: el permiso por columna le niega cambiar la línea de un tramo existente, pero el alta sigue con permiso sobre la tabla entera.**

Resuelve, o mejor dicho declara, un límite. El Plan dice que la cuenta de la aplicación no puede «modificar la geometría, que en esta práctica es tarea de QGIS» (Anexo C).<!-- etapa 6: FPT:L1646 --> El `UPDATE` de la línea por la aplicación da `42501`, el código de permiso denegado (paso 6). Pero EF Core nombra todas las columnas en el `INSERT`, también la geometría, con `NULL`, y negarle esa columna rompería el alta: es el límite que ya mostró la guía 1 con EJ-N2.10 ([T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->). En EJ-N9.5, la aplicación intenta un alta con una línea fuera de la provincia y la frena la regla espacial, no el permiso ([T-N9.3.4](#t-n9-3-4), parte 4, paso 3). **Qué no es:** un hueco que QGIS abra. Es de la vía de la aplicación, y cerrarlo, con un disparador que rechace una línea en el alta de la aplicación o con otro mapeo en EF Core, no se construyó: queda declarado.

Términos de apoyo: **rol** (`LOGIN`, `NOLOGIN`), **disparador**, **`session_user`** y **`current_user`**, **SQLSTATE** (el código de cinco caracteres con que PostgreSQL informa el resultado de una orden; `00000` es «sin error» y `42501`, permiso denegado; ver [T-N9.2.1](#t-n9-2-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | La aplicación da de alta y modifica el tramo con su cuenta y el autor de la sesión; no mueve la línea | C3: la separación de cuentas de la aplicación es del compromiso; las de técnico y consulta, de los Bloques |
| E2 | La aplicación sigue escribiendo el bacheo; el técnico no lo toca | — |
| E3 | Es el escenario del tema: el técnico completa la línea con su cuenta, y la base firma con ella | C5: el tramo dado de alta sin línea por la aplicación se completa desde QGIS |
| E4 | Las cuentas y sus permisos se crean al levantar la base desde cero, con las claves fuera del repositorio; restaurar un respaldo los tiene que conservar | — |
| E5, E6 | No aplica: ni la cuadrilla ni la revisión entran a la base con cuenta propia | — |
| E7 | La matriz de cuentas es un entregable de la tarea 4 del Plan («la matriz detallada es un entregable de la tarea 4», Anexo C)<!-- etapa 6: FPT:L1642 -->: se planifica antes de construir | — |

#### 4. Ejemplos concretos

**EJ-N9.4** (ver [T-N9.3.1](#t-n9-3-1): las versiones, la base por su ruta y la orden). Esta sección usa los pasos 2, 3, 5 y 6 de su `SALIDA.md`, y los archivos que dan las cuentas, los permisos y los datos.

**`db/40-cuentas-qgis.sh`**, las dos cuentas individuales (el archivo entero). Las claves llegan del entorno del contenedor y no quedan escritas:

```bash
#!/bin/bash
# 40-cuentas-qgis.sh · lo corre la imagen de PostGIS una sola vez, después de 20-cuentas.sh y 30-esquema.sh (EJ-N5.8).
# Las dos cuentas individuales que se conectan desde QGIS: la del técnico y la de consulta. Las claves llegan del
# entorno del contenedor (correr.sh las toma de un archivo fuera del repositorio) y no quedan escritas en ningún archivo.
# El técnico entra en el rol tramos_qgis, que creó 20-cuentas.sh y que usa el disparador de la trazabilidad:
# a quien no está en tramos_aplicacion, la base le firma el cambio con el nombre de su cuenta.
# Después, como la dueña, aplica la geometría y los permisos por columna (geometria-y-permisos.sql).
psql -v ON_ERROR_STOP=1 --no-psqlrc --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
  -v clave_tecnico="$TRAMOS_TECNICO_CLAVE" -v clave_consulta="$TRAMOS_CONSULTA_CLAVE" <<'SQL'
CREATE ROLE tramos_tecnico  LOGIN PASSWORD :'clave_tecnico';   -- el técnico QGIS: una persona, una cuenta
CREATE ROLE tramos_consulta LOGIN PASSWORD :'clave_consulta';  -- consulta (nivel 1): sólo lee
GRANT tramos_qgis TO tramos_tecnico;
SET ROLE tramos_duenio;
\i /ej/db/geometria-y-permisos.sql
SQL
```

**`db/geometria-y-permisos.sql`**, la geometría y los permisos por columna (entero). Los `REVOKE` existen porque la migración de la trazabilidad había dado `UPDATE` sobre la tabla entera, y un permiso de tabla no se recorta quitando una columna ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->):

```sql
-- geometria-y-permisos.sql · se aplica como la dueña de las tablas (tramos_duenio), sobre el esquema del caso.
-- Lo usan EJ-N9.4 y EJ-N9.5 por su ruta. Se puede volver a aplicar: no rompe nada si ya está.
\set ON_ERROR_STOP 1

-- La geometría del tramo, como la suma la migración Geometria de la guía 1 (EJ-N2.10): una línea en EPSG:4326,
-- que puede faltar. El sistema de referencia es ILUSTRATIVO: el del organismo es «(dato a completar)».
ALTER TABLE "Tramos" ADD COLUMN IF NOT EXISTS "Geometria" geometry(LineString, 4326);

-- QGIS (rol tramos_qgis): da de alta tramos y, de un tramo existente, cambia sólo la geometría, la ruta y el código.
-- La migración de la trazabilidad le había dado UPDATE sobre la tabla entera; aquí se cambia por permisos de columna.
-- No borra: nadie tiene DELETE sobre "Tramos".
REVOKE UPDATE ON "Tramos" FROM tramos_qgis;
GRANT UPDATE ("Geometria", "RutaCodigo", "Codigo") ON "Tramos" TO tramos_qgis;

-- La aplicación (rol tramos_aplicacion) no toca la geometría de un tramo existente: puede modificar todas las
-- columnas menos esa. El INSERT queda sobre la tabla entera, porque EF Core nombra todas las columnas en el alta,
-- también la geometría, con NULL (EJ-N2.10): ese límite queda a la vista en la salida.
REVOKE UPDATE ON "Tramos" FROM tramos_aplicacion;
GRANT UPDATE ("Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo",
              "AutorDelAlta", "AutorDeLaModificacion", "FechaDeAlta", "FechaDeModificacion")
    ON "Tramos" TO tramos_aplicacion;

-- Consulta: lee las tablas del negocio y no modifica nada.
GRANT SELECT ON "Zonas", "Rutas", "Tramos", "Bacheos" TO tramos_consulta;
```

**`db/60-tramos.sql`**, los dos tramos que da de alta la aplicación, sin línea (entero):

```sql
-- 60-tramos.sql · lo corre la imagen una sola vez, después de las zonas y las rutas (50-datos.sql, de EJ-N2.12).
-- Los dos tramos del conjunto de ejemplo, dados de alta por la aplicación, sin dibujo: la línea la pone el técnico
-- desde QGIS. La aplicación informa el autor (la persona de la sesión); la base le cree porque su cuenta está en el
-- rol tramos_aplicacion. Autores y datos ILUSTRATIVOS.
SET SESSION AUTHORIZATION tramos_app;
INSERT INTO "Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo",
                      "AutorDelAlta", "AutorDeLaModificacion") VALUES
    ('3f1c2a10-0000-4000-8000-000000000020', 'RN99990020', 1, 0,    12.5, 'RN9999', 'ana.carga',  'ana.carga'),
    ('3f1c2a10-0000-4000-8000-000000000030', 'RN99990030', 2, 12.5, 20,   'RN9999', 'beto.carga', 'beto.carga');
RESET SESSION AUTHORIZATION;
```

**El disparador de fecha y autor** no se copia aquí: es el de la guía 1, [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->, y está en `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/esquema.sql`, que viene de su migración. Para leer el paso 5 alcanza su condición:

`pg_has_role(session_user, 'tramos_aplicacion', 'MEMBER')` pregunta si la cuenta de la conexión es miembro del rol de la aplicación. Si lo es, la base le cree el autor que trae la fila; si no, lo pisa.

**`tests/que-puede-cada-una.sql`**, qué puede cada cuenta sobre `"Tramos"`, según la base (entero). `has_table_privilege` y `has_column_privilege` le preguntan a la base si una cuenta tiene un permiso:

```sql
-- EJ-N9.4 · Qué puede cada cuenta sobre "Tramos", según la base. Se corre con la cuenta de administración.
\pset null '(sin dato)'
SELECT r.rolname AS cuenta, r.rolsuper AS superusuario,
       coalesce((SELECT string_agg(g.rolname, ', ') FROM pg_auth_members m JOIN pg_roles g ON g.oid = m.roleid
                 WHERE m.member = r.oid), '') AS en_los_roles
FROM pg_roles r WHERE r.rolname IN ('tramos_app', 'tramos_tecnico', 'tramos_consulta') ORDER BY 1;

SELECT p.permiso,
       CASE WHEN p.columna IS NULL THEN has_table_privilege('tramos_app', '"Tramos"', p.permiso)
            ELSE has_column_privilege('tramos_app', '"Tramos"', p.columna, p.permiso) END      AS tramos_app,
       CASE WHEN p.columna IS NULL THEN has_table_privilege('tramos_tecnico', '"Tramos"', p.permiso)
            ELSE has_column_privilege('tramos_tecnico', '"Tramos"', p.columna, p.permiso) END  AS tramos_tecnico,
       CASE WHEN p.columna IS NULL THEN has_table_privilege('tramos_consulta', '"Tramos"', p.permiso)
            ELSE has_column_privilege('tramos_consulta', '"Tramos"', p.columna, p.permiso) END AS tramos_consulta,
       coalesce(p.columna, '(la tabla)') AS sobre
FROM (VALUES (1, 'SELECT', NULL), (2, 'INSERT', NULL), (3, 'UPDATE', 'Geometria'), (4, 'UPDATE', 'Codigo'),
             (5, 'UPDATE', 'RutaCodigo'), (6, 'UPDATE', 'ProgresivaOrigenKm'), (7, 'UPDATE', 'AutorDeLaModificacion'),
             (8, 'DELETE', NULL)) AS p(orden, permiso, columna)
ORDER BY p.orden;
```

Su salida (`SALIDA.md`, paso 2):

```text
### 2 · qué puede cada cuenta, según la base
Null display is "(sin dato)".
     cuenta      | superusuario |   en_los_roles    
-----------------+--------------+-------------------
 tramos_app      | f            | tramos_aplicacion
 tramos_consulta | f            | 
 tramos_tecnico  | f            | tramos_qgis
(3 rows)

 permiso | tramos_app | tramos_tecnico | tramos_consulta |         sobre         
---------+------------+----------------+-----------------+-----------------------
 SELECT  | t          | t              | t               | (la tabla)
 INSERT  | t          | t              | f               | (la tabla)
 UPDATE  | f          | t              | f               | Geometria
 UPDATE  | t          | t              | f               | Codigo
 UPDATE  | t          | t              | f               | RutaCodigo
 UPDATE  | t          | f              | f               | ProgresivaOrigenKm
 UPDATE  | t          | f              | f               | AutorDeLaModificacion
 DELETE  | f          | f              | f               | (la tabla)
(8 rows)
```

Se lee por columna: la aplicación no cambia la línea; el técnico cambia la línea, el código y la ruta, y nada más; consulta sólo lee; nadie borra.

**`src/editar-como-tecnico.py`**, la edición del técnico, tres fallas provocadas y la captura (sin el código de la captura, que es el de [T-N9.2.4](#t-n9-2-4)):

```python
"""EJ-N9.4 · Con la cuenta del técnico: completa la línea de los dos tramos y prueba tres cambios que no le
corresponden. Exporta el mapa a PNG. Uso: python3 editar-como-tecnico.py <captura.png>"""
import os
import sys

from qgis.core import (QgsCoordinateReferenceSystem, QgsGeometry, QgsMapRendererSequentialJob, QgsMapSettings,
                       QgsProject)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor

import comun

CAPTURA = sys.argv[1]
app = comun.iniciar()
proyecto = QgsProject.instance()
print("cuenta de la conexión (PGUSER):", os.environ["PGUSER"])
print("proyecto abierto:", proyecto.read(comun.PROYECTO), proyecto.fileName())
capa = proyecto.mapLayersByName(comun.CAPA_TRAMOS)[0]
print(comun.describir(capa))
print("lo que QGIS ofrece con esta cuenta:", comun.que_ofrece(capa))
print("antes:")
comun.listar(capa)

# Las líneas son ILUSTRATIVAS: la de RN99990020 es la del tramo sintético del complemento de Entorno (EJ-N6.6, donde se llama RN99990040).
LINEA_20 = QgsGeometry.fromWkt("LINESTRING(-58.4 -34.6, -58.35 -34.62)")
LINEA_30 = QgsGeometry.fromWkt("LINESTRING(-58.35 -34.62, -58.32 -34.635, -58.3 -34.65)")
fid = lambda codigo: comun.tramo(capa, codigo).id()
campo = lambda nombre: capa.fields().indexOf(nombre)

print()
edicion = comun.intentar(capa, "1 · completar la línea de los dos tramos",
                         lambda: capa.changeGeometry(fid("RN99990020"), LINEA_20)
                         and capa.changeGeometry(fid("RN99990030"), LINEA_30))
borrar = comun.intentar(capa, "2 · falla provocada: borrar RN99990030",
                        lambda: capa.deleteFeature(fid("RN99990030")))
progresiva = comun.intentar(capa, "3 · falla provocada: cambiar la progresiva de origen de RN99990030 (de 12,5 a 13)",
                            lambda: capa.changeAttributeValue(fid("RN99990030"), campo("ProgresivaOrigenKm"), 13))
firma = comun.intentar(capa, "4 · falla provocada: firmar la modificación de RN99990020 como ana.carga",
                       lambda: capa.changeAttributeValue(fid("RN99990020"), campo("AutorDeLaModificacion"),
                                                         "ana.carga"))
print()
print("después:")
comun.listar(capa)

# La captura del mapa a PNG, sin fondo de calles: la misma de pegar-linea.py (T-N9.2.4, parte 4).
# Entera, en el archivo de la carpeta del ejemplo.

esperado = edicion and not (borrar or progresiva or firma) and guardada and len(colores) > 1
print("resultado del técnico:", "como se esperaba" if esperado else "DISTINTO de lo esperado")
proyecto.clear()
app.exitQgis()
sys.exit(0 if esperado else 1)
```

Su salida (`SALIDA.md`, paso 3):

```text
######## python3 editar-como-tecnico.py /ej/capturas/tramos-en-qgis.png
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-ubuntu'
cuenta de la conexión (PGUSER): tramos_tecnico
proyecto abierto: True /ej/src/tramos.qgs
Tramos · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 2 elementos
lo que QGIS ofrece con esta cuenta: Add Features, Change Attribute Values, Fast Access to Features at ID, Change Geometries, Presimplify Geometries, Presimplify Geometries with Validity Check, Simultaneous Geometry and Attribute Updates, Transactions, Curved Geometries
antes:
  RN99990020 · (sin dibujo) · alta ana.carga · modificación ana.carga 2026-12-09 16:03:24 UTC
  RN99990030 · (sin dibujo) · alta beto.carga · modificación beto.carga 2026-12-09 16:03:24 UTC

1 · completar la línea de los dos tramos
    QGIS acepta el cambio en la capa: True · commitChanges: True
     SUCCESS: 2 geometries were changed.
2 · falla provocada: borrar RN99990030
    QGIS acepta el cambio en la capa: False · commitChanges: True
3 · falla provocada: cambiar la progresiva de origen de RN99990030 (de 12,5 a 13)
    QGIS acepta el cambio en la capa: True · commitChanges: False
     ERROR: 1 attribute value change(s) not applied.
     
  Provider errors:
         PostGIS error while changing attributes: ERROR:  permission denied for table Tramos
    
4 · falla provocada: firmar la modificación de RN99990020 como ana.carga
    QGIS acepta el cambio en la capa: True · commitChanges: False
     ERROR: 1 attribute value change(s) not applied.
     
  Provider errors:
         PostGIS error while changing attributes: ERROR:  permission denied for table Tramos
    

después:
  RN99990020 · LineString (-58.4 -34.6, -58.35 -34.62) · alta ana.carga · modificación tramos_tecnico 2026-12-09 16:03:30 UTC
  RN99990030 · LineString (-58.35 -34.62, -58.32 -34.635, -58.3 -34.65) · alta beto.carga · modificación tramos_tecnico 2026-12-09 16:03:30 UTC
captura: /ej/capturas/tramos-en-qgis.png · guardada True · 900×600 · colores distintos (un píxel de cada 2×2): 30
resultado del técnico: como se esperaba
rc: 0
rc del contenedor de QGIS: 0
```

Se lee en cuatro partes. **Lo que QGIS ofrece:** agregar, cambiar atributos y cambiar geometrías; no borrar. **El cambio 1** entra y se guarda. **El cambio 2**, borrar, QGIS ni lo acepta en la capa («acepta el cambio: False»), porque la cuenta no puede borrar; `commitChanges: True` sólo dice que no había nada que guardar. **Los cambios 3 y 4** QGIS los acepta en la capa, porque ve que la cuenta puede cambiar atributos, pero no cuáles; al guardar, la base los rechaza con `permission denied for table Tramos`. En «después», la modificación de los dos tramos quedó firmada por `tramos_tecnico`, con la hora del servidor, y el autor del alta no cambió. La captura, `capturas/tramos-en-qgis.png`, es el mapa que exportó QGIS: las dos líneas, en azul, sobre fondo blanco, sin calles, porque no se pidió ninguna tesela.

**`tests/comprobar.sql`**, la consulta que muestra capa, autor y fecha, y las comprobaciones (entero):

```sql
-- EJ-N9.4 · La consulta que muestra capa, autor y fecha, y las comprobaciones (ON_ERROR_STOP).
\set ON_ERROR_STOP 1
\pset null '(sin dato)'
SELECT 'Tramos'                                                                      AS capa,
       "Codigo"                                                                      AS codigo,
       "AutorDelAlta"                                                                AS alta_por,
       to_char("FechaDeAlta" AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') || ' UTC'  AS alta_el,
       "AutorDeLaModificacion"                                                       AS modificado_por,
       to_char("FechaDeModificacion" AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') || ' UTC' AS modificado_el,
       ST_AsText("Geometria", 5)                                                     AS geometria,
       "ProgresivaOrigenKm"                                                          AS prog_origen_km
FROM "Tramos" ORDER BY "Codigo";

DO $$
DECLARE r record;
BEGIN
    IF (SELECT count(*) FROM "Tramos") <> 2 THEN RAISE EXCEPTION 'se borró un tramo'; END IF;
    FOR r IN SELECT * FROM "Tramos" LOOP
        IF r."Geometria" IS NULL THEN RAISE EXCEPTION '% sigue sin línea', r."Codigo"; END IF;
        IF r."AutorDeLaModificacion" <> 'tramos_tecnico' THEN
            RAISE EXCEPTION '% · modificación firmada por % (se esperaba tramos_tecnico)', r."Codigo", r."AutorDeLaModificacion";
        END IF;
        IF r."FechaDeModificacion" <= r."FechaDeAlta" THEN RAISE EXCEPTION '% · la fecha de modificación no avanzó', r."Codigo"; END IF;
    END LOOP;
    IF (SELECT "AutorDelAlta" FROM "Tramos" WHERE "Codigo" = 'RN99990020') <> 'ana.carga' THEN RAISE EXCEPTION 'cambió el autor del alta'; END IF;
    IF (SELECT "ProgresivaOrigenKm" FROM "Tramos" WHERE "Codigo" = 'RN99990030') <> 12.5 THEN RAISE EXCEPTION 'cambió la progresiva'; END IF;
    IF (SELECT ST_AsText("Geometria", 5) FROM "Tramos" WHERE "Codigo" = 'RN99990020') <> 'LINESTRING(-58.4 -34.6,-58.35 -34.62)' THEN
        RAISE EXCEPTION 'la línea de RN99990020 no es la que dibujó el técnico';
    END IF;
    RAISE NOTICE 'comprobaciones de EJ-N9.4: todas en verde';
END $$;
```

Su salida (`SALIDA.md`, paso 5). Las horas van en UTC: 16:03 es 13:03 en la Argentina:

```text
### 5 · la consulta: capa, autor y fecha
Null display is "(sin dato)".
  capa  |   codigo   |  alta_por  |         alta_el         | modificado_por |      modificado_el      |                       geometria                       | prog_origen_km 
--------+------------+------------+-------------------------+----------------+-------------------------+-------------------------------------------------------+----------------
 Tramos | RN99990020 | ana.carga  | 2026-12-09 16:03:24 UTC | tramos_tecnico | 2026-12-09 16:03:30 UTC | LINESTRING(-58.4 -34.6,-58.35 -34.62)                 |          0.000
 Tramos | RN99990030 | beto.carga | 2026-12-09 16:03:24 UTC | tramos_tecnico | 2026-12-09 16:03:30 UTC | LINESTRING(-58.35 -34.62,-58.32 -34.635,-58.3 -34.65) |         12.500
(2 rows)

psql:/ej/tests/comprobar.sql:31: NOTICE:  comprobaciones de EJ-N9.4: todas en verde
DO
```

**Las mismas fallas por SQL, con cada cuenta y sin QGIS** (`SALIDA.md`, paso 6). `correr.sh` manda cada orden con la cuenta de la vía y muestra su SQLSTATE; las órdenes son las de la línea `---`:

```text
### 6 · las mismas fallas por SQL, con cada cuenta (sin QGIS de por medio)
--- tramos_app: UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.41 -34.6, -58.35 -34.62)', 4326) WHERE "Codigo" = 'RN99990020'
ERROR:  permission denied for table Tramos
SQLSTATE: 42501
--- tramos_app: UPDATE "Tramos" SET "ProgresivaDestinoKm" = 12.5, "AutorDeLaModificacion" = 'ana.carga' WHERE "Codigo" = 'RN99990020'
SQLSTATE: 00000
--- tramos_tecnico: DELETE FROM "Tramos" WHERE "Codigo" = 'RN99990030'
ERROR:  permission denied for table Tramos
SQLSTATE: 42501
--- tramos_tecnico: UPDATE "Tramos" SET "AutorDeLaModificacion" = 'ana.carga' WHERE "Codigo" = 'RN99990020'
ERROR:  permission denied for table Tramos
SQLSTATE: 42501
--- tramos_consulta: UPDATE "Tramos" SET "Codigo" = 'RN99990099' WHERE "Codigo" = 'RN99990030'
ERROR:  permission denied for table Tramos
SQLSTATE: 42501
--- tras la modificación de la aplicación (sin la línea): quién firmó cada tramo
   Codigo   | AutorDelAlta | AutorDeLaModificacion |                       geometria                       
------------+--------------+-----------------------+-------------------------------------------------------
 RN99990020 | ana.carga    | ana.carga             | LINESTRING(-58.4 -34.6,-58.35 -34.62)
 RN99990030 | beto.carga   | tramos_tecnico        | LINESTRING(-58.35 -34.62,-58.32 -34.635,-58.3 -34.65)
(2 rows)
```

La aplicación no mueve la línea, pero sí cambia sus columnas y firma con el autor de la sesión, `ana.carga`: la base le cree porque es miembro de `tramos_aplicacion`. Por eso `RN99990020` termina con autor de modificación `ana.carga`, y `RN99990030` sigue con `tramos_tecnico`. «Sin suplantación» tiene así dos capas para el técnico: no puede escribir la columna del autor (`42501`) y, aunque pudiera, el disparador la pisaría con su cuenta.

#### 5. Preguntas guía

- ¿Por qué el técnico puede mover un tramo y la aplicación no, si las dos cuentas escriben en la misma tabla?
  *Pista:* parte 2, primera pregunta; la salida del paso 2 y los `GRANT UPDATE (…)` de `geometria-y-permisos.sql`.
- ¿Qué prueba demuestra que el técnico no borra, y qué demuestra cada una de sus dos mitades, la de QGIS y la de SQL?
  *Pista:* parte 4, paso 3, cambio 2, y paso 6, el `DELETE` de `tramos_tecnico`.
- ¿Qué no puede leer la cuenta de consulta, según el Plan, y qué parte de eso comprueba EJ-N9.4?
  *Pista:* la cita del Plan en la primera pregunta de la parte 2, y los `GRANT SELECT` de `geometria-y-permisos.sql`: el ejemplo comprueba que no escribe. Que no lea las cuentas de la aplicación no lo comprueba hoy ningún ejemplo: ver [T-N9.3.3](#t-n9-3-3), parte 4, «Lo que no hace EJ-N9.5», y [T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->.
- Llega un técnico nuevo. ¿Qué órdenes corrés, y cuál no tenés que tocar?
  *Pista:* parte 2, segunda pregunta, y `40-cuentas-qgis.sh`.
- QGIS acepta el cambio de la progresiva y después «no se guarda». ¿Quién lo frenó, y por qué QGIS no lo supo antes?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta de [T-N9.3.1](#t-n9-3-1), y el paso 3, cambio 3.
- ¿Cuándo no aplica? Cuando nadie escribe en la base por fuera de la aplicación: si la geometría entrara por la API, alcanzaría con la cuenta de la aplicación y el autor desde la identidad.
  *Pista:* [T-N9.3.1](#t-n9-3-1), «¿Cuándo no aplica?», y la opción 2 de [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `GRANT UPDATE ON "Tramos" TO tramos_qgis` | `GRANT UPDATE ("Geometria", "RutaCodigo", "Codigo") ON "Tramos" TO tramos_qgis` |
| `GRANT UPDATE …` y después `REVOKE UPDATE ("Superficie") …` | `REVOKE UPDATE` de la tabla y `GRANT UPDATE (…)` con la lista de columnas permitidas |
| El autor lo manda QGIS en una columna que el técnico completa | El autor lo pone la base con la cuenta de la conexión, y el técnico no puede escribir esa columna |
| «QGIS dejó cambiar la progresiva» (porque la aceptó en la capa) | «QGIS la aceptó en la capa y la base la rechazó al guardar: `permission denied`» |
| Una cuenta `qgis` para todos | Un rol `tramos_qgis` sin ingreso y una cuenta por técnico |

**Antipatrones.** Dar permisos a la tabla entera y confiar en QGIS. Compartir una cuenta entre técnicos. Leer el autor con `current_user` dentro de una función con `SECURITY DEFINER`. Dar por cerrado el «no toca geometría» de la aplicación sin mirar el alta.

**Puntos clave.**
- Una cuenta por técnico; los permisos, en el rol.
- Permisos por columna: lista de lo permitido, no tabla menos una.
- El autor lo pone la base con `session_user`; la fecha, el servidor.
- QGIS ofrece según la tabla y la base decide por columna.
- La aplicación no mueve la línea, pero su alta todavía puede traerla: límite declarado.

#### 7. Anexo

**La matriz de cuentas sobre una tabla, comentada.** El Plan la pide como entregable de la tarea 4; ésta es su forma para la tabla del tramo, con lo que dio EJ-N9.4. Cada fila es un permiso y cada columna, una cuenta:

| Permiso | Pregunta que lo completa | Aplicación | Técnico | Consulta |
| --- | --- | --- | --- | --- |
| Leer | ¿Quién necesita ver la tabla con sus bajas? | sí | sí | sí |
| Dar de alta | ¿Por qué vías nace un tramo? | sí | sí, sobre la tabla entera: también superficie y progresivas (límite declarado) | no |
| Cambiar la línea | ¿Qué vía es dueña del dibujo? | no | sí | no |
| Cambiar código y ruta | ¿Qué datos tienen dos vías, por decisión del organismo? | sí | sí | no |
| Cambiar los demás datos | ¿Qué es sólo de la aplicación? | sí | no | no |
| Escribir el autor | ¿A qué cuenta le cree la base el autor que trae la fila? | sí (rol `tramos_aplicacion`) | no | no |
| Borrar | ¿Alguien borra, si las bajas son lógicas? | no | no | no |

**Lista de verificación.**
- [ ] Cada técnico tiene su cuenta, miembro de `tramos_qgis`; el rol no tiene ingreso.
- [ ] Los permisos de `UPDATE` del técnico son por columna, y la consulta de permisos lo muestra.
- [ ] Ninguna cuenta tiene `DELETE` sobre la tabla.
- [ ] Una modificación desde QGIS queda con el nombre de la cuenta y la hora del servidor, y el autor del alta no cambia.
- [ ] El técnico no puede escribir la columna del autor (la falla está corrida).
- [ ] Las claves de las cuentas están fuera del repositorio.

**Fuentes.** PostgreSQL 18, *System Information Functions and Operators*, [postgresql.org/docs/18/functions-info.html](https://www.postgresql.org/docs/18/functions-info.html), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.4-QGIS-Dos-Cuentas/` (`db/`, `src/editar-como-tecnico.py`, `tests/`, `SALIDA.md`) y `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/` (`20-cuentas.sh`, `esquema.sql`). Plan de Trabajo de la PPS, Anexo C («Trazabilidad», «Qué puede hacer cada cuenta»).

<a id="t-n9-3-5"></a>
### T-N9.3.5 Google Earth → KMZ → QGIS

Marca PPS: esencial (parte conceptual) · Escenarios: E3, E7 · Ejemplos: EJ-N9.3 (AC, ver [T-N9.2.4](#t-n9-2-4))

#### 1. Resumen ejecutivo

**Qué se aprende.** A describir cómo llega hoy a QGIS una línea que el organismo dibujó en Google Earth, y a escribir sobre eso, y sobre el trabajo con QGIS en la base, la sección C del estudio de factibilidad: un registro de decisión de no más de dos horas.

**Qué se necesita.** [T-N9.3.1](#t-n9-3-1) y [T-N9.3.2](#t-n9-3-2); el KMZ y lo que trae, de [T-N9.2.4](#t-n9-2-4); y la forma del registro de decisión de la guía 1 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->).

Antes de que exista el sistema, el organismo ya dibuja su red: en QGIS, o en Google Earth, y de ahí a QGIS. El Plan de Trabajo de la PPS le pide a cada practicante una sección del estudio de factibilidad, y la del perfil C es ésta: «C, el trabajo con QGIS sobre la base, incluida la vía Google Earth → KMZ → QGIS» (tarea 3).<!-- etapa 6: FPT:L594-L596 --> No es una sección de código: es la que pone por escrito cómo trabaja el técnico, qué puede cada cuenta, qué deja la trazabilidad y qué no controla nadie. En la ruta de la PPS se escribe en la tarea 3, antes de construir, así que se apoya en lo conceptual de las dos secciones anteriores; con los Bloques, la evidencia de EJ-N9.3 a EJ-N9.5 la completa.

#### 2. Definición

**¿Cómo llega hoy a QGIS una línea que el organismo dibujó en Google Earth?**

**Respuesta: se exporta de Google Earth en un archivo KMZ, el técnico lo abre en QGIS como una capa más y copia la línea en la capa de tramos; el sistema no lee el archivo.**

Resuelve qué parte del camino es del organismo y cuál toca el sistema. Cómo dibuja hoy el organismo sus líneas se cuenta en [T-N9.2.4](#t-n9-2-4); el estudio releva «cómo se lleva hoy la línea de Google Earth a QGIS, con los archivos KMZ que entregó el organismo» (Anexo A.4, punto 1).<!-- etapa 6: FPT:L1326-L1327 --> Desde que la línea está en la capa de tramos, el resto es lo de [T-N9.3.1](#t-n9-3-1) y [T-N9.3.2](#t-n9-3-2): la guarda la cuenta del técnico y la base pone el autor. EJ-N9.3 recorre ese camino con un KMZ sintético ([T-N9.2.4](#t-n9-2-4)). **Qué no es:** la importación del KMZ al sistema, la vía (d) del Plan, en la que el panel lee el archivo y completa la geometría; el organismo la dejó así: «Fuera del compromiso: opcional si alcanza el tiempo o mejora futura» (Anexo A.4)<!-- etapa 6: FPT:L1367 --> y su costo lo mide la prueba exploratoria de [T-N9.2.5](#t-n9-2-5).

**¿Qué documento deja el practicante sobre el trabajo con QGIS, y con qué forma?**

**Respuesta: la sección C del estudio de factibilidad, escrita como registro de decisión de arquitectura y en no más de dos horas.**

Un **registro de decisión de arquitectura** (ADR, por *Architecture Decision Record*) es un documento corto con un contexto, una pregunta, las opciones con su costo y lo que se decide o lo que falta para decidir ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->). Resuelve que el trabajo con QGIS quede escrito con su evidencia antes del informe preliminar del Encuentro 2. El Plan fija la forma y el tope: cada practicante redacta su sección «con la forma de un registro de decisión de arquitectura y en no más de dos horas», y la C es «el trabajo con QGIS, incluida la vía Google Earth → KMZ → QGIS (punto 2)» (Anexo A.4).<!-- etapa 6: FPT:L1376 --> El punto 2 dice qué cubre: «alta de tramos con su ruta y su código, corrección de geometría, ruta y código, cuentas individuales, qué puede modificar cada una, trazabilidad y sus límites», con la edición simultánea entre ellos, y «el estudio recomienda cómo organizar el trabajo para evitarlo» (Anexo A.4).<!-- etapa 6: FPT:L1336-L1340 --> **Qué no es:** una comparación de vías para que el organismo elija. El Plan lo aclara: «El estudio de factibilidad ya no compara vías para que el organismo elija: documenta el trabajo con la geometría y mide el costo de la única mejora que el organismo dejó abierta» (Anexo A.4).<!-- etapa 6: FPT:L1314-L1316 --> La vía de QGIS ya la decidió el organismo; la sección la documenta y dice sus límites.

**¿Quién decide si se puede dibujar sobre la imagen de Google Earth?**

**Respuesta: el organismo, que lo declaró por escrito; el Plan, la sección y la guía sólo registran esa decisión.**

Resuelve una pregunta que el practicante no puede contestar solo: las condiciones de uso de una imagen ajena. El Plan dice que Google Earth «tiene condiciones de uso adicionales» y que el organismo «declaró, el 30 de septiembre de 2026, que esas condiciones ya están vistas y que la imagen se puede usar para dibujar su red; este plan registra esa decisión y no emite una opinión propia sobre el alcance de la licencia» (Anexo G).<!-- etapa 6: FPT:L2195-L2198 --> **Qué no es:** una opinión del complemento. Este complemento tampoco la da: la sección C cita la declaración del organismo con su fecha y no la interpreta. Es distinto del fondo de calles del mapa, cuyas condiciones sí trata este complemento ([T-N9.4.6](#t-n9-4-6)).

Términos de apoyo: **registro de decisión de arquitectura (ADR)**; **estudio de factibilidad** (en el Plan, el documento de la tarea 3 con las secciones A, B y C de los tres practicantes); **informe preliminar** (la entrega del estudio en el Encuentro 2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E3 | La línea dibujada en Google Earth entra por QGIS, con la cuenta del técnico; la sección C documenta ese camino | C3: en la tarea 3 se escribe en lo conceptual; con los Bloques se completa con las corridas |
| E7 | La sección C es parte del estudio que se entrega antes de construir: deja escritas las cuentas, la trazabilidad y los límites que la tarea 4 convierte en tareas | C1: con el método tradicional o con SDD, la sección es la misma; con SDD, sus límites pasan a la especificación como restricciones |
| E1, E2 | No aplica: el alta del tramo y del bacheo en el panel no pasan por Google Earth | — |
| E4 | No aplica: levantar el sistema desde cero no depende de cómo se dibujó la red | — |
| E5, E6 | No aplica: la captura en el camino y la revisión son de [U-N9.5](#u-n9-5) | — |

#### 4. Ejemplos concretos

**EJ-N9.3 (AC, ver [T-N9.2.4](#t-n9-2-4)).** De ese ejemplo, esta sección usa dos hechos: que QGIS abre el KMZ sin convertirlo y que la línea se pega en el tramo que no tenía dibujo con la cuenta del técnico, con autor y fecha comprobados por una consulta; y la falla de la altura, que la sección C tiene que nombrar entre los límites: la línea con altura no entra en la columna sin altura. El Plan deja esa comprobación para la tarea 7, «con un archivo real» (Anexo C);<!-- etapa 6: FPT:L1670-L1671 --> el KMZ de EJ-N9.3 es sintético. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/` del repositorio de guías, corrida del 2026-12-09, con las versiones de EJ-N9.4 ([T-N9.3.1](#t-n9-3-1)). Se corre desde la raíz del repositorio de guías:

```bash
bash Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/correr.sh
```

**La sección C, un borrador de ejemplo.** No tiene corrida propia: es un documento. Lo que sigue es ILUSTRATIVO, armado con las corridas de este complemento para mostrar el grado de detalle; no es la sección de ningún practicante, y los datos del organismo que faltan van marcados. Usa la plantilla del registro de decisión de la guía 1 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->):

~~~markdown
# Estudio de factibilidad · Sección C · El trabajo con QGIS sobre la base

Estado: abierto (informe preliminar) · Fecha: <fecha del Encuentro 2> · Autor: <practicante C>

## Contexto
- El organismo dibuja la red en QGIS o en Google Earth y la lleva a QGIS en KMZ (Plan, §2.1).
- La vía de QGIS la decidió el organismo; la importación de KMZ al sistema quedó como mejora opcional (Plan, A.4).
- QGIS se conecta directo a la base: lo que tiene que valer para QGIS vive en la base (Plan, Anexo C).

## Pregunta
¿Cómo trabaja el técnico con QGIS sobre la base, qué puede cada cuenta, qué queda registrado y qué no controla nadie?

## Lo que se propone (y su evidencia)
1. Una cuenta por técnico, miembro de un rol de QGIS: alta de tramos; línea, ruta y código; no borra.
   Evidencia: EJ-N9.4, pasos 2, 3 y 6.
2. Una cuenta de consulta por persona: lee las tablas con las bajas marcadas y la capa publicada.
   Evidencia: EJ-N9.4, paso 4; EJ-N9.5, paso 4.
3. Fecha y autor puestos por la base, con el nombre de la cuenta. Mecanismo: el del ADR de trazabilidad de la tarea 3 (abierto).
   Evidencia: EJ-N9.4, paso 5.
4. Las reglas del dato en la base: fuera de la provincia, tramo incompleto.
   Evidencia: EJ-N9.5, pasos 3 y 4.
5. La línea de Google Earth llega por KMZ y se pega en QGIS; la altura no entra en la columna.
   Evidencia: EJ-N9.3. Con un archivo real del organismo: tarea 7.

## Límites
- Edición simultánea: QGIS no la controla; prevalece el último que guarda (EJ-N9.5, paso 6).
  Recomendación: asignar zonas o rutas por técnico; la fecha y el autor permiten ver un cambio pisado.
- La aplicación no mueve la línea, pero su alta todavía puede traerla (EJ-N9.4; límite de EJ-N2.10).
- Las condiciones de uso de la imagen de Google Earth: las declaró el organismo el 30/9/2026; esta sección no opina.

## Lo que falta para cerrar
- El SRC que usa el organismo en QGIS (dato a completar).
- Quiénes editan y en qué zonas (relevamiento de la tarea 1).
- Cómo se trata la altura y el SRC al pegar, con un KMZ real (tarea 7).
~~~

#### 5. Preguntas guía

- ¿Qué condiciones tiene la imagen de Google Earth, y quién las resolvió?
  *Pista:* parte 2, tercera pregunta: la cita del Anexo G y qué hace con ella la sección.
- ¿Cuándo no hace falta pasar por Google Earth?
  *Pista:* parte 2, primera pregunta: la cita de la §2.1, que nombra las dos herramientas donde se dibuja.
- Te piden que la sección C «compare QGIS con editar en el panel». ¿Qué contestás, con qué cita?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta.
- ¿Qué límite del trabajo con QGIS tiene que recomendar cómo evitarlo la sección, según el Plan, y qué recomendación tiene ya escrita el Plan?
  *Pista:* parte 2, segunda pregunta (el punto 2 del Anexo A.4), y el borrador de la parte 4, «Límites».
- ¿Qué evidencia puede citar la sección en la tarea 3, cuando todavía no se construyó nada, y cuál se suma con los Bloques?
  *Pista:* parte 1, último párrafo, y la columna «Evidencia» del borrador.
- ¿Cuándo no aplica? Cuando el organismo entrega la red ya cargada en una capa de la base y nadie la vuelve a dibujar: entonces no hay vía Google Earth que documentar, y la sección queda con el trabajo con QGIS sobre la base.
  *Pista:* el punto 1 del Anexo A.4, que pregunta «si la red ya existe como capa».<!-- etapa 6: FPT:L1324 -->

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «QGIS permite editar con seguridad» | «La cuenta del técnico cambia sólo línea, ruta y código, y no borra (EJ-N9.4, pasos 2 y 6)» |
| «Se recomienda Google Earth porque su imagen es libre» | «El organismo declaró que la imagen se puede usar para dibujar su red (30/9/2026); la sección lo registra» |
| Una tabla que compara QGIS con editar en el panel | La vía decidida, documentada con sus cuentas, su trazabilidad y sus límites |
| «La edición simultánea no es un problema» | «QGIS no la controla; se recomienda asignar zonas o rutas por técnico» |
| Ocho páginas, sin evidencia | Una página o dos, cada afirmación con su corrida o su cita |

**Antipatrones.** Opinar sobre la licencia de una imagen ajena. Volver a comparar vías que el organismo ya decidió. Escribir la sección como un tutorial de QGIS. Pasar las dos horas: el Plan dice que la sección se entrega «con lo que haya» y la tarea 9 la completa (tarea 3).<!-- etapa 6: FPT:L596 -->

**Puntos clave.**
- La línea de Google Earth llega a QGIS por KMZ; el sistema no lee el archivo.
- La sección C documenta una vía decidida: no compara.
- Forma de registro de decisión, dos horas, cada afirmación con evidencia.
- Las condiciones de la imagen las resolvió el organismo; la sección las cita.

#### 7. Anexo

**La plantilla del registro de decisión, aplicada a la sección C.** La plantilla es `Plantilla-ADR.md`, de la guía 1 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->): no se copia aquí. Ésta es la pregunta de cada campo para la sección C:

| Campo | Pregunta que lo completa en la sección C |
| --- | --- |
| Estado | ¿Es el informe preliminar (tarea 3) o la versión final (tarea 9)? |
| Contexto | ¿Qué decidió ya el organismo sobre la geometría, y con qué fecha? |
| Pregunta | ¿Qué hay que dejar escrito del trabajo con QGIS sobre la base? |
| Opciones | En la sección C no hay vías que comparar: ¿qué alternativas de organización del trabajo (zonas por técnico, otra) se consideraron para la edición simultánea? |
| Lo que se propone | ¿Qué puede cada cuenta, cómo queda la trazabilidad y qué reglas frena la base? ([T-N9.3.2](#t-n9-3-2), [T-N9.3.4](#t-n9-3-4)) |
| Evidencia | ¿Qué corrida, cita del relevamiento o fuente oficial sostiene cada punto, y qué es sólo estimado? |
| Límites | ¿Qué no controla QGIS, ni la base? |
| Lo que falta para cerrar | ¿Qué dato del organismo falta, y en qué tarea se obtiene? |

**Lista de verificación.**
- [ ] Cubre lo que pide el punto 2 del Anexo A.4: alta, corrección, cuentas, qué modifica cada una, trazabilidad y sus límites.
- [ ] Nombra la vía Google Earth → KMZ → QGIS y la distingue de la importación al sistema.
- [ ] Recomienda cómo organizar el trabajo ante la edición simultánea.
- [ ] Cita la declaración del organismo sobre la imagen, sin opinar.
- [ ] Cada punto tiene su evidencia, y lo estimado está separado de lo verificado.
- [ ] Se escribió en dos horas o menos.

**Fuentes.** Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/` (`SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, §2.1, tarea 3, Anexo A.4, Anexo C y Anexo G.

<a id="t-n9-3-3"></a>
### T-N9.3.3 Capa publicada

Marca PPS: complementario · Escenarios: E1, E3 · Ejemplos: EJ-N9.5 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A darle a quien sólo consulta una capa lista para abrir en QGIS, que muestra lo mismo que el mapa del panel: sin los tramos dados de baja, con los nombres en lugar de los números de catálogo y con las claves que permiten cruzarla con otros datos. Y a distinguirla de la tabla, que también puede abrir y que muestra las bajas.

**Qué se necesita.** EJ-N9.4 y sus cuentas ([T-N9.3.1](#t-n9-3-1), [T-N9.3.2](#t-n9-3-2)); la baja lógica de la guía 1 ([T-N2.5.2](#t-n2-5-2)<!-- etapa 6 -->).

En la aplicación, la baja lógica esconde un tramo: EF Core filtra las filas dadas de baja en cada consulta ([T-N2.5.2](#t-n2-5-2)<!-- etapa 6 -->). QGIS no pasa por EF Core: lee la tabla tal como está, y en la tabla la baja sigue ahí, marcada. Si quien consulta abre la tabla, ve un tramo que el mapa ya no muestra. El Plan de Trabajo de la PPS resuelve eso con una capa aparte, que es lo que el mapa del panel ([U-N9.4](#u-n9-4)) y QGIS leen por igual. Esta sección la construye como una vista de la base, la abre en QGIS con la cuenta de consulta y la compara con la tabla.

#### 2. Definición

**¿Qué abre quien sólo consulta, para ver lo mismo que el mapa?**

**Respuesta: la capa publicada, una vista de la base sin las bajas, con los catálogos como texto y con las claves de cruce, que leen QGIS y el mapa por igual.**

Resuelve que el usuario de consulta y el mapa no se contradigan. El Plan pide: «La red y el inventario se publican además como capas publicadas, listas para abrir: sin los registros dados de baja, con los catálogos como texto legible y con el código de ruta, el código de tramo y la progresiva, que son las claves para cruzarlas con otros datos. El visualizador rápido muestra esas mismas capas, de modo que el mapa y QGIS muestran lo mismo» (Anexo C).<!-- etapa 6: FPT:L1677-L1680 --> En EJ-N9.5, la capa `capa_tramos` trae 3 tramos y la tabla 4: el que falta es `RN99980010`, que la aplicación dio de baja (parte 4, pasos 4 y 5). **Qué no es:** la tabla con las bajas. La tabla sigue siendo legible para la cuenta de consulta, y el Plan lo quiere así: con ella se ven «los registros dados de baja marcados como tales, con la fecha y el autor de cada escritura» (Anexo C).<!-- etapa 6: FPT:L1675-L1676 --> Las dos se abren; cada una responde otra pregunta.

**¿Cómo se publica la capa para que nunca quede atrasada respecto de la tabla, sin copiar datos?**

**Respuesta: como una vista, una consulta guardada en la base, sin datos propios: cada vez que alguien la abre, muestra el estado de la tabla en ese momento.**

Resuelve que la capa nunca quede atrasada: no hay que copiar nada cuando la aplicación da una baja o el técnico corrige una línea. En EJ-N9.5, la baja que da la aplicación en el paso 2 ya no aparece en la capa del paso 4, sin ningún paso intermedio. **Qué no es:** una tabla que se edita. QGIS la abre como una capa de sólo lectura, y si la cuenta de consulta intenta escribir en ella, la base contesta `55000`: «cannot update view», porque «Views that do not select from a single table or view are not automatically updatable» (parte 4, paso 4). La documentación de PostgreSQL pide, para que una vista se pueda actualizar sola, que tenga «exactly one entry in its `FROM` list» (PostgreSQL 18, *CREATE VIEW*, la versión de la corrida), y `capa_tramos` junta el tramo con su ruta y su zona. Se corrige en la tabla y se publica en la vista.

**¿Qué permite cruzar la capa publicada con otra capa?**

**Respuesta: el código de ruta, el código de tramo y las progresivas, cuando la otra capa los tiene; y la ubicación, cuando no los tiene.**

Las **claves de cruce** son los datos que otra tabla o capa comparte con ésta y que permiten unirlas. Resuelve que el organismo pueda usar la red con sus propios datos, por ejemplo, qué tramos caen en un departamento. Para las capas ajenas, el Plan lo dice: «El cruce es por ubicación, porque esas capas no tienen los códigos de ruta ni de tramo del sistema» (Anexo B).<!-- etapa 6: FPT:L1532-L1533 --> En EJ-N9.5 la capa lleva `RutaCodigo`, `Codigo` y las dos progresivas; el cruce con una capa ajena no se corrió. **Qué no es:** el identificador interno, `Id`. La vista lo trae porque QGIS necesita una columna que distinga cada fila, y en una vista hay que declarársela (`clave="Id"` en `armar-proyecto.py`); fuera de la base no significa nada y no sirve para cruzar.

Términos de apoyo: **vista** (consulta guardada con nombre, sin datos propios), **clave de cruce**, **capa de sólo lectura**.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Quien consulta, con la cuenta de consulta de la base, abre en QGIS la capa publicada y ve los mismos tramos que el mapa, sin poder cambiarlos | C3: en el compromiso, la consulta es por el panel; la capa publicada entra con los Bloques |
| E2 | No aplica en este ejemplo: el bacheo no tiene geometría en esta base. El Plan publica también el inventario con el mismo patrón | — |
| E3 | Lo que corrige el técnico en la tabla aparece en la capa publicada en la próxima lectura, sin copiar nada | C5: el tramo sin código ni ruta aparece, marcado como incompleto ([T-N9.3.4](#t-n9-3-4)) |
| E4 | La vista se crea con la base, desde cero, con el mismo archivo (`capa-y-reglas.sql`) | — |
| E5, E6 | No aplica: la captura y la revisión son de [U-N9.5](#u-n9-5) | — |
| E7 | «El mapa y QGIS muestran lo mismo» es un criterio que se puede escribir como prueba antes de construir: lo hace la guía 2 ([T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->) | — |

#### 4. Ejemplos concretos

**EJ-N9.5 (AC).** Demuestra la capa publicada como vista sin bajas, con catálogos legibles y claves de cruce, frente a la tabla con la baja, con la cuenta de consulta, por SQL y en QGIS; y, en [T-N9.3.4](#t-n9-3-4), la regla de la provincia. Fallas provocadas en esta sección: abrir la tabla en lugar de la capa; deshacer una baja y escribir en la capa con la cuenta de consulta. Precondiciones: las de EJ-N9.4, con su carpeta al lado, porque EJ-N9.5 usa sus archivos por su ruta. Resultado esperado: la capa con 3 tramos y la tabla con 4; `42501` y `55000` para la cuenta de consulta; rc 0 en QGIS; la captura del mapa de la capa; las comprobaciones en verde. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada/` del repositorio de guías (`README.md`, `correr.sh`, `db/`, `src/`, `tests/`, `capturas/capa-publicada.png`, `SALIDA.md`), revisión `372f648`; corrida del 2026-12-09, con las versiones de EJ-N9.4 ([T-N9.3.1](#t-n9-3-1)). Los tramos, las líneas, los autores y el límite de la provincia son ILUSTRATIVOS.

La base es la de EJ-N9.4 más un paso, el 70, que aplica `src/capa-y-reglas.sql` como la dueña de las tablas. Desde la carpeta del ejemplo, con el mismo archivo de claves:

```bash
cd Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada
CLAVES="$HOME/pruebas-mapas.env" bash correr.sh
```

La corrida capturada fue `bash correr.sh`, sin `CLAVES`. Si se corta, la base se para con `docker stop guias-ej-n9-5-pg`. El archivo de claves va fuera del repositorio por el mismo motivo que en [T-N9.3.1](#t-n9-3-1). `correr.sh` y `paso-qgis.sh`, de los que salen las salidas pegadas en esta sección y en [T-N9.3.4](#t-n9-3-4), van enteros en la parte 7.

**`db/70-capa-y-reglas.sh`**, el paso 70 (entero):

```bash
#!/bin/bash
# 70-capa-y-reglas.sh · lo corre la imagen de PostGIS una sola vez, después de la base de EJ-N9.4 (20 a 60).
# Aplica src/capa-y-reglas.sql como la dueña de las tablas.
psql -v ON_ERROR_STOP=1 --no-psqlrc --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'SQL'
SET ROLE tramos_duenio;
\i /ej95/src/capa-y-reglas.sql
SQL
```

**`src/capa-y-reglas.sql`** es un solo archivo para esta sección y la siguiente. Aquí van su cabecera, la parte 1 (la baja) y la parte 4 (la capa publicada); las partes 2 y 3 (el límite y la regla) van en [T-N9.3.4](#t-n9-3-4). Las cuatro juntas son el archivo entero. Es también el archivo que leen, por su ruta y sin copiarlo, las pruebas de la guía 2 (EJ-N5.13) y la integración ID-3:

```sql
-- capa-y-reglas.sql · EJ-N9.5 · La capa publicada y la regla de la provincia, en la base.
-- Se aplica como la dueña de las tablas (tramos_duenio), sobre el esquema del caso con la geometría y las cuentas de
-- EJ-N9.4 (db/geometria-y-permisos.sql y db/40-cuentas-qgis.sh). Se puede volver a aplicar: no rompe nada si ya está.
-- Lo leen por su ruta, sin copiarlo, las pruebas de la guía 2 (EJ-N5.13) y la integración ID-3.
-- El límite de la provincia y los datos son ILUSTRATIVOS; el sistema de referencia también (EPSG:4326).
\set ON_ERROR_STOP 1

-- 1 · La baja lógica, como la suma la migración Trazabilidad de la guía 1 (EJ-N2.11). Si la base ya la trae, no hace nada.
ALTER TABLE "Tramos" ADD COLUMN IF NOT EXISTS "DadoDeBaja" boolean NOT NULL DEFAULT false;
-- La baja la da la aplicación (U-N2.5); QGIS no da de baja ni borra.
GRANT UPDATE ("DadoDeBaja") ON "Tramos" TO tramos_aplicacion;

-- … partes 2 y 3: el límite de la provincia y la regla (T-N9.3.4) …

-- 4 · La capa publicada: lo que abre quien sólo consulta y lo que muestra el mapa. Sin bajas, con los catálogos
-- legibles (ruta, zona, superficie) y las claves de cruce (código de ruta, código de tramo, progresivas).
-- El tramo sin ruta o sin código sale marcado como incompleto. El largo del dibujo, en metros (geography).
CREATE OR REPLACE VIEW capa_tramos AS
SELECT t."Id",
       t."Codigo",
       t."RutaCodigo",
       r."Nombre"                                                   AS "Ruta",
       z."Nombre"                                                   AS "Zona",
       t."ProgresivaOrigenKm",
       t."ProgresivaDestinoKm",
       CASE t."Superficie" WHEN 1 THEN 'pavimentada' WHEN 2 THEN 'no pavimentada' END AS "Superficie",
       (t."Codigo" IS NULL OR t."RutaCodigo" IS NULL)               AS "Incompleto",
       round(ST_Length(t."Geometria"::geography)::numeric, 1)       AS "LargoDelDibujoM",
       t."Geometria"
FROM "Tramos" t
LEFT JOIN "Rutas" r ON r."Codigo" = t."RutaCodigo"
LEFT JOIN "Zonas" z ON z."Id" = r."ZonaId"
WHERE NOT t."DadoDeBaja";
GRANT SELECT ON capa_tramos TO tramos_consulta, tramos_qgis, tramos_aplicacion;
```

`LEFT JOIN` trae el tramo aunque no tenga ruta, y entonces la ruta y la zona salen vacías: así el tramo incompleto aparece en la capa. `ST_Length(…::geography)` mide el largo del dibujo en metros ([T-N9.2.3](#t-n9-2-3)). La superficie pasa del número del catálogo a su nombre.

**Los datos, cada uno con la cuenta de su vía** (`SALIDA.md`, paso 2). `correr.sh` hace por SQL lo que haría QGIS, para que la capa tenga una baja y un tramo incompleto:

```text
### 2 · los datos, cada uno con la cuenta de su vía (lo que haría QGIS, por SQL)
--- tramos_tecnico: UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.4 -34.6, -58.35 -34.62)', 4326) WHERE "Codigo" = 'RN99990020'
SQLSTATE: 00000
--- tramos_tecnico: UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.35 -34.62, -58.32 -34.635, -58.3 -34.65)', 4326) WHERE "Codigo" = 'RN99990030'
SQLSTATE: 00000
--- tramos_app: INSERT INTO "Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo", "AutorDelAlta", "AutorDeLaModificacion") VALUES ('3f1c2a10-0000-4000-8000-000000000040', 'RN99980010', 1, 0, 8, 'RN9998', 'ana.carga', 'ana.carga')
SQLSTATE: 00000
--- tramos_tecnico: UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.45 -34.5, -58.42 -34.55)', 4326) WHERE "Codigo" = 'RN99980010'
SQLSTATE: 00000
--- tramos_app: UPDATE "Tramos" SET "DadoDeBaja" = true, "AutorDeLaModificacion" = 'beto.carga' WHERE "Codigo" = 'RN99980010'
SQLSTATE: 00000
--- tramos_tecnico: INSERT INTO "Tramos" ("Id", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "Geometria") VALUES ('3f1c2a10-0000-4000-8000-000000000050', 2, 20, 23, ST_GeomFromText('LINESTRING(-58.3 -34.65, -58.27 -34.67)', 4326))
SQLSTATE: 00000
```

**`tests/capa-frente-a-tabla.sql`**, lo que lee la cuenta de consulta (entero):

```sql
-- EJ-N9.5 · Lo que ve la cuenta de consulta: la capa publicada y, como falla provocada, la tabla con las bajas.
\pset null '(sin dato)'
\echo '== la capa publicada (capa_tramos): lo que muestra el mapa'
SELECT "Codigo", "RutaCodigo", "Ruta", "Zona", "ProgresivaOrigenKm" AS km_origen, "ProgresivaDestinoKm" AS km_destino,
       "Superficie", "Incompleto", "LargoDelDibujoM" AS largo_dibujo_m
FROM capa_tramos ORDER BY "Codigo" NULLS LAST;
\echo '== falla provocada: la tabla "Tramos", que trae también las bajas'
SELECT "Codigo", "DadoDeBaja", "AutorDeLaModificacion" AS modificado_por FROM "Tramos" ORDER BY "Codigo" NULLS LAST;
\echo '== cuántos hay en cada una'
SELECT (SELECT count(*) FROM capa_tramos) AS en_la_capa, (SELECT count(*) FROM "Tramos") AS en_la_tabla,
       (SELECT count(*) FROM "Tramos" WHERE "DadoDeBaja") AS bajas;
```

Su salida, más los dos intentos de escritura de la cuenta de consulta (`SALIDA.md`, paso 4):

```text
### 4 · la cuenta de consulta: la capa publicada y la tabla
Null display is "(sin dato)".
== la capa publicada (capa_tramos): lo que muestra el mapa
   Codigo   | RutaCodigo |      Ruta       |    Zona    | km_origen | km_destino |   Superficie   | Incompleto | largo_dibujo_m 
------------+------------+-----------------+------------+-----------+------------+----------------+------------+----------------
 RN99990020 | RN9999     | Ruta de ejemplo | Zona Norte |     0.000 |     12.500 | pavimentada    | f          |         5094.5
 RN99990030 | RN9999     | Ruta de ejemplo | Zona Norte |    12.500 |     20.000 | no pavimentada | f          |         5691.2
 (sin dato) | (sin dato) | (sin dato)      | (sin dato) |    20.000 |     23.000 | no pavimentada | t          |         3533.4
(3 rows)

== falla provocada: la tabla "Tramos", que trae también las bajas
   Codigo   | DadoDeBaja | modificado_por 
------------+------------+----------------
 RN99980010 | t          | beto.carga
 RN99990020 | f          | tramos_tecnico
 RN99990030 | f          | tramos_tecnico
 (sin dato) | f          | tramos_tecnico
(4 rows)

== cuántos hay en cada una
 en_la_capa | en_la_tabla | bajas 
------------+-------------+-------
          3 |           4 |     1
(1 row)

--- tramos_consulta: UPDATE "Tramos" SET "DadoDeBaja" = false WHERE "Codigo" = 'RN99980010'
ERROR:  permission denied for table Tramos
SQLSTATE: 42501
--- tramos_consulta: UPDATE capa_tramos SET "Codigo" = 'RN99990099' WHERE "Codigo" = 'RN99990030'
ERROR:  cannot update view "capa_tramos"
DETAIL:  Views that do not select from a single table or view are not automatically updatable.
HINT:  To enable updating the view, provide an INSTEAD OF UPDATE trigger or an unconditional ON UPDATE DO INSTEAD rule.
SQLSTATE: 55000
```

Se lee así: en la capa, `RN99980010` no está; en la tabla, está con `DadoDeBaja = t`. El tramo sin código ni ruta está en las dos, y la capa lo marca incompleto. La cuenta de consulta no puede deshacer la baja (`42501`) ni escribir en la vista (`55000`).

**`src/armar-proyecto.py`** de EJ-N9.5, el proyecto con la capa publicada y la tabla (entero). Importa `comun.py` de EJ-N9.4, que `paso-qgis.sh` pone en el camino de Python (`PYTHONPATH`):

```python
"""EJ-N9.5 · Arma capa-publicada.qgs: la capa publicada (la vista capa_tramos) y la tabla "Tramos", sin credenciales.
Usa comun.py de EJ-N9.4 por su ruta (PYTHONPATH)."""
import sys

from qgis.core import QgsCoordinateReferenceSystem, QgsProject
from qgis.PyQt.QtGui import QColor

import comun

PROYECTO = "/ej/src/capa-publicada.qgs"
app = comun.iniciar()
proyecto = QgsProject.instance()
proyecto.setCrs(QgsCoordinateReferenceSystem("EPSG:4326"))
publicada = comun.capa_postgis("capa_tramos", "Capa publicada", clave="Id")   # una vista: la clave se declara
tabla = comun.capa_postgis("Tramos", "Tramos (tabla, con bajas)")
publicada.renderer().symbol().setColor(QColor("#1f78b4"))
publicada.renderer().symbol().setWidth(1.6)
tabla.renderer().symbol().setColor(QColor("#e31a1c"))
tabla.renderer().symbol().setWidth(0.6)
ok = True
for capa in (tabla, publicada):
    print(comun.describir(capa))
    ok = ok and capa.isValid()
    proyecto.addMapLayer(capa)
guardado = proyecto.write(PROYECTO)
print("proyecto guardado:", guardado, PROYECTO)
proyecto.clear()
app.exitQgis()
sys.exit(0 if ok and guardado else 1)
```

**`src/ver-como-consulta.py`**, la capa frente a la tabla con la cuenta de consulta, y la captura (sin el código de la captura, que es el de [T-N9.2.4](#t-n9-2-4)):

```python
"""EJ-N9.5 · Con la cuenta de consulta: la capa publicada frente a la tabla, y el mapa de la capa publicada en PNG.
Uso: python3 ver-como-consulta.py <captura.png>"""
import os
import sys

from qgis.core import (QgsCoordinateReferenceSystem, QgsMapRendererSequentialJob, QgsMapSettings, QgsProject)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor

import comun

CAPTURA = sys.argv[1]
app = comun.iniciar()
proyecto = QgsProject.instance()
print("cuenta de la conexión (PGUSER):", os.environ["PGUSER"])
print("proyecto abierto:", proyecto.read("/ej/src/capa-publicada.qgs"))
publicada = proyecto.mapLayersByName("Capa publicada")[0]
tabla = proyecto.mapLayersByName("Tramos (tabla, con bajas)")[0]
for capa in (publicada, tabla):
    print(comun.describir(capa))
    print("  lo que QGIS ofrece con esta cuenta:", comun.que_ofrece(capa))
print("capa publicada:")
for f in sorted(publicada.getFeatures(), key=lambda f: str(f["Codigo"])):
    print(f"  {f['Codigo']} · ruta {f['RutaCodigo']} ({f['Ruta']}, {f['Zona']}) · km {f['ProgresivaOrigenKm']} a "
          f"{f['ProgresivaDestinoKm']} · {f['Superficie']} · incompleto {f['Incompleto']} · "
          f"{f['LargoDelDibujoM']} m de dibujo")
print("tabla (falla provocada: abrir la tabla en lugar de la capa):")
for f in sorted(tabla.getFeatures(), key=lambda f: str(f["Codigo"])):
    print(f"  {f['Codigo']} · dado de baja {f['DadoDeBaja']}")

# La captura del mapa a PNG: la misma de pegar-linea.py (T-N9.2.4, parte 4).
# Entera, en el archivo de la carpeta del ejemplo.
esperado = publicada.featureCount() == tabla.featureCount() - 1 and guardada and len(colores) > 1
print("resultado de consulta:", "como se esperaba" if esperado else "DISTINTO de lo esperado")
proyecto.clear()
app.exitQgis()
sys.exit(0 if esperado else 1)
```

Su salida (`SALIDA.md`, paso 5):

```text
### 5 · QGIS con la cuenta de consulta: arma el proyecto, compara la capa con la tabla y exporta el mapa

######## python3 armar-proyecto.py
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-ubuntu'
Tramos (tabla, con bajas) · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 4 elementos
Capa publicada · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 3 elementos
proyecto guardado: True /ej/src/capa-publicada.qgs
rc: 0

######## python3 ver-como-consulta.py /ej/capturas/capa-publicada.png
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-ubuntu'
cuenta de la conexión (PGUSER): tramos_consulta
proyecto abierto: True
Capa publicada · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 3 elementos
  lo que QGIS ofrece con esta cuenta: Fast Access to Features at ID, Presimplify Geometries, Presimplify Geometries with Validity Check, Transactions, Curved Geometries
Tramos (tabla, con bajas) · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 4 elementos
  lo que QGIS ofrece con esta cuenta: Fast Access to Features at ID, Presimplify Geometries, Presimplify Geometries with Validity Check, Transactions, Curved Geometries
capa publicada:
  NULL · ruta NULL (NULL, NULL) · km 20.0 a 23.0 · no pavimentada · incompleto True · 3533.4 m de dibujo
  RN99990020 · ruta RN9999 (Ruta de ejemplo, Zona Norte) · km 0.0 a 12.5 · pavimentada · incompleto False · 5094.5 m de dibujo
  RN99990030 · ruta RN9999 (Ruta de ejemplo, Zona Norte) · km 12.5 a 20.0 · no pavimentada · incompleto False · 5691.2 m de dibujo
tabla (falla provocada: abrir la tabla en lugar de la capa):
  NULL · dado de baja False
  RN99980010 · dado de baja True
  RN99990020 · dado de baja False
  RN99990030 · dado de baja False
captura: /ej/capturas/capa-publicada.png · guardada True · 900×600 · colores distintos (un píxel de cada 2×2): 43
resultado de consulta: como se esperaba
rc: 0
rc del contenedor de QGIS: 0
```

QGIS ve 3 elementos en la capa publicada y 4 en la tabla, y no ofrece editar ninguna de las dos con esta cuenta. La captura, `capturas/capa-publicada.png`, dibuja sólo la capa publicada con la extensión de la tabla: los tres tramos vigentes, en azul, uno a continuación del otro, y arriba a la izquierda el lugar vacío donde estaría `RN99980010`. No hay fondo de calles: la corrida no pidió ninguna tesela.

En QGIS de escritorio, la misma comparación es agregar la vista `capa_tramos` y la tabla `Tramos` desde la conexión con la cuenta de consulta y contar sus elementos; los nombres de los menús no se capturaron (SIN VERIFICAR).

**Lo que no hace EJ-N9.5.** La **prueba automatizada de acceso de consulta**, que el Plan pide sobre toda la base, es de la guía 2: EJ-N5.13 (AC, guía 2), en [T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->, que lee este `capa-y-reglas.sql` por su ruta. Tampoco pone las descripciones del diccionario en las tablas y los campos, ni corre el cruce con una capa ajena, ni comprueba que la cuenta de consulta no pueda leer las cuentas de la aplicación.

#### 5. Preguntas guía

- ¿Qué claves permiten cruzar la capa publicada con otra capa, y cuál de ellas no sirve para cruzar?
  *Pista:* parte 2, tercera pregunta, y la lista de columnas de la vista en la parte 4.
- ¿Cuándo hay que leer la tabla, con las bajas marcadas, y no la capa publicada?
  *Pista:* parte 2, el «qué no es» de la primera pregunta: lo que el Plan quiere ver en las tablas.
- La aplicación da de baja un tramo y en QGIS sigue apareciendo. ¿Qué capa abrió quien consulta, y cómo lo comprobás?
  *Pista:* parte 4, paso 4: la capa frente a la tabla.
- Un compañero propone copiar los tramos vigentes a una tabla `capa_tramos` cada noche. ¿Qué se pierde?
  *Pista:* parte 2, segunda pregunta.
- ¿Por qué la cuenta de consulta no puede escribir en la capa, aunque tuviera permisos?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta, y el `55000` del paso 4.
- ¿Cuándo no aplica? Cuando no hay bajas ni catálogos que traducir y nadie consulta desde QGIS: entonces la tabla alcanza. En el caso no pasa: el Plan pide bajas lógicas y consulta desde QGIS.
  *Pista:* la cita del Plan en la primera pregunta de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La capa del mapa es la tabla `Tramos` | La capa del mapa es `capa_tramos`, sin bajas |
| `Superficie = 1` | `Superficie = pavimentada` |
| Una tabla `capa_tramos` que se llena con un proceso nocturno | Una vista que lee la tabla en cada consulta |
| `JOIN` con la ruta, que deja afuera el tramo sin ruta | `LEFT JOIN`, que lo trae y lo marca incompleto |
| La capa sin código de ruta ni progresivas | La capa con las claves de cruce del Plan |

**Antipatrones.** Esconder las bajas también en la tabla, para que «no confundan». Editar sobre la capa publicada. Publicar una copia. Usar el `Id` como clave de cruce.

**Puntos clave.**
- Quien consulta abre la capa publicada; quien audita, la tabla.
- La capa publicada es una vista: siempre al día, y no editable tal como está.
- Sin bajas, con nombres legibles, con código de ruta, código de tramo y progresivas.
- El mapa y QGIS leen la misma vista.

#### 7. Anexo

**Los campos de publicación de la ficha de capa** (la ficha entera, en [T-N9.2.1](#t-n9-2-1), parte 7). Desde aquí la capa es la del caso, `"Tramos"`:

| Campo | Pregunta que lo completa | Capa del tramo (EJ-N9.4 y EJ-N9.5) |
| --- | --- | --- |
| Claves de cruce | ¿Con qué datos se une esta capa a otra, y cuáles comparten las capas ajenas? | Código de ruta, código de tramo, progresivas de origen y de destino; con capas ajenas, la ubicación |
| Cuentas que escriben | ¿Qué cuenta escribe qué columnas? | Aplicación: alta y todo menos la línea; técnico (`tramos_qgis`): alta, línea, código y ruta ([T-N9.3.2](#t-n9-3-2)) |
| Cuentas que leen | ¿Quién lee la tabla y quién la capa? | Consulta: la tabla y la capa; técnico y aplicación, también |
| ¿Publicada? | ¿Qué vista la publica, y qué filas y columnas deja afuera? | Sí: `capa_tramos`, sin bajas, con ruta, zona y superficie como texto, la marca de incompleto y el largo del dibujo en metros |
| Reglas que la base frena | Lo completa [T-N9.3.4](#t-n9-3-4) | — |

**Lista de verificación.**
- [ ] La capa publicada es una vista, y no tiene ninguna fila dada de baja.
- [ ] Tiene todos los vigentes, también los incompletos.
- [ ] Trae los catálogos como texto y las claves de cruce del Plan.
- [ ] La cuenta de consulta la lee y no puede escribirla.
- [ ] QGIS la abre con su clave declarada, y el mapa del panel lee la misma vista ([U-N9.4](#u-n9-4)).
- [ ] La prueba automatizada de acceso de consulta la cubre ([T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->).

**El lanzador de EJ-N9.5.** `correr.sh`, en la carpeta del ejemplo y casi igual al de EJ-N9.4 (no se copia aquí), arma la base de EJ-N9.4 por su ruta, más el paso 70; prepara los datos con la cuenta de cada vía (paso 2), prueba la regla (paso 3, en [T-N9.3.4](#t-n9-3-4)) y la capa (paso 4), y corre QGIS con las dos cuentas. Aquí `como` elige la clave según la cuenta, y `admin` corre una orden con la cuenta de administración:

```bash
como() {  # $1 = cuenta, $2 = orden SQL
  local clave; case "$1" in tramos_app) clave=$TRAMOS_APP_CLAVE;; tramos_tecnico) clave=$TRAMOS_TECNICO_CLAVE;;
    tramos_consulta) clave=$TRAMOS_CONSULTA_CLAVE;; esac
  echo "--- $1: $2"
  printf '%s\n' "$2;" '\echo SQLSTATE: :SQLSTATE' |
    docker exec -i -e PGPASSWORD="$clave" "$BASE" sh -c "psql -h 127.0.0.1 -U $1 -d tramos -q 2>&1"
}
admin() { docker exec "$BASE" psql -U postgres -d tramos "$@"; }

qgis() {  # $1 = cuenta, $2 = clave, $3 = paso
  PGPASSWORD=$2 lanzar --name "guias-ej-n9-5-qgis-$3" --network container:"$BASE" -v "$DIR":/ej -v "$N94":/ej94:ro \
    --ulimit core=0 --user "$(id -u):$(id -g)" -e HOME=/tmp -e QT_QPA_PLATFORM=offscreen -e PYTHONDONTWRITEBYTECODE=1 \
    -e PGHOST=127.0.0.1 -e PGPORT=5432 -e PGDATABASE=tramos -e PGUSER="$1" -e PGPASSWORD \
    "$QGIS_IMG" bash /ej/paso-qgis.sh "$3"
}
```

**`paso-qgis.sh`**, en la misma carpeta, corre dentro de cada contenedor de QGIS, como el de EJ-N9.4; sus guiones importan `comun.py` de EJ-N9.4, montado en `/ej94`.

**Fuentes.** PostgreSQL 18, *CREATE VIEW*, sección *Updatable Views*, [postgresql.org/docs/18/sql-createview.html](https://www.postgresql.org/docs/18/sql-createview.html), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada/` (`correr.sh`, `paso-qgis.sh`, `src/capa-y-reglas.sql`, `src/armar-proyecto.py`, `src/ver-como-consulta.py`, `tests/capa-frente-a-tabla.sql`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, Anexo B y Anexo C («Acceso desde QGIS a toda la información»).

<a id="t-n9-3-4"></a>
### T-N9.3.4 Reglas espaciales en la base

Marca PPS: complementario · Escenarios: E3 · Ejemplos: EJ-N9.5 (ver [T-N9.3.3](#t-n9-3-3)); EJ-N5.13 (AC, guía 2: ver [T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A poner en la base las reglas del dato que QGIS no valida: que una línea no salga de la provincia, venga de la cuenta que venga, y que un tramo sin código o sin ruta quede marcado como incompleto sin que nadie lo marque a mano. Y a saber qué no frena la base: dos técnicos que guardan el mismo tramo.

**Qué se necesita.** EJ-N9.5 ([T-N9.3.3](#t-n9-3-3)); qué regla vive en la base, de la guía 1 ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->); el disparador de [T-N9.3.2](#t-n9-3-2).

La guía 1 dejó dicho que una regla del dominio no protege lo que entra por otra puerta, y que llevar las reglas a la base lo decide el capítulo que integra QGIS ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->). Éste es ese capítulo. El Plan de Trabajo de la PPS pide una regla espacial concreta: «La base rechaza una geometría fuera de la provincia» (Anexo C).<!-- etapa 6: FPT:L1618 --> Esta sección la escribe como un disparador con una función de PostGIS, la prueba con las tres cuentas y con la de administración, la apaga a propósito para ver qué pasa sin ella, y mira en QGIS qué ve el técnico cuando la base le rechaza un guardado. Cierra con lo que no es una regla: la edición simultánea.

#### 2. Definición

**¿Quién frena una geometría dibujada fuera de la provincia si QGIS escribe directo?**

**Respuesta: la base, con un disparador que revisa la línea antes de guardarla y la rechaza si sale del límite, venga de QGIS, de la aplicación o de la cuenta de administración.**

Resuelve que la regla valga para todas las vías, porque la base es «el único punto que comparten las dos vías» (Anexo C).<!-- etapa 6: FPT:L1600-L1601 --> En EJ-N9.5, una línea fuera del límite se rechaza con `23514` y el mismo mensaje para el técnico (al modificar y al dar de alta), para la aplicación y para la cuenta de administración; y en QGIS, el técnico ve al guardar el mensaje de la base (parte 4, pasos 3 y 6). `23514` es el SQLSTATE de una violación de restricción (`check_violation`), el que la función pide al rechazar. **Qué no es:** la validación del panel. El panel puede avisar antes, pero QGIS no pasa por él, así que una regla que vive sólo en el panel no frena al técnico ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->). Tampoco es una restricción `CHECK` de la columna: la regla consulta otra tabla, la del límite, y por eso va en una función que corre el disparador.

**¿Cómo sabe la base si una línea queda entera dentro de un polígono?**

**Respuesta: con una función espacial de PostGIS, `ST_CoveredBy(A, B)`, que es verdadera si ningún punto de A queda afuera de B.**

Resuelve la pregunta geométrica sin escribirla a mano. La referencia oficial de PostGIS la define así: «Tests if every point of A lies in B»; «Equivalently, tests that no point of A lies outside (in the exterior of) B» (manual de PostGIS 3.7, *ST_CoveredBy*; «Availability: 1.2.2»). Es el manual de la rama 3.7, la de la corrida (PostGIS 3.7.0); su índice se titula «PostGIS 3.7.1dev Manual». **Qué no es:** `ST_Within`. La misma página recomienda `ST_CoveredBy` en su lugar, por tener una definición más simple, sin la particularidad de que «boundaries are not within their geometry». De la definición se sigue que una línea que termina justo sobre el límite queda adentro, porque el borde no es el exterior; ese caso no se corrió. Tampoco alcanza con que la línea toque el polígono: la línea de EJ-N9.5 que sale de la provincia empieza adentro y termina afuera, y se rechaza.

**¿Qué otras reglas del tramo tienen que vivir en la base, si QGIS escribe directo?**

**Respuesta: las que el Plan pide para los Bloques, empezando por la del tramo incompleto, que la base calcula sin que nadie la marque, y las del código y su ruta, que este complemento decide llevar a la base; las demás quedan escritas y sin construir.**

Resuelve qué se lleva a la base y qué no. Para el tramo incompleto, el Plan dice: «Si la ruta o el código quedan vacíos, el tramo queda incompleto de forma automática —y ninguna cuenta cambia ese estado a mano—» (Anexo C).<!-- etapa 6: FPT:L1666-L1667 --> En EJ-N9.5 la marca es una columna calculada de la vista, `"Incompleto"`, y no un dato guardado: ninguna cuenta la puede escribir, porque no existe en la tabla (parte 4, [T-N9.3.3](#t-n9-3-3)). El código repetido ya lo rechaza la base del caso, que lo declara único (caso de estudio, [§8](#cde-abierto)). El caso dejó afuera de la base, en su versión 1, el formato del código y que la ruta sean los 6 primeros caracteres del código, y le pasó la decisión al capítulo que integra QGIS: sin esas reglas, una fila cargada desde QGIS con el código `RN99990050` y la ruta `RH0001` entra (caso de estudio, [§8](#cde-abierto)). **Criterio de este complemento:** las dos van a la base, porque el código y la ruta son justo los datos que el técnico escribe desde QGIS, y en la base valen para las dos vías. El tramo incompleto no tiene código o no tiene ruta, así que la regla tiene que aceptar el vacío, y una restricción `CHECK` lo hace sola: la documentación de PostgreSQL dice que «a check constraint is satisfied if the check expression evaluates to true or the null value» (PostgreSQL 18, *Constraints*). La forma que propone este complemento, con el formato del diccionario (prefijo `RN`, `RH` o `RI`, y ocho dígitos):

```sql
-- Criterio de esta guía: el formato del código y la ruta igual a su prefijo (Caso-De-Estudio.md §4.2, §4.3 y §8).
-- Un código o una ruta vacíos dan NULL, y el CHECK lo acepta: el tramo incompleto sigue entrando.
ALTER TABLE "Tramos" ADD CONSTRAINT "CK_Tramos_CodigoFormato"
    CHECK ("Codigo" ~ '^R[NHI][0-9]{8}$');
ALTER TABLE "Tramos" ADD CONSTRAINT "CK_Tramos_RutaDelCodigo"
    CHECK (left("Codigo", 6) = "RutaCodigo");
```

No está en `capa-y-reglas.sql`: se probó aparte, con `tests/reglas-del-codigo.sql` de EJ-N9.5, después de los pasos 1 y 2 de `correr.sh` y dentro de una transacción que se deshace (`SALIDA.md`, paso 3b). Los dos `CHECK` entran sobre los datos de ejemplo; el ejemplo del caso, `RN99990050` con la ruta `RH0001`, se rechaza con `23514`, y un código de siete dígitos, también; el tramo sin código ni ruta entra, y el alta de la aplicación con código y ruta que cumplen, también:

```text
--- tramos_tecnico: el ejemplo del caso, código RN99990050 con la ruta RH0001
psql:/ej95/tests/reglas-del-codigo.sql:19: ERROR:  new row for relation "Tramos" violates check constraint "CK_Tramos_RutaDelCodigo"
SQLSTATE: 23514
--- tramos_tecnico: un código con otro formato (RN9999005, siete dígitos)
psql:/ej95/tests/reglas-del-codigo.sql:22: ERROR:  new row for relation "Tramos" violates check constraint "CK_Tramos_CodigoFormato"
SQLSTATE: 23514
--- tramos_tecnico: un tramo sin código ni ruta (queda incompleto)
INSERT 0 1
SQLSTATE: 00000
--- tramos_app: el alta de la aplicación, con código y ruta que cumplen
INSERT 0 1
SQLSTATE: 00000
```

Las progresivas y la regla de que un tramo no se cruce a sí mismo, que el Plan pide «si el organismo confirma» (Anexo C),<!-- etapa 6: FPT:L1618-L1619 --> quedan sin construir: van a la ficha de capa como reglas pendientes (parte 7). **Qué no es:** pasar todas las reglas del diccionario a la base sin mirar quién escribe. Una regla que sólo vale para la aplicación puede quedarse en la aplicación mientras ninguna otra vía escriba ese dato; el formato del código ya no es de ésas, porque con QGIS el código y la ruta tienen dos vías.

**¿Qué pasa si dos técnicos guardan el mismo tramo?**

**Respuesta: se guardan los dos, sin aviso, y queda el último; la base no lo frena, porque no es una regla del dato.**

Resuelve qué riesgo aceptó el organismo. El Plan lo dice: «QGIS, en cambio, no controla la edición simultánea: si dos técnicos, o un técnico y un usuario del panel, cambian el mismo dato, prevalece el último que guarda desde QGIS» (Anexo C);<!-- etapa 6: FPT:L1656-L1658 --> el organismo «aceptó ese riesgo para la ruta y el código», y «La fecha y el autor de la última modificación, visibles en QGIS y en el panel, permiten advertir un cambio pisado», con zonas o rutas asignadas por técnico (Anexo C).<!-- etapa 6: FPT:L1658-L1660 --> En EJ-N9.5, dos técnicos, el técnico A y el técnico B (así los nombra la corrida), cambian la línea de `RN99990020`, guardan primero A y después B, los dos sin error, y queda la de B (parte 4, paso 6). **Qué no es:** una falla de la regla de la provincia. Las dos líneas estaban adentro y las dos eran válidas: no hay regla que elegir entre ellas.

Términos de apoyo: **función espacial**, **`ST_CoveredBy`**, **`SECURITY DEFINER`** (una función que corre con los permisos de su dueña y no con los de quien la llama), **edición simultánea**.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | El alta de la aplicación con una línea fuera de la provincia también se rechaza | C3: la regla entra con el Bloque 1; en el compromiso no hay geometría |
| E2 | No aplica en este ejemplo: el bacheo no tiene geometría en esta base | — |
| E3 | Es el escenario del tema: el técnico dibuja, la base frena lo que sale del límite y el técnico ve el mensaje en QGIS | C5: el tramo dado de alta sin código ni ruta queda incompleto, calculado |
| E4 | La regla y el límite se crean con la base, desde cero, con `capa-y-reglas.sql`; restaurar un respaldo los tiene que traer | — |
| E5, E6 | No aplica: [U-N9.5](#u-n9-5) | — |
| E7 | Cada regla de la base es un criterio que la guía 2 escribe como prueba antes de construir ([T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->) | C1: con SDD, las reglas van a la especificación como restricciones verificables |

#### 4. Ejemplos concretos

**EJ-N9.5** (ver [T-N9.3.3](#t-n9-3-3): qué demuestra, la orden y las versiones). Esta sección usa los pasos 3, 6 y 7 de su `SALIDA.md`.

**`src/capa-y-reglas.sql`, partes 2 y 3**: el límite de la provincia y la regla. Con la cabecera y las partes 1 y 4 de [T-N9.3.3](#t-n9-3-3) son el archivo entero:

```sql
-- 2 · El límite de la provincia: una capa de un solo polígono. ILUSTRATIVO: un rectángulo, no el límite real.
CREATE TABLE IF NOT EXISTS limite_provincia (
    id      integer PRIMARY KEY,
    nombre  text NOT NULL,
    limite  geometry(Polygon, 4326) NOT NULL
);
INSERT INTO limite_provincia (id, nombre, limite)
VALUES (1, 'Provincia de ejemplo', ST_MakeEnvelope(-58.6, -34.8, -58.2, -34.4, 4326))
ON CONFLICT (id) DO NOTHING;
GRANT SELECT ON limite_provincia TO tramos_consulta, tramos_qgis, tramos_aplicacion;

-- 3 · La regla: una línea que no queda entera dentro de la provincia no se guarda, venga de QGIS, de la aplicación o
-- de quien sea. ST_CoveredBy(A, B) es verdadero si ningún punto de A queda afuera de B (referencia de PostGIS).
-- SECURITY DEFINER: la función corre con los permisos de la dueña, así que quien edita no necesita leer el límite.
CREATE OR REPLACE FUNCTION tramos_dentro_de_la_provincia() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $$
BEGIN
    IF NEW."Geometria" IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM limite_provincia p WHERE ST_CoveredBy(NEW."Geometria", p.limite)) THEN
        RAISE EXCEPTION 'el tramo % queda fuera de la provincia', coalesce(NEW."Codigo", '(sin código)')
            USING ERRCODE = 'check_violation',
                  HINT = 'La línea tiene que quedar entera dentro del límite de la provincia.';
    END IF;
    RETURN NEW;
END $$;
DROP TRIGGER IF EXISTS "TR_Tramos_Provincia" ON "Tramos";
CREATE TRIGGER "TR_Tramos_Provincia" BEFORE INSERT OR UPDATE OF "Geometria" ON "Tramos"
    FOR EACH ROW EXECUTE FUNCTION tramos_dentro_de_la_provincia();
```

El límite es una tabla con un solo polígono, un rectángulo que arma `ST_MakeEnvelope` con el oeste, el sur, el este, el norte y el SRC: de -58,6 a -58,2 de longitud y de -34,8 a -34,4 de latitud. Es ILUSTRATIVO: no es el límite real de ninguna provincia. El disparador corre `BEFORE INSERT OR UPDATE OF "Geometria"`: en cada alta y en cada cambio de la línea, no cuando cambia otra columna. La función es `SECURITY DEFINER`, así que lee el límite con los permisos de la dueña; el autor no se ve afectado, porque el disparador de [T-N9.3.2](#t-n9-3-2) usa `session_user`, que esa marca no cambia.

**La regla con cada cuenta** (`SALIDA.md`, paso 3). Cada orden va con la cuenta de la línea `---`; la cuenta de administración apaga la regla dentro de una transacción que se deshace:

```text
### 3 · la regla de la provincia: una línea que sale del límite no entra, venga de donde venga
--- tramos_tecnico: UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.35 -34.62, -58.5 -34.64, -58.65 -34.66)', 4326) WHERE "Codigo" = 'RN99990030'
ERROR:  el tramo RN99990030 queda fuera de la provincia
HINT:  La línea tiene que quedar entera dentro del límite de la provincia.
CONTEXT:  PL/pgSQL function tramos_dentro_de_la_provincia() line 5 at RAISE
SQLSTATE: 23514
--- tramos_tecnico: INSERT INTO "Tramos" ("Id", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "Geometria") VALUES ('3f1c2a10-0000-4000-8000-000000000060', 2, 0, 3, ST_GeomFromText('LINESTRING(-59.0 -34.6, -58.9 -34.6)', 4326))
ERROR:  el tramo (sin código) queda fuera de la provincia
HINT:  La línea tiene que quedar entera dentro del límite de la provincia.
CONTEXT:  PL/pgSQL function tramos_dentro_de_la_provincia() line 5 at RAISE
SQLSTATE: 23514
--- tramos_app: INSERT INTO "Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo", "AutorDelAlta", "AutorDeLaModificacion", "Geometria") VALUES ('3f1c2a10-0000-4000-8000-000000000070', 'RH00010010', 1, 0, 5, 'RH0001', 'ana.carga', 'ana.carga', ST_GeomFromText('LINESTRING(-58.35 -34.62, -58.5 -34.64, -58.65 -34.66)', 4326))
ERROR:  el tramo RH00010010 queda fuera de la provincia
HINT:  La línea tiene que quedar entera dentro del límite de la provincia.
CONTEXT:  PL/pgSQL function tramos_dentro_de_la_provincia() line 5 at RAISE
SQLSTATE: 23514
--- la cuenta de administración tampoco la saltea, salvo que apague la regla (falla provocada, con ROLLBACK):
ERROR:  el tramo RN99990030 queda fuera de la provincia
HINT:  La línea tiene que quedar entera dentro del límite de la provincia.
CONTEXT:  PL/pgSQL function tramos_dentro_de_la_provincia() line 5 at RAISE
Null display is "(sin dato)".
BEGIN
ALTER TABLE
UPDATE 1
   Codigo   |                      geometria                       | dentro_de_la_provincia 
------------+------------------------------------------------------+------------------------
 RN99990030 | LINESTRING(-58.35 -34.62,-58.5 -34.64,-58.65 -34.66) | f
(1 row)

ROLLBACK
   Codigo   |            geometria_despues_del_rollback             
------------+-------------------------------------------------------
 RN99990030 | LINESTRING(-58.35 -34.62,-58.32 -34.635,-58.3 -34.65)
(1 row)
```

La regla no mira quién escribe: rechaza al técnico al modificar y al dar de alta, a la aplicación y a la cuenta de administración, con el mismo código. El tramo sin código sale en el mensaje como «(sin código)». Con la regla apagada, la línea entra, y la consulta dice `dentro_de_la_provincia = f`; el `ROLLBACK` deja la línea como estaba. Apagar un disparador es una orden de estructura (`ALTER TABLE`), y en la corrida la dio la cuenta de administración. Las cuentas de las vías no pueden darla: con `tramos_app`, `tramos_tecnico` y `tramos_consulta`, `ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Provincia"` sale con `must be owner of table Tramos` y `42501`, y la regla sigue habilitada (EJ-N9.5, `tests/sin-estructura.sql`, paso 3d de su `SALIDA.md`).

**`tests/sin-la-regla.sql`**, la falla provocada con la regla apagada (entero):

```sql
-- EJ-N9.5 · Falla provocada: la misma línea fuera de la provincia, con la regla apagada. Todo dentro de una
-- transacción que se deshace (ROLLBACK): la base queda como estaba. Se corre con la cuenta de administración.
\pset null '(sin dato)'
BEGIN;
ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Provincia";
UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.35 -34.62, -58.5 -34.64, -58.65 -34.66)', 4326)
WHERE "Codigo" = 'RN99990030';
SELECT "Codigo", ST_AsText("Geometria", 5) AS geometria,
       ST_CoveredBy("Geometria", (SELECT limite FROM limite_provincia WHERE id = 1)) AS dentro_de_la_provincia
FROM "Tramos" WHERE "Codigo" = 'RN99990030';
ROLLBACK;
SELECT "Codigo", ST_AsText("Geometria", 5) AS geometria_despues_del_rollback FROM "Tramos" WHERE "Codigo" = 'RN99990030';
```

**`src/editar-como-tecnico.py`** de EJ-N9.5, el guardado rechazado y la edición simultánea (entero):

```python
"""EJ-N9.5 · Con la cuenta del técnico: la base frena una línea fuera de la provincia, y dos ediciones del mismo
tramo a la vez (prevalece la última que guarda)."""
import os
import sys

from qgis.core import QgsGeometry, QgsProject

import comun

app = comun.iniciar()
proyecto = QgsProject.instance()
print("cuenta de la conexión (PGUSER):", os.environ["PGUSER"])
print("proyecto abierto:", proyecto.read("/ej/src/capa-publicada.qgs"))
tabla = proyecto.mapLayersByName("Tramos (tabla, con bajas)")[0]
print(comun.describir(tabla))
fid = lambda capa, codigo: comun.tramo(capa, codigo).id()

# La línea sale del límite de la provincia (ILUSTRATIVO: oeste en -58,6): el último punto queda en -58,65.
AFUERA = QgsGeometry.fromWkt("LINESTRING(-58.35 -34.62, -58.5 -34.64, -58.65 -34.66)")
print()
afuera = comun.intentar(tabla, "1 · falla provocada: llevar la línea de RN99990030 fuera de la provincia",
                        lambda: tabla.changeGeometry(fid(tabla, "RN99990030"), AFUERA))

# Dos técnicos con la misma capa abierta: dos capas de QGIS sobre la misma tabla, cada una con su edición.
print()
print("2 · edición simultánea de RN99990020: A y B abren la capa, cambian la línea y guardan, primero A y después B")
a = comun.capa_postgis("Tramos", "Tramos (A)")
b = comun.capa_postgis("Tramos", "Tramos (B)")
LINEA_A = QgsGeometry.fromWkt("LINESTRING(-58.4 -34.6, -58.37 -34.605, -58.35 -34.62)")
LINEA_B = QgsGeometry.fromWkt("LINESTRING(-58.4 -34.6, -58.38 -34.62, -58.35 -34.62)")
a.startEditing(); b.startEditing()
print("   A cambia:", a.changeGeometry(fid(a, "RN99990020"), LINEA_A), "· B cambia:",
      b.changeGeometry(fid(b, "RN99990020"), LINEA_B))
guarda_a = a.commitChanges(); print("   A guarda:", guarda_a, list(a.commitErrors()) if not guarda_a else "")
guarda_b = b.commitChanges(); print("   B guarda:", guarda_b, list(b.commitErrors()) if not guarda_b else "")
tabla.reload()
final = comun.tramo(tabla, "RN99990020").geometry()
print("   la línea que quedó:", final.asWkt(5), "· es la de B:", final.equals(LINEA_B))
print()
print("después:")
comun.listar(tabla)
esperado = (not afuera) and guarda_a and guarda_b and final.equals(LINEA_B)
print("resultado del técnico:", "como se esperaba" if esperado else "DISTINTO de lo esperado")
proyecto.clear()
app.exitQgis()
sys.exit(0 if esperado else 1)
```

Su salida (`SALIDA.md`, paso 6):

```text
### 6 · QGIS con la cuenta del técnico: la regla frena el guardado; dos ediciones a la vez

######## python3 editar-como-tecnico.py
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-ubuntu'
cuenta de la conexión (PGUSER): tramos_tecnico
proyecto abierto: True
Tramos (tabla, con bajas) · proveedor postgres · válida True · SRC EPSG:4326 · tipo LineString · 4 elementos

1 · falla provocada: llevar la línea de RN99990030 fuera de la provincia
    QGIS acepta el cambio en la capa: True · commitChanges: False
     ERROR: 1 geometries not changed.
     
  Provider errors:
         PostGIS error while changing geometry values: ERROR:  el tramo RN99990030 queda fuera de la provincia
    HINT:  La línea tiene que quedar entera dentro del límite de la provincia.
    CONTEXT:  PL/pgSQL function tramos_dentro_de_la_provincia() line 5 at RAISE
    

2 · edición simultánea de RN99990020: A y B abren la capa, cambian la línea y guardan, primero A y después B
   A cambia: True · B cambia: True
   A guarda: True 
   B guarda: True 
   la línea que quedó: LineString (-58.4 -34.6, -58.38 -34.62, -58.35 -34.62) · es la de B: True

después:
  NULL · LineString (-58.3 -34.65, -58.27 -34.67) · alta tramos_tecnico · modificación tramos_tecnico 2026-12-09 16:03:45 UTC
  RN99980010 · LineString (-58.45 -34.5, -58.42 -34.55) · alta ana.carga · modificación beto.carga 2026-12-09 16:03:45 UTC
  RN99990020 · LineString (-58.4 -34.6, -58.38 -34.62, -58.35 -34.62) · alta ana.carga · modificación tramos_tecnico 2026-12-09 16:03:54 UTC
  RN99990030 · LineString (-58.35 -34.62, -58.32 -34.635, -58.3 -34.65) · alta beto.carga · modificación tramos_tecnico 2026-12-09 16:03:45 UTC
resultado del técnico: como se esperaba
rc: 0
rc del contenedor de QGIS: 0
```

En el intento 1, QGIS acepta el cambio en la capa y el guardado falla: el error que muestra es el de la base, con su mensaje y su pista. QGIS no validó nada. En el 2, las dos ediciones se guardan y la línea que queda es la de B; la fecha de modificación de `RN99990020` (16:03:54 UTC) es la del último guardado, y el autor no distingue a A de B porque en el ejemplo los dos usan la misma cuenta. Con dos técnicos reales, cada uno con su cuenta, el autor diría quién guardó último.

**`tests/comprobar.sql`** de EJ-N9.5, las comprobaciones finales (entero):

```sql
-- EJ-N9.5 · Las comprobaciones finales (ON_ERROR_STOP). Se corre con la cuenta de administración.
\set ON_ERROR_STOP 1
\pset null '(sin dato)'
SELECT coalesce("Codigo", '(sin código)') AS codigo, "DadoDeBaja" AS baja, "AutorDelAlta" AS alta_por,
       "AutorDeLaModificacion" AS modificado_por,
       to_char("FechaDeModificacion" AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') || ' UTC' AS modificado_el,
       ST_AsText("Geometria", 5) AS geometria,
       ST_CoveredBy("Geometria", (SELECT limite FROM limite_provincia WHERE id = 1)) AS dentro
FROM "Tramos" ORDER BY "Codigo" NULLS LAST;
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM capa_tramos c JOIN "Tramos" t USING ("Id") WHERE t."DadoDeBaja") THEN
        RAISE EXCEPTION 'la capa publicada muestra una baja'; END IF;
    IF (SELECT count(*) FROM capa_tramos) <> (SELECT count(*) FROM "Tramos" WHERE NOT "DadoDeBaja") THEN
        RAISE EXCEPTION 'la capa no tiene todos los tramos vigentes'; END IF;
    IF EXISTS (SELECT 1 FROM "Tramos" WHERE "Geometria" IS NOT NULL
               AND NOT ST_CoveredBy("Geometria", (SELECT limite FROM limite_provincia WHERE id = 1))) THEN
        RAISE EXCEPTION 'hay una línea fuera de la provincia'; END IF;
    IF NOT EXISTS (SELECT 1 FROM capa_tramos WHERE "Incompleto") THEN
        RAISE EXCEPTION 'el tramo sin código ni ruta no sale como incompleto'; END IF;
    RAISE NOTICE 'comprobaciones de EJ-N9.5: todas en verde';
END $$;
```

Su salida (`SALIDA.md`, paso 7):

```text
### 7 · las comprobaciones
Null display is "(sin dato)".
    codigo    | baja |    alta_por    | modificado_por |      modificado_el      |                       geometria                       | dentro 
--------------+------+----------------+----------------+-------------------------+-------------------------------------------------------+--------
 RN99980010   | t    | ana.carga      | beto.carga     | 2026-12-09 16:03:45 UTC | LINESTRING(-58.45 -34.5,-58.42 -34.55)                | t
 RN99990020   | f    | ana.carga      | tramos_tecnico | 2026-12-09 16:03:54 UTC | LINESTRING(-58.4 -34.6,-58.38 -34.62,-58.35 -34.62)   | t
 RN99990030   | f    | beto.carga     | tramos_tecnico | 2026-12-09 16:03:45 UTC | LINESTRING(-58.35 -34.62,-58.32 -34.635,-58.3 -34.65) | t
 (sin código) | f    | tramos_tecnico | tramos_tecnico | 2026-12-09 16:03:45 UTC | LINESTRING(-58.3 -34.65,-58.27 -34.67)                | t
(4 rows)

psql:/ej95/tests/comprobar.sql:22: NOTICE:  comprobaciones de EJ-N9.5: todas en verde
DO
```

**EJ-N5.13 (AC, guía 2: ver [T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->).** La prueba automatizada de estas reglas, con la cuenta de cada vía, no se repite aquí: la escribe la guía 2, que lee este `capa-y-reglas.sql` por su ruta. Dónde: `Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/` del repositorio de guías.

#### 5. Preguntas guía

- ¿Qué regla no alcanza con validar en el panel, y por qué?
  *Pista:* parte 2, el «qué no es» de la primera pregunta, y el paso 3: quién escribe en cada línea `---`.
- ¿Qué riesgo aceptó el organismo con la edición simultánea, y con qué lo mitiga?
  *Pista:* parte 2, cuarta pregunta, y el paso 6, intento 2.
- Una línea termina justo sobre el límite de la provincia. ¿Entra? ¿Y si usaras `ST_Within`?
  *Pista:* parte 2, segunda pregunta: la definición y el «qué no es».
- El técnico da de alta un tramo sin código. ¿Dónde queda la marca de incompleto, y por qué nadie puede sacarla a mano?
  *Pista:* parte 2, tercera pregunta, y la columna `"Incompleto"` de la vista en [T-N9.3.3](#t-n9-3-3), parte 4.
- ¿Cómo comprobás que la regla existe y funciona, sin confiar en que «nadie dibujó afuera»?
  *Pista:* el paso 3: la falla provocada con la regla apagada, y `tests/comprobar.sql`.
- ¿Cuándo no aplica? Cuando la regla depende de un dato que la base no tiene: el límite real lo da el organismo; mientras falte, el rectángulo es ILUSTRATIVO y la regla, sólo un patrón.
  *Pista:* parte 4, el párrafo después de las partes 2 y 3 de `capa-y-reglas.sql`.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El panel no deja guardar una línea afuera» | «La base rechaza la línea afuera con `23514`, venga de QGIS, del panel o de la administración» |
| `ST_Within(NEW."Geometria", p.limite)` | `ST_CoveredBy(NEW."Geometria", p.limite)`, que acepta la línea sobre el borde |
| Una columna `Incompleto` que el técnico o el panel marcan | La marca calculada en la vista, a partir del código y la ruta |
| «La regla está probada porque nunca falló» | La falla provocada con la regla apagada, y la regla rechazando a cada cuenta |
| «QGIS avisa si otro guardó antes» | «QGIS no avisa: queda el último; fecha y autor muestran quién» |

**Antipatrones.** Validar sólo en la aplicación lo que QGIS también escribe. Dejar que una cuenta de vía apague la regla. Guardar el estado de incompleto como un dato que alguien escribe. Prometer que la base resuelve la edición simultánea.

**Puntos clave.**
- La regla espacial vive en la base, en un disparador, y no mira quién escribe.
- `ST_CoveredBy`: ningún punto de la línea afuera del límite.
- El incompleto se calcula; nadie lo marca.
- La edición simultánea no es una regla: es un riesgo aceptado, que se organiza.

#### 7. Anexo

**El campo de reglas de la ficha de capa** (la ficha entera, en [T-N9.2.1](#t-n9-2-1), parte 7):

| Regla | Pregunta que la completa | Capa del tramo (EJ-N9.5) |
| --- | --- | --- |
| Dentro de la provincia | ¿Con qué límite, de qué tabla, y con qué función? | Disparador `"TR_Tramos_Provincia"`, `ST_CoveredBy` contra `limite_provincia`; `23514`. El límite es ILUSTRATIVO: dato a completar |
| Tramo incompleto | ¿Se guarda o se calcula, y quién podría cambiarlo? | Calculado en `capa_tramos`: sin código o sin ruta |
| Código que no se repite | ¿En todo el sistema o dentro de la ruta? | Único en la base del caso (caso de estudio, [§8](#cde-abierto)) |
| Formato del código y ruta igual al prefijo | ¿Vive en la base o sólo en la aplicación? | En la base, por criterio de este complemento: dos `CHECK` (parte 2, tercera pregunta), probados aparte en EJ-N9.5 (`SALIDA.md`, paso 3b): `23514` para el ejemplo del caso |
| Progresivas | ¿Vive en la base o sólo en la aplicación? | Sin construir: pendiente para los Bloques |
| No se cruza a sí mismo | ¿Lo confirmó el organismo? | Sin confirmar ni construir |
| Edición simultánea | ¿Qué se acepta y cómo se organiza? | No la frena la base: prevalece el último; zonas o rutas por técnico |

**La regla, comentada.** Las preguntas que completan cada pieza de un disparador de regla espacial:

```sql
-- ¿Qué tabla guarda el límite, con qué tipo y qué SRC? ¿Es el de la ficha de capa?
-- ¿Qué filas revisa: todas, o sólo las que tienen línea (NEW."Geometria" IS NOT NULL)?
-- ¿Qué función responde la pregunta geométrica, según su referencia oficial?
-- ¿Qué SQLSTATE y qué mensaje ve el técnico en QGIS al guardar?
-- ¿Cuándo corre (BEFORE INSERT OR UPDATE OF "Geometria"), y por qué no en cada cambio de otra columna?
-- ¿Con qué permisos lee el límite (SECURITY DEFINER), y quién puede apagarla?
```

**Lista de verificación.**
- [ ] La regla rechaza a cada cuenta, con la falla corrida para cada una.
- [ ] Con la regla apagada, la misma línea entra (la falla provocada está corrida y deshecha).
- [ ] La función espacial está citada de su referencia oficial, con la fecha de consulta.
- [ ] El tramo incompleto se calcula, y la capa publicada lo muestra.
- [ ] Las reglas sin construir están en la ficha, con su motivo.
- [ ] La edición simultánea está declarada como riesgo, con su organización.

**Fuentes.** Manual de PostGIS 3.7, *ST_CoveredBy*, [postgis.net/docs/manual-3.7/ST_CoveredBy.html](https://postgis.net/docs/manual-3.7/ST_CoveredBy.html), consultada el 2026-12-09. PostgreSQL 18, *Constraints*, [postgresql.org/docs/18/ddl-constraints.html](https://www.postgresql.org/docs/18/ddl-constraints.html), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada/` (`src/capa-y-reglas.sql`, `src/editar-como-tecnico.py`, `tests/sin-la-regla.sql`, `tests/comprobar.sql`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, Anexo C («Cómo se integra QGIS», «Modelo de datos», «Edición simultánea», «Alta de tramos desde QGIS»).
