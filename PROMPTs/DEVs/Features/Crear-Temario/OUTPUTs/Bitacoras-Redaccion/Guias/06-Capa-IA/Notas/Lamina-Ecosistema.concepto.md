# Concepto de lámina · Tu ecosistema de IA local (T-N12.3.5 y T-N12.3.6)

Fase 1219 · forma de `TR-G6` §6 · va al circuito de pizarras. Genérica: nada de la casa.

**Pregunta que abre:** «¿Está listo mi servidor?», con su rama «no»: falta el modelo → perfil `descarga`.

**Preguntas, en orden, con su artefacto:**
1. ¿Qué modelo entra en mi máquina? → clase 4B cuantizada, contexto acotado.
2. ¿Qué servicios monto? → `compose.yaml`: motor, gateway, interfaz web (opcional).
3. ¿Quién llega? → un puerto, sólo `127.0.0.1`.
4. ¿Está listo? → `/v1/models` nombra el modelo.
5. ¿Qué tan rápido? → tokens/s, medidos en tu máquina.
6. ¿Y el editor? → `/v1/chat/completions`, opcional.

**Qué se ve primero:** la máquina del pasante como un recuadro; adentro, el compose con el motor en su red interna, y una sola puerta (el gateway) hacia la aplicación, el editor y `curl`.

**Hermanas:** la LG-06 (el adaptador de la aplicación es el que entra por la puerta) y la de contenedores de U-N6.2 (volumen nombrado).

**Elementos, con su texto exacto** (12):
1. «Tu ecosistema de IA local»
2. «Tu máquina: CPU y 16 GB»
3. «motor · Ollama · red interna, sin salida»
4. «modelo clase 4B · contexto acotado»
5. «volumen de modelos: queda al bajar todo»
6. «descarga: una vez, con salida a internet»
7. «gateway · un puerto · sólo 127.0.0.1»
8. «interfaz web (opcional)»
9. «¿Listo? la lista de modelos lo nombra»
10. «tokens por segundo: medí los tuyos»
11. «tu aplicación → adaptador»
12. «tu editor (opcional) → /v1»

**Boceto:**

```text
+---------------- (2) Tu máquina: CPU y 16 GB ----------------+
| (1) Tu ecosistema de IA local                              |
|  (11) tu aplicación --+                                     |
|  (12) tu editor ------+--> (7) gateway 127.0.0.1           |
|        curl ----------+        |  red interna              |
|                                +--> (3) motor --- (5) vol. |
|                                |     (4) modelo 4B         |
|                                +--> (8) interfaz web       |
|  (6) descarga ---> internet         (5) vol.               |
|  (9) ¿listo?   (10) tokens/s                                |
+-------------------------------------------------------------+
```

Sin números medidos en la lámina: los valores viven en la guía.
