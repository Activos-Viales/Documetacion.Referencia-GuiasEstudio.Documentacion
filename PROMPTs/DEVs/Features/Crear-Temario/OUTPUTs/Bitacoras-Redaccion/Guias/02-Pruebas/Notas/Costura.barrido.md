Método: barrido, sin cómputo (carta 039 §3; despacho 1328), 8 capítulos y frontmatter · 2026-12-09 21:5x

# Costura · barrido de la guía 2

**Veredicto: OBSERVADA.** Las remisiones están bien. Quedan EJ-N5.12 desfasado de EJ-N5.7, dos BLOQUEO y un frontmatter atrasado.

## 1. Remisiones por id

Script con cercos (``` y ~~~); no queda ningún cerco abierto.
- 32 anclas propias, ninguna repetida; cada `##`/`###` U-/T- tiene su `<a id>`.
- 605 enlaces `](#…)`: 192 van a otras guías (todos existen y llevan `<!-- etapa 6 -->`) y 27 a `mr-*`/`cde-*`, que existen en `Marco-De-Referencia.md` y `Caso-De-Estudio.md`, marcados. Ninguno roto.
- Todo U-, T- y EJ- en prosa existe en `ART` o en `RG/`. EJ-N5.5 y EJ-N6.13 son E (laboratorio); EJ-N6.13 se define en U-N6.6.

## 2. Frontmatter

Existe. `traces` coincide con lo escrito: 8 U, 24 T en el orden de los capítulos (T-N5.5.4 antes de T-N5.5.2) y EJ-N5.1 a EJ-N5.14 (10 carpetas en `RG/Ejemplos/02-Pruebas/`, más los E). **Atrasado por la 1328** (lo corrige quien cierre; no es de este rol):
- `confidence` dice que correr EJ-N5.3 en `59399ba` queda SIN VERIFICAR. G2-b lo corrió: 22/22, y 2/22 en rojo con la falla.
- `sdk_validado` no nombra el SDK 10.0.405 de esa corrida (U-N5.5 L95), y dice que la matriz de EJ-N5.12 está «A CONSTRUIR, se completa en la guía 5». U-N5.8 L23 ya remite a EJ-N8.9 (revisión G2-c).

## 3. Alarma de largo (carta 026, línea 13)

Hay 24 secciones `###`, medidas en caracteres hasta el próximo `##`/`###` fuera de código. La mediana es 20.269. **Más de 30.000 (8)**, para la cohesión:
- T-N5.7.2 58.351
- T-N5.4.2 56.287
- T-N5.3.1 48.678 (+2.671 por la frontera 400/422 de la 1328)
- T-N5.6.1 43.546
- T-N5.5.1 42.969 (con la decisión 3 de la 1221, unos 36.700)
- T-N5.4.3 38.783
- T-N5.4.1 32.591
- T-N5.6.4 31.418

Las cifras de `Pendientes-Presidencia-G2.md` quedaron viejas en T-N5.6.1 y T-N5.4.3.

Con menos de 11.000: T-N5.6.2 (10.748) y T-N5.1.3 (8.896). Con cinco definiciones: T-N5.2.2 (decisión 4 de la 1149).

## 4. Lo que queda en el texto

- **EJ-N5.7 → EJ-N5.12** (G2-a, G2-c): `TramoIncompletoTests.cs` tiene 2 pruebas. U-N5.8 (L182, L379, L394, L410 y L452), el README de EJ-N5.12 (L65) y su `SALIDA.md` todavía nombran `Un_tramo_sin_codigo_no_tiene_ruta`, y T-N5.8.2 la usa como «falso verde real». Hace falta la corrida y que la presidencia decida en qué se apoya T-N5.8.2.
- **BLOQUEO 1481:** las fallas A, B y C de EJ-N5.9, y el filtro `Historia=HC-2` (U-N5.6 L778 y L1217).
- **BLOQUEO 1472:** EJ-N5.13 `SALIDA.md` L838 (H-11) y la 2.ª corrida limpia del paso 10b de EJ-N5.8.
- **Bitácora en una salida copiada:** U-N5.6 L1177 dice «fase 1328 sin commit». Se va con la corrida que destrabe la 1481, si se pone el hash del commit de cierre.
- Quedan 14 SIN VERIFICAR, todos con su motivo: van en la sección de la guía 2 de `COH/Corridas-Pendientes.md`. Los «A CONSTRUIR» de T-N5.2.3 (U-N5.2 L483, L520 y L554) son legítimos: lo declara el trazado. U-N5.7 L1065 es una cita de `ART`. No queda ningún «pendiente de corrida» ni comentario a la presidencia.
- **INFRA:** queda el volumen `guias-g2b-n58_datos`, que el daemon da «in use» por un contenedor a medio crear. No hay contenedores ni redes `guias-g2*`.
- EJ-N5.11 sigue fuera de `Ejemplos/README.md` y de `Ejemplos.sln`. La frontera 400/422 sólo tiene respaldo en `Notas/`; la propuesta es un paso 13 en la `SALIDA.md` de EJ-N3.3 (guía 1).

## 5. A la cohesión (1163)

- **Paráfrasis:**
  - T-N5.2.1 frente a T-N1.5.3, la misma pregunta (`ART:L667` y L921; `Trazado.refutacion.md` H-9);
  - T-N5.2.2, que se lea en orden y sin paráfrasis (decisión 4);
  - en T-N5.7.2, los archivos copiados enteros se pueden remitir por ruta.
- **Un solo cambio:**
  - la marca `EJ-Nx.y (<marca>, guía n)` en las guías 2 a 7 (decisión 1);
  - U-N5.1 llama «prueba» al método (U-N5.6 H4);
  - «las mismas cuentas» frente a la base con dos roles (U-N5.4 L120, L1399 y L1841);
  - «SIN CORRIDA» en U-N5.4 L1721, cuando la variante ya corrió en la 1221;
  - «101 pruebas en verde» en U-N5.6, parte 6, cuando la corrida vigente da 102.
- **Erratas a la 2.1.3:**
  - fila E1 de U-N5.4: no va, queda con HC-8 (decisión 3);
  - `ART:L910`, sin U-N2.5 ni U-N3.6 (`Trazado.md` T-1);
  - `ART:L938`: «la versión local en .NET 10» A CONSTRUIR, pero EJ-N1.11 ya la trae (U-N5.7, nota 5);
  - la suite Appium del laboratorio, sin id (U-N5.5, nota 2).
- **Propuestas de G4 sin aplicar:**
  - las preguntas guía de T-N5.1.3 (rótulos en negrita; G4 de U-N5.1 sin cambio);
  - la pregunta nueva del H-4 de U-N5.4, la plantilla con «Origen» y el H-4/H-5 de U-N5.5 (decisiones 2 a 4 de la 1221).
