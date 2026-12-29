Método: aplicación de la revisión (carta 014, §3.3)
Fecha: 2026-12-08
Quién: aplicador de la LG-05
Entrada: `Revision.md` (H1 a H6) sobre la versión 1.0 · Salida: versión 1.1

# Aplicación de la revisión de la LG-05

| # | Nivel | Decisión | Qué se hizo y dónde |
| --- | --- | --- | --- |
| H1 | P2 | **Aplicado** | `BAJ` va de `P9-A` a `S1`: corre a y = 940, baja por x = 300, rodea el paso 0 y entra arriba del paso 1. El 0 no, porque vale para todo el proyecto. El cruce con la vuelta 2 no se puede evitar, porque la vuelta encierra los pasos 1 a 4d. Por eso se marca con un puente en (714, 1290), con `cruces` en la conexión. El encabezado del ciclo empieza en x = 360 para dejar pasar la bajada. |
| H2 | P2 | **Aplicado en parte** | No se tocan las pastillas que fija el concepto. La placa de la bajada suma «· sale del Sprint Backlog», y el `LEEME.md` lo declara en «Frente a la hermana LG-03». **Queda para la coordinación de trazados:** sumar la 11 a la banda, o llevar la rama SDD de LG-03 a la 9. Esta carta no autoriza a escribir en `Coordinacion-Trazados.md`. |
| H3 | P2 | **Aplicado** | El recuadro del ciclo lleva borde `carrilC` a trazos «22 12», y la bajada es azul a trazos, como el trazo `sdd` de LG-03. En la leyenda: «azul a trazos = SDD (guía 5)». |
| H4 | P3 | **Aplicado** | `S1-A` dice «Notas de una página, con fuente», el texto de `ART` L1089. El Trazado (L172) sigue diciendo «Notas de Research»: el aviso va abajo. |
| H5 | P3 | **Aplicado** | La leyenda tiene ahora diez símbolos, en dos columnas, en 2360,2805 – 4841,3251. Se sumaron «cartel verde = la pregunta que abre» y «flecha horizontal = lleva al paso siguiente», que tiene un trazo más fino que la vuelta. |
| H6 | P3 | **Aplicado** | Cada paso tiene una flecha corta, de `Sx-P.tb+18` a la pastilla. `tb` es una expresión nueva: el pie del último renglón. Las cajas bajan 100 px (a 2100, y a 2084 en Build) y los carriles ganan alto: Persona pasa de 280 a 310 px y Asistente, de 264 a 284. |

**Por arrastre.** Con la leyenda más grande, el pie pasa a dos renglones. El salto de renglón reemplaza el «·» del elemento 20, y el inventario lo controla en dos fragmentos. La nota, el pie y el rótulo subieron entre 40 y 60 px.

## Generador y verificador

- `lg05.py` suma la expresión `ID.tb`, los puentes (`cruces`), las flechas del color de su trazo y los íconos `sdd`, `eje_h` y `flecha_v`.
- `verificar_lg05.py` suma:
  - el control 12, de cruces: dos trazos que se cortan necesitan el puente marcado;
  - las 8 flechas pregunta → artefacto, entre las conexiones que se exigen;
  - el destino `BAJ` → `S1`;
  - los literales nuevos del inventario.
- **R2 y R4:** se probaron cuatro daños en una copia fuera de la carpeta, y los cuatro dieron rojo:
  - la bajada sin puente: cruces 1;
  - la bajada al borde del ciclo: conexiones 1;
  - sin la flecha del paso 2: conexiones 1;
  - «Notas de Research»: inventario 1.

## Resultado

- **Verificador: verde** en los 12 controles y en lo privado. Son 128 formas, 119 renglones y 28 trazos.
- **Render con la regla 5:** 1,31 s el de impresión (4961 px) y 0,61 s el de pantalla (2400 px).
- **Miré el PNG de pantalla y dos recortes nuevos:**
  - `recortes/apl-bajada-cruce.png`: el puente se ve como un corte en la vuelta 2, y la flecha azul entra en Research;
  - `recortes/apl-leyenda-rotulo.png`: todo el texto se lee.
- **Lo que queda a la vista:** la bajada corre a 50 px del borde superior del ciclo, y los dos son azules a trazos. Se distinguen por el grosor (10 contra 5) y por la punta de la flecha.

## Avisos fuera de esta carpeta (no se escribieron)

- **Trazado G5 L172:** cambiar el artefacto del paso 1 a «Notas de una página, con fuente», según `ART` L1089.
- **Coordinación de trazados:** decidir de qué pastilla sale la rama SDD, la 9 o la 11. Es un cruce LG-03 ↔ LG-05 (H2).
- **LG-03:** si su revisión cambia una pastilla de la banda o el estilo `sdd`, la LG-05 los repite.

Sigue: revisión de quien pidió.
