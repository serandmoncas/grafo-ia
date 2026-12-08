---
title: "Modelos abiertos y cerrados"
date: 2026-12-08
tags: [fundamentos, etica]
aliases: ["Open weights", "Modelos de pesos abiertos", "Open source vs closed"]
---

# Modelos abiertos y cerrados

Un modelo **cerrado** solo se usa a través del servicio de quien lo creó, por una app o una API: [Claude](../claude/claude.md) es un ejemplo. Un modelo **abierto** (más exacto: "de pesos abiertos") publica sus pesos, los números que resultan del [Preentrenamiento](preentrenamiento.md), para que cualquiera lo descargue, lo corra en su propio equipo y le haga [Ajuste fino](ajuste-fino.md). Llama de Meta, Mistral, Qwen o DeepSeek son familias conocidas (verificar las versiones vigentes). Casi nunca se publican también los datos de entrenamiento, por eso "código abierto" no es del todo exacto.

La elección es un intercambio. Los cerrados suelen estar en la frontera de capacidad y no exigen hardware propio. Los abiertos dan control, [Privacidad y datos](../etica/privacidad.md) locales y costo fijo, a cambio de operar la infraestructura. Para la [Seguridad de la IA](../etica/seguridad-de-ia.md) también hay debate: abrir los pesos facilita la investigación y la auditoría, pero también quitar las salvaguardas.

Relacionado: [Modelo de lenguaje grande (LLM)](llm.md) · [Ajuste fino](ajuste-fino.md) · [Privacidad y datos](../etica/privacidad.md) · [Seguridad de la IA](../etica/seguridad-de-ia.md) · [API de Claude](../claude/api-de-claude.md)

Arriba: [Fundamentos de la IA](INDEX.md) · [Inicio](../README.md)
