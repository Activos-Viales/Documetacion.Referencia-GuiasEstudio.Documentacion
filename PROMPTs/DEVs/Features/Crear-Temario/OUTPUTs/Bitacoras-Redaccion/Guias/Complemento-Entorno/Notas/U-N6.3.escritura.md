Método: mesa de escritura (carta 019 §2.3), fase 1143 · Fecha: 2026-12-09 · Voces: V-OPS (técnica), V-ACA, V-EDM, V-NOV

# U-N6.3 · Escritura

**Caracteres (`wc -m`):** apertura 1.801; T-N6.3.1 7.036; T-N6.3.2 13.108; T-N6.3.3 7.038; T-N6.3.4 7.864; fuentes 698. Total 37.545 (trazado: 24.000 + 1.500, SIN MEDIR). T-N6.3.2 dobla porque transcribe completas las dos salidas (E5-6, E5-3) y los dos archivos que el lector escribe (M4).

**Lo que `PL` no resolvió:**
- Marca PPS mixta de la unidad (esencial T-N6.3.1/2; opcional T-N6.3.3/4): se escribió «esencial (…); opcional (…)». `PL` §4 pide un solo valor.
- Ejemplo que es configuración sin corrida (EJ-N6.8): estado «E, contraejemplo; configuración sin corrida». G2 pide salida capturada a todo E: la sección declara que nada se presenta como salida suya. Lo decide la revisión.
- Lista de fuentes: bloque «Fuentes del capítulo» al final, para la etapa 6 (M1).
- Glosario común: términos nuevos para `RG/01-Marco-De-Referencia/Glosario.md` (no lo edité): capa del entorno, toolchain, `global.json`, `rollForward`, fin de línea (CRLF/LF), `.gitattributes`, `.editorconfig`, devcontainer, etiqueta, digest, «dubious ownership».

**V-NOV marcó:** «toolchain», «CRLF», «digest», «runtime», «banda 4xx», «dubious ownership». Se definen en su primer uso; «banda» se explica con el ejemplo 10.0.4xx. Marcó que E5-6 y E5-2 usan versiones viejas (10.0.400, rc.2, sdk:8.0): cada sección dice que son de aquella corrida, no las de la casa.

**Decisiones técnicas (se avisan):**
1. El modelo de `global.json` y `.gitattributes` es la raíz de `RG/` (`79d501f`): valen para todos los ejemplos del caso. El `.gitattributes` del texto es un subconjunto de esas líneas; E5-3 prueba sólo la regla `*.sh eol=lf`; la combinación `* text=auto` (sin `eol=lf` general) no se corrió: SIN VERIFICAR en el texto.
2. EJ-N6.8: se cita por línea sin transcribir `devcontainer.json:L3`, la cabecera del `Dockerfile` ni nombres de volúmenes/contenedores propios. Medido [E1]: LE no tiene `global.json` ni `.gitattributes` en `origin/main` (`git ls-tree`): suma al contraejemplo.
3. El devcontainer mínimo de la parte 7 de T-N6.3.3 va ILUSTRATIVO, sin corrida.
4. Digest de `postgis:18-3.7`: EJ-N6.6 no tenía `SALIDA.md` al escribir; se remite a ella sin valor. La republicación del 2026-12-07 va SIN VERIFICAR.
5. Plan de Trabajo (`PV/`, privado): citado como «el Plan de Trabajo de la PPS», con su texto (tarea 5, «versiones fijadas»; DoD 4), sin ruta.
6. Fuentes oficiales abiertas el 2026-12-09, con cita literal: Microsoft Learn (global.json), git-scm (gitattributes), containers.dev, docs.docker.com (digests). `GEN` re-medido en `19fa5b9`: L290, L1353, L1356, L1407, L1531, L1534, L1537, L1540, L1549, L2536-L2537, L2580, L2603, L2607, L2619.
7. `.editorconfig` se trata como «qué no es» en T-N6.3.2 (opcional, el Plan no lo nombra).
