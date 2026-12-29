Método: mesa de escritura del capítulo (carta 019 §2.3; despacho 1147), fase 1147
Fecha-hora: 2026-12-09 · Quién: escritura de U-N4.10 (V-NET, V-WEB, V-UX, V-EDM, V-ACA, V-NOV)

# U-N4.10 · Escritura

## Largo (`wc -m`)

| Parte | Total | Código |
| --- | --- | --- |
| Apertura (con ejemplo base) | 5.232 | 0 |
| T-N4.10.1 | 18.545 | 6.565 |
| T-N4.10.2 | 22.502 | 9.295 |
| T-N4.10.3 | 22.763 | 8.043 |
| T-N4.10.4 | 24.476 | 11.338 |
| **Capítulo** | **93.518** | 35.241 (38 %) |

TR: 24.000 (3,9×). Lo empuja M4: 16 archivos a mano. Van en parte sólo `CosturaTests.cs` y `NavegadorDePrueba.cs` (`Largo.codigo.md` §5). Sin recorte (carta 019 §5).

## Lo que PL no resolvió

- Ejemplo base en la apertura (PL §4): EJ-N4.21 recorre las cuatro secciones; va una vez con sus seis campos y cada sección lo nombra.
- Una falla que enseña en dos temas (F1 en el contrato y en la matriz): va entera en T-N4.10.2 y, en T-N4.10.4, sólo su fila.
- El ancla pública de lo privado: TR §3 dice `PLAN:L366`, pero la regla está en `PLAN:L374`. Lo que EJ-N4.21 no demuestra va «criterio de esta guía», sin cita.

## V-NOV

- Se pierde en: npm, TypeScript, empaquetador, bundle, capa de interop, `DotNetObjectReference`, acuse, target de MSBuild, archivo de bloqueo, manifiesto de estáticos, único generador, insumo de construcción y fixture. Cada término se define la primera vez que aparece y va al glosario. T-N4.10.3 abre con el diagrama de los tres targets.
- F2 con `dotnet run`: explicado con F2a a F2d.
- JavaScript básico y tipos de TypeScript se dan por sabidos (deuda del temario, como en U-N4.6).

## Decisiones técnicas (se avisan)

1. **Versiones:** van las de la corrida (TS 7.0.2, esbuild 0.28.2, `@types/node` 22.20.7, Bootstrap 5.3.9, `@types/leaflet` 1.9.23), no las de `ART` §5.1.5 (5.9.3, 0.25.12, 22.20.1, 5.3.8, que eran SIN VERIFICAR). Es candidata a errata de `ART`.
2. **Node:** el 2026-12-09, nodejs.org lista la 22 como LTS y enlaza v22.24.0, más nueva que la 22.23.5 fijada. El fin de soporte no figura en la página: sigue SIN VERIFICAR (TR §9).
3. **El fixture se escribió a mano** y lo vigilan las dos mitades. No se regeneró desde una captura en un navegador: lo declaro y lo dejo como criterio.
4. **La matriz va en dos tablas:** la medida (`SALIDA.md` §9) y la de lectura, que es criterio, con la columna del anfitrión HTML SIN VERIFICAR.
5. **E5** remite a T-N9.5.2. Sin circuito, nada está medido.

## Pendiente para la presidencia

- El clic en un navegador y el comando único con Node y el SDK juntos: pendiente de corrida (BLOQUEO del ejecutor).
- `Ejemplos.sln` y `Ejemplos/README.md` no suman EJ-N4.21 todavía.
- La revisión del commit de la carpeta todavía no existe.

## Investigación (R1)

0 búsquedas; 3 páginas: nodejs.org *Previous releases*, npm *npm-ci*, MSBuild *How MSBuild builds projects*. `MS-JS` y `LF-INS`, de `ART`/`ENM-E` y U-N4.6. R5 no aplica.
