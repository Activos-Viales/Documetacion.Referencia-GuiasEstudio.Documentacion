# 1714 · verificacion (v0.2.0)
Vie 18/12, 15:12. RG `construccion/2.2`, `51fe2c4`; status: 14 `M` (CHANGELOG, 12 de Ejemplos/07-Movil, guía 7). **2 ROJOS.**

## Corridas
- `correr_todo.py` rc 0: V1-V9 VERDE (V1 0, V2 0 por clase; V4 rotos 0).
- `probar.py` rc 0: 16/16 true; carpeta borrada.
- `verificar_todas.py LG-07-…` rc 0 (11 controles); `--vacia` rc 1 (ROJO, esperado).
- `Generadores/verificar.py --pizarras --prohibidos` rc 0, «RESULTADO: ok».

## Comprobaciones
- Status = lo declarado (1712: SALIDA; Texto7: README y CHANGELOG; Armado: guía 7). Sin construcción: V1/V2 en 0.
- RestAPI: 0 enlaces nuevos (N33 no publicada, TextoC). Guía 5 sin cambio (N24).
- 0.3.0 cotejada en `v0.3.0`=`ec645ce`: guía 7 L95 y L4748 = 07-Red L67-L68, L73, L204, L210 y Demo/README L505. Bien.
- §6/§7: U-N13.1-7 en la guía (L95, L364, L4702 `Oidc` SIN VERIFICAR, L4732, L4748, L4996); teléfono SIN VERIFICAR (RUA-3, dos BLOQUEO). Declarados con motivo: LG-07 (L338 «e63fe48», L501 desbloqueo, falsa con `Api`), `ART:L1327, L1338` (al PO), `FC_OIDC_EMISOR` ×2 como corte.

## Rojos
1. `Ejemplos/07-Movil/EJ-N13.7-V1-A-V2/README.md:L3`: «`v0.1.5`, la versión que instala el lector». Choca con L95 y con el grep de §7. Falta: «con la `v0.1.5`», SIN VERIFICAR con la 0.2.0.
2. `G7/Plantillas/` (fila 1714 de §6): ni aplicada ni declarada. §7 de 01-/02- igual de v0.1.5 a v0.2.0 (cambios antes de L226 y L298): no se cambia. Falta: una línea en Texto7.

## Observación
`Directory.Packages.props` L5, L17, L24, L26 y el csproj L20 conservan «v0.1.5»: la 1712 lo pasó a la 1714, que lo dejó afuera.
