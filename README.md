# Site da Northe Marketing

Site estático (HTML, CSS e JavaScript), no mesmo modelo do blindcorpseg: basta publicar no GitHub Pages.

## Antes de publicar

1. Abra `_gerador/config.py` e troque `SITE` pelo domínio definitivo. O atual, `northemkt.com.br`, é provisório.
2. Confira WhatsApp e e-mail no mesmo arquivo.
3. Se tiver Google Analytics, preencha `GA_ID`. O aviso de cookies passa a aparecer sozinho.
4. Rode `python3 _gerador/build.py`. Isso atualiza todas as páginas, o sitemap, o robots.txt e o llms.txt.
5. Envie tudo para o repositório, ative o GitHub Pages e crie o arquivo `CNAME` com o domínio.
6. No Google Search Console, envie `sitemap.xml`.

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
