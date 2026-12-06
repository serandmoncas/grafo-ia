"""Lee el vault y regenera visor/index.html (grafo interactivo). Uso: python3 visor/construir.py"""
import os, re, json, html, sys
from urllib.parse import unquote

AQUI_ = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.expanduser(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(AQUI_)
AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETAS = ["fundamentos", "uso", "agentes", "claude", "desarrollo", "memoria", "etica"]
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

nodos = {}
for c in CARPETAS:
    for f in sorted(os.listdir(os.path.join(ROOT, c))):
        if f.endswith(".md") and f != "INDEX.md":
            nodos[f[:-3]] = dict(c=c, path=f"{c}/{f}", txt=open(os.path.join(ROOT, c, f)).read())

def destino(desde, href):
    p = os.path.normpath(os.path.join(os.path.dirname(nodos[desde]["path"]), unquote(href.split("#")[0])))
    id = os.path.basename(p)[:-3] if p.endswith(".md") else None
    return id if id in nodos else None

def inline(desde, s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    def rep(m):
        id = destino(desde, html.unescape(m.group(2)))
        return f'<a href="#{id}" data-id="{id}">{m.group(1)}</a>' if id else m.group(1)
    return LINK.sub(rep, s)

datos, aristas = [], set()
for id, n in nodos.items():
    t = n["txt"]
    titulo = re.search(r'^title: "(.+)"', t, re.M).group(1)
    alias = re.search(r"^aliases: \[(.+)\]", t, re.M)
    cuerpo = t.split("\n---\n", 1)[1]
    cuerpo = re.sub(r"<!--.*?-->", "", cuerpo, flags=re.S)
    bloques = []
    for b in re.split(r"\n\s*\n", cuerpo.strip()):
        b = b.strip()
        if not b or b.startswith("# ") or b.startswith("Arriba:") or b.startswith("Relacionado:") or b.startswith("|"):
            continue
        if re.match(r"^\d+\. ", b):
            items = re.split(r"\n(?=\d+\. )", b)
            lis = ["<li>" + inline(id, re.sub(r"^\d+\. ", "", i)) + "</li>" for i in items]
            bloques.append("<ol>" + "".join(lis) + "</ol>")
        else:
            bloques.append(f"<p>{inline(id, b)}</p>")
    if not bloques:
        bloques = ["<p><i>Nodo en construcción: su autor aún no lo escribe.</i></p>"]
    rel = re.search(r"^Relacionado: (.+)$", t, re.M)
    relacionados = [d for d in (destino(id, m.group(2)) for m in LINK.finditer(rel.group(1) if rel else "")) if d]
    for m in LINK.finditer(cuerpo):
        d = destino(id, m.group(2))
        if d and d != id:
            aristas.add(tuple(sorted((id, d))))
    datos.append(dict(id=id, t=titulo, c=n["c"], p=n["path"], a=alias.group(1).replace('"', "") if alias else "",
                      h="".join(bloques), rel=relacionados))

out = dict(nodes=datos, links=[dict(source=a, target=b) for a, b in sorted(aristas)])
plantilla = open(os.path.join(AQUI, "plantilla.html")).read()
js = json.dumps(out, ensure_ascii=False).replace("</", "<\\/")
open(os.path.join(AQUI, "index.html"), "w").write(plantilla.replace("__DATOS__", js))
print(len(datos), "nodos,", len(aristas), "aristas")
