# T25 · ejemplo (EJ-N7.11)

Inicio 19:40: rama construccion/2.8, HEAD 532e643, status ` M CHANGELOG.md`, ` M README.md` (ajenos).

**Escrito:** `Ejemplos/03-Tradicional/EJ-N7.11-Traspaso-Desde-I5/README.md` y `TRASPASO.md`; viñeta EJ-N7.11 en CHANGELOG §0.7.0.

**Fuentes (git show):**
- Etiquetas: i1 fd95a76, i2 09991a8, i3 f8b1f82, i4 987e043, i5 e06c32b.
- Pruebas: SALIDA.md@i1 (5); SALIDA-I2 (138+53); I3 (176+67); I4 (186; 90+8); SALIDA-I5@i5 l.3 (96/96, 309 verdes, rc 1 por HC-7.3/8.3/9.1/RNF-M.1), l.33-38 (HC-9.2 rojo: id del cuerpo vs `Location`), §6 (corregida), l.339 (HC-9 no aceptada, 9.1 parcial).
- ADR: EJ-N1.15 0001; EJ-N12.24 0003/0004 (fuera de I0–I7, marco l.61). ID-1 sin ADR ni CODEOWNERS (ls-tree i5).
- I6/I7: marco l.162-163; ID-3 sobre id1-i5: sistema/README l.3, l.23, l.120.
- Levantar: INSTALACION@i5 §8; PdC-1 README l.3, l.46-47. Claves: nombres de .env.example@i5.
- Perfiles: marco l.133.

**Discrepancia (la declaro como D3; pide corrección en la plantilla):** el README de `id1-i5` es igual al de la rama y SÍ describe I5 (blob 0f8517fa; i3=i4=048fea70, «I0, I1 e I2»). La frase «en id1-i3 a id1-i5 el README describe I2» vale sólo para i3 e i4; además el Estado del README@i5 dice que HC-9 «falla», y SALIDA-I5 la da por corregida. La plantilla (Bitácoras …/03-Desarrollo-Tradicional/Plantillas/Plantilla-Traspaso.md, parte 1 y paso 1 de la parte 4) repite «id1-i3 a id1-i5»: no la toqué (no es mía).

**Dependencia:** el README del ejemplo enlaza `Guias/03-Desarrollo-Tradicional/Plantilla-Traspaso.md`, que todavía no existe en el repo: la publica el armado.

ILUSTRATIVO: fechas del traspaso, roles, issues sin número, firma.
