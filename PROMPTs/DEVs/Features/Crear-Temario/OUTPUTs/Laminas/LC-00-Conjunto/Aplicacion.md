Método: aplicación (carta 040, §3.5) · 2026-12-08 · aplicador
Insumos: `Revision.md` (H1 a H14), `LC-00.def.json` 1.0, `Generadores/`, `insumos/`, el despacho (AJ-8, AJ-9, AJ-10; AJ-5 diferido).

# Aplicación de la revisión a LC-00 (1.0 → 1.1)

## 1. Resultado

- **Verificador: verde en los diez controles** y en lo privado: 291 formas, 437 renglones, 31 trazos y 180 elementos de inventario.
- **Los tres controles nuevos (H13) se probaron contra la 1.0** y dan rojo donde la revisión vio el defecto: 4 en `sobre` (G2, G3 y G5), 18 en puertos (C6-2, C6-3 y C8 con 1 px visible) y 8 en decoraciones (I0 a I7). En la 1.1 dan verde.
- **Render con la regla 5:** 2,7 s la impresión (7016 px) y 0,9 s la pantalla (2400 px).
- **Recortes de control:** `recortes/apl-01` a `apl-07`.
- **Despacho:** AJ-9 sigue en N1 y AJ-8 en N3. AJ-10 sigue en G6, ahora en tres renglones y con los tres proveedores: servidor Ollama local, Gemini en su nivel gratuito y Claude por API. AJ-5 no se dibuja. No se tocó nada fuera de los archivos autorizados.

## 2. Hallazgo por hallazgo

| H | Nivel | Decisión | Qué se hizo |
| --- | --- | --- | --- |
| H1 | P1 | Aplicado | Pasillos de la columna 2 de 42 a 90 px. Puertos de radio 11 con trazo de 4 (antes 18 y 5). RL-2 baja por x 2690 y RL-3 por x 2740, así que los puertos no se pisan, y RL-3 sigue derecho de G4 a G6. Ahora quedan 64 px de trazo a la vista (`apl-01`, `apl-02`). El lugar salió de la franja izquierda (de 450 a 360 px), sin achicar G1 (A19) |
| H2 | P2 | Aplicado | Patrones de período corto: RL-2 `24 12` (36 px) y RL-3 `14 6 3 6` (29 px). Cada tramo lleva una punta de sentido, de → a, en la mitad del segmento más largo. Hay placas RL-2 y RL-3 en los dos pasillos. RL-3 pasa a `#4A8FD6`: en gris medido sobre el PNG da 133, contra 82 de RL-1 (antes 101 contra 82) y 169 de RL-2. Contra el fondo da 3,17:1, y las placas RL-3 llevan texto en tinta (4,66:1). C4 y C5 quedan sin placa (A23) |
| H3 | P2 | Aplicado, ampliado | La revisión vio G3 y G5. El control nuevo encontró también G2 («de» tocaba N6). Las insignias pasan a 80 × 56 y quedan enteras sobre el techo en G1, G2, G3 y G5. En G5, un aire extra (`COL3-AIRE`) deja 120 px entre los paradores y la ciudad, y la columna 3 pasó de 40 a 60 px entre elementos (`apl-05`, `apl-07`) |
| H4 | P2 | Aplicado | La franja del mojón ahora es gris secundario y va debajo del texto, a 5–14 px de la base. El mojón tiene cabeza 40 y pie 14 (`apl-03`) |
| H5 | P2 | Aplicado | Las unidades están en N6 y N9 («6 unidades» y «5 unidades», en negrita): la cuenta cierra en 65 + 6 + 5 = 76 |
| H6 | P2 | Aplicado, segunda opción | El pie de G7 dice «Fuera de las rutas RL-1 a RL-3», que surge de las rutas del inventario §6. Se quitaron E5 y PdC-8, porque el inventario no los asigna a la guía 7. La primera opción («se relaciona con…») también afirmaba un vínculo que no está en el inventario |
| H7 | P3 | Aplicado | Barra: «… · orden · botones». Grilla: «… · paginado · asistentes» |
| H8 | P3 | Aplicado | La etiqueta 2.1 «AJ-7 · el asistente, en el panel ←» va entre AJ-4 y AJ-10. AJ-10 baja a tres renglones con el texto completo del despacho (A6 revertido) |
| H9 | P3 | Aplicado | El renglón de unidades lleva el núcleo: N5, N7, N11, N8, N12 y «N13, nuevo». Se sumó N8 en G5, que la revisión no pedía, por coherencia |
| H10 | P3 | Aplicado | Siglas nuevas: IA, SDK, REST («estilo de API web», sin introducir HTTP) y V2 («versión 2»; V2 está en el inventario, por eso se explica y no se cambia). Se sumó GPS, que aparece en G7 sin explicar |
| H11 | P3 | Aplicado | La insignia de la leyenda es la placa chica con «N6» adentro, como en la red (`apl-06`) |
| H12 | P3 | Aplicado | Rótulo con `pad` 20. Entra en dos renglones porque «Leyenda» pasó a la fila de RL-4 y RL-5 (A20) |
| H13 | P3 | Aplicado | Tres controles nuevos en `verificar_lc00.py`: (8) lo `sobre` no toca renglones ajenos; (9) cada tramo deja 40 px o más visibles fuera de los puertos, y los puertos no se pisan; (10) ninguna decoración interna cruza el texto de su forma. El 10 lee lo que anota el dibujo (`L.decos`) y no una copia de la geometría. El texto «2.1» ahora se mide contra el rectángulo inscripto en el rombo, a la altura de la cifra |
| H14 | P3 | Aplicado con apartamiento | Los carteles no llevan poste (se eligió la opción «ninguno»; en la leyenda, el cartel tampoco). Esto devuelve 12 px por cartel. El rombo queda en 140 × 100 y no en 150 × 100 (A22): «2.1» deja 8 px por lado y lo comprueba el control 2 |

No se rechazó ningún hallazgo. H3 y H9 se ampliaron, y en H6 y H14 se eligió una de las opciones que daba la revisión.

## 3. Cambios en el código

- **`lc00.py`:**
  - puertos parametrizables por estilo (`puerto_r`, `puerto_sw`);
  - punta de sentido (`sentido`, `flecha_*`);
  - rombo parametrizable (`rombo_w`, `rombo_h`, `rombo_dx`), compartido por el texto y el dibujo;
  - franja del mojón por parámetro (`franja`, `franja_color`);
  - texto en la insignia de la leyenda;
  - registro `decos`, y `puertos()` para el verificador.
- **`verificar_lc00.py`:**
  - los controles 8 a 10;
  - el inventario al día con N5 a N13, AJ-7 en G6, las unidades de N6 y N9, el nuevo pie de G7, AJ-6 completo, las siglas nuevas y las siete placas RL.
- **`LC-00.def.json`:** versión 1.1.
- **`LEEME.md`:** zonas, verificación, control de cambios y los apartamientos A19 a A23.

## 4. Qué se entiende primero (relectura de la 1.1)

Se ven el título, las siete ciudades y, ahora, las rutas: el rojo, el ámbar y el azul se siguen de ciudad en ciudad, con su sentido y su placa en cada pasillo. Después aparecen el método a la derecha y el caso abajo. **Queda para quien pida:** C4 y C5 no llevan placa (A23).
