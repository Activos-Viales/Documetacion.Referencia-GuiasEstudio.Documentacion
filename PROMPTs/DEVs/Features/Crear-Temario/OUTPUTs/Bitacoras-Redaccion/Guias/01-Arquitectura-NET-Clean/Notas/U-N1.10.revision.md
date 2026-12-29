# U-N1.10 · Revisión (fase 1144, caps. 4 y 7)

2026-12-09 · mesa de revisión (carta 019 §2.4; despacho 1144). Voces: revisor .NET que no escribió, V-EDL, V-NOV. G4: lectura crítica, umbral PROPUESTA (PP-2).

**Cotejo.** Coinciden: el código de V1, V2, V3 y EJ-N1.22 (diff contra `RG/`) y sus números de línea; las `SALIDA.md` de EJ-N1.21, .22, .2 y .7; EJ-N1.3 en `19fa5b9`; EJ-N1.7 en `59399ba`; HC-2; `PA:L239`; las citas de Microsoft (abiertas hoy, actualizadas el 2026-12-03). `VIS`: los dos labs son públicos. Sin fuentes privadas.

## Hallazgos

1. **P1 · L267, L69 · la captura de EJ-N1.3 es de otro caso.** `L13-arranque.txt` es el log de `api-memoria` (ARQ §5.2, L1619): otro `Program.cs`, sin SQLite ni `EnsureDatabaseCreated`. El de `19fa5b9` (L15, L22) no tiene esa captura; la ejecución ya lo anotaba. **Dirección:** «arranque de la versión en memoria del mismo laboratorio (L13)», o citar L17.
2. **P1 · L1560 · «cada 500 trae la misma frase: …activate 'AltaDeTramo'».** El 500 de la consulta dice «…'ConsultaDeTramos'» (`SALIDA.md` L212). **Dirección:** nombrar las dos frases.
3. **P1 · L1251, L1021 · EJ-N1.7 no tiene dos puntos de entrada.** El comentario de L7 dice «la web y la API», pero en `59399ba` `ApiWeb/Program.cs:19` llama a su propio `AddApplication`, y el README (L29) dice: «no comparten código». **Dirección:** citar el comentario como intención del autor y decir que la API trae su copia. Sacar «dos puntos de entrada» y el «(EJ-N1.7)» de la fila E1.
4. **P2 · L91 · `Host.CreateDefaultBuilder` «para servicios sin web».** La misma página dice: «For an HTTP workload, call the ConfigureWebHostDefaults method after the CreateDefaultBuilder method» (generic-host, 2026-12-09). **Dirección:** «el arranque anterior a `WebApplication`, que con `ConfigureWebHostDefaults` también arma una web».
5. **P2 · L560 · `ARQ:L408` no sostiene la frase** sobre el paquete y el tipo de `builder.Services`: L408 es la fila «Inversión de dependencias». **Dirección:** anclar en *Dependency injection in ASP.NET Core*, «Framework-provided services», o SIN VERIFICAR.
6. **P2 · L267, L381, L568, L680, L1238, L1251 y las partes 7 · repos públicos sin URL.** Lab-Documentos y Lab-E2E.WebBlazor no se pueden abrir, y `PL` §5.2 (parte 7) pide la URL. U-N1.1 y U-N1.4 a U-N1.7 la ponen. **Dirección:** `https://github.com/hdcm-dev/<repo>/blob/<rev>/…`.
7. **P2 · L1586 · pregunta sin respuesta medida.** Sin `AddScoped<ConsultaDeTramos>()`, nadie lo pide y la validación no lo ve. El parámetro del `MapGet` cae en la regla que L646 deja SIN VERIFICAR, y el modelo del capítulo lleva a una respuesta no comprobada. **Dirección:** preguntar por `RutasConocidas` (análoga a la falla 1), o marcarla como pendiente de corrida.
8. **P2 · L326, L398, L624, L692, L752, L819 · el núcleo usa ejemplos del cierre.** EJ-N1.22 y EJ-N1.7 se describen en el cap. 7, pero el cap. 4, que se lee antes, los usa con «ver»: va contra `PL` §5.1 («entero en la primera») y el cotejo del despacho. V-NOV: en L398 aparecen `ana`, `beto` y el 401 sin presentar, y L1340 («no tiene registrado como pedido por otro servicio») no se entiende. **Dirección:** una línea por ejemplo en el núcleo, con quiénes son ana y beto. L1340: «un servicio que falta y que no pide ningún servicio registrado».
9. **P3 · L1552-L1556, L1336 · captura recortada y cuenta.** Dice «el registro empieza así», pero se salta la L118 de `SALIDA.md`. Las compilaciones son cinco, no cuatro. **Dirección:** poner «…» en el corte y escribir «cinco».
10. **P3 · L560, L1234, L321, L1628, L10 · versiones y anclas.** Los paquetes 10.0.12 van sin fuente oficial ni fecha (la de nuget.org está en `Directory.Packages.props:L135`). `PA:L239` y `ART` §5.1.2 son siglas de la bitácora. **Dirección:** URL de nuget.org con su fecha. `PA` como «Plan de Trabajo, Anexo, Definición de terminado» (carta 019 §5). `ART`, a la etapa 6.
11. **P3 · L1283-L1299, L460 · forma.** A la plantilla del `Add…` le falta `using Tramos.Application;`: copiada, no compila. La marca de T-N1.10.3 no sigue la marca partida de `PL` §5.1. **Dirección:** sumar el `using`; «esencial (registrar) · opcional (servicios con clave)».
12. **P3 · L27, L1535 · `Ripio`, fuera del catálogo v1, recibe 201.** Está declarado, pero el novato aprende un valor que la cadena rechaza con 422 (carta 021 §2.2). **Dirección:** pendiente de corrida para la presidencia: repetir con `NoPavimentada`.

## G1, G2 y G4 (`PL` §9)

- **G1:** apertura con los bloques de §4 y el ejemplo base; partido según §11.1. En cada tema: ancla, cabecera, siete partes, «¿Cuándo no aplica?», «Puntos clave» y E1 a E7 (M8). Mermaid válido, preguntas sin su término, ids de `ART`. En contra: 8 y 11.
- **G2:** los cuatro ejemplos tienen `SALIDA.md`, y lo no medido va SIN VERIFICAR. Sin hosts ni datos reales. En contra: 1 a 3, 5, 6, 9 y 10. Las revisiones de `RG/` quedan pendientes del commit.
- **G4 (PROPUESTA):** la identificación de la unidad (línea, mitad, qué pasa si se mueve) se responde con la tabla de T-N1.10.2. Débiles: T-N1.10.6 («de `appsettings.json`» pasa sin la prioridad de fuentes) y T-N1.10.7 («con pruebas» también responde). **Propuesta:** que T-N1.10.7 pregunte «sin escribir pruebas, sólo arrancando».

Sin BLOQUEO.
