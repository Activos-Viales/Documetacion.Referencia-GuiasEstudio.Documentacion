Método: ejecutor de corridas (carta 027 §2.1; despacho 1234), G1 (U-N1.0, U-N1.9, U-N1.1) · 2026-12-09

# Costura G1 · ejecutor

`dotnet/sdk:10.0.403` (`212fe4cb…e61e`) y `postgis/postgis:18-3.7` (`d15ce495…1269`); todo con `correr-con-turno.sh`, prioritario 2/4, i9dev.

| Pendiente | Estado | Dónde (`RG/`) | Turno |
| --- | --- | --- | --- |
| U-N1.0 H4: material de C# sin `SALIDA.md` | **hecho:** los dos ejercicios pasan (23 en verde); rojo `Expected: 2` / `But was:  1`, con tramo en el texto | `EJ-N1.13-…/SALIDA-Ejercicios-CSharp.md` (nuevo); una línea en su `README.md` | 1155 |
| U-N1.0 H11: enum mal escrito | **hecho:** `CS0117 … 'Pavimentda'` | ídem, paso 5 | 1155 |
| U-N1.0 H3: `Contains` de L28 | **confirma:** el IL llama a `System.MemoryExtensions::Contains<…>`; `All` es `Enumerable` | ídem, paso 6 (`Llamadas.cs`, sin paquetes) | 1155 |
| U-N1.0: los tres `<!-- presidencia -->`; líneas de EJ-N1.14, .15, .17, .21, .22 | **hecho:** 22 citas de línea (15 de .17, 5 de .14, 2 de .21) cotejadas con `git show 264647b`, todas iguales; los tres pasan a «revisión `264647b`». .15 y .22 se citan sólo como carpeta | — | — |
| U-N1.1 H4: `global.json` con SDK ausente | **hecho:** pide 10.0.404 con `latestPatch`; `--version` y `new` salen con 155, «A compatible .NET SDK was not found.»; tramo en el texto | `EJ-N1.1-…/SALIDA.md`, corrida 3 | 1166 (salida de error aparte, se repitió) y 1171 |
| U-N1.1: título del paso 1.2 | **hecho sin tocar la salida:** la fila 1.2 de la tabla aclara y remite a la corrida 3 | ídem | — |
| U-N1.9 H2: espera con `pg_isready` | **confirma:** la secuencia escrita (sin `-d` ni `-it`); lista a los 2 s, 8 en verde; tramo en el texto; el comentario «150 s» pasa a «150 s en una corrida, 2 s en otra» | `EJ-N1.17-…/SALIDA.md`, sección nueva | 1186 base, 1195 SDK |
| EJ-N1.18: preguntas fuera de las seis | **hecho:** puertos con «¿Qué quiere hacer el usuario?» + «puerto de quien pregunta» (como T-N1.9.4); pruebas, con las preguntas de las piezas; párrafo «Los puertos» bajo §2 | `03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` | — |
| EJ-N1.18: sin `SALIDA.md` | **hecho:** 19 `git grep`, ninguna «NO ESTÁ»; en U-N1.9 salen el SIN VERIFICAR y «revisión de un compañero pendiente» | `…/Historia-Clase-Capa-Pregunta.SALIDA.md` (nuevo) | — |

**Decisiones que se avisan.** 1) El material de C# no tiene id en `TR` §3 y no lo invento: su salida va junto a EJ-N1.13, sobre cuya copia se hacen los ejercicios. Con id y carpeta, se mueve y cambian dos rutas de U-N1.0. 2) La salida de EJ-N1.18 comprueba existencia, no ubicación; no es la revisión de un compañero.

**Para la presidencia.** U-N1.1 L92 sigue con «revisión A CONSTRUIR» de EJ-N1.1, cuya `SALIDA.md` cambia en esta fase: va con el commit. U-N1.9 L27 dice ahora que EJ-N1.17 entró en `264647b`. Las salidas nuevas se citan sin revisión. Las remisiones entre capítulos son del revisor. La base 1186 esperó 12 min en cola, y el SDK 7 min con la base arriba (la traba de bases ocupando lugares sigue).

Del host: `docker exec … pg_isready`, `docker stop` de mi base y `docker image inspect`. Corridas sobre copias, sin volúmenes; al cerrar no queda nada encendido.
