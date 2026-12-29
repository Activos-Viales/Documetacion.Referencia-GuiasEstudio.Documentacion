# D37 · lgs (LG-01, LG-02, LG-05 y cifras) · 2026-12-10

Inicio: RG `9bf0c52`, `status --porcelain` vacío; ningún V015 «EN CURSO».

Temario, «Prerreq.»: U-N8.0 «U-N11.2 y U-N11.3 (guía 4), con su prerrequisito U-N11.1; […] La guía 3 deja de ser prerrequisito»; U-N8.1 «U-N1.2. Recomendadas, no requisito: U-N7.3, U-N7.4 y U-N7.5»; U-N8.2 «U-N8.1; U-N1.2, U-N1.6. Sin U-N7.3». Coinciden con D37.

| Archivo | Antes | Después | De dónde |
|---|---|---|---|
| LG-01.def.json «Hilo n» y lg01.py L269 | «(trazado §6)» | quitado | la guía 1 no tiene sección de las nueve preguntas |
| LG-02.def.json X4b, marca | «(N9 §6, fila «Entrega N5»…, citada en el trazado §4)» | «Fuente: criterios del complemento de Mapas, T-N9.3.3 y T-N9.3.4; el caso de QGIS, en T-N5.4.2» | §6 de T-N9.3.3 («sin bajas») y T-N9.3.4; T-N5.4.2 («La aplicación no pisa una corrección hecha desde QGIS») |
| LG-05.def.json U-N8.0 | Antes: guía 3 + guía 4 | Antes: guía 4, U-N11.2 y U-N11.3 | temario |
| ídem U-N8.1 | Antes: guía 3 + U-N1.2 | Antes: U-N1.2; bloque nuevo «Recomendadas, no requisito: → guía 3, U-N7.3 a U-N7.5» | temario |
| ídem U-N8.2 | Antes: U-N7.3 + U-N1.2 y U-N1.6 | Antes: guía 1, U-N1.2 y U-N1.6 | temario |
| verificar_lg01/02/05.py | — | 13/12 «sin trazado» (forma del 12 de LG-05); LG-05: 13 «antes» contra el temario | D37 |
| Rutas-De-Lectura.md | «de la 1 a la 7» | «de la 1 a la 8» | temario |
| Estoy-Aca-Que-Aplico.md (2 filas) | «5 · Desarrollo con SDD» | «5 · SDD (Spec Kit)» | temario |
| Marco-De-Referencia.md | «…la 7 va última porque espera a UICascaron» | «de la 1 a la 8 […]; la 8 va después de la 5 y del complemento de entorno, que es lo que pide en el temario, y la 7 espera a UICascaron» | filas U-N14.x |

Verificadores: las tres en VERDE (LG-01 y LG-05 «trece controles»); `--vacia` rc 1 en las tres. Fallas plantadas en copias .prueba-d37 (borradas): rc 1, nombrando la falla: LG-01 y LG-02 «cita el trazado: …(trazado §6)»; LG-05 «13 antes: U-N8.2: «Antes: → guía 3, U-N7.3» pide U-N7.3». PNG de pantalla mirados: se leen bien.

Barrido (definición, SVG y lgNN.py; sin LC-00): sólo LG-01 y LG-02, corregidas; «Trazada al código» (LG-05) queda; LG-04 `nota` (no dibujada) cita «Trazado de la guía 4»: no se tocó.

## Para la presidencia
- LG-02 X4b dice «A CONSTRUIR»; T-N5.4.2 dice que EJ-N5.13 está «construido».
- Marco L197 «guía 1» a «guía 7», tabla sin la 8, y fila N6 «1, 2, 3, 5 y 7».
- README del mapa L87 «5 · Desarrollo con SDD» (tabla de LC-00).
