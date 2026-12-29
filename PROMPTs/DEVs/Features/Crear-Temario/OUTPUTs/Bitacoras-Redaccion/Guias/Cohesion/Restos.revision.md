# Restos · revisión (rev) · 2026-12-12 18:01–18:13 · CONFORME

**Al empezar:** HEAD `5b1cb19`. Status: 37 M = 27 del armado + 10 de Presentaciones/ (sus notas).

| V1–V9 | verde los nueve (correr_todo, rc 0) |
|---|---|

probar.py: 16 de 16. Presentación: rc 0, «ok». verificar_todas (6 cambiadas): salida 0; `--vacia`: rojo en las 6. Control de marcas sobre las 12: verde (LG-02 y LG-07, 1 excepción con motivo cada una).

**D45, punto por punto (verde):**
- Insignias: rehecha con «Prerreq.», igual a la de lc00 (G6 suma N6 por U-N12.3, L397; G3 N6/N9 por guía 3 L12 y L94). Paradores, README y marco: 1,2,3,5,6,7,8 y 3,7. Falla plantada en copia: rc 1, «G3 lleva N9…», «parador N6…», «parador N9…».
- Obrador: «200 ejemplos; / 117 con su salida». Marco: 0,245 % (95 de 38 832), «4, 5, 6 y 8 … salvo T-N14.2.1, 14.2.4, 14.6.1 a 14.6.3», `TR-G8`. README del mapa: temario 2.1.3.
- Marcas: las 30 de LG-01 nombran ejemplos construidos. Fallas plantadas: «EJ-N2.7 (construido)», y LG-02 sin motivo: «excepción sin motivo». Rótulos y LEEME suben (LC-00 2.2.1, LG-01 2.2, LG-02 2.1, LG-05E 1.5, LG-07 2.1, LG-08 1.1).
- Guía 2: EJ-N5.12 → EJ-N8.9 (AC, 2026-12-09). Las guías siguen con 62 marcas; ningún U-*.md cambió.
- Presentación: agenda con 35 y 120 min; 3.1, 3.4, 3.6 y 3.8 y el cierre, con README §4/L78; 6 renglones de diff; LEEME L10; insignia entera en 16 y 22; 02, 04, 16, 17, 18 y 22 mirados.
- Bitácora y secretos: 0 en el texto nuevo de RG/ ni en tools/laminas/ («1234» y «1300», previos, no son fases). Restos: 00-Temario sin cambios, Guias/ sólo láminas y Pruebas.md, 0 *.prueba-restos, mi carpeta borrada.

**Commit:** `01-Marco-De-Referencia/Marco-De-Referencia.md 02-Mapa-Conceptual/{README.md,LC-00.def.json,LC-00.svg,LC-00.png,LC-00-pantalla.png} Guias/02-Pruebas/Pruebas.md Guias/{01-Arquitectura-NET-Clean/LG-01,02-Pruebas/LG-02,05-Desarrollo-Con-SDD/LG-05E,07-Aplicaciones-Moviles-UICascaron/LG-07,08-SDD-En-Equipo/LG-08}{.def.json,.svg,.png,-pantalla.png} Presentaciones/Presentacion-001/{Guion.md,Laminas/LEEME.md,Laminas/fuentes/recortes.def.json,Laminas/fuentes/recortes.medicion.json} Presentaciones/Presentacion-001/Laminas/{02,04,16,17,18,22}-*.png`

**PNG (18):** 72 961 944 → 72 930 730 B (−31 214).

## Para la presidencia
1. lc00: marco L279 «temario 2.1.2»; marco 0.3.1 sin fila; la excepción por renglón se pone roja si se corre la guía 3.
2. lam: (b) U-N1.5 L736/L805, U-N3.1 L53; revisar U-N2.5 L91/L638 y Caso-De-Estudio L130; N7 de LG-02; LG-01 «existente» sin carpeta (EJ-N1.6/1.8, N2.2/2.3, y también EJ-N2.6, N3.4, N3.7, N3.13 en la 2.ª línea); LEEME LG-05E sin fila 1.4; `estado` de LG-02; sin LG05E_SPECKIT, LG-05E da rojo.
3. armado: `insignias_documentadas` y `excepciones_a_construir` llegan a RG/: ¿van?
4. pres: la 18 corta la G6-N6; en la 22, la N6 de G5 queda suelta.
5. rev: «parte 2 … trazada» no figura en RG/; la 04 corta el obrador a la derecha (igual en HEAD); LG-08 «C en equipo» (igual en HEAD).
