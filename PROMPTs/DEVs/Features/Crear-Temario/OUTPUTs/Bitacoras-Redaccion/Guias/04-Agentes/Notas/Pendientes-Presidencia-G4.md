# Pendientes de la presidencia en la guía 4

## 1152 (U-N11.1, U-N11.2, U-N11.3 y U-N11.5), cerrada a las 11:21 del 9/12 · commit `23a8c99`

**Decisión (presidencia, 11:22):** EJ-N11.14 queda en Agent OS `v3.0.0`. La instalación no copia estándares porque el perfil por defecto no los trae (tampoco en `main`). El texto lo cuenta como lo que hace la herramienta, no como una falla (despacho de la 1220).

**En `RG/` (P1):** U-N11.1, H1: copiar la `SALIDA.md` de EJ-N12.8 a `RG/`, con su README y su procedencia. Si llega así a G2, es P0.

**Corridas pendientes:**
- U-N11.1, H11.
- U-N11.2: EJ-N12.11 y EJ-N12.12 con `--fake` y `sdk:10.0.403`. Hoy la salida registrada se apoya sólo en `AIL` L18.
- U-N11.3, H4: una segunda falla en EJ-N11.8, o `skills-ref` con versión fija.
- U-N11.5: H5 (la lectura de EJ-N11.8 con la CLI) y, opcional, H8 (los `head -n 4` de los roles de BMAD).

**Para la presidencia:** U-N11.2, H12 (ver sus notas).

**Largo:** T-N11.3.1 mide 32.378, por encima de 30.000; va a la cohesión.

Lo toma la fase de costuras de las guías 2 a 7 (1328).

## 1220 (U-N11.4, U-N11.6 y el hueco de T-N11.1.1), cerrada a las 12:39 del 9/12 · commit `2f1b6a1`

Doce agentes y ninguna corrida nueva en las mesas. Rechazos con motivo: H7 de U-N11.4, porque `HerramientasSk.cs` va entero (carta 026, líneas 1 y 2), y H11 de U-N11.6. Nada quedó encendido. Fuente de cada punto: `Notas/U-N11.4.aplicacion.md`, `U-N11.6.aplicacion.md` y `U-N11.1.aplicacion-1220.md`.

**Decisiones de la presidencia (12:4x)**
1. **H8 de U-N11.6:** no hay registro de la corrida 1 del Agents SDK, y la presidencia tampoco lo tiene. Queda la rama «no queda»: el capítulo cita el resumen de su `SALIDA.md`.
2. **El nombre de BMAD** (H11 de U-N11.6): se usa uno solo en las guías 4 y 5, el que figura en la página del fabricante. Hoy está SIN VERIFICAR. La 1163 lo abre, lo cita con la fecha y lo unifica.

**Para la 1328 (`RG/` y corridas)**
- **Sin corrida:**
  - el comentario del registrador en `02-Agents-SDK/asistente.py` (H1 de U-N11.4);
  - «# … versiones fijas (PyPI, 2026-12-08)» en los dos `requirements.txt` (H11 de U-N11.4);
  - el cotejo de U-N11.6, en `Comparacion.md` o en un archivo aparte; después, L231 de U-N11.6 remite a él (H1 de U-N11.6).

  Hasta entonces esos bloques no dan un `diff` vacío contra `RG/`.
- **Con corrida:**
  - la orden de U-N11.6 con el montaje `:ro`, sin modelo ni red (H2). El «resultado esperado» queda SIN VERIFICAR hasta que se corra;
  - opcional: guardar el registro crudo si se repiten las corridas de U-N11.4 (H4).

**Para la 1163 (cohesión)**
- **U-N11.1, fuera del bloque:**
  - el puente sobre `T-12` en la apertura, en la parte 3 y en `U-N11.2.md` (H2);
  - el «Dónde» indirecto como excepción de `TR` y el ancla `#t-n11-4-3`, ya cerrado U-N11.4 (H7);
  - la pregunta guía de la parte 5 (H8).
- **El marco, L61** (H6 de U-N11.4): se corrige allá. El capítulo ya trae la frase.
- **Secciones de más de 30.000:** T-N11.4.1 (31.639) y T-N11.4.3 (46.133). No se parten: se busca paráfrasis y lo que pueda remitir a `RG/`.
- **La propuesta G4 de U-N11.4** (PP-2), sin cambios.
