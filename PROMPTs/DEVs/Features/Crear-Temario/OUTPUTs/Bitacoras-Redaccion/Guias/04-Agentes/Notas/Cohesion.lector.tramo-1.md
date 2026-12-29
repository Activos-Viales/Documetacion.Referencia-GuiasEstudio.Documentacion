# Cohesión · lector · G4 tramo 1 (U-N11.1 a U-N11.4) · 1163 · 10/12

REM: los 38 `](#id)` existen (`grep -rl 'id="<id>"' BR/Guias/ BR/01-Marco…`). Sin términos V1 fuera de comentarios.

| Tipo | Lugar | Cita | Propuesta |
| --- | --- | --- | --- |
| VOC | U-N11.3:L578, L752 | «el `CLAUDE.md` o el `AGENTS.md` es la constitución»; «la constitución es el `CLAUDE.md`» | Contradice L557 y U-N8.2:L48-52 (`.specify/memory/constitution.md`; «artefacto del método»). Remitir a T-N8.2.1 |
| VOC | U-N11.4:L858; filas «Agente» L135, L866 | «el escalón anterior al agente»; `create_agent`/`AsAIAgent` en la fila «Agente» | U-N11.2:L60/L179: «el artefacto no fija el escalón». Decir el escalón de cada ejemplo; el anterior al agente es el workflow |
| PEND H2 | U-N11.1:L8, L85, L221, L271, L425; U-N11.2:L74, L148, L152, L428 | `T-12` como tramo normal; anexo: «por ejemplo, T-12» | En la corrida T-12 no existe (L145). Vigente: alinear con `RN99990020` |
| NE | U-N11.1:L25, L213; U-N11.2:L26, L229; U-N11.4:L104 | «(AC)», «(E)» | Se explican recién en U-N11.3:L22. Pasar esa línea a la apertura |
| VOC | U-N11.3:L708; U-N11.4:L123 | *harness* = «el agente de código»; `create_agent`, «a highly configurable harness» | Dos sentidos. Usar «agente de código» y glosar *harness* una vez |
| VOC | U-N11.3:L6 | «el pasante termina repitiendo» | «el practicante» (marco L109 y resto de la guía) |
| REM | U-N11.2:L235 | «agente de código… ([T-N11.1.2])» | Se define en T-N11.1.1 (U-N11.1:L61-63) |
| REP | U-N11.4:L858 | «M.E.AI define la interfaz `IChatClient`» | Dueña T-N12.3.1: una línea y remitir |
| PAR | U-N11.3:L221-370 | `verificar_skill.py` (6.816 c.), entero | Archivo de apoyo; ya está en `RG/…/07-Skill-Del-Caso/`. Remitir por ruta: T-N11.3.1 pasa de 32.669 a ~26.000 |
| PAR | U-N11.4:L174-244, L927-1020, L1087-1153 | `inventario.py`, `Inventario.cs` (las mismas reglas), `RegistroDeLlamadas.cs` | Apoyo y en `RG/`: remitir. T-N11.4.3 (46.111), T-N11.4.1 (31.639) |
| PAR | U-N11.1:L280; U-N11.2:L103; U-N11.3:L778 | «la imagen va fijada en `10.0.403`, no con la etiqueta `10.0`» | Tres veces en un documento: una y remitir |
| PAR | U-N11.3:L582-588 | la línea de `AgentSession` de EJ-N12.11 | Ya está en U-N11.2:L113, L142: remitir |
| PAR | U-N11.2:L241 / U-N11.3:L47; U-N11.1:L94 / U-N11.3:L53 | «encabezado YAML»; «token» | Se definen dos veces: dejar la primera |
| NE | U-N11.2:L253-356 | «nace con una carta escrita» | «carta» sin definir (sentido de CG-GEN). Riesgo para V1 |
| VOC | U-N11.3:L543, L778 | «guía de la capa de IA… `Dot-Net-…md`» | En el resto es `AIL` |
| PEND H8 | U-N11.1:L158-168 | ninguna pregunta usa la corrida real | Vigente: sumar la de la revisión 1220 |
| PEND H7 | U-N11.1:L92 | «Dónde» indirecto | `#t-n11-4-3` ya existe (hecho); el hash de `RG/` es del armador |
| PEND H6 | Marco:L61 / U-N11.4:L81 | «todo ejemplo corre también sin modelo, con un cliente guionado» | Vigente: falso para EJ-N11.10 a 12 |
| PEND | `RG/…/08-Lab-Documentos/EJ-N12.8/SALIDA.md` | P1 de la 1152 | Hecho: existe |
| PEND | BMAD | nombre único | En el tramo sólo «BMAD Method» (U-N11.4:L29, L35); se ve en el tramo 2 |

**Las tres más graves**
1. La constitución es `CLAUDE.md` (U-N11.3) frente a `constitution.md` (U-N8.2): el practicante sale de la guía 4 con un error que la guía 5 contradice.
2. En U-N11.4, «agente» es el objeto de la biblioteca: deshace la regla del escalón de U-N11.2.
3. `T-12` es el tramo del ejemplo en las aperturas, pero en la corrida no existe (H2, P1).
