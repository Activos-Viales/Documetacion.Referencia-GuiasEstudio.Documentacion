# Despacho de la fase 1202 (anexo de la carta 019)

- Pieza: 01-Arquitectura-NET-Clean. TR = BR/Guias/01-Arquitectura-NET-Clean/Trazado.md (TR-G1): §3 da la carpeta de cada ejemplo y su fila; §8 da la cadena de la ola 1.
- Notas en BR/Guias/01-Arquitectura-NET-Clean/Notas/Cadena.<n>.md y Cadena.revision.md.
- Carpeta de ejemplos: RG/Ejemplos/01-Clean/<carpeta de TR §3> (por ejemplo, 01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/).
- Imágenes permitidas: mcr.microsoft.com/dotnet/sdk:10.0.403 y postgis/postgis:18-3.7 (volúmenes con prefijo guias-, borrados al terminar). Los paquetes salen de RG/Directory.Packages.props (EF Core 10.0.12 con Npgsql 10.0.3, según la sonda del piloto: BR/Piloto/Sondas-Versiones.md). El restore de NuGet necesita red: el contenedor la usa sólo para eso.
- Eslabones, en este orden (TR §8): 1) EJ-N1.11, EJ-N1.12 y EJ-N1.13; 2) EJ-N2.7, primera parte (modelo y configuración desde el diccionario, sin base); 3) EJ-N2.14 y EJ-N2.15; 4) el proveedor de PostgreSQL del capítulo 17 y EJ-N2.7, segunda parte (primera migración, instantánea y actualización local sobre base vacía en PostGIS, y la salida de la lectura sin seguimiento); 5) EJ-N3.3 (con controladores) y EJ-N3.16.
- Esta fase no escribe texto de las guías: sólo el código, sus SALIDA.md y las notas. Las mesas de escritura de la 1144, la 1145 y la 1146 citan estos ejemplos por ruta.
- Decisiones de la presidencia: las de la carta §4.
