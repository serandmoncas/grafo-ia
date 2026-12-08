---
title: "Transformer"
date: 2026-12-04
tags: [fundamentos, arquitectura]
---

# Transformer

Arquitectura de red neuronal presentada en 2017 por un equipo de Google en el artículo "Attention Is All You Need" ([arXiv:1706.03762](https://arxiv.org/abs/1706.03762)). Su idea central es el [Mecanismo de atención](mecanismo-de-atencion.md): cada [Token](token.md) mira a los demás para decidir qué es relevante. En los LLM que generan texto, cada token solo mira a los anteriores, porque el siguiente todavía no existe. Se entrena en paralelo y escala muy bien, por eso es la base de casi todos los [Modelo de lenguaje grande (LLM)](llm.md).

El tamaño de lo que puede "mirar" a la vez es la [Ventana de contexto](../uso/ventana-de-contexto.md).

Relacionado: [Mecanismo de atención](mecanismo-de-atencion.md) · [Modelo de lenguaje grande (LLM)](llm.md) · [Token](token.md) · [Ventana de contexto](../uso/ventana-de-contexto.md)

Arriba: [Fundamentos de la IA](INDEX.md) · [Inicio](../README.md)
