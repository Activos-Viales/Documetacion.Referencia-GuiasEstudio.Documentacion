Método: ejecutor de corridas (carta 027 §2.1; despacho 1234), grupo G5 · 2026-12-09

# Costura G5 · ejecutor (U-N2.8, U-N2.4, U-N2.5, U-N2.6)

**Digest de PostGIS, para toda la guía (G5 a G12):** `postgis/postgis:18-3.7` = `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (`docker image inspect`, i9dev). Su última asignación de etiqueta es de las 08:49 UTC del 9/12, anterior a todas las corridas de la guía de ese día. Es el mismo de EJ-N6.6 y EJ-N2.I. SDK 10.0.403: `sha256:212fe4cb…efe61e`.

| Pendiente | Estado |
| --- | --- |
| U-N2.8 H8: paso 12 con `.csproj` y filtro | Hecho. Con el `.csproj` también corren 26: la orden queda sin filtro. `FullyQualifiedName~Tests.Registro.` deja 5 (sin base). Causa: SIN VERIFICAR (la ruta lleva `-Y-Registro`). `SALIDA.md` paso 14 y texto de T-N2.8.3 |
| U-N2.4: corrida del cambio de nombre | Hecho. Renombrar `Reparado` a `Bacheado` saca un solo `UpdateData` sobre `Nombre`, con el aviso de pérdida de datos. EJ-N2.9 paso 15; texto alineado (L276, L612, «Dónde») |
| U-N2.4, U-N2.5, U-N2.6: digest | Hecho. En «Dónde» y en `SALIDA.md` de EJ-N2.9, .11, .12 y .16. Se quitó la marca de U-N2.6 |
| U-N2.5: `ExecuteUpdate` sin autor | Hecho. Prueba nueva en `TrazabilidadTests.cs`: queda `ana.carga`, la fecha cambia y llega el filtro de la baja. Pasos 13-14: 13/13 trazabilidad, 85 con base, 65 sin base. Se actualizaron README, el texto (parte 2, parte 4 con extracto, tabla de vías) y los recuentos (84 → 85) |
| U-N2.5 (opcional): `migrations script Trazabilidad Inicial` | Hecho. EJ-N2.11 paso 12, leído sin aplicar: sin `DROP ROLE`. Aplicarlo sigue SIN VERIFICAR |
| U-N2.6: guion 3 con `createdb -T template0` | Hecho. Ahora el guion lo usa (en los dos `createdb`): iguales dueños, permisos, filas y pruebas. Los pasos 0 y 1 se repitieron, y el guion 1 dio igual (`diff`). Se actualizaron `SALIDA.md` §3, la copia del capítulo (L376, L419), el párrafo L430 y la plantilla |
| EJ-N2.I H12: README L5 | Hecho: «T-N2.2.1, U-N2.3, U-N2.4 y U-N2.6». El par malo/bueno de la parte 6 es texto del capítulo: va al revisor |
| EJ-N2.I H5 (opcional): README tal cual | No hecho. Es opcional, y pide `docker run -d` y `docker exec` desde el host, fuera de la autorización de la carta 019 §2.2 |
| EJ-N2.12 README L55 «se construye en la ola 3» | Corregido en `RG/`: remite a la carpeta de EJ-N2.I |
| Commit de EJ-N2.9 y por qué la cadena no lleva el catálogo; «revisión pendiente» y `<!-- presidencia -->` | No hecho: son de la presidencia al hacer el commit |
| EJ-N2.I H1 (U-N2.4 L83 «ola 3»), H7 (pistas) | No son de este rol: H1 es del revisor y H7, de la 1236 |

**Turnos** (`prioritario 2 4`, i9dev): 1158 (base), 1161 (SDK: EJ-N2.9, .11, .16 y el paso 0 de .12), 1172 (filtro, sin base), 1173 (guion 1) y 1188 (guion 3). Unos 25 minutos de contenedor, con cola. Volúmenes `guias-ej-n2-12-*` creados y borrados. Corrió sobre una copia en el scratch, ya borrada.

**Del host, además de `docker run` con turno:** `docker image inspect` (digest y hora de la etiqueta), `docker volume rm` de los dos volúmenes propios, y `docker ps`/`inspect` sobre `guias-g5-*`. Al terminar no queda nada de G5 encendido (`docker ps --filter name=guias-`).
