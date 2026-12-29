Método: aplicador del capítulo (carta 019 §2.5; despacho 1215, pieza 2; carta 026 §3)
Fecha-hora: 2026-12-09 · Quién: aplicación de EJ-N2.I en U-N2.6

# U-N2.6 · EJ-N2.I · Aplicación

**Caracteres finales (`wc -m`, antes → después):** apertura 5.136 (sin tocar); T-N2.6.1 19.039 (sin tocar); T-N2.6.2 29.389 → 30.904 (+5,2 %); el bloque 10.996 → 12.511 (+13,8 %); archivo 53.564 → 55.079. `diff`: sólo el bloque (L432 en adelante, hasta la parte 5); lo de antes y la cola, iguales. Marca «ola 3»: 0.

**Regla 13, a la presidencia:** T-N2.6.2 pasa los 30.000. Lo sumado es lo que piden las reglas 9 a 11 y M5 (las órdenes a mano completas, el `fail:` del paso 2.2 con su tramo, dos definiciones), sin repetir nada. Recortar sacaría órdenes (regla 11). Definiciones nuevas: 2 (*digest*, *restore*), por debajo de 5.

**Aplicados:**
- H2: la lista junta proveedor, migraciones y semilla; un párrafo dice que los pasos 1 y 2 son el cierre desde cero (E4, I5) y que el volcado restaurado es lo del capítulo (Bloques, I6). I5 e I6 van con `[incrementos](#mr-incrementos)<!-- etapa 6 -->`, como H-1.
- H3: la lista a mano empieza con `cd` a la carpeta del ejemplo y el `export` de la cadena (la de `README.md`); suma la espera con `until curl … /capas` y `kill %1` tras cada consulta. Se dice que hacen a mano lo de `levantar_api` y `parar_api` (`comun.sh`).
- H4: paso 2.2 marcado «recortado», con las dos líneas `fail:` de `SALIDA.md` y su explicación; en 2.4 queda una remisión al 2.2.
- H5: la frase dice en qué no se usaron las órdenes tal cual: bases en primer plano, sin `-d` ni la espera, y el volcado en `respaldo/`.
- H8: geometría y U-N2.5 con su migración (EJ-N2.10, EJ-N2.11, verificadas en `Migrations/`); las cuentas con `sql/cuentas.sql` de EJ-N2.12.
- H9: una línea: el aviso de 11.0.1 no se sigue; el manifiesto fija 10.0.12 (`.config/dotnet-tools.json`, `rollForward: false`), la versión de EF Core de los paquetes.
- H10, en parte: sale el comentario de cohesión (está en la nota de escritura, decisión 1).
- H11: *digest* y *restore* con una frase cada uno, como en U-N1.9.

**Rechazado, H10 en parte:** queda `<!-- presidencia: revisión del commit que versione la carpeta -->` en «Dónde». Es el mismo enganche de U-N2.2 (EJ-N2.10), sin anclas de la bitácora, y H6 depende de él.

**Fuera del bloque, para la presidencia y la costura (sin tocar):** H1 (U-N2.4 L83: la remisión «se construye en la ola 3» es falsa; va «EJ-N2.I ([T-N2.6.2](#t-n2-6-2), parte 4)»); H6 (commit, revisión en «Dónde», fila en «Fuentes», `Ejemplos.sln`); H7 (preguntas de la parte 5 con pista); H12 (README L5 frente a «no integra U-N2.5», y el par malo/bueno de la parte 6).

**Pendiente de corrida (H5, opcional, presidencia):** las órdenes de `README.md` tal cual, desde la raíz, con `-d`, la espera y `../respaldo`, con su salida en `SALIDA.md`. También la lista a mano de H3 no se corrió así (el guion usa sus funciones); el texto lo dice.
