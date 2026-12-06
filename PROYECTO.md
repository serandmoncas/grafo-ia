# Ficha: Grafo de IA

> Fuente de verdad del **qué** y el **por qué** de este proyecto. El estado global
> (activo o estacionado) vive en la cartera:
> `~/Documents/Sam's/200 🧾 Pendientes/Cartera de proyectos.md`.

- **Tipo:** contenido <!-- software | contenido | mixto -->

## Intención

Mostrar con un ejemplo real por qué y cómo usar un grafo de conocimiento como memoria de una IA. Nació de la pregunta de Javier Correa, que quiere un proyecto con memoria en grafo. De paso, deja material de estudio sobre IA, Claude y desarrollo asistido por IA, separado de la bóveda personal para poder compartirlo.

## Para quién

Javier Correa (decidir si usa memoria en grafo y cómo), estudiantes del curso de IA y cualquiera que vea el repo público.

## Promesa / resultado

El lector navega un grafo de conceptos de IA (en Obsidian, GitHub o el visor) y ve, con una demo lado a lado, en qué responde mejor una IA que usa el grafo que una que lee un solo documento largo.

## Apetito

4 sesiones de revisión humana (propuesta de Claude, revisar): reglas de navegación (GI-001), demo con Javier (GI-002 y GI-005), aristas con tipo (GI-010 y GI-011) y una revisión de contenido (GI-020 y GI-021).

## Fecha de corte

19 dic 2026 (revisión de cierre del ciclo).

## Criterio de abandono

Si para el 19 dic la demo comparativa (GI-002) no muestra una ventaja clara del grafo, o Javier no la usa, el grafo queda solo como material de estudio y no se le invierte más (propuesta de Claude, revisar).

## Dominio (Cynefin)

Complejo: no se sabe de antemano si el grafo le da ventaja a la IA frente a un documento o a RAG, ni qué reglas de navegación funcionan. La sonda barata es la demo GI-002 con 3 preguntas.

## No-objetivos

- No es una base de datos de grafos (Neo4j y similares) ni un GraphRAG en producción.
- No reemplaza ni toca la bóveda personal.
- No es un curso completo de IA: cubre los conceptos que el curso y la demo necesitan.

## Nota de reingreso

<!-- Se actualiza al estacionar o al cerrar una sesión larga. -->
- **Dónde está:** 52 nodos públicos en GitHub; visor interactivo (artifact privado); CLAUDE.md para agentes, skill `agregar-concepto` y revisor de enlaces listos. Pendientes en [docs/backlog.md](docs/backlog.md).
- **Siguiente acción:** GI-001, que Sergio escriba en `CLAUDE.md` las reglas de cómo navega la IA el grafo.
- **Qué lo bloquea:** GI-001 (bloquea la demo GI-002).
