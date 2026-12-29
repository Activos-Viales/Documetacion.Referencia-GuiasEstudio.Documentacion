# U-N1.2 · Escritura (fase 1144, cap. 5)

2026-12-09 · mesa de escritura (carta 019 §2.3; despacho 1144). Voces de `TR` §1: V-NET, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`):** apertura 2.098; T-N1.2.1 17.527; T-N1.2.2 11.182; T-N1.2.3 4.757; T-N1.2.4 12.204. Total 47.768: 2,0× los 24.000 de `TR` §3 (sin recortar, carta 019 §5).

**Lo que `PL` 0.4 no resolvió:**
1. T-N1.2.2 y T-N1.2.4, sin pregunta propia: `ART:L656` pide escribirle una a T-N1.2.2 o justificar la fusión; `PL` §5.2 dice que no se inventa. Seguí `PL`: abre con «Pregunta: la de T-N1.2.1» y una frase dice por qué (pesa la fuente, no abre otra necesidad).
2. Ext sin carpeta en `RG/`: «Dónde» con URL, commit y fecha.
3. AC de la cadena ya corrido: «AC, con `SALIDA.md`», como la 1143.
4. Parte 7 sin plantilla (T-N1.2.3): «No aplica» y lista; T-N1.2.2 comenta la frase de la fuente que va al ADR.
5. Remisión a otro documento de la misma guía (N3, T-N3.1.5): la marqué `<!-- etapa 6 -->`, como si fuera otra guía.
6. Glosario: capa, DTO, metadato del ensamblado, transitividad (no edito `RG/Anexos/`).

**V-NOV:** se perdía en (a) las seis capas sin definir: bloque de términos al abrir la parte 2; (b) `MSB4006` en `Infrastructure` y no en `Domain`: trampa; (c) `GetReferencedAssemblies` y «metadato»: una frase cada uno; (d) «composition root» en la cita de Microsoft: remite a T-N1.3.2; (e) «DTO»: definido. Sigue declarado: Hexagonal frente a Onion, SIN VERIFICAR.

**Decisiones técnicas que se avisan:**
1. **`VIS`:** sumé la fila de eShopOnWeb (carta 019 §1, regla 5): público, `HEAD` `4da8212`, medido de nuevo con el `ls-remote` de §2.1.
2. **EJ-N1.10:** leí las `<ProjectReference>` de los `.csproj` en `4da8212` (raw de GitHub, `curl`, sin cómputo) y el aviso de archivado en la página del repo. Hallazgo: `ApplicationCore → BlazorShared`. Lo uso como lectura; que `BlazorShared` haga de `Contracts` va como lectura de la guía, no medida.
3. **R3:** abrí la página de Microsoft (actualizada el 2026-12-04) y la de Martin el 2026-12-09; las citas de `ART`/R6 coinciden. Páginas abiertas: 3 (Microsoft, Martin, eShopOnWeb).
4. Pasos 5 y 6 de EJ-N1.11 en T-N1.2.1; 7 y 4 en T-N1.2.4, como mapeó el ejecutor.
5. La lámina LG-01 dibuja Panel → Application; el texto describe el código, Panel → Contracts (despacho).
6. Plan citado por nombre (`PC:L178`, `L230`, `L339`; `PA:L239`; `PG:L198`), carta 019 §5.
7. «Dónde» de EJ-N1.11 cita `883da15`, de la rama local sin push: si el commit de la presidencia cambia, hay que actualizar las cuatro menciones.

**Para la presidencia:** pisé `s0.md` a `s4.md` del scratchpad de la sesión al medir; si eran de otro agente, se regeneran.

Sin BLOQUEO.
