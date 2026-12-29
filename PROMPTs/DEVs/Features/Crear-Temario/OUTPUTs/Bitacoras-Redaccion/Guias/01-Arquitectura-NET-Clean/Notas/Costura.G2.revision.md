# Costura G2 · revisión (fase 1234)

Capítulos: U-N1.10, U-N1.2, U-N1.3. Sin cómputo. Contra `Pendientes-Presidencia-G1.md`, `Costura.G2.ejecutor.md` y el despacho 1234.

**Veredicto: CONFORME.**

## Lo que corregí (Edit, sólo esas líneas)

- U-N1.2 L10: fuera `(`DET:L116`, «Evaluación» de U-N1.2; `N:L158`)`.
- U-N1.2 L257: fuera `(`001:L29`, citado en `DET:L17`)`.
Ya no quedan `001`, `DET` ni `N` en el texto. `PC:`, `PA:` y `ART` son siglas internas de la carta 026 §2.5 y quedan para la 1236.

## Comprobaciones

| Punto | Resultado |
| --- | --- |
| Pendientes del grupo | Hechos o con motivo. `Ripio`: 0 en los tres capítulos y en EJ-N1.21 y EJ-N1.22. «cinco compilaciones» en `EJ-N1.22/SALIDA.md` L33: hay 5 `dotnet build` con 0 avisos y 0 errores. U-N1.3 L24 cita `264647b`, que existe y es la última revisión de EJ-N1.14. EJ-N1.14 está en `Ejemplos.sln` (13 entradas nuevas, sin CR, igual que `HEAD`) y en el catálogo. |
| `883da15` en U-N1.2 | Cinco menciones. Es la revisión de `EJ-N1.11/SALIDA.md`, que G1 cambió en esta fase: hay que actualizar las cinco al hacer el commit. |
| Mermaid de U-N1.2 L49-L60 | Lo leí: la sintaxis está bien. Sin render, que queda para la etapa 6, como dice el ejecutor. |
| Marcas de otra fase | No hay «ola», «pendiente de corrida» ni `<!-- presidencia -->`. Los `<!-- etapa 6 -->` se quedan (carta de la 1235). Los SIN VERIFICAR de U-N1.2 L402 y L422 y de U-N1.3 L723 son de contenido; la lista no los pide como corrida. |
| Remisiones por ancla | Todas existen, salvo `#t-n13-2-1`, `#t-n8-2-1` y `#u-n5-3`, que son de otras guías y llevan `<!-- etapa 6 -->`. |
| Código del capítulo frente a `RG/` | Los dos `pedidos.sh`, los `Program.cs`, `Tramos.cs` y `appsettings.json` de EJ-N1.21 (V1, V2, V3) y de EJ-N1.22, y las capas de V3: iguales. Los tramos de salida (L813, L1556, L1558, L1567, L1573-L1576) están tal cual en sus `SALIDA.md`. U-N1.3: los seis bloques con ruta de EJ-N1.14, iguales. U-N1.2: los bloques de EJ-N1.11, iguales; el `.csproj` difiere sólo en el BOM y `Atajo.cs` es la falla provocada. Lo que no se halla son plantillas, órdenes o extractos con «…». |
| Bitácora en `RG/` | `grep` en EJ-N1.11, .14, .21, .22, `Ejemplos/README.md` y `Ejemplos.sln`: no hay anclas, cartas, fases, turnos, hosts ni rutas del workspace. |
| Nada encendido | `docker ps --filter name=guias-g2` vacío. |

## Para la presidencia, al hacer el commit

- Hay «revisión pendiente» en 11 líneas de U-N1.10 (EJ-N1.21 y EJ-N1.22): L26, L321, L455, L568, L619, L747, L877, L973, L1316, L1376 y L1630. El ejecutor nombró sólo L26 y L321. Las dos carpetas cambiaron en esta fase: va el hash del commit nuevo.
- `sdk_validado` (`Trazado.md` L420): no lo puede editar un rol de la fase. Va «SDK 10.0.403 (EJ-N1.14, 2026-12-09)».
- En el catálogo de `Ejemplos/README.md`, la fila de EJ-N1.22, que sumó G8, quedó antes de la de EJ-N1.14. Hay que ordenarlas por id.
- U-N1.3 (medir el repositorio de la bitácora para `VIS`): sigue en «Para `PL` 0.5 y `VIS`».
