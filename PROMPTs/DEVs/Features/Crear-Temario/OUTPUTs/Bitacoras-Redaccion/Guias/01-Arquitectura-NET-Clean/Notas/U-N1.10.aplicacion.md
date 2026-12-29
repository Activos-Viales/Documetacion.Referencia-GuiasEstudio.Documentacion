# U-N1.10 · Aplicación (fase 1144, caps. 4 y 7)

2026-12-09 · aplicador (carta 019 §2.5; despacho 1144). Doce hallazgos: 11 aplicados, 1 pendiente de corrida. Sin rechazos.

| # | Qué se hizo |
| --- | --- |
| 1 | L13 dicha como captura de la versión en memoria del mismo laboratorio, con otro `Program.cs`. L17 no muestra el arranque y `capturas/api-logs/` no está versionado: no sirven |
| 2 | Las dos frases del 500: `AltaDeTramo` en los altas, `ConsultaDeTramos` en la consulta |
| 3 | Comentario de L7 como intención del autor; la API trae su copia (`ApiWeb/Program.cs:19`, README «no comparten código», abiertos en `59399ba`). Fila E1 sin «dos puntos de entrada» ni EJ-N1.7 |
| 4 | `CreateDefaultBuilder` como arranque anterior, con la cita de `ConfigureWebHostDefaults` (página abierta hoy) |
| 5 | `ARQ:L408` sale; ancla en «Framework-provided services», con cita literal abierta hoy; el SDK web sin paquete, medido en el `.csproj` de V2 |
| 6 | Enlace al repo en cada mención y URL `blob/<rev>` en cada parte 7; las rutas existen en `19fa5b9` y `59399ba`, que están en `origin/main` |
| 7 | La pregunta ahora borra el registro de `RutasConocidas`: se responde con lo medido en la falla 1 |
| 8 | Una presentación de EJ-N1.22 (con `ana`, `beto`, `X-Usuario` y el 401) en T-N1.10.2 y de EJ-N1.7 en T-N1.10.5; las cabeceras dicen «se presenta acá». Respuesta de L1340 reescrita según la dirección |
| 9 | «…» en el corte y aviso; «cinco» compilaciones (cinco `dotnet build` en `SALIDA.md`) |
| 10 | nuget.org con su URL y fecha para los dos paquetes 10.0.12 (DI abierta hoy: 2026-09-08; Abstractions, según `Directory.Packages.props`). `PA:L239` pasa a «Plan de Trabajo de la PPS, Anexo B, Definición de terminado». Los seis `ART` §5.1.2 pasan a comentarios `<!-- etapa 6 -->` |
| 11 | `using Tramos.Application;` en la plantilla; marca «esencial (registrar) · opcional (servicios con clave)» |
| 12 | **Pendiente de corrida** (presidencia): repetir EJ-N1.21 y EJ-N1.22 con `NoPavimentada` en vez de `Ripio`. El texto sigue declarando el valor (L27) |

**Fuera de la lista.** La cita del punto 4 («revisado (...), integrado, y el sistema levanta desde cero») no era literal. Se cotejó con `Final-Plan-Trabajo.md` L1563-L1564 y se repuso textual; también la del punto 5 (L1565).

**G4 (PROPUESTA).** Aplicada: la pregunta del autor equivocado se resuelve «sin escribir pruebas, sólo arrancando». La debilidad de T-N1.10.6 queda sin cambio, porque la revisión no da dirección.

**Para la presidencia.** `EJ-N1.22-Errores-De-Arranque/SALIDA.md` L32 dice «las cuatro compilaciones», y en la salida hay cinco. Está en `RG/`: no la toqué.

**Caracteres finales (`wc -m`).** Apertura 8.059 · T-N1.10.1 16.735 · .2 13.368 · .3 15.594 · .5 12.907 · .6 11.939 · .8 9.773 · cierre: encabezado 176 · .4 21.334 · .7 23.016. Total 132.901 (antes 127.521).

Sin BLOQUEO.
