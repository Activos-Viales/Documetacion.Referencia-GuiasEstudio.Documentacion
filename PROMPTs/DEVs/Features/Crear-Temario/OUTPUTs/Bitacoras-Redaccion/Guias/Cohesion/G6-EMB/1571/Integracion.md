# 1571 · Integración (etiqueta: integrador)

Lun 14/12/2026, 21:00-21:10. Rama `construccion/2.2` comprobada; sin git. Respaldo en `g6emb-respaldo/integrador/`. Regla R0.

## Insertado
- `06-Capa-IA/U-N12.4.md`: T-N12.4.4 en L515-L716 y T-N12.4.5 en L718-L976, tras T-N12.4.3.
- `ART`: Versión 2.2 y Fecha 2026-12-14 (L4-L5); U-N12.4, tres celdas de Diseno §2 (L1219); filas nuevas (L1245-L1246); control de cambios 2.2 (L1863).

## Los [EJ?] (18 en 4.4, 14 en 4.5): ninguno queda
- Árbol, 24 fragmentos (23 fichas), oro 12+12+6, imagen `0.8.7-pg18-bookworm`, `VectorData.Abstractions` 10.8.2, colección por modelo: del README y el código.
- `RegistroDeFragmento` (suma `Titulo`) y `FusionRrf` (clase con `Puntuado` y desempate por id): pegados del código, con L.
- Mensaje de dimensión (`RaizDeBusqueda.cs` L65-L66) y normalización de `ListaPorTerminos` (L7-L17).
- Conector: R0, sin reemplazo; puesto desde 1 (0.032266, paso 3b); filtro en `HybridSearchOptions` (L160-L162) y `--verificar` ok con `conector` (3c); `english`, `plainto_tsquery`, 17/30 distintas.
- Salidas: 55/55, paso 2, falla 3a, `Almacen` 3/3, persistencia 24 filas.
- Paso 4 «de una sola corrida»: tabla, pareada (nada afirmado; mejor 6-1, p=0,125), vacíos 0/6, cosenos solapados, umbral sin calibrar; digest `ac6da0dfba84`, Ollama 0.40.11.
- La orden `-v "$PWD":/src` del borrador no fue la corrida: pasó a la de SALIDA (raíz montada).
- Citas: «repositorio de guías, revisión `02be85b`: `Ejemplos/…/EJ-N12.27-…/`» (HEAD de la rama; el armado la fija). Simulé su regla: las 4 resuelven la carpeta.
- Estilo: URLs con enlace y fechas «consultada el», Fuentes y apertura de `AIL` de 4.5 como en 4.4.

## Cuentas
§5: 98 unidades; 344 temas (antes 342); guía 6, 35 (antes 33).

## Limpieza
Versión pegada a la sección: «§8.8 de la 1.3.0, ancla `c8-8`, L…» y «§14.6 de la 1.3.0, ADR-05, L…». La primera forma (L antes del ancla) dejaba «,,», que RESTO_VISIBLE no ve; la reordené. LIMPIEZA+RESTOS a mano = `limpiar()`: sin restos, sin «.0:», sin `AIL`, paréntesis parejos. Sale «(§8.3; §8.8 de la 1.3.0, ancla `c8-8`; §14.6 de la 1.3.0, ADR-05)» y «(§8.8 de la 1.3.0, ancla `c8-8`)».

## SIN VERIFICAR
Voyage AI y proveedores con clave; el modelo sobre el almacén y la fusión del conector con el modelo; tiempos; el umbral; dónde deja de alcanzar la memoria. `02be85b` no contiene el ejemplo: el commit y el armado lo reemplazan.
