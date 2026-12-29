# Costura G6-b · ejecutor (fase 1328; U-N12.3 y U-N12.4)

Turno **1439**, i9dev, prioritario 2 CPU / 4 GB, 23:31:39–23:32:20 UTC, terminado. Quedó en cola y se activó solo. Un contenedor, `guias-1328-g6b`, con la imagen `dotnet/sdk:10.0.403`, `--rm` y `--user`, y `RG/` y `LD/` en sólo lectura. Sin modelo.

| Pendiente | Estado |
| --- | --- |
| U-N12.3 H3: la prueba sin red con `ChatToolMode` | HECHO. **Construido (se avisa):** `tests/…/ModoDeHerramientaTests.cs`, 3 casos, archivo aparte: el código que copia el capítulo no cambia. Con `RequireAny`: Ollama no manda `tool_choice`, Gemini `"required"`, Claude `{"type":"any"}`. RG: `SALIDA.md` paso 3 y su fila; paso 1 vuelto a correr (19/19); README L21. Capítulo: la fila de la tabla (parte 7 de .4); 16 → 19 en la apertura, el árbol y el bloque de salida |
| U-N12.3 H5: la salida del cuarto caso | HECHO: bloque `claude-haiku-4-5` en `SALIDA.md` paso 3, sin la historia («se sumó después»). Capítulo: la frase del cuarto caso; «con sus tres primeros casos» |
| U-N12.4 H2: la ruta de la `SALIDA.md` de EJ-N12.5 a 7 | HECHO: `RG/Ejemplos/06-Capa-IA/EJ-N12.5-a-7-SALIDA.md` (la ruta que propuso la escritura). Las pruebas de la 1154, copiadas tal cual, y la copia en `/tmp/w` aclarada; sin turnos ni ids. Ruta en las partes 4 y 7 de T-N12.4.2 y T-N12.4.3 |
| U-N12.4 H6: `--fake --verificar` en 05 y 07 | HECHO: los dos con código 0; 05, 5 de 6 pares con duraciones simuladas; 07, «invariantes de código: se cumplen». Salida completa en esa `SALIDA.md`, paso 2. El SIN VERIFICAR de «Para ir más lejos» se cambió por el tramo de salida; en T-N12.4.3, una frase para 07 |
| U-N12.3, de la 1219: H1, H7 y H8 | Se corrieron en la 1154 (`servidor-local/SALIDA.md`, pasos 12 a 15), pero no llegaron al texto porque el tramo estaba protegido. HECHO ahora: la tabla de memoria (32k, 64k y swap; gateway, 21 MiB; interfaz, 1011 MiB), el límite de la interfaz (404 por el gateway, anda por su puerto) y el reparto por `/api/chat` en T-N12.3.6. Lo que falta sigue SIN VERIFICAR |
| U-N12.3, de la 1219: H4, sin gateway | NO HECHO: SIN VERIFICAR, como ya dice el texto. Pide el motor con el modelo, y la carta 039 no trae la imagen de Ollama ni el volumen (decisión 2) |
| `RG/…/servidor-local/SALIDA.md`: la frase «por el gateway» y la de los «282 tokens» | Ya corregidas en la 1154 (L12 y L190). Sin cambio |
| `Notas/Lamina-Ecosistema.concepto.md`, elemento 8 | Fuera de mi rol: es una nota de la presidencia. Con el paso 15, la interfaz no va detrás del gateway |

**Contradicción con el texto anterior:** ninguna. El paso 15 confirma el límite de la interfaz; el paso 13 reemplaza la cuenta («≈7 s + ≈2 s») por la medida (6,7 a 7,1 s + 0,3 s).

**Para otros grupos (no se tocó):**
- U-N12.7 L446 (G6-d) dice «las 16 pruebas» de EJ-N12.25: ahora son 19.
- El `README` de EJ-N12.23 y la nota de U-N12.6 dicen `guias-ia_publica`: los ve G6-c.
- EJ-N12.26: lo ve G6-e.

**Largo (`wc -m`):** U-N12.3, de 154.338 a 154.839 (+0,3 %); U-N12.4, de 52.192 a 53.465 (+2,4 %).

**Al terminar:** `docker ps --filter name=guias-` muestra sólo `guias-g2b-n58-db-1` y `guias-g2c-n59-db-1`, que son de G2. Nada mío; no se crearon volúmenes ni redes.
