| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador ENM-A (carta `EXP/evidencia/028`) |
| Corrige | — |
| Secciones leídas | carta 028 entera; carta 026 §1–§3 y §4 (ENM-A); ENM-A entero; su refutación entera; `ART` L85, L302, L304, L425–L434, L437, L481, L490, L646, L692, L695, L696, L837, L838; `DEV` L83, L88, L93–L99, L117, L170, L400–L403, L425–L431; N10 §5.1–§5.4; N1 L314; N5 L277–L285; `ARQ` L2272, L2276–L2281, L2346; `PAN` L592, L594; `KB-CADM` L249; `E2G/Beginner-Guide.md` §6–§8 (encabezados, L1296) |

# Aplicación de la refutación de ENM-A

| Hallazgo | Verificación de la evidencia | Decisión | Cambio (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-ENM-A.1 P1 | `ART:L437` es C# base; el ORM es de U-N2.1 (`ART:L481`) y la página de U-N4.1 (`ART:L646`); la apertura usaba ORM, DTO, Entity y doble. Se sostiene | Aplicar | Objetivo: la apertura lee y anota EJ-N1.17; la escritura va al cierre. NOV-7; T-N1.9.1 define ORM con dueño; «comprobar la regla»; «doble» sale de la apertura (§2, §3.1 A1) | `grep -n doble`: sólo en NOV-4, NOV-7 y T-N5.1.4 |
| H-ENM-A.2 P1 | `DEV:L170`: la guía 3 construye sobre la 1; `DEV:L88` es una entrada de consulta; `DEV:L402` pide remitir en una o dos líneas. Se sostiene | Aplicar | Prerrequisitos del cierre: la apertura, U-N1.4 y U-N1.5; U-N7.4 sólo remisión, también en la metodología (§3.1 A1) | `grep U-N7.4`: no figura como prerrequisito |
| H-ENM-A.3 P2 | `ART:L302` es la fila T3, 32 h; N10:L213, cita literal. Se sostiene | Aplicar | Apertura esencial por N10 §5.4, en la unidad y en T-N1.9.1 y T-N1.9.2; las horas de T3 quedan SIN VERIFICAR y pasan a P-ENM-A.4, con PP-1 (§3.1 A1 y A3; §9) | `grep -c 'sin fuente en el Plan'` = 0 |
| H-ENM-A.4 P2 | `DEV:L95` «Tampoco deberían tener vencimiento»; `DEV:L97` «Quedan abiertas». Se sostiene | Aplicar; la decisión es de quien pidió | Desacuerdo 3 y §5: EF Core avisada y abierta; P-ENM-A.1 atada a la revisión; P-ENM-A.2 con recomendación (§2, §5, §9) | `grep -c 'sin objeción (\`DEV:L93\`'` = 0 |
| H-ENM-A.5 P2 | `DEV:L431` está bajo el [MC] de `DEV:L427` (`Ejemplos.sln`); no estaba en M1–M10. Se sostiene | Aplicar | M11, adaptada: la regla de la categoría, para la guía 2; la fuente de Lab-E2E, SIN VERIFICAR (`grep -i categor` en `E2G/` da 0); `Ejemplos.sln`, a ENM-C. B6 remite a M11; §1 suma L431 (§1, §3.2 B6, §4) | 11 evaluadas: 4 adoptadas y 7 adaptadas |
| H-ENM-A.6 P2 | NuGet, abiertas el 2026-12-08: NUnit «5.0.0», «Last updated 9/27/2026»; Mvc.Testing «11.0.0», «Last updated 11/10/2026», y la más alta de la línea 10.0 es 10.0.15; bunit «2.15.2», «Last updated 11/10/2026»; `ART:L490` «EF Core 10: SIN VERIFICAR». Se sostiene | Aplicar | B8 con versión, fecha y URL; fila de EF Core, PostgreSQL y PostGIS que remite a N2; saltos de versión mayor a P-ENM-A.3 (ENM-C); §7 con las URL (§3.2 B8, §7, §9) | Ningún «SIN VERIFICAR» para un paquete con página oficial abierta |
| H-ENM-A.7 P2 | N10 §5.2 pide contenidos con qué problema resuelve, dos preguntas guía, metodología y ejemplos; `ART:L692`: U-N5.1 pide U-N1.2. Se sostiene | Aplicar (primera dirección: completar y actualizar prerrequisitos) | T-N5.1.4 y T-N5.5.4: «qué problema resuelve», preguntas guía, metodología y ejemplos (EJ-N1.13 y EJ-N1.17; EJ-N5.3 y EJ-N5.11, `N5:L277`, `L285`); T-N5.1.4 suma U-N1.3, U-N1.5 y T-N1.9.2 como prerrequisitos (§3.2 B1 y B2) | Los cuatro campos presentes en los dos temas |
| H-ENM-A.8 P2 | `ARQ:L2272` dice «DTOs para lo que viaja»; la P4 de `MS` está en «All-in-one applications» (página abierta). Se sostiene | Aplicar | T-N1.9.1: cita literal de L2272, la plantilla de un proyecto (`MS`) y el ORM en `ARQ:L2278`; P4 atribuida a «All-in-one» y relacionada con el esquema (§3.1 A1) | `grep 'a la vez transporte'` = 0 |
| H-ENM-A.9 P3 | `sed -n 838p` da una línea vacía; la lista está en L837. Se sostiene | Aplicar | L838 → L837 (§3.2 B3; §3.3) | `grep -c L838` = 0 |
| H-ENM-A.10 P3 | `grep TramoService`: sin marca. Se sostiene | Aplicar | `TramoService.Guardar` de EJ-N1.17, nombre ILUSTRATIVO; EJ-N1.17 marca nombres y datos ILUSTRATIVOS (§3.1 A1) | Las dos líneas con `TramoService` llevan ILUSTRATIVO |
| H-ENM-A.11 P3 | `PAN:L592` en T-N1.9.2 y T-N5.1.4; `ART:L646` U-N4.1; EJ-N1.13 es la regla sin base (`N1:L314`). Se sostiene | Aplicar | T-N5.1.4 dueño de `PAN:L592` y T-N1.9.2 remite; T-N5.5.4 remite a U-N4.1; filas de T-N1.9.3 remiten a N3 y N4; sin EJ-N5.15: salidas capturadas en EJ-N1.17 y EJ-N1.13; cuentas 129 y 64; M8 ajustada (§3.1, §3.2, §3.3, §4) | `grep -c EJ-N5.15` = 1, sólo en el control de cambios |

**Resultado.** 11 hallazgos: 11 aplicados, 0 en parte, 0 rechazados. Ninguno era de clase C. Van a «Preguntas abiertas» (§9): P-ENM-A.1 [C], que ya existía; P-ENM-A.2 (EF Core, decisión de quien pidió); P-ENM-A.3 (saltos de versión mayor, ENM-C) y P-ENM-A.4 (horas de T3, integración).

**Lo que se agregó además de corregir:** la sección §9, que pide la carta 028 para lo que decide quien pidió, y §10, control de cambios. La última línea del documento quedó cambiada.

**Tamaño.** El documento cerró con 35.155 caracteres (`wc -m`). Pasa el rango de 16.000 a 28.000 de la carta 026, que rige para la comisión. Lo agregado sale de H-ENM-A.1, .3, .4, .5, .6, .7 y .11, y de las secciones §9 y §10. Nada se agregó sin un hallazgo que lo pidiera. La presidencia decide si recorta en la integración.

**Fuera de alcance, declarado:** la descripción de EJ-N1.13 en N1 y la lista de `ART:L837` se dejan como «texto para integrar». No se editó ningún archivo fuera de los dos autorizados.

Sigue: integración de la versión 2.0 (WF4b) · presidencia
