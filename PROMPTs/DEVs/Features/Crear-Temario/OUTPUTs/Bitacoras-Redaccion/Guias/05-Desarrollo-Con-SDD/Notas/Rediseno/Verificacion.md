Método: verificación final del rediseño (carta 028 §3.8, fase 1237)
Fecha-hora: 2026-12-09T10:08-03:00
Quién: verificador

# Verificación del rediseño de la guía 5

**Veredicto: OBSERVADA.** Los cuatro controles de la carta pasan. Quedan tres diferencias de contenido entre la hoja y el temario; no son de forma y no las corregí.

## Los cuatro controles

| Control | Da | Cómo lo medí |
| --- | --- | --- |
| 1. El `TR5` cubre cada tema de `RN8` | Pasa | Los 19 temas y las 5 unidades, con el título y el orden de `RN8` §2; cada tema, en la fila de su unidad (§3) y en `traces`; T-N8.0.2, sólo como retirado. El «qué es · qué no es» no se copia: §3 remite a `RN8` §2 |
| 2. La LG-05E nombra los pasos de la investigación, con sus ids | Pasa | SK-0 a SK-9, en orden, con su comando y «(opcional)» en SK-3, SK-5 y SK-7: en la definición y en el SVG. `SKI` §2 coincide con Spec Kit `v1.4.9` (`docs/reference/agentic-sdd.md:15`, clon local) |
| 3. Nada del SDD propio como estándar; sin puente a Scrum ni equipo | Pasa | Hoja: 0 de Scrum, Sprint, backlog y épica; «equipo», una vez, en la remisión a la guía aparte; la LG-05, una vez, como «otra variante». Trazado: «Sprint», sólo en una negación (§1); el equipo, en la línea de la apertura y la remisión de §4; `DOC-SDD`, sólo como lo que sale |
| 4. Sin infraestructura propia | Pasa | Sin IP, rutas de máquina, URL ni nombres de máquinas o sesiones, en el SVG, los PNG y el trazado. Ollama y los agentes que se nombran son productos públicos |

**El verificador de la hoja:** lo corrí y da verde en los doce controles. Con seis roturas mías (orden, paso que falta, comando, «(opcional)», «Sprint» y «equipo»), dio rojo donde debía las seis veces. No toqué la hoja ni la LG-05.

## Observaciones sobre la hoja

1. **Converge.** La hoja dice «converge verifica contra la spec» (paso 9). `templates/commands/converge.md` no trae la palabra «test»: contrasta el código y agrega tareas, como ya dice T-N8.4.4. Propuesta: «converge contrasta el código con la spec; no corre pruebas».
2. **Las partes.** La hoja corta entre SK-7 y SK-8 («Parte 2, la construcción y las pruebas»); el temario, entre U-N8.3 y U-N8.4, con implement en la parte 1 y «Las pruebas» como parte 2, como las nombra la carta (§3.3). Propuesta: la hoja sigue al temario.
3. **La versión.** La hoja rotula «la versión, fijada» sobre `uv tool install specify-cli`, que no la fija. La forma fijada es `--from git+…@v1.4.9` (`docs/installation.md:31`; `REF` 6).

Ya está en `TR5` §6: la hoja no dibuja la matriz, la firma ni dos de los tres niveles, ni lleva ids de tema.

## Lo que corregí (de forma)

`TR5` §6, fila SK-2: daba T-N8.0.1 como tema del paso, y `RN8` §2 lo da sin paso propio. Quedó «T-N8.2.2; lo anticipa T-N8.0.1» (fila 2.0.1 del control de cambios).

## Sin comprobar

Las citas de Kiro, BMAD y Böckeler; la errata; el md5 del trazado antes de la copia (`Trazado-2.1.md` mide 31.881 y llega a la 1.3). `RN8` mide 15.152 caracteres, y su tope era 14.000.
