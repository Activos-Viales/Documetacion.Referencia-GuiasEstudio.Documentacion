# Lo que falta: G6, revisión ligera (fase 1236)

Capítulos U-N2.9, U-N3.1 y U-N3.2. Los originales se rehicieron invirtiendo cada `diffs/<capítulo>.1236.diff` sobre el capítulo actual: el `patch -R` entra limpio y da 62.342, 116.430 y 104.310 caracteres (`wc -m`), los mismos de la nota del ajustador.

**Veredicto: CONFORME.** No corregí nada.

- **Lo que no se rompe:** los bloques de código de antes siguen todos (15, 35 y 31), y hay 3 nuevos (2 en U-N2.9, 1 en U-N3.1). No falta ningún destino de enlace ni ninguna cita «…» de 20 caracteres o más. Los únicos destinos nuevos son `#mr-escenarios`, `#mr-contextos` y `#mr-incrementos`, que existen en el marco (líneas 65, 86 y 135), con `<!-- etapa 6 -->`.
- **Pistas:** 17 de 17, 25 de 25 y 17 de 17, cada una debajo de su pregunta. Ninguna da la respuesta: remiten a la parte, la pregunta, la fila o el ejemplo. Las tres sin respuesta en la guía (T-N2.9.1, orden invertido; T-N3.2.2, sin el transformer; T-N3.2.4, sin `EsquemaBearer`) lo dicen y nombran la corrida que falta; T-N3.1.3 remite a «Lo que este ejemplo no mide».
- **Órdenes:** las sumadas coinciden con las `SALIDA.md`: los dos contenedores, `dotnet build` y `dotnet run` de EJ-N2.17 (líneas 14-36), los dos contenedores de EJ-N3.3 (líneas 21-33) y el `dotnet ef database update` completo (línea 189). El paso 8 de EJ-N1.20 que se manda reproducir trae su orden. El cambio de T-N3.2.3 queda bien: el paso 12 de la `SALIDA.md` de EJ-N3.6 mide el 400 con `null`.
- **Siglas:** E1 a E7, C1 a C5 e I0 a I7 se explican en el primer uso, con remisión al marco. `ART` se explica en el primer uso de cada capítulo. No quedan `PC:L…` ni `PA:L…` fuera de un `<!-- etapa 6 -->`.

**Para la presidencia:** las tres corridas que piden las pistas sin respuesta. En U-N3.1, el texto llama `ej-n3-3-pg` a la base, como su bloque de contenedores; el paso 11 de la `SALIDA.md` usa `tramos-pg`. Es coherente para el lector y no lo toqué.
