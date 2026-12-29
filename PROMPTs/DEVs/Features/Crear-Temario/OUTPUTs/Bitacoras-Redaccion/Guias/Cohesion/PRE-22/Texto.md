# PRE-22 · Texto (2026-12-18 15:44-15:56)

Al empezar: rama construccion/2.2 · HEAD 2a2d099 · status: 10 M ajenos (CHANGELOG ya tocado por Ronda en L14, que no toqué). Fuentes: `G1` = Bitacoras/Guias/01-…, `G6` = …/06-Capa-IA. Respaldo en scratchpad/pre22-respaldo/texto/.

1. **H13:** `G1/Anexo-Mapeos.md:L11`. Antes: «tal como la compiló EJ-N2.15». Después: «muestra la configuración esencial de cada fila: la línea… El código completo, que compila y migra, está en EJ-N2.15 (`Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/`)». El póster la cita: leyenda de la placa en la definición, con un «[…]» (entera se salía de la zona S: rojo 9 y 12).
2. **P2-4:** `CHANGELOG.md:L10`, la lista suma la forma 2 de P-OUT y la causa del `CHECK` no leído (5 → 7).
3. **LEEME LG-01:** L101 «once» → «trece»; L114, el control 13 (sin el trazado).
4. **P2-2:** `G1/U-N2.7.md` L1255, L1266, L1274 y L1298 sin «(a)»–«(d)»; la pregunta (d) ya no nombra los términos que define; las 4 pistas (L1387-L1397) nombran el bloque por su pregunta; L1445 «**Fuentes.** Todas consultadas…». P2-1, sin cambio (D20). P2-5: `G1/Anexo-Mapeos.md:L59`, pasos 22 y 28 → 22 y 29.
5. **D65 P3:** `G6/U-N12.4.md:L640` dice por qué monta el repositorio (el `Directory.Packages.props` de la raíz, como en las pruebas de arriba) y que la corrida usó la copia en `/tmp/repo`; L649 suma `--logger "console;verbosity=normal"`, como SALIDA §3b: sin él no sale la salida que muestra el capítulo.
6. **LG-01E 1.3** en `Laminas/LG-01E-Mapeos-EF-Core/`: la definición sin «estado» y con la fecha 2026-12-18; SVG y PNG regenerados (7016 y 2400); los comentarios sin H*, § ni A17; el verificador con `--inventario` (antes `--contrato` y Carta); LEEME nuevo. Verificador: verde 32 (con un anexo simulado: el publicado más estos cambios); con la lista vacía, rojo 14; el 19 en rojo contra el anexo anterior. `laminas_rg.py --seco`: LG-01E, 29 fuentes podadas, V1/V2 0, generador público = SVG. Fila en `laminas_rg.py:L36`; `armar.py:L47` suma la LG-01E a PIEZAS (el bloque del documento principal lo arma `seccion_lamina` con el «Qué es» del LEEME: 821 caracteres, enteros). Bloque en `G1/Anexo-Mapeos.md:L94-L100`, antes de Fuentes: si iba antes de la tabla, corría las L55, L57 y L88 que cita el póster (control 32). `00-Como-Leer.md` y README no citan la LG-06E: nada. CHANGELOG L10, una línea. V1 [] y V2 {} sobre lo agregado.

## Para la presidencia
- Re-armar (guías 1 y 6, CHANGELOG ya va), `laminas_rg.py` y V1-V9; el anexo armado tiene que dar verde con `verificar_lg01e.py --anexo`.
- La hoja compañera A3 (D72) no está construida: no se instaló.
- `verificar_todas.py` no tiene la LG-01E (pide `--anexo` e `--inventario`).
- «El número de versión»: el CHANGELOG dice que lo fija la publicación; no lo toqué.
