Método: mesa de escritura del capítulo (carta 019 §2.3; despacho 1215, pieza 4; carta 026 §3), voces V-NET, V-WEB, V-UX, V-EDM, V-ACA, V-NOV
Fecha-hora: 2026-12-09 · Quién: escritura de U-N4.8 (cap. 41)

# U-N4.8 · Escritura

**Caracteres (`wc -m`):** apertura 3.270; T-N4.8.1 (alias) 580; T-N4.8.2 17.228; T-N4.8.3 (alias) 491; archivo 21.569. TR §3 estimaba 8.000 para el capítulo: 2,7×. T-N4.8.2 queda dentro de la alarma de 11.000 a 26.000 (carta 026, línea 13); tres definiciones. Sin recorte.

**Lo que `PL` no resolvió.**
1. Un alias con ejemplo (EJ-N4.16 es de T-N4.8.1 en N4 §5): §11.2 no prevé parte 4. Se nombra en la cabecera del alias y se describe con sus campos en T-N4.8.2, parte 4, como contraste (la misma pantalla de localidades en Razor).
2. El porqué del panel sin señal, que pide la ficha (`ART:L851`) y que U-N9.5 toma de esta unidad, no tiene tema propio (T-N4.8.1 es alias): va en «Qué es» de la apertura, con `MS-HOST` y el Plan de Trabajo, y remite a T-N4.1.1 y U-N13.1.
3. La parte 4 de un E\* que no se corre: «Resultado esperado» como tabla de lectura con línea y archivo, y las órdenes sólo para clonar y listar (línea 11 de la carta 026), sin ninguna salida.

**Lo que marcó V-NOV y cómo quedó.**
- «XAML», «code-behind»: definidos al abrir la parte 2; van al glosario común con «ViewModel», «contexto de enlace» y «comando».
- «¿Por qué la flecha de vuelta no es una referencia?»: un párrafo debajo del mermaid.
- Leer XML: «se da por sabido», deuda del temario.
- E5 y C2 se explican en la apertura y remiten al marco (línea 9).
- Sin equivalencia con Spring ni React: no se abrió fuente (R1: tres páginas) y no hacía falta.

**Decisiones técnicas (se avisan).**
1. EJ-N4.15 se cita en `1f02f40` (`origin/main`), no en `59399ba` del clon local, como dejó dicho el ejecutor. Las capturas del repo (`evidencia/2026-09-12-maui/`) son de `10ce735`, anteriores al cambio de nombres (`946d023`, `e9dea2a`): se nombran y se dice que no son salida de la revisión citada. El estado sigue E\*.
2. La regla de nombre de `[RelayCommand]` (`LoadAsync` → `LoadCommand`) va SIN VERIFICAR: la página no se abrió; el texto muestra sólo lo que el código usa.
3. La versión de MAUI la pone el workload (`$(MauiVersion)`): SIN VERIFICAR.
4. Lab-E2E.WebBlazor y Lab-Documentos se nombran con su URL: son públicos (`VIS`). Del README de EJ-N4.16 no se transcriben los hosts ni el túnel que nombra.
5. Las anclas de la bitácora (`ART:L851`, `PM:L95-L97`, `PC:L231`) van en comentarios `<!-- etapa 6 -->`; el Plan de Trabajo se nombra y se cita textual (carta 019 §5).
6. EJ-N4.17 no se construye: T-N4.8.3 remite a T-N13.8.1 y nombra EJ-N13.12 (TR §9). La errata de la cuenta de A CONSTRUIR va al expediente 0002 (presidencia).

**Fuentes abiertas (R1, R3):** `MS-HOST`, `MS-MVVM` y `MS-OBS`, el 2026-12-09.

**Pendiente de corrida:** ninguna pedida por el despacho. Si G2 pide salida de EJ-N4.15 o EJ-N4.16, hace falta una imagen con el workload de Android, que la 1146 no permite.
