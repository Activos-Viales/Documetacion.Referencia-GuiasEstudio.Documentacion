# U-N1.2 · Aplicación (fase 1144, cap. 5)

2026-12-09 · aplicador (carta 019 §2.5; despacho 1144). Doce hallazgos: 12 aplicados, 0 rechazados, ninguno pendiente de corrida.

| # | Decisión | Qué cambió |
| --- | --- | --- |
| 1 P2 | aplicado | T-N1.2.4: qué proyecto tiene prueba (Domain, Application, Infrastructure; Contracts en `SuperficieTests.cs`) y cuál no (WebAPI, Panel); sólo la de Domain frena paquetes. Ajustadas las listas de verificación de T-N1.2.1 y T-N1.2.4, C1 de T-N1.2.1 y los criterios |
| 2 P2 | aplicado | Rótulo «arranque»; en EJ-N1.11 la flecha sirve a `/capas`. Medido: el primer registro es EJ-N2.7, `Program.cs` L7, `AddInfrastructure` (`883da15`); EJ-N1.12 y EJ-N1.13 no registran nada. Fuente sumada |
| 3 P2 | aplicado | «una pila de capas… no es una regla de orden sino de dirección» |
| 4 P2 G4 | aplicado | Vecino «inversión de dependencias» con `ARQ:L256`; pregunta con antecedente («la referencia entre dos proyectos»), también en T-N1.2.2 y T-N1.2.4; los términos de apoyo, después del «qué no es» |
| 5 P3 | aplicado | `CS0234` del compilador; `MSB4006` del build, en el restore (puntos clave, «qué no es» de T-N1.2.4, tabla del balance, criterios) |
| 6 P3 | aplicado | «el único código de las bibliotecas de capa» |
| 7 P3 | aplicado | Paso 4 con `dotnet run … &`, `curl` y `kill %1`, de `SALIDA.md` |
| 8 P3 | aplicado | Panel en futuro; plantilla vacía de Blazor |
| 9 P3 | aplicado | Frase de la corrida anterior quitada |
| 10 P3 | aplicado | Tabla con `BlazorAdmin → BlazorShared` y `BlazorShared`: ninguno. Medido en `4da8212` (raw, `curl`, sin cómputo): `Program.cs` de Web y PublicApi llaman a `Infrastructure.Dependencies.ConfigureServices`. Otros usos fuera del arranque: SIN VERIFICAR |
| 11 P3 | aplicado | Cita literal del pedido con `001:L29` vía `DET:L17`; evaluación anclada en `DET:L116` y `N:L158` |
| 12 P3 | aplicado | Mermaid con `subgraph` del centro (Domain y Application) y las de afuera apuntando a él |

**Caracteres finales (`wc -m`, por ancla):** apertura 2.114; T-N1.2.1 18.716; T-N1.2.2 11.525; T-N1.2.3 4.757; T-N1.2.4 13.445. Total 50.557 (antes 47.768).

**Para la presidencia:**
- `883da15` ahora tiene cinco menciones (sumé la de EJ-N2.7): si cambia al publicar, se actualizan las cinco.
- Anclas de la bitácora en el texto publicable: `001`, `DET` y `N` se suman a `ART`, que ya estaba; decidir si quedan.
- El mermaid nuevo no se renderizó: validar en la etapa 6.

Sin BLOQUEO.
