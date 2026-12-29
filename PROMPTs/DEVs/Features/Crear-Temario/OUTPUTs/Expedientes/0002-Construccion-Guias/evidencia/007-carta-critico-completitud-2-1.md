Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T16:46-03:00
Quién: presidencia de la mesa

# Carta — crítico de completitud de la versión 2.1, contra la revisión de quien pidió (fase 1134)

Sos **el crítico de completitud** del temario 2.1. Tu pregunta es una sola: **¿está todo lo que quien pidió ajustó en su revisión, y está bien puesto?** No corregís: hallás.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3.

## 1. Insumos

- `ART` 2.1, por secciones.
- `REV`, entero.
- Los cuatro documentos 1.1 de la fase 1133 y sus informes de aplicación, en lo que necesites.
- Los informes de la integración en `CT/OUTPUTs/Bitacoras/Integracion-21/`: `Integrador-Estructura.informe.md`, `Redactor-Bloques.informe.md` e `Insercion.constancia.md`.
- La copia de la 2.0, para `diff`: `CT/OUTPUTs/Bitacoras/Integracion-21/ART-2.0.copia.md`.

## 2. Qué revisás

1. **Cada ajuste,** de AJ-1 a AJ-10:
   - dónde está en `ART` (sección y línea) y si cumple el literal de `REV`;
   - AJ-5, diferido y sin entrar;
   - AJ-8 (a), AJ-9 y AJ-10, como decisiones de quien pidió;
   - el gateway, sólo como idea; MyAI, sin abrir.
2. **Lo que se perdió.** Con `diff` contra la 2.0 y con `grep -o 'U-N[0-9.]*\|T-N[0-9.]*\|EJ-N[0-9.]*' | sort -u`, comprobá que ningún id de la 2.0 desapareció sin una decisión que lo diga.
3. **Las piezas sueltas:**
   - marcas o «[CUENTA 2.1]» que quedaron;
   - cuentas que no coinciden con `grep`;
   - siglas sin definir;
   - anclas del índice rotas;
   - encabezados duplicados;
   - numeración de §5 que no sigue;
   - bloques sin cerrar.
4. **Lo privado:** enlaces a `IA.Knowledge.Base` o a PushDispatch en texto que pasará a las guías, y nombres de infraestructura propia.
5. **No delta** fuera de §12.

## 3. Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Critica-Completitud-2-1.md`, de 10.000 caracteres como máximo:
- la tabla de AJ-1 a AJ-10: dónde está y si cumple;
- hasta **15 hallazgos** (`H-CC21.n`), con su nivel P0–P3, su ancla, su impacto y la dirección de la corrección;
- «Lo que revisé y está bien», tres ítems como máximo.

La última línea no vacía es `Sigue: aplicación final · aplicador 2.1`. Escribís sólo ese archivo. Tu texto final tiene 3 líneas como máximo.
