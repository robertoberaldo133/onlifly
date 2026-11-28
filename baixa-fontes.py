# Baixa as fontes do Google e hospeda no proprio site.
# Uso: python -I baixa-fontes.py <css-do-google-ja-baixado>
#
# Por que: fonte vinda do Google custa uma conexao nova a outro dominio, e o
# navegador so comeca a baixar depois de ler o CSS de la. Hospedada aqui, vem
# na mesma conexao e pode ser pre-carregada.
#
# Detalhe que economiza 200 KB: a API css2 do Google serve **fonte variavel**.
# Os varios pesos de uma familia apontam para o MESMO arquivo, que cobre toda a
# faixa. Baixar um arquivo por peso duplica o mesmo conteudo tres vezes. Aqui
# cada familia vira um arquivo so, com a faixa de peso declarada no @font-face.

import io, os, re, sys, hashlib, urllib.request

CSS_ENTRADA = sys.argv[1]
PASTA = "assets/fonts"
SAIDA_CSS = "assets/fontes.css"
SO_SUBCONJUNTO = "latin"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

s = io.open(CSS_ENTRADA, encoding="utf-8").read()
blocos = re.findall(r"/\*\s*([a-z0-9-]+)\s*\*/\s*@font-face\s*\{(.*?)\}", s, re.S)

os.makedirs(PASTA, exist_ok=True)

familias = {}
for sub, b in blocos:
    if sub != SO_SUBCONJUNTO:
        continue
    fam = re.search(r"font-family:\s*'([^']+)'", b).group(1)
    peso = int(re.search(r"font-weight:\s*(\d+)", b).group(1))
    url = re.search(r"url\((https[^)]+\.woff2)\)", b).group(1)
    d = familias.setdefault(fam, {"urls": set(), "pesos": []})
    d["urls"].add(url)
    d["pesos"].append(peso)

for n in os.listdir(PASTA):
    os.remove(os.path.join(PASTA, n))

linhas = ["/* Fontes da marca, hospedadas no proprio site.",
          "   Geradas por baixa-fontes.py. Nao editar na mao. */", ""]
total = 0
for fam, d in familias.items():
    if len(d["urls"]) != 1:
        print("ATENCAO:", fam, "tem", len(d["urls"]),
              "arquivos diferentes; baixando o primeiro apenas")
    url = sorted(d["urls"])[0]
    nome = fam.lower().replace(" ", "-") + ".woff2"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        dados = r.read()
    io.open(os.path.join(PASTA, nome), "wb").write(dados)
    total += len(dados)
    lo, hi = min(d["pesos"]), max(d["pesos"])
    faixa = str(lo) if lo == hi else "%d %d" % (lo, hi)
    linhas.append("@font-face{font-family:'%s';font-style:normal;font-weight:%s;"
                  "font-display:swap;src:url('fonts/%s') format('woff2')}"
                  % (fam, faixa, nome))
    print("%-16s pesos %-9s %6d bytes  %s" % (fam, faixa, len(dados), nome))

io.open(SAIDA_CSS, "w", encoding="utf-8", newline="\n").write("\n".join(linhas) + "\n")

print()
print("familias:", len(familias), "| arquivos:", len(os.listdir(PASTA)))
print("peso total:", round(total / 1024), "KB")
print("css:", SAIDA_CSS)
