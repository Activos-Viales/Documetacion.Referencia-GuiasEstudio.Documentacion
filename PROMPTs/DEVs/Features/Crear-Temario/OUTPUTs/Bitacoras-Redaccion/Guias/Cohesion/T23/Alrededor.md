# T23 · alrededor (temario 2.3, rutas, glosario, README, CHANGELOG, guion) · 2026-12-20 17:28

RG al empezar: rama `construccion/2.6`, HEAD `565c482`; status: ` M` Guion.md, Laminas/29-LG-05…png, Laminas/LEEME.md, recortes.def.json, README.md; `??` Guias/Complemento-CDD/. Respaldos: scratchpad `t23-respaldo/alrededor/`.

## Fuentes (fuera de git)
- `ARTIFACTs/Tematrio-…md`: 2.3, 2026-12-20; §5.8.3 N15 (3 unidades, foco C, marca opcional, ejemplos «—»; 9 temas con pregunta); fila en §4.1.1; §4.1 101 unidades; fila 2.3 en §12.
- `Piezas/02-Mapa-Conceptual/Rutas-De-Lectura.md`: «siete»; §1 tres complementos; RL-2 paso 4 y §6.7 «Consulta opcional» con el complemento; RL-7 (§9; Fuentes pasa a §10), fila y nodo en §2.
- `Piezas/02-Mapa-Conceptual/README.md`: «Las siete rutas»; RL-7 no se dibuja.
- `Piezas/Anexos/Glosario.md`: CDD, Corpus (en CDD; el otro pasa a «de un asistente»), Fuente citada, K0 a K3, Lazo, Ola, Parcela, Planteo, SDD ágil.
- `Piezas/02-Mapa-Conceptual/Preguntas-De-Consulta.md`: CON-13 → T-N15.3.1, CON-14 → T-N15.2.1 (V9 pide secciones de 2000+; T-N15.1.x y T-N15.3.2 no llegan).
- `armado/verificar/V6_*.py`: N15 → Complemento-CDD (sin eso, 12 huecos falsos).

## RG (a mano)
README (tres complementos, temario 2.3, «siete» y fila RL-7, fila del complemento en §4, carpeta en §5, vigente 0.5.0); CHANGELOG `cl-0-5-0`; Guion: bloque 4 (complemento de consulta) y 7 (traspaso, tarea 9 = T9 del Plan).
Regenerados con armar.py y temario.py: 00-Temario, 02-Mapa-Conceptual (3), Anexos/Glosario, guía 5 (sale «SDD ágil»).

## Cuenta
temario.py: ids sin destino 0, V1 0. 98 → **101 unidades**, 347 → **356 temas** (filas U-/T- de 00-Temario).

## RL-7 y la apertura
Ids comprobados en el temario. Manda la apertura: U-N2.2 va entre U-N2.7 y su cierre; U-N1.10 se intercala tras U-N1.1; U-N1.9 tiene cierre después de U-N1.5.

## Verificadores
V3-V9 VERDE. V1 ROJO: sólo «1203» del ejemplo del autor (ya avisado). V2 ROJO: 158, todas la sigla CDD (temario 40; sin la sigla, 0).

## Para la presidencia
1. V2: decidir si la sigla del método es pública (excepción) — ahora toca temario, glosario, rutas, README, CHANGELOG y guion.
2. Guía 5 cambió texto y sigue `version: 0.1.0`: sumarla a PUBLICADOS si lleva 0.5.0.
3. LG-05 en RG (`laminas_rg.py`) no se regeneró: el CHANGELOG ya dice «Variante: SDD ágil».
4. V8 cuenta 6 rutas en el README: no controla RL-7.
5. Guion L4 del bloque 4 abre la lámina del CDD «desde su repositorio»: revisar si va.
