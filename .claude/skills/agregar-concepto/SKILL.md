---
name: agregar-concepto
description: Agrega un concepto nuevo al grafo de IA como nodo enlazado (nota, enlaces de ida y vuelta, índice, revisión). Úsala cuando pidan "agrega el concepto X", "crea un nodo sobre X", "esto debería estar en el grafo", o cuando en una conversación aparezca un concepto importante que el grafo no tiene.
---

# Agregar un concepto al grafo

Un nodo nuevo solo vale si queda conectado. Sigue los pasos en orden.

## 1. ¿Ya existe?

Busca el concepto por título, alias y sinónimos (también en inglés):

```bash
grep -ril "<concepto>" --include=*.md . | grep -v .claude
```

Si existe, no lo dupliques: mejora esa nota. Si existe con otro nombre, agrega el nombre nuevo a sus `aliases`.

## 2. Ubícalo

Elige la carpeta del tema según `README.md` (fundamentos, uso, agentes, claude, desarrollo, memoria, etica). Si dudas entre dos, elige donde estén más de sus vecinos. Nombre de archivo en minúsculas con guiones, único en todo el vault.

## 3. Escríbelo

Usa la plantilla de `CONTRIBUIR.md`. Definición en 2 a 6 frases y en lenguaje sencillo, con un ejemplo si ayuda. Si afirmas un dato que cambia (versiones, fechas, cifras), cita la fuente o márcalo `(verificar)`.

## 4. Conéctalo en las dos direcciones

- **De ida:** enlaza cada concepto del grafo la primera vez que lo mencionas y cierra con `Relacionado:` (de 2 a 6 nodos).
- **De vuelta:** agrega el nodo nuevo al `Relacionado:` de 1 a 3 notas existentes que se apoyen en él. Obsidian calcula los backlinks, pero GitHub y los agentes solo ven los enlaces escritos.
- Si mencionas un concepto importante que no existe, anótalo como candidato en tu respuesta. No lo crees en cadena sin preguntar.

## 5. Índice y revisión

Agrega una línea al `INDEX.md` de la carpeta: `- [Título](archivo.md): cuándo leerla.` Luego corre:

```bash
python3 scripts/revisar_enlaces.py
```

Termina solo cuando diga 0 enlaces rotos y 0 huérfanas.

## 6. Informa

Di qué nodo creaste, con qué nodos lo conectaste (en las dos direcciones) y qué candidatos a nodo nuevo encontraste.
