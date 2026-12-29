# 1846 · texto (Revision-Texto.md)

Mar 15/12 21:45. `RG`: `construccion/2.2`, `47cf7ac`, status vacío al empezar (después aparecen README.md y SALIDA.md de EJ-N12.27: del agente del ejemplo, no míos). Respaldo en `scratchpad/g6emb-respaldo/1846/texto/`. `U` = `Guias/06-Capa-IA/U-N12.4.md`.

**P1-1 aplicado.** `U` L728→L731 «vacío cuando ningún fragmento tiene evidencia»; L754→L757 «Respuesta: sin evidencia, vacío»; L756→L759 agrega que una no respondible con evidencia no se garantiza y se mide (T-N12.6.1), 0 de 6 (`SALIDA.md` L296, paso 4); L923→L932, la pregunta separa «sin evidencia» de «no la contesta el manual».

**P1-2 aplicado.** L784→L791: ya no dice «la gana»; código para términos, sinónimo para coseno, «cuál acierta se mide». Nuevo «Qué mirar en t01» L896: términos FL-1 y FL-3 en 5.45 (id), coseno FL-3 primero, fusión 1/61 + 1/62 en los dos, decide el id (`ListaPorTerminos.cs` L46, `FusionRrf.cs` L35; `SALIDA.md` L66-L69).

**P2.**
1. Aplicado. `Piezas/Anexos/Glosario.md` L228: sin «(60)» ni «desde 1» fijos (los declara cada motor); «*No es:* promediar puntajes, que mezcla escalas distintas».
2. Aplicado. L776→L779-L781: pregunta y respuesta; las tres pistas que nombraban «Cómo se mide» (L926-L930→L935-L939) remiten al sexto bloque de la parte 2.
3. Aplicado. L512: «Si el diseño prevé seguir por términos sin modelo, una prueba lo fija (cómo se arma, en T-N12.4.5)».
4. Aplicado, con un rechazo. L527: «los demás temas» (U-N12.5 a U-N12.8 citan `19fa5b9`: 27 líneas) y que desde §8.8 la numeración choca (comprobado en el clon de Lab-Documentos: §8.8 «Aplicación por escenario» en `19fa5b9`, «Vectores en memoria…» en `9572a63`); «de la 1.3.0» en L543, L558 (§8.11), L618 (§8.10), L743. Temario L1245: «§8.3 de la 1.3.0». **Rechazado** en el primer elemento de cada paréntesis (§8.1 de L1245, «§8.3, L1713» de L1246): `temario.py` borra «`AIL` §n» y dejaba a la vista «( de la 1.3.0;» (probado con `limpiar`); §8.1 a §8.7 son las mismas secciones en las dos revisiones, sólo cambia la línea, que la limpieza también borra.
5. Aplicado (se saca). L620: sin «la 10.11.0 está publicada desde el 2026-10-14».
6. Aplicado. L645→L644-L649: orden completa, con `--network ej-n12-27-almacen_default` (`compose.yaml` L11, README L52). «Sin puerto publicado» de `SALIDA.md` L10: queda para quien aplica el ejemplo.
7. Aplicado. `00-Como-Leer.md` L123: sin modelo, `--guion` con las dos listas; sin modelo y sin guion, sólo términos (README L26, L34).
8. y 9. Sin cambio (D20; CHANGELOG del armado).

**Control.** V1 y V2 en memoria sobre las líneas agregadas de los cuatro archivos: 0 y 0. No toqué `RG`, el CHANGELOG ni la carpeta del ejemplo.
