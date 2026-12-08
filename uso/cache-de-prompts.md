---
title: "Caché de prompts y costos"
date: 2026-12-08
tags: [uso, claude]
aliases: ["Prompt caching", "Costo por token"]
---

# Caché de prompts y costos

Usar un modelo por la [API de Claude](../claude/api-de-claude.md) se paga por [Token](../fundamentos/token.md): los de entrada (lo que envías) y los de salida (lo que el modelo escribe), y los de salida cuestan varias veces más. En una conversación o un [Agente de IA](../agentes/agente.md) se reenvía todo el contexto en cada turno, así que el costo crece con la [Ventana de contexto](ventana-de-contexto.md).

La caché de prompts ataca ese problema: marcas el inicio fijo del prompt (instrucciones, documentos, definición de herramientas) y el proveedor lo guarda unos minutos. Las siguientes llamadas que empiezan igual leen esa parte de la caché a una fracción del precio normal (alrededor del 10 % en Claude, verificar en la [documentación de precios](https://platform.claude.com/docs/en/about-claude/pricing)) y responden más rápido. Regla práctica de [Ingeniería de contexto](ingenieria-de-contexto.md): lo estable va primero y lo que cambia va al final.

Relacionado: [API de Claude](../claude/api-de-claude.md) · [Token](../fundamentos/token.md) · [Ventana de contexto](ventana-de-contexto.md) · [Ingeniería de contexto](ingenieria-de-contexto.md) · [Familia de modelos Claude](../claude/familia-de-modelos-claude.md)

Arriba: [Usar un modelo: prompts y contexto](INDEX.md) · [Inicio](../README.md)
