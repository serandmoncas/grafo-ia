---
title: "RAG (generación aumentada por recuperación)"
date: 2026-12-04
tags: [uso, memoria]
aliases: ["Retrieval-Augmented Generation", "GraphRAG"]
---

# RAG (generación aumentada por recuperación)

Técnica en la que, antes de responder, se buscan fragmentos relevantes en una base de documentos (casi siempre con [Embeddings](../fundamentos/embeddings.md)) y se insertan en la [Ventana de contexto](ventana-de-contexto.md). Reduce [alucinaciones](../fundamentos/alucinacion.md) y permite usar información privada o reciente.

Su variante GraphRAG recupera sobre un [Grafo de conocimiento](../memoria/grafo-de-conocimiento.md): trae un nodo y sus vecinos, no solo textos parecidos.

Relacionado: [Embeddings](../fundamentos/embeddings.md) · [Ventana de contexto](ventana-de-contexto.md) · [Grafo de conocimiento](../memoria/grafo-de-conocimiento.md) · [Memoria de IA](../memoria/memoria-de-ia.md)

Arriba: [Usar un modelo: prompts y contexto](INDEX.md) · [Inicio](../README.md)
