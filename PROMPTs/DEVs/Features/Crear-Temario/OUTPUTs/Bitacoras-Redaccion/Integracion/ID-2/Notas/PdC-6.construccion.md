# PdC-6 · Construcción (constructor de PdC-6, 1158, punto 4)

9/12, de 22:36 a 22:51. Con `id1-i2` (B) e `id2c-i2` (C), como pide el despacho.

## Qué dejé en `RG/Integracion/Pruebas-De-Concepto/PdC-6-Dos-Metodos/`

- `pruebas/`: `correr.sh` (todo), `caja-negra.sh` (el contrato de EJ-N3.6 por HTTP), `cotejar-contrato.py`, `calibrar-cotejo.sh` (el rojo), `cotejar-esqueleto.sh`, `leyo-a-b.sh` y `con-token/curl`.
- `compose.c.yaml` (puertos de C por variable) y `SALIDA.md`. El `README.md` es del punto 5.

## Turnos (prioritario 2/4, tarea 189, «1158 PdC-6»)

Los tres, activos al pedirlos y cerrados como `terminado`:

| Turno | Horario | Corrida |
| --- | --- | --- |
| 1488 | 22:41:58 a 22:43:43 | 1.ª: defecto mío en `caja-negra.sh`. Usé el mismo código en dos altas: en B, el alta sin token entró y las siguientes dieron 422 «ya existe», en cascada. Además, el token de C salió impreso en el registro del scratchpad. Lo tapé; nada llegó a `RG/` |
| 1489 | 22:44:24 a 22:47:59 | 2.ª: la API de C no contestó en 60 s. Subí la espera a 300 s y sumé su registro. Causa: SIN VERIFICAR |
| 1490 | 22:48:21 a 22:49:13 | 3.ª: es la de `SALIDA.md`. C contestó a los 2 s |

## Resultado (`SALIDA.md` §2)

- **Esqueleto** (`id2c-i1` contra EJ-N1.11): igual, 10 proyectos y 10 referencias.
- **El cotejo del contrato:** se vio en rojo una vez, con una copia en una carpeta temporal y `/api/tramos/{id}` cambiada.
- **C contra el contrato de EJ-N3.6:** las 3 operaciones del tramo tienen otra ruta. Con el mapa declarado, hay 34 diferencias más en la spec y 36 en el documento servido.
- **`probar.sh` de ID-1:** B, 34 bien; C, 4 bien y 30 MAL.
- **`caja-negra.sh`:** B, 16 bien y 6 MAL (5 sin 401; 1 acepta un número como texto); C, 3 bien y 19 MAL (todo 404).
- **Las «bien» de C pasan con un 404:** están marcadas para que no cuenten.

**Lo que establezco:** con estas etiquetas, la misma vara no cuenta defectos de comportamiento de C, porque el eje del contrato no quedó fijo.

**«¿Leyó a B?»** En `RG/` hay 4 carpetas y 46 archivos: 0 coincidencias. Fuera de `RG/` busqué los mismos términos en los 35 `.jsonl` crudos (`scratchpad/id2c-1158-aux`, `sdd-1153-aux` y `-aux2`), con las llamadas a herramientas: 0 archivos con algún término. Es una búsqueda por texto: «en lo leído no aparece».

## Para la presidencia y para el punto 5

- **Propuesta:** una pasada de `caja-negra.sh` con un mapa declarado de rutas y campos contra C. Es lo único que daría defectos de comportamiento comparables. No la corrí: el despacho pide las mismas pruebas.
- **La etiqueta `id2c-i5`** (`025baa0`, 22:34) apunta a «las sesiones de la spec 002». `ID-2C.004` dice que i5 (HC-9) no se construyó. El etiquetador tiene que revisarla.

## Al terminar

- `docker ps -a` y `docker volume ls` con `name=guias-id2`: 0 y 0.
- Las imágenes `tramos-*:pdc6` y `guias-id2c-*`, borradas.
- La carpeta de trabajo (`scratchpad/pdc6/trabajo`), borrada. Quedan los registros y `turno-pdc6.sh`.
- Sin commit ni etiqueta.
