# Definición de hecho: Grafo de IA

## Nodo (nota de concepto)

- [ ] Un concepto por nota; definición primero, en 2 a 6 frases y en lenguaje sencillo.
- [ ] Frontmatter con `title`, `date`, `tags` y `aliases` si aplica (ver [CONTRIBUIR.md](../CONTRIBUIR.md)).
- [ ] Enlaza los conceptos del grafo que menciona y cierra con `Relacionado:`.
- [ ] Tiene al menos 1 enlace de entrada (de 1 a 3 notas existentes lo enlazan de vuelta) y está en el `INDEX.md` de su carpeta.
- [ ] Los datos que cambian (versiones, fechas, cifras) tienen fuente o la marca `(verificar)`.
- [ ] Nada personal: el vault es público.

## Cada cambio (antes de commit)

- [ ] `python3 scripts/revisar_enlaces.py` sale con 0 enlaces rotos y 0 huérfanas.
- [ ] Si cambiaron notas: `python3 visor/construir.py` y republicar el artifact (hasta que exista GI-030).
- [ ] `docs/backlog.md` al día.
