# 1571 · Corrida de EJ-N12.27 (etiqueta: corredor)

Lun 14/12/2026, 20:32-21:00 (-03), i9dev. Rama `construccion/2.2`; sin commit. Regla R0. Escritos: `SALIDA.md` y `README.md` del ejemplo.

## Pasos (sin BLOQUEO)
1. Sin modelo: 55/55 (T1944). T1942 falló por la caché de NuGet montada en /tmp/.nuget (root); corrección del arnés: `NUGET_PACKAGES=/nuget`.
2. `--guion --verificar`: ok, código 0.
3. Generador caído (`localhost:9`): sólo términos, lo dice; ok. Almacén pgvector 0.8.7-pg18 (`38681dc6…`, PG 18.7), T1943 1/1 sin puertos; `Almacen` 3/3 (0.032266 = 1/63+1/61); `codigo` y `conector`, ok; fusión distinta en 17/30 (1.º igual en 21); 3.ª corrida: 24 filas. Índice de texto `english`.
4. Ollama 0.40.11 (`dea72d1e…`), T1945 5/9 (16 min en cola), `qwen3-embedding:0.6b` `ac6da0dfba84` 639 MB, sin reemplazo; SDK T1955. Nombres `guias-ia-*` libres antes; `down -v` con el volumen.
5. Voyage AI y proveedores con clave: no corridos.

## Medición con el modelo (hit@1 hit@3 MRR; 12/12/24)
- términos: 0.75 1.00 .861 · 0.33 0.42 .410 · 0.54 0.71 .635
- coseno: 0.58 0.67 .686 · 0.58 0.83 .732 · 0.58 0.75 .709
- fusión: 0.58 0.92 .736 · 0.50 0.83 .653 · 0.54 0.88 .694
- Pareada: nada afirmado; mejor, significado fusión/términos 6-1 p=0.125; todas 6-2 p=0.289 y 5-2 p=0.453.
- Vacíos correctos 0/6; respondibles vacías 0/24.
- Coseno del mejor: respondibles 0.35-0.65, no respondibles 0.33-0.48 (se solapan; umbral 0.30 sin calibrar).
- 27 s; 32 POST /api/embed, todos 200.

## Observaciones para la redacción
- En el generador caído, el renglón por pregunta dice «sin modelo de embeddings configurado» (la cabecera dice la causa). Sin coseno, la pareada fusión/coseno da «se afirma» vacío: declarado en SALIDA.
- Memoria y pgvector, mismo guion: misma fusión; un puesto del coseno fuera de k cambia (6→7).

## Limpieza
Turnos 1942-1946 y 1955 cerrados; red propia borrada; sin contenedores, volúmenes ni redes míos. Imágenes ya presentes (no se bajó ninguna). Clave y env borrados.
