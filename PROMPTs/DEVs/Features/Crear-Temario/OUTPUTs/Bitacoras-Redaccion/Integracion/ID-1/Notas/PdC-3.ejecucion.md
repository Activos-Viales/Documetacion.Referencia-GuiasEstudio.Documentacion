Método: constructor de PdC (despacho 1157, rol 2; V-QA), fase 1157
Fecha-hora: 2026-12-09T20:16-03:00
Quién: constructor de I4 y PdC-3

# PdC-3 · Autor sin suplantación · ejecución

**Estado: corrido, rc 0.** Salida en `RG/Integracion/Pruebas-De-Concepto/PdC-3-Autor-Sin-Suplantacion/SALIDA.md`.

| Corrida | Turno | Resultado |
| --- | --- | --- |
| `pruebas/probar.sh` en el servicio `integracion` de ID-1, con I4 arriba desde cero | 1429 (el del compose de I4) | 1: modelo malo, 4 de 4 en rojo; 2: prueba débil contra el malo, verde; 3: ID-1 tal cual + nivel 1 con autor falso, 5 verdes |

**Forma** (la de la 1156): `PdC-3-…/` con `.slnx`, `tests/`, `pruebas/probar.sh` y `SALIDA.md`. Sin `compose.yaml` propio: usa la base del sistema de ID-1 y su servicio `integracion` (un solo compose, un solo turno, como pide el despacho).

**Qué compone, por ruta y sin copiar:** `AutorDelCompromisoTests` y `ApiConBase` de ID-1 (I4), contra la API de ID-1. Propio: `ModeloMalo.cs` (un `IStartupFilter` lee el `autor` del cuerpo y un `IAutorActual` lo usa; sólo dentro de la prueba), `PdC3Tests.cs` (`ElModeloBueno`, `ElModeloMalo`, `LaPruebaDebilContraElModeloMalo`, `ElNivel1ConAutorFalso`).

**Decisiones técnicas (se avisan):**
1. **El rojo es un modelo malo inyectado en la prueba**, no un cambio en el código de ID-1 con `sed` (como en PdC-2): el despacho pide «un endpoint que toma el autor del cuerpo», y así el mismo binario de ID-1 corre en las corridas 1 y 3.
2. **La prueba débil corre y pasa contra el malo**: es la evidencia de «qué la pasaría sin validar» (NI §6), no una afirmación.
3. **El 403 del nivel 1** lleva en el cuerpo el nombre de la cuenta de carga y cuenta filas antes y después.
4. La pata QGIS (EJ-N9.4) queda A CONSTRUIR (I6), dicho en `SALIDA.md` §3.

**Para el escritor del caso:** el `README.md` de PdC-3 es tuyo (rol 4); la tabla «qué la pasaría» está en `SALIDA.md` §2. Al correr `AutorDelCompromisoTests` también corre la clase base dentro del ensamblado de PdC-3; `probar.sh` filtra por clase.

**Para la presidencia:** la carpeta queda fuera del `git add` del etiquetador (sólo `ID-1-…`): sin commit.

**Encendido:** corrió dentro del compose de I4; `down -v` al final: 0 contenedores `guias-` y 0 volúmenes `guias-id1-`.
