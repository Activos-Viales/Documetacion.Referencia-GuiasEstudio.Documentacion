| Fila | Valor |
| --- | --- |
| Tipo | aplicación final |
| Fecha | 2026-12-08 |
| Autor | aplicador final de la 2.1 (carta `EXP2/evidencia/008`), fase 1134 |
| Entrada | `CT/OUTPUTs/Bitacoras/Integracion-21/Critica-Completitud-2-1.md` (H-CC21.1 a H-CC21.10) |
| `ART` antes | 340.925 caracteres, 1.737 líneas (`wc -m`, `wc -l`) |
| `ART` después | 342.814 caracteres, 1.737 líneas (una fila borrada en §0 y una agregada en §10) |

# Aplicación final de la versión 2.1

## 1. Hallazgos

Las anclas de «verificación» son del estado previo (las de la crítica).

| Hallazgo | Verificación | Decisión | Cambio en `ART` | Comprobación |
| --- | --- | --- | --- | --- |
| H-CC21.1 | L1421: 13.11 «SIN VERIFICAR, pendiente» y 13.15 «no existe», contados como Ext; L1404 los suma a los 100 existentes y dice que los Ext tienen URL | Aplicar | §0 (marcas): «Ext pendiente», que no cuenta como existente ni como A CONSTRUIR. §6: fila N13 con «Ext pendiente»; cuenta 67 E, 25 E\*, 4 Er, 1 Ext, 2 Ext pendiente, 97 AC (= 196); «de los 97 existentes, 92 con ruta local y 5 no» | La suma da 196; 92 = 67 + 25. L262 y L1500 hablan de AC y E\*, que no cambian por este hallazgo |
| H-CC21.2 | L1627, «La guía los cita como criterio», contra L112: «sin enlazarlos ni nombrar su producto de origen» | Aplicar | PN-2: «La guía traslada su criterio con ejemplos propios del caso, sin esa aceptación y sin citarlos ni enlazarlos (§0, «Lo privado»)» | `grep -c 'La guía los cita como criterio'` = 0 |
| H-CC21.3 | L1419: 11.8 E `KB-SKILL`, ruta en `IA/IA.Knowledge.Base/`; choca con L112 | Aplicar | §6: 11.8 sale de los existentes y entra en A CONSTRUIR (97): «un skill propio del caso con el formato de la especificación pública de Agent Skills, https://agentskills.io/specification». U-N11.5: «EJ-N11.8 y EJ-N11.13 a 11.15 (AC)». §3.3 y §8: 97 A CONSTRUIR | `KB-SKILL` en §6 = 0; se conserva en §0 y en §11, como fuente interna de la mesa (L112 lo permite) |
| H-CC21.4 | L413, L896, L1225, L1425, L1431 y L1437 tienen rótulos de versión o de novedad; L411 («Flechas de la 2.0») es el antecedente | Aplicar, también en L411, que tiene el mismo defecto | «Flechas de las guías 4 y 6»; «Flechas de la guía 7 y de la costura del mapa»; «Ejemplos A CONSTRUIR de N4: el panel en V2 y la costura del mapa»; «… de N12: tres proveedores y consola en el panel»; «Las carpetas de los ejemplos de las guías 1, 6 y 7»; «… de las enmiendas y de N13, por núcleo»; «Los A CONSTRUIR de N12 son EJ-N12.20 a 12.26 y EJ-N12.I» | `grep` de «Flechas de la 2», «ejemplos nuevos», «que suma la 2.1» y «pasa a «EJ-N12» = 0. Las menciones de versión quedan en la cabecera, §11 y §12 |
| H-CC21.5 | `diff` de L40 y L86: idénticas; `grep -c` = 2 | Aplicar | Se borra la fila de L86 | `grep -c` = 1 |
| H-CC21.6 | L97 dice que la sigla no se usa sola; hay 4 usos sueltos en T-N1.10.1 (dos), T-N1.10.6 y T-N1.10.7 | Aplicar | «(`MS-HOST`, en el sentido de `ENM-D`)» en los cuatro | `grep -c '(`MS-HOST`)'` = 0 |
| H-CC21.7 | RL-6: «1, 2, el complemento de Mapas y 7». U-N13.5 pide U-N6.2 y U-N6.3 y U-N13.7 pide U-N6.1 y U-N6.6; L365: N6 «lo usa… la 7» | Aplicar | RL-6: «1, 2, los complementos de Entorno (U-N6.1 a U-N6.3 y U-N6.6, que piden U-N13.5 y U-N13.7) y de Mapas, y 7» | Coincide con los prerrequisitos de N13 (§5.7.1) |
| H-CC21.8 | L1345: U-N9.4 pide «U-N4.6, U-N4.10 (`ENM-E` E6)»; la fila de L469 sólo lista U-N3.1 y U-N4.6 | Aplicar | §4.3, tabla de comprobación: «U-N3.1, U-N4.6, U-N4.10 (`ENM-E` E6)» | La fila coincide con los prerrequisitos de U-N9.4 |
| H-CC21.9 | L894 «Node.js 22.x»; L1062 «Node 26.14.0 LTS»; sin pregunta en §10. https://nodejs.org/dist/index.json, abierta el 2026-12-08: `v22.23.5`, 2026-11-11, lts «Jod»; `v26.14.0`, 2026-11-30, lts «Lithium» | Aplicar | L894: «Node.js 22.23.5, LTS «Jod», publicada el 2026-11-11 (https://nodejs.org/dist/index.json, 2026-12-08)», con remisión a P-NODE.1. §10, fila P-NODE.1 nueva: ¿conviven o se unifican? La recomendación es que convivan hasta que una corrida de EJ-N4.21 con 26.14.0 dé la misma salida (`ENM-E`:L187, «pasar a 24 (también LTS) exige volver a medir (R4): lo decide el piloto»). Decide la construcción, con el piloto | `grep -c 'Node.js 22.x'` = 0; `grep -c P-NODE` = 2; el id no existía antes |
| H-CC21.10 | L1737: «Sigue: inserción de bloques…», con los bloques ya insertados (`Insercion.constancia.md`, punto 2) | Aplicar, ajustado al paso actual | «Sigue: consistencia y jurado de la versión 2.1 (fase 1135) · presidencia». La aplicación final ya está hecha, y la consistencia es de la fase 1135 (carta 009) | `tail -n1` |

