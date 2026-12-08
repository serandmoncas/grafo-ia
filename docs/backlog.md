# Backlog: Grafo de IA

> Fuente de verdad de lo pendiente. Estados: `pendiente` · `🌙 lista para turno nocturno` · `🌙 activada` · `en curso` · `hecha` · `en pausa`.
> Actualizado: 2026-12-06.

## Dónde quedamos

El grafo existe (52 nodos, 7 temas), es público en [serandmoncas/grafo-ia](https://github.com/serandmoncas/grafo-ia) y tiene visor interactivo (artifact privado "Grafo de IA" en claude.ai, generado con `python3 visor/construir.py`). El objetivo de fondo es mostrarle a Javier Correa **por qué y cómo** usar un grafo como memoria de una IA. Ya están el `CLAUDE.md` para agentes, la skill `agregar-concepto` y el revisor `scripts/revisar_enlaces.py`. **Lo que bloquea todo lo demás es GI-001.**

## Frente 1: que una IA use el grafo como memoria

| ID | Tarea | Quién | Estado |
|---|---|---|---|
| GI-001 | Escribir en `CLAUDE.md` la sección "Cómo responder una pregunta usando el grafo" (5 a 10 líneas, reemplaza el TODO): entrada (README, INDEX o grep), cuántos saltos, qué enlaces seguir primero, qué hacer si falta el nodo, si cita los nodos usados. | Sergio | pendiente |
| GI-002 | Demo comparativa para Javier: 3 preguntas del curso respondidas por `claude -p` (a) dentro del vault con las reglas de GI-001 y (b) con todo el contenido concatenado en un solo documento. Comparar precisión, tokens usados y si cita fuentes. Salida: `docs/demo-grafo-vs-documento.md`. | Claude | pendiente (después de GI-001) |
| GI-003 | Probar la skill `agregar-concepto` con un concepto real (p. ej. "evals") y ajustar lo que falle. | Claude con Sergio | pendiente |
| GI-004 | Escribir el nodo `memoria/palacio-de-memoria.md` (TODO dentro): qué es, para qué le sirve a una IA y en qué se diferencia de un grafo. | Sergio | pendiente |
| GI-005 | Mostrarle a Javier el grafo, el visor y la demo; anotar qué quiere replicar en su proyecto. | Sergio | pendiente (después de GI-002) |

## Frente 2: enlaces con significado

| ID | Tarea | Quién | Estado |
|---|---|---|---|
| GI-010 | Propuesta de **aristas con tipo** (`depende de`, `es un tipo de`, `se opone a`, `se usa en`…). Leer primero `CONTRIBUIR.md`, `memoria/por-que-un-grafo.md` y 5 nodos de `fundamentos/`. Entregar en `~/Documents/Sam's/🌙 Turno Nocturno/<fecha>/grafo-ia-aristas/propuesta.md`: lista de 4 a 6 tipos con definición, una sintaxis que funcione en Obsidian **y** GitHub (p. ej. propiedades en el frontmatter o `Relacionado:` con prefijo), 10 a 20 aristas de ejemplo reescritas y cómo lo leería el visor. **No clasificar todas las aristas ni hacer prototipo de código.** **No tocar el repo.** | 🌙 | 🌙 reactivada en versión corta (nota del 8 dic). La primera versión gastó dos noches sin entregar porque intentó clasificar las 200 aristas. |
| GI-011 | Aplicar la propuesta de GI-010 que Sergio apruebe: migrar las aristas, actualizar `CONTRIBUIR.md`, la skill y el visor (color o estilo por tipo). | Claude | pendiente (después de GI-010) |

## Frente 3: contenido y pedagogía

| ID | Tarea | Quién | Estado |
|---|---|---|---|
| GI-020 | Verificar con fuentes los nodos con datos que cambian: `claude/familia-de-modelos-claude.md`, `agentes/mcp.md`, `desarrollo/vibe-coding.md`, `fundamentos/transformer.md`. Entregar en `~/Documents/Sam's/🌙 Turno Nocturno/<fecha>/grafo-ia-verificacion/informe.md` una tabla afirmación → fuente → correcta/corregir, con el texto corregido propuesto. **No tocar el repo.** | Claude | hecha en sesión el 8 dic (el turno falló tras 7 h); correcciones con fuente en las 4 notas, falta que Sergio las revise |
| GI-021 | Borradores de nodos faltantes: evals, interpretabilidad, caché de prompts y costos, modelos abiertos vs cerrados. Seguir la plantilla de `CONTRIBUIR.md` y enlazar a nodos existentes con rutas relativas correctas. Entregar los `.md` en `~/Documents/Sam's/🌙 Turno Nocturno/<fecha>/grafo-ia-nodos/`. **No tocar el repo.** | Claude | hecha en sesión el 8 dic: `desarrollo/evals.md`, `etica/interpretabilidad.md`, `uso/cache-de-prompts.md`, `fundamentos/modelos-abiertos-y-cerrados.md`; falta que Sergio las revise |
| GI-022 | Rutas de estudio (p. ej. "de cero a Claude Code en 12 nodos") como notas en una carpeta `rutas/`, y resaltarlas en el visor. | Claude con Sergio | pendiente |
| GI-023 | Una pregunta de repaso por nodo para usar en el curso. | Claude | pendiente |

## Frente 4: mantenimiento

| ID | Tarea | Quién | Estado |
|---|---|---|---|
| GI-030 | Publicar el visor en GitHub Pages con una GitHub Action que corra `visor/construir.py` y `scripts/revisar_enlaces.py` en cada push. Requiere OK de Sergio para tocar la configuración del repo. | Claude | pendiente |
| GI-031 | Mientras no exista GI-030: tras cambiar notas, correr `python3 visor/construir.py` y republicar el artifact "Grafo de IA". | Claude | recurrente |
| GI-032 | Decidir si compartir el artifact del visor (hoy privado) o esperar a GitHub Pages. | Sergio | pendiente |
| GI-033 | Decidir si el proyecto entra a la cartera del Método IA (skill `aplicar-metodo`). | Sergio | pendiente |
