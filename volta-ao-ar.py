# Devolve a home ao ar no lugar da pagina de manutencao.
# Uso: python -I volta-ao-ar.py   (dentro de onlifly-rewrite)

import io, os

if not os.path.exists("home-nova.html"):
    raise SystemExit("home-nova.html nao existe: o site ja deve estar no ar")

h = io.open("home-nova.html", encoding="utf-8").read()
h = h.replace('\n<meta name="robots" content="noindex, nofollow">', "")
if "noindex" in h:
    raise SystemExit("ainda sobrou noindex na home; conferir na mao")

io.open("index.html", "w", encoding="utf-8", newline="\n").write(h)
os.remove("home-nova.html")

r = io.open("robots.txt", encoding="utf-8").read()
r = r.replace("Disallow: /home-nova.html\n", "")
io.open("robots.txt", "w", encoding="utf-8", newline="\n").write(r)

print("home de volta ao ar. A pagina de manutencao continua em manutencao.html")
print("Publicar com: git add -A && git commit -m \"Volta o site ao ar\" && git push origin main")
