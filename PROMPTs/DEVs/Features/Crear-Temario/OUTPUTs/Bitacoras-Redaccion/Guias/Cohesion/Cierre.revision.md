Método: revisor del cierre de la cohesión (carta 037 §2; D1 a D31) · 2026-12-10 · Solo leí, con git y docker ps · Sin corridas, sin commit

# Cierre: revisión · **OBSERVADA**

## Lo comprobado
- **Decisiones del cierre:** todas quedaron aplicadas por el rol que nombran, o tienen escrito su motivo: D1, D2, D3, D6, D8, D9, D10 (9 excepciones en `EXC_D10`), D11, D13 a D19, D21 (como deuda), D22 (H-1 en `traces`), D25 a D30, y D7 en `ART`. La guía 8 deja D8 sin editar y da el motivo. D4, D12, D20, D23, D24, D31 y D32 no son del cierre.
- **`Cierre.verificacion-2.md`:** V1 a V9 dan verde, y V7 queda como alarma (D20).
- **Muestra de 5 capítulos** contra `antes-cierre/`: U-N3.7 7,24 % (D3), U-N4.2 0,41 % (D21), U-N13.7 1,73 % (D30), U-N6.1 2,90 % (D9) y G3-Pruebas 0,91 % (D27). Por fuera de lo decidido cambia un 0 %. Lo que enseñan no cambia.
- **`Ejemplos/` e `Integracion/`:** el diff coincide palabra por palabra con `Cierre.ejemplos.md` y `Cierre.mapa-e-integracion.md`. No hay nada más.
- **`git status`:** 65 archivos modificados, todos dentro de lo esperado. `docker ps --filter name=guias-` no muestra nada.
- **Archivos protegidos:** no cambiaron. `ART` sigue en la 2.1.3 y suma una fila fechada el 2026-12-10. `Corridas-Pendientes.md` no tiene filas de la 1399, y cada rol dejó su diff (el de la guía 8, vacío).

## Rutas de RG/ para el commit
00-Temario/README.md 01-Marco-De-Referencia/Marco-De-Referencia.md 02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md 02-Mapa-Conceptual/Rutas-De-Lectura.md Anexos/Glosario.md README.md CHANGELOG.md Guias/ Ejemplos/ Integracion/ tools/laminas/LG-03/lg03.py tools/laminas/LG-06/lg06.py

## Carpetas de Ejemplos/ e Integracion/ cambiadas (después del commit: armar.py y V5)
Ejemplos/01-Clean/EJ-N1.20-Program-Comentado/ Ejemplos/01-Clean/EJ-N2.18-Niveles-De-Aislamiento/ Ejemplos/04-Agentes/ Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/ Ejemplos/ Integracion/ID-1-Compromiso-Desde-Cero/ Integracion/ID-2-Misma-Porcion-B-Y-C/ Integracion/ID-3-Tramo-En-El-Mapa/ Integracion/Pruebas-De-Concepto/PdC-3-Autor-Sin-Suplantacion/ Integracion/Pruebas-De-Concepto/PdC-6-Dos-Metodos/

## Para la presidencia
1. **Lo que hace OBSERVADA la revisión.** D28 cambió el comentario de `EJ-N2.18/.../Casos.cs`, pero U-N2.9:L1008-L1009, en BR y en `RG/` (guía 1, documento 2), sigue copiando el comentario viejo. Lo arregla el aplicador de la guía 1, y después hay que volver a armar.
2. **LG-ENT:** el pie de la lámina sigue diciendo «Fuentes: el trazado del complemento…» (`lgent.py`:L437, `meta.fuentes`): es el BLOQUEO 1 de los armados, abierto. Lo mismo con «trazado §…» en los pies o en las definiciones de LG-03, LG-05, LG-06 y LG-08.
3. `prueba_identidad.py` sigue saliendo con 1 por las 5 plantillas, que no exceptúa.
4. «`RN99990020` de EJ-N6.6» sigue en `EJ-N9.9` (`SALIDA.md`:L19 y `capas.sql`:L1), en `EJ-N9.4/.../editar-como-tecnico.py`:L24 (que copia U-N9.3:L595) y en `generar.py`:L14 de EJ-N9.8.
5. U-N12.9:L33 dice «las corridas del 2026-12-09», y la `SALIDA.md` es del 2026-12-10.
6. El marco deja cuatro propuestas (`Cierre.aplicacion.md`), sin aplicar.
7. `02-Mapa-Conceptual/README.md`:L72 sigue describiendo LG-MAP con «siete guías… 91 unidades».
8. `RG/01-Marco-De-Referencia/Caso-De-Estudio.md`:L2 dice «doc_id: <lo fija la etapa 6>». Es de antes del cierre.
9. La LG-08 no sube de versión (la fija el trazado), y «Carla revisa el #24» pasa a D31 y D32.
