# 1869 · menores (17/12/2026 07:30)

**1. LEEME de la LG-01.** Cobertura (L72): 127 temas (N1 38, N2 34, N3 22, N4 33). Verificación (L132): suma el resultado de la 2.2.2. `verificar_lg01.py` con 26 términos (host, ruta, repositorio; igual que la 1828) da VERDE en los trece controles, salida 0, con 41 pasos, 37 unidades, 127 temas, 1.524 renglones, 132 cajas y 244 trazos, y 6 referencias. No se tocan el generador, el SVG ni los PNG. Queda para la presidencia: la lista de L101 describe 12 de los 13 controles. Con los 32 términos de V2, el control da 20 falsos positivos (subcadenas de una palabra común de la clase sesión).

**2. V9.** Hay respaldo en g1ef-respaldo/1869/menores/. Cambia `CANDIDATAS` fijo por `PISO` CON-4..CON-12: si falta una, da rojo. Se suma toda CON-k (k>=4) que nombre el archivo.
- `correr_todo.py` sobre RG: rc 0, V9 VERDE con 11 preguntas (CON-11 con 5 enlaces y CON-12 con 4) y 0 rojos.
- Copia mínima (15 archivos) en g1ef-tmp/v9: sana da VERDE. Con CON-12 → `#t-n2-7-no-existe`, ROJO rc 1, con 2 rojos. El V9 viejo, sobre la misma copia rota, da VERDE (el hueco que se cierra).
- Con una CON-13 que no resuelve, ROJO con 12 preguntas: la lista sale del archivo.
