| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N3 |
| Corrige | — |
| Secciones leídas | Carta 012; pedido 001 entero; folio 002 §1–§5; folio 003; `00-Nucleos-Y-Cohesion.md` §0, §1, N3 en §2, §3, K17 y K19, §5; N3 y su refutación enteros; `N10` §3.2, §4, §5 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 y §3.3 (`IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md:L265-L295`); `Rule-Escalas-De-Juicio.md` §3.3 (L105-L126). Base IA.Knowledge.Base @ `4947314` |
| Lo que cargué de ellas | Quien aplica verifica; un `C` sólo funda una pregunta; la ausencia de un término, sólo con E1; la unidad de aplicación es el documento |

# Aplicación de la refutación de N3

## Índice

1. [Método](#1-método)
2. [Hallazgos](#2-hallazgos)
3. [Comprobación de conjunto](#3-comprobación-de-conjunto)

## 1. Método

Prefijos de N3 §0. Volví a correr cada comando de la refutación y abrí cada cita, sin cómputo. `MS-POL` se volvió a abrir el 2026-12-06 (actualizada el 2026-12-02). Ningún hallazgo es de clase `C`, así que ninguno va a «Preguntas abiertas». Resultado: 11 aplicados, 0 en parte, 0 rechazados.

## 2. Hallazgos

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N3.1 · P1 · E2+E1 | `P:02:L255` «Autorización siempre en el servidor [8]»; `P:05:L199` [8] = Blazor; N4 L58 y L70 delegan en N3; `grep -i 'AuthorizeView\|AuthenticationState\|Blazor'` en N3: L70, L90, L174, L250, ninguna sobre componentes; `MS-POL`: «Apply policies to Razor components» | Aplicar | §4 U-N3.4: T-N3.4.5 nuevo (política en el panel, frontera con N4), nivel condicionado a K-N1.a; §7 K-N1.a | T-N3.4.5 con ancla y fila de preguntas |
| H-N3.2 · P1 · E1+E2 | `AUTH:L195`, `L217`, `L574`, `STK:L299` son ítems de inventario; `grep -c -i identity` da 0 en los 6 índices de `P:` y en `Final-Plan-Trabajo.md`; `IdentityService.cs:L7`, `UserStore.cs:L12-L13` coinciden; `grep -rl AddIdentity…` en LD y LE: 0 archivos | Aplicar | §4 T-N3.3.3: equivalencia SIN VERIFICAR, ancla [8], sin ejemplo existente; §7 elevada con K-N1.a; §8 fila 5 | Ya no hay rótulo E2 sobre la equivalencia |
| H-N3.3 · P1 · E4+E2 | `N10` §5.4 (opcional; «nivel: sin fuente»); `N1:L232` «sin fuente hasta K-N1.a»; `grep -c JWT` en `P:01` y `P:02`: 0 y 0 | Aplicar | §2 desacuerdo 2; §4 nota de nivel, U-N3.3, T-N3.3.2, U-N3.4 (recurso opcional); §5 EJ-N3.7 y EJ-N3.12 | `grep complementario` en N3: queda sólo la escala (L129) y las cuentas de técnico y consulta |
| H-N3.4 · P1 · E2 | U-N3.2 «Esencial» y T-N3.2.2 con «esquema Bearer» (N3 v1.0 L154, L158) | Aplicar | §4 U-N3.2: T-N3.2.2 = seguridad declarada (esencial, `REST:L3025`); T-N3.2.4 nuevo = Bearer, sin fuente hasta K-N1.a; §5 EJ-N3.4 | Sin renumerar: EJ-N3.6 sigue en T-N3.2.3 |
| H-N3.5 · P1 · E1+E4 | `awk` por unidad: preguntas sólo en U-N3.1 y U-N3.2; sin metodología U-N3.5 a U-N3.7; «cuándo no aplica» 1 vez; 18 temas | Aplicar | §4: nota de forma; tabla «Preguntas por tema» (identificadora, dos guías, cierre) en U-N3.1 a U-N3.6; preguntas guía en U-N3.7; metodología en U-N3.5 a U-N3.7 | E1: 20 temas y 20 filas de preguntas; 7 unidades con preguntas y metodología |
| H-N3.6 · P2 · E2 | `REST:L717-L725` «tres proyectos independientes», `RestApiJwt.Auth` «Servicio de autenticación»; `AUTH:L280` «Arquitectura B: servicio de autenticación independiente» | Aplicar | §5 EJ-N3.7: arquitectura B, opcional; se toman sólo token, claims y vencimiento; §4 U-N3.7 metodología y ejemplos | EJ-N3.7 aparece en U-N3.7 sólo por su topología |
| H-N3.7 · P2 · E1 | `IdentityService.cs:L18-L19` constantes; `grep` de clave: L11 en `appsettings.json` de Auth y de Api; `REST:L4456` | Aplicar | §5 EJ-N3.8 marcado simplificación de laboratorio; §4 U-N3.5 criterios de calidad (malo y bueno) y ejemplos | Los valores no se transcriben |
| H-N3.8 · P2 · E2 | `P:02:L251` nivel 3 «Previsto, sin funciones propias (Etapa 2)»; N3 v1.0 L186 reconoce «sin fuente en el Plan» | Aplicar: a opcional, en su lugar | §4 T-N3.4.4 opcional e ILUSTRATIVO; §5 EJ-N3.12 opcional, se construye sólo con regla de NI | Coherente con H-N3.3 |
| H-N3.9 · P2 · E2 | `P:01:L277` ampliación: «cuentas de técnico y de consulta», no niveles; `P:02:L251-L252` | Aplicar | §4 U-N3.4 Nivel: técnico y consulta complementario (`L277`); niveles 3 y 4 sin fuente (`L251`, `L252`) | Cada nivel con su línea |
| H-N3.10 · P3 · E1 | `grep -n 'camino feliz'` en `TAUTH`: L200; L198 dice «Tres consecuencias de diseño…» | Aplicar | §2 tabla de voces, V-QA | `grep L198` en N3: 0 |
| H-N3.11 · P3 · E2 | EJ-N3.2 «sin salida registrada»; `ls` de `LE/src/MovilidadUrbana.ApiWeb/Controllers/`: `LocalidadesController.cs` | Aplicar | §2 desacuerdo 1: premisa reformulada (los dos usan controllers; sólo `JWT/` tiene capturas) | Premisa coincide con EJ-N3.1 y EJ-N3.2 |

## 3. Comprobación de conjunto

- El documento sigue autocontenido: §7 K-N1.a enumera todo lo condicionado (T-N3.2.4, T-N3.3.2, T-N3.4.5, EJ-N3.7, EJ-N3.9 y la equivalencia con Identity), y §9 suma las fuentes nuevas.
- Lo que no pidió ningún hallazgo no se tocó: mapa, cadena de §3, dependencias de §6 y K17 y K19.
- N3 tiene ahora §11 «Control de cambios» (1.0 comisión, 1.1 esta aplicación) y su última línea es la de abajo [E1: `tail -n 1`]. Tamaño: 46.928 caracteres (`wc -m`).

Sigue: integración (WF3) · presidencia
