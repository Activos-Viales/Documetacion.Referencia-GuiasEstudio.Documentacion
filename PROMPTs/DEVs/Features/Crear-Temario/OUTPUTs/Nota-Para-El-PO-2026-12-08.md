# Nota para leer primero: el temario completo y el prompt de construcción

**Mar 8/12/2026, de madrugada.** Responde a tu devolución 0001 ([Plan-De-Desarrollo.md](../../../../../Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md), borrador 12). Nada de la construcción arrancó: espera tu OK.

## Qué tenés para leer, en este orden

1. **Esta nota.**
2. **El temario completo, versión 2.0:** [Tematrio-Descripcion-Contenido-Metologias.md](../ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md). Para ubicarte:
   - §4.1.1, las guías;
   - §4.3, las rutas de lectura;
   - §5, las unidades por guía;
   - §10, lo que decidís vos.
3. **El Plan de Desarrollo:** [Plan-De-Desarrollo.md](Plan-De-Desarrollo.md). Dice qué se construye, cómo, con qué mesas y a qué costo. Su §3 responde tu «¿Qué opinás?» sobre el SDD con el mapa en dos niveles, y su §9 lista lo que decidís.
4. **El prompt de construcción, editado:** [Redaccion-Guias-Y-Ejemplos.md](../Redaccion-Guias-Y-Ejemplos.md). Tu versión original está, literal, en la [evidencia 029](Expedientes/0001-Temario-Activo-Viales/evidencia/029-prompt-base-redaccion-original.md) para que compares. Tu texto que seguía valiendo quedó como estaba; la línea de invocación, también.
5. **La estimación por etapa** está en el Plan, §7, para que INFRA la ubique cuando des el OK.

## Qué cambió en el temario

- **Seis guías y dos complementos,** como los armaste:
  1. arquitectura .NET Clean;
  2. pruebas, con la E2E completa;
  3. desarrollo tradicional;
  4. agentes, orquestación, skills y memoria;
  5. desarrollo con SDD, en dos partes;
  6. capa de IA y aplicaciones conversacionales;
  - y los complementos de entorno, contenedores, Git y CI, y de mapas y GIS.

  Quedan 76 unidades, 243 temas y 168 ejemplos, de los cuales hay que construir 80.
- **Dos núcleos nuevos:**
  - **N11, para la guía 4:** los conceptos y los seis frameworks, cada uno con su sección, su versión fijada y un ejemplo común (el asistente de inspección de tramos, con datos inventados);
  - **N12, para la guía 6:** la capa de IA aplicada al caso vial, apoyada en las guías de Lab-Documentos y en el asistente de Lab-E2E.
- **La unidad puente** del mapa-simple al SDD (U-N8.0, abre la guía 5), el **comparativo** Clean frente a vista/servicio/DAL (U-N1.9, abre la guía 1) y la **integración en las dos líneas**: el caso completo por la vía tradicional y por SDD (ID-2C).
- **Las guías van completas, ordenadas por tema;** la PPS usa una parte, con una marca por unidad. Un documento autocontenido y una lámina por guía, el árbol del repo, `Ejemplos.sln` y las etapas 0 a 6.
- **Lo que propuso Mi-Claudia** se evaluó punto por punto: casi todo se adoptó o se adaptó con su motivo. Se rechazó una sola parte: usar la propia construcción de las guías como ejemplo de la guía 5.

**Veredicto del jurado: aprobado con deuda.** Lo que falta es escribir material: 60 temas sin su «qué no es» y 25 sin pregunta propia. Eso lo cierra la construcción. Además, en el piloto se miden las horas y el largo real de un capítulo.

## Lo que decidís vos

Nada tiene vencimiento. Va con mi recomendación:

| # | Qué | Recomiendo |
| --- | --- | --- |
| 1 | **El OK para empezar** | Por etapas: ahora el trazado y las láminas, que aprobás antes de que se escriba; con la medida del piloto, el resto |
| 2 | **Cómo se lanza el prompt** | Un workflow por etapa, cada uno con su pase, no una corrida única: así se detiene en tus aprobaciones |
| 3 | **El «Agents SDK» del dictado de la 01:02** | El de OpenAI, con el Claude Agent SDK al lado como variante |
| 4 | **Semantic Kernel** | Tratarlo junto a su sucesor, Microsoft Agent Framework, con el ejemplo en MAF y la forma de SK al lado. ¿O querés un ejemplo propio para SK? |
| 5 | **Público o privado** | El repo de guías y el `.Documentacion` son **públicos hoy**. Nada de esta mesa está versionado todavía: ni el temario, ni el expediente, ni tu devolución. Recomiendo las guías públicas, con un barrido antes de cada publicación. Qué se versiona del `.Documentacion`, y cómo, lo decidís vos |
| 6 | **Las seis decisiones técnicas** | Confirmarlas como están; EF Core se sostiene |
| 7 | **L-3 y L-4** | Las responden el organismo y los tutores; si ya las sabés, mejor |
| 8 | **`B-Tradicional/`** | Enlazar las etiquetas de git del ID-1, no copiar el código |
| 9 | **Tres Knowledge de capa de IA en borrador** | Que la guía 6 los cite como criterio, con aviso |
| 10 | **«mapa-medio.png»** | Tus dictados de las 20:55 y las 21:03 lo nombran, y no está en el workspace. Lo leí como el mapa-simple. ¿Es otro mapa? |

El detalle de cada una está en el Plan §9 y en el temario §10.

## Lo que no se hizo

- **Nada de la construcción:** ni el trazado, ni el piloto, ni las mesas, ni el repo de guías.
- **Ningún commit.**
- **Los anexos del Profile** (glosario, listas, README y mapa «estoy acá → qué aplico») pasaron a ser piezas del repo de guías y se hacen en la construcción.

Todo lo de la mesa está en el [expediente](Expedientes/0001-Temario-Activo-Viales/), folios 011 a 014, y en las [bitácoras](Bitacoras/README.md).
