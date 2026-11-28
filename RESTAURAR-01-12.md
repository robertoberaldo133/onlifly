# Voltar o site ao ar no dia 01/12

O site esta em manutencao por decisao do Roberto, em 28/11/2026, para
terminar a configuracao antes da campanha comecar no dia 01.

## O que esta no ar agora

`index.html` e a pagina de manutencao, com `noindex` e a data de volta
escrita nela. As demais paginas continuam no ar: termos de uso, politica de
privacidade e a ferramenta de cotacao.

## A home nova

Esta em `home-nova.html`, com `noindex` e bloqueada no `robots.txt`. E ali que
se trabalha enquanto o site esta em obra, e da para ver como fica abrindo
www.ofviagens.com.br/home-nova.html

## Para voltar ao ar, no dia 01/12

    cd onlifly-rewrite
    python -I volta-ao-ar.py
    git add -A && git commit -m "Volta o site ao ar" && git push origin main

O script faz tres coisas: tira o `noindex` da home nova, poe ela no lugar do
`index.html` e remove a linha do `robots.txt`.

Depois, conferir no ar:

    curl -s https://www.ofviagens.com.br/ | grep -c "Viaje mais"      # tem que dar 1
    curl -s https://www.ofviagens.com.br/ | grep -c noindex           # tem que dar 0
