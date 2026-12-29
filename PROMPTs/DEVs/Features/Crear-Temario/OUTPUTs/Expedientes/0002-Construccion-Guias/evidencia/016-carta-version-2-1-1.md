Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T20:43-03:00
Quién: presidencia de la mesa

# Carta — la versión 2.1.1 del temario: erratas y decisiones de quien pidió (fase 1186)

**Qué es.** Quien pidió aprobó la etapa 0 el 2026-12-08 a las 20:41: «y esta aprobada la fase, que empiece». Antes del piloto, esta fase lleva a `ART`, a los trazados y a las notas del Plan dos cosas: las erratas que encontró el trazado y las decisiones de quien pidió. Así el piloto mide sobre los textos finales. Es una 2.1.1: **corrige y asienta, no rediseña.**

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3. Además:
- `BR/` = `CT/OUTPUTs/Bitacoras-Redaccion/`;
- `TR-<pieza>` = `BR/Guias/<carpeta>/Trazado.md`;
- `COORD` = `BR/Guias/Coordinacion-Trazados.md`.

## 1. Lo que se aplica

### 1.1 Decisiones de quien pidió (8/12)

**P1** (P-ENM-D.2, 20:41), literal: «no te interesa de que lenguaje los pasantes vienen, te deje que son noveles, por tanto tienen conocimientos basicos de c#. seguramente inyección de depdencias no conocen, tal vez conozcan algo de inyección de java spring, y tal vez sepan algo de reac, y nocreo que mas».
- En `ART`, T-N1.10.8 deja de ser una tabla de varios entornos. Parte de C# básico y de alguien que no conoce la inyección de dependencias.
- El único contraste es la inyección de Spring en Java, con fuente oficial y fecha. A lo sumo, una nota para quien conoce algo de React.
- Se actualizan TR-G1 y la pregunta P-ENM-D.2 de §10, que pasa a respondida.

**P2:** `Plantilla-Plan-De-Pruebas.md` pasa a la guía 2, la del tema dueño T-N5.7.1. Se cambia en `ART`, donde lista las plantillas; en TR-G2 y TR-G3; y con una nota fechada en `PLAN` §5.3.

**Devolución 0002** (folio 003 de `EXP2`): P-N13.2 y P-N13.3 pasan a respondidas en `ART` §10.
- La guía 7 suma el apartado «Si encontrás una falla o tenés una duda», con marcadores para las direcciones. Se agrega en TR-G7 y como una línea en `ART`.
- Los fundamentos citan los conocimientos de UICascaron cuando existan, y desde ya `Knowledge-App-Hibrida-OTA-Offline-First`.

**U-5** (consulta 44, en la bitácora de las 20:3x).
- La app de plantilla de UICascaron no trae receptor propio: lo toma al compilar, con `FcReceptorUrl`.
- Sus rutas son `POST {receptor}/acciones/{accion}`, `POST {receptor}/respuestas` y `GET {receptor}/referencias/{conjunto}`.
- Un endpoint de ASP.NET Core con esas rutas reemplaza al receptor.

Se asienta en `ART` §10 y en TR-G7, en EJ-N13.14.

**La guía 7, partida** (folio 003): TR-G7 §8 dice qué escribe la fase 1155 (G7-a) y qué la 1180 (G7-b).

### 1.2 Erratas (`COORD` §3, punto 4; TR-G7 §9; folio 004 §3)

