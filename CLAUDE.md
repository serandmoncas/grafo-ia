# Grafo de IA: instrucciones para agentes

Este proyecto sigue el Método IA. Lee [`PROYECTO.md`](PROYECTO.md) antes de proponer trabajo.

Este vault es un grafo de conocimiento sobre IA, Claude y desarrollo asistido por IA. Cada nota `.md` es un nodo (un concepto) y cada enlace markdown es una arista. Úsalo como memoria: es la fuente de verdad para responder preguntas del curso, y crece cuando aprendes algo nuevo.

Entrada al grafo: [README.md](README.md). Cada carpeta tiene un `INDEX.md` con una línea por nodo.

## Cómo responder una pregunta usando el grafo

<!-- TODO (Sergio): escribe aquí, en 5 a 10 líneas, cómo debe navegar la IA.
     Es la decisión central del experimento con Javier. Preguntas que te ayudan:
     - ¿Por dónde entra? ¿El README, el INDEX del tema o una búsqueda (grep) del término?
     - ¿Cuántos saltos sigue desde el nodo de entrada? (1 salto = vecinos; 2 = vecinos de vecinos).
       Más saltos dan más contexto pero llenan la ventana de contexto.
     - ¿Qué enlaces sigue primero: los de "Relacionado:" o los que están dentro del texto?
     - ¿Qué hace si el grafo no tiene la respuesta: responde de memoria y lo dice,
       o primero propone el nodo que falta?
     - ¿Debe citar los nodos que usó (por ejemplo: "Fuentes: rag.md, embeddings.md")? -->

## Cómo escribir en el grafo

- Para crear un nodo usa la skill `agregar-concepto` (`.claude/skills/agregar-concepto/SKILL.md`). Las reglas de formato están en [CONTRIBUIR.md](CONTRIBUIR.md).
- Enlaces markdown relativos, nunca `[[wikilinks]]`: el grafo se lee en Obsidian, GitHub y VS Code.
- Antes de terminar cualquier cambio corre `python3 scripts/revisar_enlaces.py` y deja 0 enlaces rotos y 0 huérfanas.
- Nada personal: este vault es público.
- Si cambian notas, regenera el visor con `python3 visor/construir.py`.

## Pendientes

Con responsable y estado en [docs/backlog.md](docs/backlog.md). Léelo al retomar.
