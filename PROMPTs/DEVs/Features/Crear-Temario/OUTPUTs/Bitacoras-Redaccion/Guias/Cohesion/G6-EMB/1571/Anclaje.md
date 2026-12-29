# 1571 · Anclaje (etiqueta: anclaje)

Lun 14/12/2026, 21:08-21:17. `AIL` leída en `9572a63` (`version: 1.3.0`), sin fetch. Respaldo: `g6emb-respaldo/anclaje/U-N12.4.md.antes`.

**P0: 0 · P1: 1 · P2: 4 · anclas arregladas: 2.**

## Comprobado
- **`AIL`:** cada cita de T-N12.4.4 (L515-L716), T-N12.4.5 (L718-L976) y ART L1245-L1246 dice lo atribuido, y las comillas son literales (salvo P2-1). `19fa5b9` existe.
- **URLs, bajadas hoy:** Anthropic, letra por letra (L534, L759); Voyage (oficiales Python y TypeScript; ni .NET ni C#); Microsoft, las dos páginas, con sus fechas; Cormack (PDF); Qdrant, las dos citas; CommunityToolkit/AI `7e5a53ff76` (`PostgresSqlBuilder.cs` L681 y L691, `PostgresCollection.cs` L24, `InMemoryCollection.cs` L22); bge-m3 (1024); nuget (10.8.2, 10.11.0, 1.0.1 y 1.0.2 existen).
- **Ejemplo:** cada cifra está en `SALIDA.md` (55/55 y 407 ms; 3/3; 0.032266 y 0.032796; 17/30 y 21; 24 filas; tabla, pareadas, vacíos, cosenos, 32 pedidos, 19,0 s, 639 MB, digests) o en README y código: los archivo:L coinciden (`RegistroDeFragmento` L14-L35 y L55-L61, `RaizDeBusqueda` L65-L66, `ListaPorTerminos` L7-L17, `BuscadorEnAlmacen` L13-L18 y L160-L162, `FusionRrf` L10-L40). Cálculos rehechos. Ningún número de otro lado.
- **Reglas:** Voyage AI, «nombra» (el único «recomienda» es de Microsoft sobre `InMemory`, `AIL` L1755); «la constante de RRF», puesto desde 1, y la «k» de las citas, aclarada; lo no corrido, SIN VERIFICAR.
- **V1 y V2:** VERDE los dos, con `--raiz` sobre una copia (temas, filas de ART y el ejemplo sin `bin` ni `obj`: 36 archivos) y `--salida` al scratchpad.

## Anclas arregladas (2), en `06-Capa-IA/U-N12.4.md`
1. L773: «(`AIL`, glosario, L157)» → «(`AIL` §0.4, L157)».
2. L976: «glosario (L157)» → «§0.4 (L157)».

L157 está en §0.4; el glosario (Anexo C, L4307) sólo remite a §0.4 y §11.4. El número no cambió: cambió la sección. Si no entra en «ancla», se deshace con el respaldo.

## Para otra fase
- **P1** · L572, L716, L788, L976: la revisión `02be85b` no contiene EJ-N12.27 (`git cat-file -e`, sólo lectura: la ruta está en disco, no en la revisión). Va la del commit que lo traiga, que todavía no existe.
- **P2-1** · L557: cita empalmada. En `AIL` L3047, entre «Deja de valer si» y «si el corpus deja de salir…» está la cláusula de (c). Abrir las comillas en «si el corpus…» y decir que es la de (e).
- **P2-2** · L893 y L619: el digest de la imagen y «PostgreSQL 18.7» están en «Qué se corrió» (`SALIDA.md` L10), no en el paso 3b.
- **P2-3** · ART L1246: «puesto contado desde 1» lleva sólo la cita de `AIL` L1761, que no da la base del puesto: es de Cormack y de `FusionRrf.cs` L28.
- **P2-4** · L624-L626 y L848-L850: la orden es la de `SALIDA.md` L31-L33, pero su L12 dice que la corrida copió la carpeta a `/tmp/repo`, y las rutas de la salida lo muestran: la orden, tal cual, no corrió. Declararlo o correrla.

## SIN VERIFICAR
Voyage AI, Gemini y Claude (piden clave). La fecha de nuget (2026-10-14): sale de `Fuentes.md` §4; no la reabrí.

## Aplicado por la presidencia (lun 14/12 21:17)
- **P1:** las cuatro citas a EJ-N12.27 (L572, L716, L788 y L976) pasan de `02be85b` a `eee92fb`, el commit de `construccion/2.2` que trae el ejemplo (`git cat-file -e` comprobado). Respaldo: `scratchpad/g6emb-respaldo/presidencia/U-N12.4.md.antes-p1`.
- **P2-1 a P2-4:** quedan para el aplicador de la cohesión de la 1573, que los lee de este archivo.
