Método: construcción de la lámina (carta 028 §3.6, fase 1237)
Fecha-hora: 2026-12-09T09:43-03:00
Quién: constructor de la lámina

# LG-05E 1.0: la construcción

**Dónde:** `LAM/LG-05E-SDD-Estandar/`, con `LG-05E.def.json`, `LG-05E.svg`, `LG-05E-pantalla.png` (2.400 × 7.039), `LG-05E.png` (3.600 de ancho), `Generadores/lg05e.py` y `verificar_lg05e.py` (copias adaptadas de la LG-05 2.0), `recortes/` y `LEEME.md` con el molde, las zonas, la cobertura, la verificación y las decisiones D1 a D11.

**La LG-05 no se tocó:** los md5 de su generador, verificador, definición, SVG y LEEME son los de antes de empezar.

## Lo que lleva

- **El mapa de la estructura**, en el lugar de la banda de producto:
  - seis capas en estratos: quién orquesta (arriba y con borde), la persona, el agente, los prompts y las skills, la constitución y los artefactos en el repo;
  - la tabla de variantes: Spec Kit (la persona), Spec Kit con un workflow (el CLI), Kiro (el producto) y BMAD 7.2.1 (la persona, con un agente guía), con la corrección de `SKI` §6.
- **Los pasos SK-0 a SK-9**, uno por comando, con el id de la investigación. La cadena arranca en la funcionalidad. Hay dos vueltas «se realimenta»: converge vuelve a `tasks.md`, y un requisito que cambia vuelve a `spec.md`.
- **Lo que queda afuera:** Scrum y el equipo. Del equipo, una sola remisión: «→ guía aparte, A CONSTRUIR».

## Verificación

- **Verde en los doce controles:** los once de la LG-05 y el 12 nuevo, «sin puente a Scrum ni equipo».
- **El control 1 lee los pasos de `SKI` §2.** Comprueba el id, el orden, el comando y la marca «(opcional)».
- **Prueba aislada (R4):** 17 roturas, de a una, y rojo en el control esperado cada vez.
- **Ancho estimado frente a Inkscape:** real/estimado ≤ 0,977 en las cuatro tipografías.

## Para los que siguen

- **Para el verificador (§3.8):** la hoja nombra SK-0 a SK-9 con sus comandos, y no nombra infraestructura propia. Se pasaron 14 términos privados por `LG05E_PRIVADOS`.
- **Para el retrazador (§3.7):** la §6 del `TR5` nuevo puede nombrar la LG-05E como lámina de la guía. Los conceptos de la hoja no llevan ids `T-N8.k.j`, porque el temario nuevo se escribía en paralelo. Si el `TR5` nuevo los fija, sumarlos es una corrección de la definición (LEEME, «Lo que queda para la coordinación»).
- **Citas:** las de Spec Kit se releyeron en el repo, en `v1.4.9`. De Kiro y de Böckeler sólo se usa lo que trae `SKI`.