**Cierre.** §12, fila 2.1: «Aplicación final: 10 hallazgos», con el detalle y la remisión a este informe. La cabecera ya decía «EN REVISIÓN: jurado de la versión 2.1 (fase 1135)», así que no se tocó.

**Comprobaciones de conjunto:**
- ids `U-`, `T-` y `EJ-N` de la copia previa contra `ART` (`comm -23`): no se perdió ninguno;
- 14 vallas de código;
- `diff`: 25 líneas cambiadas.
- La cifra «196 ejemplos (96 A CONSTRUIR)» de la fila 2.1 de §12 se conserva, porque es la cuenta de la inserción. Lo agregado da la cuenta posterior, 97.

## 2. Lo que pasó a §10

- **P-NODE.1** (H-CC21.9): la convivencia de Node 22.23.5 en la guía 1 y Node 26.14.0 en la guía 4. Tiene recomendación, la decide la construcción con el piloto y no tiene vencimiento.
- **PN-2** (H-CC21.2) sigue en §10, como pregunta a quien pidió. Cambió sólo la recomendación.
- No hubo hallazgos de clase C.

## 3. Lo que no se tocó

- `CG-GEN` y `CG-MET` (EJ-N11.1 y EJ-N11.2) no se revisaron, porque ningún hallazgo los nombra.
- Las versiones de TypeScript, esbuild y `@types/node` siguen «SIN VERIFICAR», como venían.

Sigue: consistencia y jurado (fase 1135) · presidencia
