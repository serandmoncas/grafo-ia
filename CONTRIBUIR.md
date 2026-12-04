---
title: "Cómo agregar un nodo"
date: 2026-12-04
tags: [inicio, guia]
---

# Cómo agregar un nodo

Estas reglas valen para personas y para agentes de IA (por ejemplo, Claude Code trabajando dentro de esta carpeta).

1. **Un concepto por nota.** Nombre de archivo en minúsculas con guiones (`ventana-de-contexto.md`), dentro de la carpeta del tema. Nombres únicos en todo el vault.
2. **Frontmatter** con `title`, `date`, `tags` (lista) y `aliases` si el concepto tiene otro nombre (por ejemplo en inglés).
3. **Definición primero**, en 2 a 6 frases, en lenguaje sencillo. Luego por qué importa o un ejemplo.
4. **Enlaza al mencionar.** Si el texto nombra otro concepto del grafo, enlázalo la primera vez. Si el concepto no existe y es importante, crea su nota: así crece el grafo.
5. **Cierra con `Relacionado:`** enlazando las notas en las que se apoya, a las que contradice o a las que reemplaza. Esas aristas son el significado del grafo.
6. **Enlaces markdown relativos** (`[Token](../fundamentos/token.md)`), no `[[wikilinks]]`, para que funcionen en Obsidian, GitHub y VS Code.
7. **Agrega la nota al `INDEX.md`** de su carpeta, con una línea que diga cuándo leerla.
8. **Nada personal.** Este grafo es para compartir: sin datos privados de nadie.

## Plantilla

```markdown
---
title: "Nombre del concepto"
date: AAAA-MM-DD
tags: [carpeta]
aliases: ["Nombre en inglés"]
---

# Nombre del concepto

Definición corta, enlazando [otros conceptos](../carpeta/otro.md) al mencionarlos.

Relacionado: [Nodo A](a.md) · [Nodo B](../otra/b.md)
```

Up: [Inicio](README.md)
