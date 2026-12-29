Método: mesa de escritura de la guía 1 (carta `EXP2/evidencia/017-carta-piloto.md` §1.2); voces V-NET, V-ACA, V-EDM y V-NOV
Fecha: 2026-12-08 · Quién: mesa de escritura (fase 1141)

# Notas de la escritura del piloto (T-N1.1.2)

**Largo, con `wc -m`:** `T-N1.1.2.md`, 10.753 (partes 1 a 7: 0,8 · 2,6 · 1,2 · 3,5 · 0,6 · 1,0 · 0,9 mil); `00-Apertura.md`, 1.057. La sección pasa el rango del trazado (4.000 a 8.000, SIN MEDIR). Pesan la parte 4 (dos procedencias y la trampa) y la parte 2.

## Lo que la plantilla no resolvió

1. **Dos salidas con dos SDK.** EJ-N1.1 tiene los pasos 1.2 a 1.9 con 10.0.403 y la falla sólo en L03 (10.0.400); la cabecera da un solo estado («E») y «Dónde» una sola ruta. Se escribieron las dos, y la falla con 10.0.403 va SIN VERIFICAR. `sdk_validado` tiene que nombrar los dos SDK.
2. **Evidencia que nace en la bitácora.** `PL` pide «ruta y revisión, o SALIDA.md», pero la salida del piloto está en `PI/`, fuera de `RG/`. Se propuso `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` (PROPUESTA DEL PILOTO).
3. **«Qué deja» con un punto de la definición de terminado.** `ART` no le da uno a U-N1.1 (su evaluación es «reproduce L02 y L03»). La apertura usa esa evaluación y la pregunta de identificación.
4. **Términos de apoyo.** SDK, ensamblado, espacio de nombres, plantilla, código de salida y MSBuild no son conceptos del tema, pero el novato los necesita. `PL` no les da lugar: van en una línea antes del primer bloque, o dentro del bloque. Falta el archivo del glosario común donde se anotan.
5. **Las siete filas de la parte 3.** En un tema conceptual, tres filas son «No aplica» o «fuera del compromiso», y suman 1.200 caracteres. Se propone dejar que las filas «No aplica» se junten en una línea.
6. **Fuentes en una guía pública.** `ARQ` y `LAB/capturas` se citan con su sigla y su revisión. Cuáles siglas quedan en el repo lo decide el trazado (`MR` §10).
7. **Parte 7 de un artefacto de una línea** (la `<ProjectReference>`): queda corta; se sumó una tabla de campos.

## Lo que marcó V-NOV y cómo quedó

- «espacio de nombres» se usaba sin definirlo → ahora se define en la parte 2 (`ARQ` §1.1).
- «tipos», en la pregunta de `ART` → se aclaró con «las clases, por ejemplo». La pregunta no se cambió.
- `classlib` y `console` → se explican como plantillas.
- Código de salida, `CS` y `MSB` → se explican en la parte 4 y en la parte 2.
- `Program.cs` sin `Main` y `Console` sin `using System;` → se explican con Microsoft Learn (2026-12-08).
- La trampa de `dotnet remove` con la carpeta (código 0, no quita nada) → aviso ⚠ en la parte 4, con las dos mediciones.
- «12.5» frente a «12,5» según la configuración regional → declarado SIN VERIFICAR.
- Declarado, sin corregir: E1, C3, I0 e I1 se leen en el marco de referencia; el `.slnx` se nombra sin abrirlo.

Fuentes web abiertas el 2026-12-08: Microsoft Learn, *dotnet reference add*, *dotnet reference remove* y *The using directive*.
