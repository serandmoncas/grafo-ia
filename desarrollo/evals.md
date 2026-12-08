---
title: "Evals (evaluaciones)"
date: 2026-12-08
tags: [desarrollo, etica]
aliases: ["Evals", "Evaluaciones de modelos"]
---

# Evals (evaluaciones)

Conjunto de casos de prueba con la respuesta esperada (o un criterio para juzgarla) que mide qué tan bien funciona un modelo, un [Prompt](../uso/prompt.md) o un [Agente de IA](../agentes/agente.md). Son a una aplicación con IA lo que las [pruebas](tdd-con-ia.md) son al código: sin ellas no sabes si un cambio de prompt o de modelo mejoró algo o rompió otra cosa.

Hay tres formas de calificar: comparar con la respuesta exacta, escribir una regla en código (¿el JSON es válido?, ¿cita una fuente?) o pedirle a otro modelo que juzgue con una rúbrica ("LLM como juez"). Los laboratorios usan evals de capacidad y de [Seguridad de la IA](../etica/seguridad-de-ia.md) antes de lanzar un modelo; en un proyecto propio basta empezar con 20 casos reales y correrlos cada vez que cambias algo.

Relacionado: [Pruebas y TDD con IA](tdd-con-ia.md) · [Ingeniería de prompts](../uso/ingenieria-de-prompts.md) · [Alucinación](../fundamentos/alucinacion.md) · [Alineamiento](../etica/alineamiento.md) · [Familia de modelos Claude](../claude/familia-de-modelos-claude.md)

Arriba: [Desarrollo de software asistido por IA](INDEX.md) · [Inicio](../README.md)