| # | Errata | Dónde |
| --- | --- | --- |
| E1 | «E3» en las guías 3 y 5: ninguna usa E3. Lo único que la 3 toma de N9 es U-N9.1 y U-N9.2, para T-N7.3.2 | `ART` §4.1.1; TR-C-MAP (la L66 contradice la L157) |
| E2 | «Historias, diccionario y matriz se aprenden a producir en la guía 3»: sólo las historias. El diccionario es de U-N2.1 y la matriz, de U-N3.4 | `ART` §4.3.1; `BR/01-Marco-De-Referencia/Marco-De-Referencia.md` §8 |
| E3 | RL-6 sin las guías 3 y 5: suma, como remisión de U-N13.8, U-N7.3 y U-N7.5 (variante B) y U-N8.2 a U-N8.4 (variante C) | `ART` §4.3 (RL-6) y su nota en `PLAN` §4.3 |
| E4 | Los E\* de N13: «la misma forma que las demás» y «no se copian» no caben juntas | `ART` §6. Aplicás la salida que propone TR-G7 §9, si se sostiene |
| E5 | El contraste tradicional frente a SDD: EJ-N8.10 frente a EJ-N8.12 | `ART` §5.5 y §6, según TR-G5 §9 |
| E6 | T-N1.5.3 y T-N5.2.1 con preguntas casi iguales: la de T-N5.2.1 tiene que identificar lo suyo | `ART` §5.2, según TR-G2 §4 |
| E7 | U-N6.4 y U-N6.5 piden N2, N3 y N4. Rige `ART`; `PLAN` dice N1, N3 y N4 | Nota fechada en `PLAN` §6.3 |
| E8 | El dueño de la definición de terminado es T-N5.6.3; `PLAN` §3.5 dice T-N7.5.3 | Nota fechada en `PLAN` §3.5; y en TR-G5, si remite mal |
| E9 | El ciclo U-N9.5 → U-N4.8 → guía 7 → U-N9.5 | Aplicás la propuesta de TR-G7 §9 sólo si no obliga a escribir N9 después de la 7, porque N9 va antes de la guía 3. Si lo obliga, U-N9.5 conserva U-N4.8 y la apertura de U-N9.5 lo declara. Decidís con la evidencia y lo dejás escrito |
| E10 | TR-G5, en la L172: «Notas de una página, con fuente» | TR-G5 |
| E11 | En qué paso leen el complemento de mapas RL-1 y RL-2 | `ART` §4.3, según `COORD` y TR-C-MAP |

### 1.3 Lo que no se aplica acá

Las decisiones sobre láminas (P3 estratos, P4 sólo disciplinas, P5 unificar el artefacto) y la rama SDD de la LG-05 van a la fase de las láminas como pizarra (1187).

## 2. Los roles

### 2.1 Aplicador

Verificás cada punto contra su fuente y lo aplicás con Edit en `ART`, en los trazados nombrados, en `MR` y en `PLAN`, sólo con notas fechadas «Actualización 2.1.1 (2026-12-08)». Si un punto no se sostiene, lo rechazás con motivo. Además:
- **En `ART`:**
  - la versión pasa a **2.1.1**;
  - la fila «Estado» sigue en APROBADO CON DEUDA y suma «2.1.1: erratas y decisiones de quien pidió (fase 1186)»;
  - §12 suma la fila 2.1.1.
- **Los ids existentes no cambian** y no se agregan temas. El apartado de fallas es una sección de un tema existente, la que diga TR-G7, no un tema nuevo.
- **En cada trazado que cambies,** una fila «1.3 · 2.1.1» en su «Control de cambios».

Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md`, de 6.000 caracteres como máximo, con una tabla: punto, verificación, decisión, archivo y sección. Tu texto final tiene 3 líneas como máximo.

### 2.2 Verificador

Comprobás, sin editar:
- que cada punto de §1 esté aplicado o rechazado con motivo, mirando el texto;
- que los ids de `ART` sean los mismos que antes: compará con `git diff --no-index` contra `CT/OUTPUTs/Bitacoras/Integracion-21/ART-2.1.copia.md`, la copia previa, y con `grep -o 'U-N…\|T-N…\|EJ-N…' | sort -u`;
- que nada privado haya entrado;
- que el Plan conserve su texto aprobado y sólo sume notas.

Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Verificacion-2-1-1.md`, de 4.000 caracteres como máximo. Termina en «VERDE» o en «ROJO: …». Tu texto final tiene 3 líneas como máximo.
