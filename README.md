# Site da Northe Marketing

Site estático (HTML, CSS e JavaScript), no mesmo modelo do blindcorpseg: basta publicar no GitHub Pages.

## Publicação

1. O domínio é `northemkt.com.br` e já está no arquivo `CNAME`.
2. No GitHub, em Settings > Pages, publique a partir da branch `main`, pasta `/ (root)`.
3. Cadastre os registros de DNS no Registro.br e, quando o domínio responder, marque "Enforce HTTPS".
4. No Google Search Console, envie `sitemap.xml`.
5. Google Analytics é opcional: preencha `GA_ID` em `_gerador/config.py` e rode `python3 _gerador/build.py`. O aviso de cookies passa a aparecer sozinho.

## Novo artigo

1. Copie um arquivo de `_gerador/artigos/` e mude o nome (ele vira o endereço da página).
2. Edite o cabeçalho (titulo, curto, desc, cat, data, rel) e o texto abaixo do `---`.
3. Rode o build. Blog, sitemap e "leia também" se atualizam sozinhos.
4. Capa própria: acrescente um desenho em `_gerador/capas.py`. Sem isso, entra a imagem padrão.

## Onde mudar cada coisa

- Serviços, segmentos e perguntas frequentes: `_gerador/conteudo.py`
- Página inicial, menu e rodapé: `_gerador/build.py`
- Cores e fontes: `assets/site.css`
- Perguntas do diagnóstico: `assets/diagnostico.js`

Não edite os `.html` da raiz: o build escreve por cima.
A pasta `_gerador` não é publicada pelo GitHub Pages, desde que não exista um arquivo `.nojekyll`. Em outra hospedagem, não envie essa pasta.
Se o repositório for público, o conteúdo de `_gerador` fica visível no GitHub.
