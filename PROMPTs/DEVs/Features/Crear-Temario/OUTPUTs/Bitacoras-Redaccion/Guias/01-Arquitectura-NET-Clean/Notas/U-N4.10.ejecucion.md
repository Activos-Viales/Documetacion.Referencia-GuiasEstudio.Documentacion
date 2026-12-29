Método: ejecutor del capítulo (carta 019 §2.2), fase 1147
Fecha-hora: 2026-12-09T07:55-03:00
Quién: ejecutor de U-N4.10

# U-N4.10 · Ejecución

| Ejemplo | Temas | Estado | Dónde | Salida y turnos |
| --- | --- | --- | --- | --- |
| EJ-N4.21 | T-N4.10.1 a .4 | AC: construido y corrido (A MEDIR → medido, salvo el navegador) | `RG/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/` (README, SALIDA) | `SALIDA.md`; turnos 1031 (versiones npm), 1032 (Node), 1038, 1042, 1045 (iteración .NET), 1048 (corrida final). Todos terminados, salida 0 |

Cómputo: unas 7 min en total. Sin volúmenes, sin base. Imágenes: `node@sha256:1314fb30ec37…` (Node 22.23.5, npm 10.9.9) y `sdk:10.0.403` (`sha256:212fe4cb…`).

## Lo que la escritura tiene que saber

- **Forma:** `mapa-tramo/` (TS) → biblioteca Razor `Tramos.Mapa` (único generador; `_content/Tramos.Mapa/js/main.js`) → panel `/mapa`. Contrato gemelo `contrato.ts` / `Contrato.cs`; callback `"TramoActivado"`; acuse `tramo-activado`; `version` comparada de los dos lados. Tramo ILUSTRATIVO `RN99990040`.
- **Versiones medidas** (difieren de ART §5.1.5, que dice TS 5.9.3, esbuild 0.25.12, @types/node 22.20.1, Bootstrap 5.3.8): TypeScript 7.0.2, esbuild 0.28.2, Leaflet 1.9.4, Bootstrap 5.3.9, @types/node 22.20.7, @types/leaflet 1.9.23, con fecha del registro npm.
- **Batería 7/7; pruebas .NET 6/6.** El viaje: la llamada que hizo `dist/main.js` en la batería se despacha con `DotNetDispatcher` sobre un `JSRuntime` real (sin navegador) y llega al `EventCallback`.
- **Fallas con salida:** F1 callback distinto → batería verde, viaje rojo: «does not contain a public invokable method with [JSInvokableAttribute("AlActivarTramo")]»; F2 sin target → manifiesto 0, **en Development igual 200** (sirve la carpeta), publish desde limpio sin `js/` y 404, segundo publish 200; F3 → 500 e `InvalidOperationException` del prerender; F4 → `EBADENGINE`. Sin Node: el target corta con mensaje propio.
- La matriz va en `SALIDA.md` §9.

## BLOQUEO

- **Navegador:** ninguna imagen permitida lo trae. Leaflet dibujando, el clic y el viaje por el circuito: SIN VERIFICAR (§10), pendiente de corrida.
- **Un solo comando** (`dotnet build` con Node y SDK juntos, criterio de T-N4.10.3): no hay imagen con los dos. Medido por partes.

## Decisiones técnicas (se avisan)

1. Núcleo (`tramos.ts`) separado del dibujo con Leaflet: Leaflet no carga en Node.
2. Tres targets (construir / entregar / declarar); npm sólo si cambió una fuente.
3. Sumé `@types/leaflet` 1.9.23 (no estaba en el despacho): Leaflet no trae tipos.
4. Node en un solo lugar: `engines` + `.npmrc engine-strict`.
5. Sin proyecto Contracts: el ejemplo no usa la API.
6. `main.js` avisa en consola si .NET rechaza (la fuente privada lo calla).

## Desvíos

- Leí del host `docker image inspect` (los digests del despacho) y un `docker ps` final.
- No edité `Ejemplos.sln` ni `Ejemplos/README.md` (comunes, en paralelo): faltan 3 proyectos y la fila de EJ-N4.21.
