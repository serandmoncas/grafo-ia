"""Revisa la salud del grafo: enlaces rotos, notas huérfanas y notas sin índice.

Uso: python3 scripts/revisar_enlaces.py   (desde la raíz del vault)
Sale con código 1 si hay enlaces rotos; las huérfanas son solo aviso.
"""
import os, re, sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENLACE = re.compile(r"\[[^\]]*\]\(([^)\s]+\.md)(?:#[^)]*)?\)")
SALTAR = {".obsidian", ".git", ".claude", "scripts", "node_modules"}

notas = []
for d, subdirs, archivos in os.walk(RAIZ):
    subdirs[:] = [s for s in subdirs if s not in SALTAR]
    notas += [os.path.join(d, a) for a in archivos if a.endswith(".md")]

rotos, entrantes = [], {os.path.normpath(n): 0 for n in notas}
for n in notas:
    texto = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", open(n, encoding="utf-8").read(), flags=re.S))
    for href in ENLACE.findall(texto):
        if href.startswith("http"):
            continue
        destino = os.path.normpath(os.path.join(os.path.dirname(n), unquote(href)))
        if destino in entrantes:
            entrantes[destino] += 1
        else:
            rotos.append((os.path.relpath(n, RAIZ), href))

# Gestión del proyecto (Método IA): se validan sus enlaces, pero no son nodos del grafo.
GESTION = {"README.md", "CLAUDE.md", "PROYECTO.md", "voz.md"}
es_nodo = lambda r: r not in GESTION and not r.startswith("docs" + os.sep)
huerfanas = [os.path.relpath(n, RAIZ) for n, k in entrantes.items()
             if k == 0 and es_nodo(os.path.relpath(n, RAIZ))]

print(f"{len(notas)} notas revisadas")
for origen, href in rotos:
    print(f"  ROTO      {origen} -> {href}")
for h in sorted(huerfanas):
    print(f"  HUÉRFANA  {h} (nadie la enlaza)")
if not rotos and not huerfanas:
    print("  todo bien: 0 enlaces rotos, 0 huérfanas")
sys.exit(1 if rotos else 0)
