# Costura G4 · Ejecutor (fase 1234; U-N2.1, U-N2.7, U-N2.2, U-N2.3)

2026-12-09. Carta 027 §2.1 y despacho 1234. Corridas sobre una copia de `RG/`; a `RG/` volvieron sólo los archivos de abajo. Turnos: 1157 (base `guias-g4-pg`), 1159 y 1181 (SDK `guias-g4-sdk`; el 1181, 10 min en cola). SDK `212fe4cb…e61e`, PostGIS `d15ce495…3f21269`. Al cerrar, `docker ps --filter name=guias-` no muestra nada del grupo.

| Pendiente | Estado | Qué quedó |
| --- | --- | --- |
| EJ-N2.15: `migrations add` de TPC con `LogTo` (U-N2.7, P de la 1145) | Hecho | TPC responde `Done.` y su migración no tiene ninguna línea con `Progresiva`. Con `LogTo` en `Warning`, TPC y TPT sin ninguna advertencia; en `Debug`, sólo el inicio y el cierre del contexto. `SALIDA.md`: L63 corregida, fila 6 y una «Segunda corrida» (pasos 9 a 12). U-N2.7: L822, L958 y punto clave L981 alineados |
| EJ-N2.10 con `RN99990020` entre los km 0 y 12,5 (U-N2.2, H1) | Hecho | `GeometriaTests.cs` L78 `0m, 12.5m`, en `RG/` y en la copia de U-N2.2 L318. Se corrió de nuevo entero (pasos 1 a 10, 62/75 en verde): 12,500 km por progresivas y los mismos 5.095,457 m del dibujo. `SALIDA.md` regenerado (ya sin la nota de la IP). U-N2.2: salida L651 y párrafo L656 sin el comentario |
| EJ-N2.7 sin la referencia directa a Relational (U-N2.2, H4) | Hecho | Se confirma la predicción: Infrastructure y sus pruebas quedan con Relational 10.0.4 y la WebAPI con 10.0.12 (por `Design`). Compila con 0 avisos y pasan las 67 pruebas: la trampa no avisa. `SALIDA.md` de EJ-N2.7, «Tercera parte», paso 21. U-N2.2 L160: SIN VERIFICAR y comentario fuera |
| U-N2.1, H2: el límite del conversor | Hecho | Sonda de un solo archivo (`#:project`, `PublishAot=false`): la base acepta `RX12`. Contar, buscar otro tramo y proyectar otra columna funcionan. Leer todos los tramos (con seguimiento o sin él) y `Select(t => t.Codigo)` fallan con `Tramos.Domain.DomainException` **sin envolver**. EJ-N2.7 paso 22. Se cerraron los SIN VERIFICAR de U-N2.1 (E3, parte 4, pregunta y punto clave), U-N2.7 L1152 y U-N2.3 L252 |
| Las constantes de `CodigoDeTramo` y la precisión de `Tramo` en la cadena (U-N2.1, nota) | No hecho | Agrega código a la cadena: hay 24 copias de `TramoConfiguration` en `RG/` y la copian U-N2.4 y U-N2.8 (G5). La fase corrige y no agrega. U-N2.1 ya lo presenta como mejora pendiente. Lo decide la presidencia |
| U-N2.3 | — | No tiene corridas pendientes en la lista |

**Fuera de mi rol (para el revisor y para G12):** `Anexo-Mapeos.md` L43 sigue diciendo «Con TPC, la migración no se probó [SIN VERIFICAR]… no registró el log». La salida ya está en EJ-N2.15, pasos 10 a 12, pero el texto es de G12 y no lo toqué.

**Decisiones técnicas que aviso:**
1. Las sondas de EJ-N2.7 no le suman archivos al ejemplo: el programa vive en `/tmp` y su texto queda en la salida. El `.csproj` se repone en el mismo paso, como en el paso 7 de EJ-N2.15.
2. Con AOT por omisión, el programa de un solo archivo cayó con «Model building is not supported when publishing with NativeAOT». Lo apagué con `#:property PublishAot=false` y lo corrí otra vez: la salida pegada es la de esa segunda corrida.
3. El paso 12 de EJ-N2.15 se repitió con `cat` del registro entero, porque la primera vez sólo dio la cuenta. Va la segunda corrida completa.

**Archivos:** `RG/`: los `SALIDA.md` de EJ-N2.7, EJ-N2.10 y EJ-N2.15, y `GeometriaTests.cs` de EJ-N2.10. Guía: U-N2.1, U-N2.2, U-N2.3 y U-N2.7. Barrido H11 de lo que agregué: sin fases, turnos ni ids.

Sin BLOQUEO.
