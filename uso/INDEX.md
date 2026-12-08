# Usar un modelo: prompts y contexto

Up: [Inicio](../README.md)

- [Prompt](prompt.md): La instrucción o mensaje que se le da a un modelo.
- [Ingeniería de prompts](ingenieria-de-prompts.md): Práctica de redactar prompts claros: decir el objetivo, dar contexto, mostrar ejemplos (few-shot), pedir un formato, separar instrucciones de datos (por ejemplo con etiquetas XML) y dejar que el modelo piense antes de responder (Razonamiento extendido).
- [Ventana de contexto](ventana-de-contexto.md): Cantidad máxima de tokens que un modelo puede considerar a la vez: el Prompt, el historial, los documentos y la respuesta.
- [Ingeniería de contexto](ingenieria-de-contexto.md): Diseñar todo lo que entra a la Ventana de contexto: instrucciones del sistema, archivos como CLAUDE.md, resultados de herramientas, memorias y documentos recuperados con RAG (generación aumentada por recuperación).
- [RAG (generación aumentada por recuperación)](rag.md): Técnica en la que, antes de responder, se buscan fragmentos relevantes en una base de documentos (casi siempre con Embeddings) y se insertan en la Ventana de contexto.
- [Razonamiento extendido](razonamiento-extendido.md): Capacidad de un modelo de "pensar" paso a paso antes de dar la respuesta final.
- [Multimodalidad](multimodalidad.md): Capacidad de un modelo de trabajar con varios tipos de entrada o salida: texto, imágenes, PDF, audio.
- [Caché de prompts y costos](cache-de-prompts.md): Cómo se cobra por token y cómo la caché abarata reenviar el mismo contexto.
