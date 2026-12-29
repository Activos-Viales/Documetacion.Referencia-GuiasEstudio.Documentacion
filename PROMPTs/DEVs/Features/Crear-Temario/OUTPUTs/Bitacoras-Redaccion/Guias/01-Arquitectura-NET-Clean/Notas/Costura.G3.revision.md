# Costura G3 · revisión (fase 1234)

Capítulos: U-N1.4, U-N1.5, U-N1.6, U-N1.7 y U-N1.8. Sin cómputo. Contra `Pendientes-Presidencia-G1.md`, `Costura.G3.ejecutor.md` y el despacho 1234.

**Veredicto: CONFORME.**

## Lo que corregí (Edit, sólo esas líneas)

- U-N1.4 H6 (aviso de U-N1.0, revisión P2 6): L16 y L660 decían que la excepción y `try`/`catch` «se dan por sabidos» y que el inventario «no los nombra». U-N1.0 L92-L93 los registra y los enseña en T-N1.0.2. Las dos líneas remiten ahora a [T-N1.0.2](#t-n1-0-2).

## Comprobaciones

| Punto | Resultado |
| --- | --- |
| Pendientes del grupo | Los seis están hechos. La sonda: S1-S5 en `EJ-N1.12/SALIDA.md`, que dan 500, 201, `12.346` y `22003`. El 422 con la regla está medido en EJ-N3.3, paso 6 (`1000000` y `12.3456`). «una invariante» en `Tramo.cs` y en U-N1.4, donde no queda ningún «un invariante». La copia previa de U-N1.5: `cp … /tmp/` en `SALIDA.md` L101 y L181. El paso 9 de EJ-N1.11. La frase de H1. El ADR y «una falla equivalente» en `SALIDA.md` L26, L34 y L154 y en `README.md` L28. U-N1.8 no tenía pendientes. |
| Marcas de otra fase | No quedan «ola», «pendiente de corrida» ni `<!-- presidencia -->`. Los comentarios que quedan son de código, de plantilla o `<!-- etapa 6 -->`. Lo que queda y no es marca: EJ-N1.16 «A CONSTRUIR en la etapa 4» (U-N1.5 L731 y L773), que es integración del Plan, y el bacheo A CONSTRUIR (HC-5, L808). U-N1.4 L607 (la fila escrita con SQL) y los SIN VERIFICAR de U-N1.7 son de contenido: la lista no los pide. |
| Código del capítulo frente a `RG/` | El ADR de U-N1.7 (L178-L241) da un `diff` vacío contra `0001-capas-como-proyectos.md`. En U-N1.4, U-N1.5, U-N1.6 y U-N1.7, cada bloque con ruta de EJ-N1.11, .12, .13 y .15 es igual línea a línea (sólo falta el comentario de ruta). Los tramos de salida (sonda S5, pasos 3 y 4, `[73 ms]`, paso 9 y los CS0200 y CS1729) están tal cual en sus `SALIDA.md`. Fuera de `RG/`: plantillas, Lab-Documentos y lo ILUSTRATIVO. |
| Bitácora en `RG/` | `grep` en los siete archivos que tocó G3 (presidencia, fase, turno, carta, hosts, rutas, ids de capítulo, `DET`/`00N`): nada. |
| Nada encendido | `docker ps --filter name=guias-` no muestra nada de G3. Lo que sigue arriba es de G7 y G9. |

## Para la presidencia, al hacer el commit

- `883da15` ya no corresponde a archivos que cambiaron en esta fase. En U-N1.4, L19 y L478 (`EJ-N1.12/SALIDA.md`, que ahora tiene la sonda) y L607 (`EJ-N2.7/SALIDA.md`, modificado). En U-N1.6, L94, L245, L363, L410 y L468 (`EJ-N1.11/SALIDA.md`, paso 9). Hay que poner el hash del commit nuevo.
- Siguen con «un invariante» 26 `Tramo.cs` de la cadena, U-N2.1 y U-N4.3. `EJ-N3.3/SALIDA.md` L61 puede remitir a la sonda de EJ-N1.12, y `Caso-De-Estudio.md` §4 y §8, dejar su SIN VERIFICAR (S5). Son de otros grupos.
- U-N1.5 H9, U-N1.8 (unidad sin temas) y U-N1.7 H11 siguen en «Para `PL` 0.5 y `VIS`» y en la errata 2.1.3.
