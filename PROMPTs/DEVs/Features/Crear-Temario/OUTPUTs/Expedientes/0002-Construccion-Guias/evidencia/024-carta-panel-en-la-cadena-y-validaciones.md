Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T03:13-03:00
Quién: presidencia de la mesa

# Carta — el panel vuelve a la cadena, las validaciones del diccionario y la limpieza de `RG/`

**Qué es.** La cadena que crece (fase 1213) compila y pasa sus pruebas, pero deja tres cosas, que corrige esta fase antes de escribir la guía 1:
1. **El panel salió del esqueleto.** La carta 021 §2.1 enumeró cinco capas y omitió el panel. El constructor borró el proyecto `Panel` de EJ-N1.11 (`Notas/Cadena.1.md`, decisión 1). Pero el esqueleto es «de punta a punta» y «el panel consume la API por loopback» (`ART`, I1, L1473 y L1483); U-N1.6 lo enseña como un proyecto por capa (`ART` L636), y la lámina lo dibuja. La falla es de la presidencia.
2. **El dominio no valida lo que fija el diccionario** (`Notas/Cadena.revision-2.md`, la sonda):
   - una progresiva de `1000000` da 500 (22003), y `12.3456` se guarda como `12.346` sin aviso;
   - el código vacío da 400;
   - la consulta no pasa la ruta a mayúsculas.

   Los ejemplos de una guía no pueden enseñar un 500 como respuesta a un dato inválido.
3. **Quedan restos de la bitácora en `RG/`** (`Cadena.revision-2.md`):
   - P1: turnos y fases en las `SALIDA.md` de EJ-N6.3 y EJ-N6.6;
   - P2: ids de decisión (P-…) en la raíz.

Las rutas, la autorización y las reglas son las de la carta 019 (§1, §2.2, §4 y §5) y la carta 021 (§2). La cadena actual está en el árbol de trabajo, sin commit, sobre `f70e657`.

## 1. Lo que se hace

1. **El panel en el esqueleto y en cada paso.**
   - El proyecto `Panel` de EJ-N1.11 vuelve como estaba en el commit `f741df5` (`Ejemplos/01-Clean/EJ-N1.11-Esqueleto/src/EJ-N1.11.Tramos.Panel/`), con la referencia que fija K-I.1: Panel → Contracts.
   - Se copia sin cambios a cada paso de la cadena (EJ-N1.12, EJ-N1.13, EJ-N2.7, EJ-N2.14, EJ-N3.3 y EJ-N3.16), con el prefijo de cada ejemplo y su `.slnx`, para que la solución sea la misma y crezca. EJ-N2.15 no lo lleva.
   - Los ejemplos del panel de N4 (fases 1146 y 1147) crecen desde EJ-N3.16.
2. **Las validaciones del diccionario** (`BR/01-Marco-De-Referencia/Caso-De-Estudio.md`, diccionario v1).
   - `Tramo` valida en el dominio el rango y los decimales de las progresivas, como dice el diccionario, y el formato del código y de la ruta.
   - El alta responde 422 ante un dato inválido, igual que con la ruta inexistente.
   - Si el diccionario normaliza la ruta a mayúsculas, la consulta la normaliza.
   - Cada regla nueva lleva su prueba.
   - Se escribe en EJ-N1.12 (el dominio) y en EJ-N1.13 (el alta), y llega a los pasos siguientes por la copia que crece.
   - Si una regla no está en el diccionario, no se inventa: se anota para la mesa de escritura.
3. **La recaptura:** cada ejemplo que cambia se compila, se prueba y su `SALIDA.md` se vuelve a capturar con turno. Las salidas de migraciones y consultas que no cambian se conservan, salvo los tiempos.
4. **La limpieza de `RG/`:**
   - se quitan los turnos, las fases y los ids de decisión de las `SALIDA.md` de EJ-N6.3 y EJ-N6.6 y de la raíz;
   - la línea de la orden queda como la correría el lector;
   - lo que es salida capturada no se toca.
5. **EJ-N3.3,** que nace de unir EJ-N2.14 con la segunda parte de EJ-N2.7 y suma la migración `Bacheos` (`Cadena.5.md`), se acepta así. Su `README.md` lo dice en una línea, para que la mesa lo explique.

## 2. Los roles

- **Constructor (un agente, con cómputo).** Hace §1 en el orden de la cadena. Reescribe las notas `Notas/Cadena.<n>.md` que cambian y escribe `Notas/Cadena.panel-y-validaciones.md`, de 3.500 caracteres como máximo. Su texto final tiene 3 líneas como máximo.
- **Revisor (un agente, con cómputo).** En un solo contenedor con turno, compila los ocho ejemplos y corre sus pruebas con base.
  - Comprueba que cada paso tenga el panel con Panel → Contracts, que las validaciones respondan 422 con su prueba, y que en `RG/` no quede nada de la bitácora (`grep`).
  - Escribe `Notas/Cadena.revision-3.md`, de 3.500 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.
  - Corrige lo que sea de forma.
  - Su texto final tiene 3 líneas como máximo.
