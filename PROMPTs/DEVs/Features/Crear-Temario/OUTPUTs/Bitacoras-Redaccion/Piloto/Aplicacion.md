Método: aplicador (carta `EXP2/evidencia/017-carta-piloto.md` §1.4)
Fecha: 2026-12-08 · Quién: aplicador (fase 1141)

# Aplicación de la revisión del piloto

`S` = `…/Capitulos/U-N1.1/T-N1.1.2.md`; `AP` = `…/00-Apertura.md`; `REVI` = `PI/Revision.md`; `SAL` = `PI/EJ-N1.1-SALIDA.md`. Cada hallazgo se verificó contra su ancla antes de aplicarlo.

| H | Decisión | Qué se hizo y con qué prueba |
| --- | --- | --- |
| H1 · P1 | Aplicado | Verificado: en L03 el `CS0234` nombra `'Infrastructure'` en `'MyProject'` (`LAB/capturas/L03-using-sin-referencia.txt:L11`). La parte 4 ya no predice el código: «falla con un error `CS`», el par de L03 con su caso y SIN VERIFICAR con 10.0.403. La casilla del anexo quedó «sale con 1 y un error `CS`». Repetir el paso 1.10 con la ruta del `.csproj` queda para el próximo turno de cómputo |
| H2 · P1 | Aplicado | `ARQ:L131` dice «los tipos públicos de aquel». `S` §2 dice ahora «tipos públicos (las clases declaradas `public`)», y el comentario de `Tramo.cs` dice por qué es `public` |
| H3 · P1 | Aplicado en la sección | `Tramo.cs` y `Program.cs` entran en la parte 4, copiados de `SAL` §1.4 y §1.5. El `SALIDA.md` en `RG/` sigue A CONSTRUIR: hasta que exista, la casilla 1 de G2 no pasa |
| H4 · P2 | Aplicado | Cita abierta el 2026-12-08: «By default, an interpolated string uses the current culture defined by the CultureInfo.CurrentCulture property» (learn.microsoft.com/…/tokens/interpolated). Se quitó el SIN VERIFICAR |
| H5 · P2 | Aplicado | `ARQ:L130`: «Un archivo `.csproj` y los archivos de código de su carpeta». El «qué no es» del proyecto ahora dice que es el `.csproj` el que hace el proyecto. El ancla pasó de §1.4 a §1.1, donde está la frase |
| H6 · P2 | Aplicado, adaptado | U-N1.0 trae POO, genéricos, LINQ, `async` y records (`ART:L642`). El uso de la terminal no tiene dueño: también es prerrequisito de U-N6.1 (`ART:L1305`, «terminal y editor»). `AP` lo declara «se da por sabido». Queda como deuda del temario |
| H7 · P2 | Aplicado | Una frase en «Qué es» de `AP`: el paquete se nombra como vecino y se evalúa en T-N1.7.3, con enlace |
| H8 · P2 | Aplicado, salvo una | Enlazadas T-N1.1.1 (dos veces), T-N1.2.1 (dos veces), T-N1.6.3 y T-N1.7.3. **Rechazada** la de `S:L116`: está dentro de un comentario XML del bloque de código, donde un enlace no se interpreta |
| H9 · P3 | Aplicado | Verificado en `L04-ciclo-compilar.txt:L7-L10` (SDK 10.0.400). Se agregó «medido entre dos bibliotecas» |
| H10 · P3 | Aplicado | `ARQ:L164` (§1.2): la forma con el sustantivo primero, recomendada para guiones y documentación. Una frase antes de las plantillas |
| H11 · P3 | Aplicado en parte | «Dónde» bajó de unos 900 a unos 230 caracteres: ruta en `RG/` (A CONSTRUIR) y capturas con revisión y SDK. No se llevó al anexo: `PL` §5.2 pide «dónde está» en cada ejemplo. H3 sumó unos 900 |
| H12 · P3 | Al Molde | Las siglas `ARQ` y `LAB` faltan en `PL` §1; es un cambio de plantilla, no de la sección |

## Largo medido (`wc -m`)

| Archivo | Antes | Después |
| --- | --- | --- |
| `S` | 10.753 | 11.649 |
| `AP` | 1.057 | 1.228 |

`S` sigue por encima del rango de 4.000 a 8.000 (`TR-G1:L430`). No se recortó más: cortar el código o la trampa haría al novato perder lo que G4 le pregunta, y falsearía la medida con la que la presidencia decide si se parte la guía 1. Es **un solo tema**, el primero y con código: no alcanza para corregir el rango (R4). La presidencia lo mide junto con el resto.

## Lo que queda abierto

- **G2:** no pasa hasta que exista `RG/Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` y la guía tenga frontmatter con `sdk_validado` que nombre 10.0.400 (las capturas L) y 10.0.403 (`SAL`).
- **G3:** H1 se cierra sólo con la corrida del paso 1.10 con la ruta del `.csproj`; hasta entonces queda SIN VERIFICAR, declarado.
- **G4:** la propuesta de `REVI` §3 sigue siendo PROPUESTA; no se tocó.
- El `CS0246` de `S` parte 5 es un caso hipotético, no una predicción de EJ-N1.1: se dejó.
