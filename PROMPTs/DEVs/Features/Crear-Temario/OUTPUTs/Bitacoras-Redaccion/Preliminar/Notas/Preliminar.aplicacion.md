# Fase 1161 · aplicación (rol 4)

2026-12-09. Edité `armar.sh`, las tres `Entradas/`, `LEEME.md` y `Prueba-Identificacion.md`; no toqué capítulos ni `RG/`. Sin contenedores, commit ni push.

## Hallazgos de la revisión

1. **Aplicado.** Una pregunta crítica por capítulo, con datos nuevos: `Obras.Web`/`Obras.Datos`, puentes y turnos. Para no delatar el concepto, los grupos llevan sólo el id. Sin respuestas.
2. **Aplicado como glosario; el anexo, rechazado.** «Términos del caso» en cada entrada (G1 y G2: 2.444; G3: 3.007), tomados del marco §2-§5 y §9. El marco no entra: tiene 97 renglones con anclas de la bitácora y nombra `IDEA` 4 veces. Si se lo quiere como anexo, decide la presidencia.
3. **Aplicado.** `armar.sh` copia `Plantilla-Historia-De-Usuario.md` sin cambios (control: igual). El terminado va en una línea en la entrada de G3.
4. y 11. **Aplicado en el LEEME:** qué son (E), (AC) y Ext pendiente; A CONSTRUIR suelto; `SALIDA.md` no viaja y los pasos se siguen a mano.
5. **Aplicado en `armar.sh`:** «T-… (en la guía completa)», sin repetir el id. Dentro de un paréntesis la nota va entre corchetes, y si es otra pieza dice «guía n» o «complemento». Quedan 0 «en la guía completa:» y 0 «((». Cubre los hallazgos 3, 4 y 5 del armador.
6. **Aplicado: control 4b.** Busca, con el código en línea, `SIGLA:L`, `` `ART` § `` y «deuda del temario». Encuentra en G1 25 renglones: `ARQ:L55` (1), `ART` § (17) y deuda (8). No se corrigen: van a la 1163.
7. **Aplicado.** En el índice de G1, U-N1.8 y U-N3.7 llevan «**Entero** (no tiene secciones)»; el «Cómo leer» lo dice.
8. **A la 1163:** `PAN` se usa antes de definirse; es del capítulo.
9. **Aplicado:** «…para responder la pregunta de una prueba?». Es la única que difiere del capítulo.
10. **Sin cambios.** El despacho dice que el caso va «sin cambios»: su frontmatter queda para la presidencia.

## Prueba aislada

- **Enlaces:** fixture de 12 casos (misma pieza, otra guía, complementos, marco, con y sin paréntesis, rango, código en línea): 11 bien; un enlace seguido de «(» sale sin espacio, y no aparece en los documentos.
- **Control 4b:** en una copia sembré `XYZ:L12`, `PAN:L7`, `ZZ-1:L3`, `` `ART` §3 `` y «deuda»: marcó todo, y no marcó `ARQ:L99` dentro de un bloque.

## Corrida final (`./armar.sh`, dos veces: salida 0 y el mismo sha256)

```
wc -m: G1 284949 · G2 107865 · G3 96426 · LEEME 3999 · Prueba 3944 · Caso 30478 · Plantilla 4579
rótulo 42/42 · 9/9 · 9/9 | rotos 0 | anclas repetidas 0 | 4: ninguna | 4b: G1 25 (arriba)
hosts, IP y privados: ninguno | comentarios: 0 | orden y temas: igual | láminas y plantilla: igual
secciones > 30.000: ninguna (máx. T-N7.3.3 21369) | guias- de la 1161: 0 contenedores, 0 volúmenes
enlaces a texto 655: (en la guía completa) 327 · [..] 44 · «, en la guía completa)» 62 · otra guía 51 · complementos 74
```

«Cómo leer»: G1 2.960, G2 2.728, G3 2.847 (tope 3.000). Quedan 4 casos de «(…) (en …)» seguidos, como «(opcional) (en la guía completa)». Es un P3 y no se tocó.
