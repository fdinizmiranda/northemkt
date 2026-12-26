"""Gera o site da Northe: python3 _gerador/build.py  (só usa a biblioteca padrão)
Artigo novo: crie um .html em _gerador/artigos/ copiando o cabeçalho de outro e rode o build.
Blog, sitemap, llms.txt e "leia também" são atualizados sozinhos."""
import json,re,html,pathlib,sys,math
from urllib.parse import quote
A=pathlib.Path(__file__).resolve().parent; R=A.parent; sys.path.insert(0,str(A))
from config import *; from conteudo import *; import capas
MES="janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
dt=lambda d:f"{int(d[8:])} de {MES[int(d[5:7])-1]} de {d[:4]}"
zap=lambda t="Oi, vim pelo site da Northe e quero conversar":f"https://wa.me/{WHATS}?text={quote(t)}"
e=lambda s:html.escape(s,quote=True)
paginas=[]  # (arquivo, prioridade, frequência, data, título, descrição, grupo)

arts=[]
for p in (A/"artigos").glob("*.html"):
    c,b=p.read_text("utf8").split("\n---\n",1); a=dict(l.split(": ",1) for l in c.strip().splitlines())
    a.update(slug=p.stem,arq=f"artigo-{p.stem}.html",corpo=b.strip()); a["min"]=max(2,math.ceil(len(re.sub("<[^>]+>"," ",b).split())/200)); arts.append(a)
ordem=["instagram-bonito-nao-paga-boleto","quanto-investir-em-anuncios-no-instagram","anuncio-nao-salva-oferta-confusa","checklist-antes-de-anunciar","bio-do-instagram-para-negocio-local","trafego-pago-ou-organico"]
arts.sort(key=lambda a:ordem.index(a["slug"]) if a["slug"] in ordem else -1); arts.sort(key=lambda a:a["data"],reverse=True)
por={a["slug"]:a for a in arts}
for a in arts:
    if a["slug"] in capas.CAPAS: (R/f"assets/capa-{a['slug']}.svg").write_text(capas.svg(a["slug"]),"utf8")
def capa(a): return f"assets/capa-{a['slug']}.svg" if a["slug"] in capas.CAPAS else "assets/og-northe.jpg"
def alt(a): return capas.CAPAS[a["slug"]][1] if a["slug"] in capas.CAPAS else ""

EMP={"@type":"ProfessionalService","@id":SITE+"/#empresa","name":"Northe Marketing","url":SITE+"/","logo":SITE+"/android-chrome-512x512.png","image":SITE+"/assets/og-northe.jpg","description":"Agência de marketing em Curitiba para negócios locais. Conteúdo para Instagram e tráfego pago no Meta Ads.","email":EMAIL,"telephone":"+"+WHATS,"address":{"@type":"PostalAddress","addressLocality":"Curitiba","addressRegion":"PR","addressCountry":"BR"},"areaServed":[{"@type":"City","name":"Curitiba"},{"@type":"AdministrativeArea","name":"Região Metropolitana de Curitiba"}],"openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"18:00"},"sameAs":[INSTA],"knowsAbout":["Conteúdo para Instagram","Tráfego pago","Meta Ads","Marketing para negócios locais"],"founder":[{"@type":"Person","name":"Fernando Miranda"},{"@type":"Person","name":"Patrick Fraga"}]}
def faqld(f): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in f]}
def trilha(*it):
    ld={"@type":"BreadcrumbList","itemListElement":[dict({"@type":"ListItem","position":i+1,"name":n},**({"item":f"{SITE}/{'' if u=='index.html' else u}"} if u else {})) for i,(n,u) in enumerate(it)]}
    h='<nav class="trilha" aria-label="Você está em"><ol>'+"".join(f'<li>{f"<a href={chr(34)}{u}{chr(34)}>{n}</a>" if u else n}</li>' for n,u in it)+"</ol></nav>"
    return h,ld
def faq(f): return '<div class="faq">'+"".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q,r in f)+"</div>"

MENU=[("O piloto","index.html#piloto","piloto"),("Como funciona","index.html#como-funciona",""),("Segmentos","index.html#segmentos","seg"),("Blog","blog.html","blog"),("Quem somos","index.html#quem-somos","")]
def final(t="Descubra onde o seu perfil perde clientes",p="Responda 10 perguntas olhando para o seu Instagram. Você recebe uma nota e os três primeiros pontos para arrumar.",z=None):
    return f'''<section class="final"><div class="wrap"><svg viewBox="66 48 126 144" aria-hidden="true"><path d="M129 55 73 185l56-41 58 41z" fill="#010e05"/></svg><h2>{t}</h2><p>{p}</p><div class="botoes"><a class="btn btn-1" href="diagnostico.html">Fazer diagnóstico gratuito</a><a class="btn btn-2" href="{zap(z) if z else zap()}" target="_blank" rel="noopener">Chamar no WhatsApp</a></div></div></section>'''
def pagina(arq,titulo,desc,corpo,ld=(),atual="",og="assets/og-northe.jpg",tipo="website",pri=None,freq="monthly",data=HOJE,grupo="",nome="",robots="index, follow, max-image-preview:large",extra="",limpo=False):
    url=SITE+"/"+("" if arq=="index.html" else arq)
    if pri: paginas.append((url,pri,freq,data,nome or titulo,desc,grupo))
    raiz="/" if arq=="404.html" else ""
    menu="".join(f'<a href="{u}"{" aria-current=page" if k and k==atual else ""}>{n}</a>' for n,u,k in MENU)
    if atual=="blog": menu=menu.replace("aria-current=page",'aria-current="page"')
    menu=menu.replace(" aria-current=page",' aria-current="true"')
    ldj=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":list(ld)},ensure_ascii=False)}</script>' if ld else ""
    canon=f'<link rel="canonical" href="{url}">' if "noindex" not in robots else ""
    t=f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<meta name="author" content="Northe Marketing">
<meta name="theme-color" content="#010e05">
{canon}
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Northe Marketing">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="assets/fonts/montserrat-v31-latin-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{ldj}
</head>
<body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<div class="progresso" aria-hidden="true"></div>
<header class="barra"><div class="wrap">
<a class="marca" href="index.html"><img src="assets/logo-northe.svg" alt="Northe Marketing, página inicial" width="137" height="42"></a>
<button class="abre" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="2.500" stroke-linecap="round"><path d="M3 7h20M3 13h20M3 19h20"/></svg></button>
<nav class="menu" id="menu" aria-label="Principal">{menu}<a class="btn btn-1" href="diagnostico.html">Diagnóstico gratuito</a></nav>
</div></header>
<main id="conteudo">
{corpo}
</main>
''' + ('' if limpo else f'''<footer class="rodape"><div class="wrap"><div class="colunas">
<div><img src="assets/logo-northe.svg" alt="Northe" width="170" height="52"><p>Agência de marketing em Curitiba/PR para negócios locais.</p><p style="margin-top:10px">Atendemos Curitiba e região metropolitana, de segunda a sexta, das 8h às 18h.</p></div>
<nav aria-label="Serviços"><h2>Serviços</h2>{"".join(f'<a href="{s["slug"]}.html">{s["nome"]}</a><br>' for s in SERVICOS)}<a href="diagnostico.html">Diagnóstico do perfil</a></nav>
<nav aria-label="Segmentos"><h2>Segmentos</h2>{"".join(f'<a href="{s["slug"]}.html">{s["nome"]}</a><br>' for s in SEGMENTOS)}</nav>
<div><h2>Contato</h2><a href="{zap()}" target="_blank" rel="noopener">WhatsApp {WHATS_TXT}</a><br><a href="{INSTA}" target="_blank" rel="noopener">Instagram @northemkt</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div><div class="fim"><span>© 2026 Northe Marketing</span><a href="politica-de-privacidade.html" style="padding:0">Política de privacidade</a></div></div></footer>
''')+f'''<div class="cookies" role="region" aria-label="Aviso de cookies" hidden><p>Usamos cookies do Google Analytics para entender as visitas, só se você aceitar. Veja a <a href="politica-de-privacidade.html">política de privacidade</a>.</p><button class="btn btn-2" value="nao">Recusar</button><button class="btn btn-1" value="sim">Aceitar</button></div>
<script>window.NORTHE={{whats:"{WHATS}",ga:"{GA_ID}"}}</script>
{extra}<script src="assets/site.js" defer></script>
</body>
</html>
'''
    t=t.replace("2.500","2.5").replace('.cookies" hidden','')
    if raiz: t=re.sub(r'(href|src)="(?!https?:|#|/|mailto:)([^"]+)"',r'\1="/\2"',t)
    (R/arq).write_text(t,"utf8")
def card(a,cls="",h="h3"): return f'<a class="post {cls}" href="{a["arq"]}" data-cat="{a["cat"]}"><img src="{capa(a)}" alt="{alt(a)}" width="800" height="450" loading="{"eager" if cls else "lazy"}"><div><span class="cat">{a["cat"]}</span><{h}>{a["curto"]}</{h}><p>{a["desc"]}</p></div></a>'

# ---------- Home ----------
tic="".join(f'<path d="M280 {38 if i%9 else 30}v{14 if i%9 else 26}" stroke="{"#3ddc61" if i%9==0 else "#2d6b40"}" stroke-width="{4 if i%9==0 else 2}" transform="rotate({i*10} 280 280)"/>' for i in range(36))
pontos="".join(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Montserrat" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>' for t,x,y,w,s,c in [("N",280,100,800,38,"#fff"),("L",478,290,700,24,"#8fb89b"),("S",280,488,700,24,"#8fb89b"),("O",82,290,700,24,"#8fb89b")])
rosa="".join(f'<path d="M280 150 {292} 268 280 280 268 268z" fill="#0d3a1c" transform="rotate({r} 280 280)"/>' for r in (45,135,225,315))
bussola=f'<svg class="bussola" viewBox="0 0 560 560" role="img" aria-label="Bússola com a agulha apontando para o norte"><circle cx="280" cy="280" r="262" fill="#041a0b" stroke="#2d6b40" stroke-width="2"/><circle cx="280" cy="280" r="216" fill="none" stroke="#1b4227" stroke-width="2"/><circle cx="280" cy="280" r="140" fill="none" stroke="#1b4227" stroke-width="2"/>{tic}{rosa}{pontos}<g class="agulha"><path d="M280 118 214 372l66-46z" fill="#178a31"/><path d="M280 118v208l66 46z" fill="#0b4019"/><path d="M280 118 214 372l66-46 66 46zM280 118v208" fill="none" stroke="#3ddc61" stroke-width="4" stroke-linejoin="round"/></g></svg>'
home=f'''<section class="abertura"><div class="wrap"><div>
<h1>Instagram bonito não paga boleto.</h1>
<p class="sub">Somos a Northe, agência de marketing em Curitiba. Ajudamos negócios locais a transformar Instagram em clientes, com conteúdo e tráfego pago.</p>
<div class="botoes"><a class="btn btn-1" href="diagnostico.html">Fazer diagnóstico gratuito</a><a class="btn btn-2" href="#piloto">Conhecer o piloto</a></div>
<p class="nota">São 10 perguntas, e o resultado aparece na hora.</p></div>{bussola}</div></section>

<section class="secao faixa" id="problema"><div class="wrap"><div class="topo-secao"><h2>Seu cliente decide em 2 segundos se fica no perfil</h2><p class="intro">Nesse tempo, ele precisa entender o que você vende, para quem é e como compra. Compare a mesma clínica com duas bios diferentes.</p></div>
<div class="perfis">
<article class="perfil"><header><span class="avatar"><svg width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="#6f8b78" stroke-width="2"><path d="M4 26c6-14 9 8 13-6s8 8 13-9M6 12h9M19 27h10"/></svg></span><div><b>Studio Aurora</b><span>@studioaurora.oficial</span></div></header><p class="bio">Realçando a sua melhor versão<br>Amor em cada detalhe<br>Desde 2015</p><span class="acao">5 links diferentes</span>
<ul class="respostas"><li><span>O que vende?</span><span>Não dá para saber</span></li><li><span>Para quem?</span><span>Não dá para saber</span></li><li><span>Como compra?</span><span>Escolha um link e descubra</span></li></ul></article>
<article class="perfil claro"><header><span class="avatar"><svg width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="#3ddc61" stroke-width="3" stroke-linecap="round"><circle cx="17" cy="17" r="6"/><path d="M17 3v4M17 27v4M3 17h4M27 17h4M7 7l3 3M24 24l3 3M27 7l-3 3M10 24l-3 3"/></svg></span><div><b>Studio Aurora | Depilação a laser</b><span>@studioaurora.oficial</span></div></header><p class="bio">Laser para pele clara, morena e negra<br>Avaliação antes da primeira sessão<br>Água Verde, Curitiba</p><span class="acao">Agendar no WhatsApp</span>
<ul class="respostas"><li><span>O que vende?</span><span>Depilação a laser</span></li><li><span>Para quem?</span><span>Todos os tons de pele, na região</span></li><li><span>Como compra?</span><span>Um toque e abre a conversa</span></li></ul></article>
</div><p class="legenda">Empresa fictícia, criada para o exemplo.</p></div></section>

<section class="secao" id="diagnostico"><div class="wrap teste"><div><h2>Descubra o que o seu perfil deixa sem resposta</h2><p class="intro">Abra o Instagram da sua empresa e responda 10 perguntas. No final, você vê a sua nota de 0 a 20 e os três primeiros pontos para arrumar.</p><p class="intro">Não pedimos e-mail nem telefone para mostrar o resultado.</p><div class="botoes"><a class="btn btn-1" href="diagnostico.html">Fazer diagnóstico gratuito</a></div></div>
<div class="amostra"><p>Quem abre seu perfil entende em 2 segundos o que você vende?</p><a href="diagnostico.html">Não, precisa procurar</a><a href="diagnostico.html">Mais ou menos</a><a href="diagnostico.html">Sim, está na primeira linha da bio</a></div></div></section>

<section class="secao faixa" id="piloto"><div class="wrap"><div class="topo-secao"><h2>Um piloto de 60 dias, com escopo fechado</h2><p class="intro">Conteúdo e anúncio trabalham para a mesma oferta. Você sabe o que vai receber em cada mês antes de assinar.</p></div>
<div class="entrega"><div><span class="n">12</span><div><h3>Conteúdos de feed</h3><p>8 peças estáticas ou carrosséis e 4 reels, com legenda e chamada para ação.</p></div></div><div><span class="n">12</span><div><h3>Stories</h3><p>Para o perfil continuar ativo entre um post e outro.</p></div></div><div><span class="n">4</span><div><h3>Criativos de anúncio</h3><p>Até quatro por mês, aproveitando o conteúdo do calendário.</p></div></div><div><span class="n">1</span><div><h3>Campanha por vez</h3><p>No Meta Ads, com objetivo definido e otimização toda semana.</p></div></div></div>
<div class="duas sep"><div><h3>Também está incluído</h3><ul class="lista"><li>Diagnóstico do perfil, da oferta e do público local</li><li>Plano dos primeiros 30 dias</li><li>Agendamento e publicação</li><li>Reunião quinzenal de até 30 minutos</li><li>Relatório mensal simples</li></ul></div><div><h3>Fica de fora</h3><ul class="lista nao"><li>Captação presencial de fotos e vídeos</li><li>Site ou landing page</li><li>Atendimento e resposta a mensagens</li><li>Outras redes sociais</li><li>Garantia de vendas</li></ul></div></div>
<div class="botoes"><a class="btn btn-1" href="piloto-conteudo-e-trafego.html">Ver o piloto completo</a><a class="btn btn-2" href="conteudo-para-instagram.html">Sobre o conteúdo</a><a class="btn btn-2" href="trafego-pago-meta-ads.html">Sobre os anúncios</a></div></div></section>

<section class="secao" id="como-funciona"><div class="wrap"><div class="topo-secao"><h2>Da primeira conversa ao fim do piloto</h2><p class="intro">Uma rotina simples, com datas combinadas e a sua aprovação em cada etapa.</p></div>
<ol class="rota"><li><span class="quando">Antes de começar</span><div><h3>Conversa de 20 minutos</h3><p>Entendemos como você vende hoje e mostramos onde o Instagram pode ajudar. Se não fizer sentido, falamos na hora.</p></div></li><li><span class="quando">No início</span><div><h3>Diagnóstico e plano</h3><p>Olhamos perfil, oferta e público da sua região. Você recebe o plano de conteúdo e campanha dos primeiros 30 dias.</p></div></li><li><span class="quando">Todo mês</span><div><h3>Calendário para aprovar</h3><p>As peças chegam em lote. Você comenta, aprova e nós publicamos.</p></div></li><li><span class="quando">Toda semana</span><div><h3>Campanha acompanhada</h3><p>Olhamos custo, cliques e conversas, e ajustamos o que for preciso.</p></div></li><li><span class="quando">No fim dos 60 dias</span><div><h3>Decisão com os números na mesa</h3><p>Vemos juntos o que funcionou, o que não funcionou e se vale continuar.</p></div></li></ol></div></section>

<section class="secao faixa" id="segmentos"><div class="wrap"><div class="topo-secao"><h2>Cada negócio trava em um ponto diferente</h2><p class="intro">Reunimos os problemas mais comuns e ideias de conteúdo para quatro segmentos.</p></div>
<div class="links-seg">{"".join(f'<a href="{s["slug"]}.html"><h3>{s["nome"]}</h3><p>{s["resumo"]}</p><img src="assets/simbolo-northe.svg" alt="" width="24" height="28"></a>' for s in SEGMENTOS)}</div><p class="intro">Seu segmento não está aqui? <a href="#" data-contato>Conte o que você vende</a>.</p></div></section>

<section class="secao" id="compromissos"><div class="wrap comp"><div><h2>O que você pode cobrar da gente</h2><p class="intro">Estamos começando e ainda não temos cases para mostrar. Por isso, preferimos deixar os compromissos por escrito.</p></div><dl>
<div><dt>Seu dinheiro fica na sua conta</dt><dd>A conta de anúncios e o cartão são da sua empresa. Você enxerga cada real gasto.</dd></div><div><dt>Nada vai ao ar sem o seu aceite</dt><dd>Vale para posts, anúncios e qualquer aumento de verba.</dd></div><div><dt>O escopo está no papel</dt><dd>Quantidade, prazo e o que não entra. Pedido extra vira orçamento separado, sem surpresa na fatura.</dd></div><div><dt>O número ruim também aparece no relatório</dt><dd>Se uma campanha não andou, você vai saber por nós, com a sugestão do que mudar.</dd></div></dl></div></section>

<section class="secao faixa" id="para-voce"><div class="wrap"><div class="topo-secao"><h2>A Northe é para você?</h2></div><div class="duas"><div><h3>Provavelmente sim, se</h3><ul class="lista"><li>Você tem um negócio local e já usa o Instagram</li><li>Publica quando dá e não sabe o que isso traz</li><li>Tem um serviço que quer vender mais</li><li>Alguém da equipe consegue responder rápido</li></ul></div><div><h3>Talvez ainda não, se</h3><ul class="lista nao"><li>Você procura garantia de vendas</li><li>Não consegue enviar fotos e vídeos do dia a dia</li><li>Precisa de alguém para atender os clientes no direct</li><li>Quer só uma arte avulsa</li></ul></div></div></div></section>

<section class="secao" id="quem-somos"><div class="wrap"><div class="duas"><h2>Quem cuida do seu projeto</h2><div><p>A Northe nasceu em Curitiba, da parceria entre Fernando Miranda e Patrick Fraga. A ideia do nome é simples: antes de acelerar, saber para onde ir.</p><p style="margin-top:14px">Do plano ao relatório, você fala direto com os sócios.</p></div></div>
<div class="socios"><article class="socio"><img src="assets/fernando-miranda.jpg" alt="Fernando Miranda, sócio da Northe" width="640" height="640" loading="lazy" onerror="this.remove()"><h3>Fernando Miranda</h3><p class="papel">Gestão, processos e qualidade</p><p>Tem 16 anos de experiência em processos, sistemas de gestão e auditoria. Na Northe, cuida para que o combinado seja entregue.</p></article><article class="socio"><img src="assets/patrick-fraga.jpg" alt="Patrick Fraga, sócio da Northe" width="640" height="640" loading="lazy" onerror="this.remove()"><h3>Patrick Fraga</h3><p class="papel">Comercial e relacionamento</p><p>É quem conversa com você primeiro. Entende o negócio, apresenta o piloto e diz quando a Northe não é o melhor caminho.</p></article></div></div></section>

<section class="secao faixa" id="perguntas"><div class="wrap comp"><div><h2>Perguntas frequentes</h2><p class="intro">Não achou a sua? <a href="#" data-contato>Pergunte para nós</a>.</p></div>{faq(FAQ)}</div></section>

<section class="secao" id="blog"><div class="wrap"><div class="topo-secao"><h2>Para ler antes de investir</h2><p class="intro">Guias práticos sobre perfil, conteúdo e anúncios. <a href="blog.html">Ver todos os artigos</a></p></div><div class="posts">{"".join(card(a) for a in arts[:3])}</div></div></section>

<section class="final" id="contato"><div class="wrap"><svg viewBox="66 48 126 144" aria-hidden="true"><path d="M129 55 73 185l56-41 58 41z" fill="#010e05"/></svg><h2>Conte o que você vende. A gente mostra por onde começar.</h2><p>Uma conversa de 20 minutos, sem compromisso. Atendemos pelo WhatsApp {WHATS_TXT} e pelo Instagram @northemkt.</p><div class="botoes"><a class="btn btn-1" href="{zap()}" data-contato>Quero conversar</a><a class="btn btn-2" href="{INSTA}" target="_blank" rel="noopener">Ver o Instagram</a></div></div></section>

<dialog id="contato-janela" aria-labelledby="ct"><button class="fecha" aria-label="Fechar">×</button><form novalidate><h2 id="ct">Vamos conversar</h2><p style="margin-top:10px">Montamos a mensagem e você envia pelo seu WhatsApp.</p>
<div class="campo"><label for="nome">Seu nome</label><input id="nome" name="nome" autocomplete="name"><p class="erro">Escreva o seu nome.</p></div>
<div class="campo"><label for="empresa">Empresa</label><input id="empresa" name="empresa" autocomplete="organization"><p class="erro">Escreva o nome da empresa.</p></div>
<div class="campo"><label for="segmento">Segmento</label><select id="segmento" name="segmento"><option value="">Selecione</option><option>Clínica de estética</option><option>Clínica odontológica</option><option>Academia</option><option>Pet shop</option><option>Restaurante ou alimentação</option><option>Loja</option><option>Outro serviço</option></select><p class="erro">Escolha um segmento.</p></div>
<div class="campo"><label for="desafio">O que mais pega hoje?</label><select id="desafio" name="desafio"><option value="">Selecione</option><option>o perfil está parado</option><option>posto, mas ninguém chama</option><option>já anunciei e não deu resultado</option><option>quero começar a anunciar</option><option>não sei por onde começar</option></select><p class="erro">Escolha uma opção.</p></div>
<button class="btn btn-1">Montar mensagem</button><p class="miudo">O site não grava esses dados. Veja a <a href="politica-de-privacidade.html">política de privacidade</a>.</p></form>
<div class="pronto" hidden><h2>Mensagem pronta</h2><p style="margin-top:10px">Falta só abrir o WhatsApp e tocar em enviar.</p><a class="btn btn-1" href="{zap()}" target="_blank" rel="noopener">Abrir o WhatsApp</a></div></dialog>'''
pagina("index.html","Agência de marketing em Curitiba para negócios locais | Northe","Ajudamos negócios locais de Curitiba a transformar Instagram em clientes, com conteúdo e tráfego pago. Faça o diagnóstico gratuito do seu perfil.",home,[{"@type":"WebSite","@id":SITE+"/#site","url":SITE+"/","name":"Northe Marketing","inLanguage":"pt-BR","publisher":{"@id":SITE+"/#empresa"}},EMP,faqld(FAQ)],pri="1.0",freq="weekly",grupo="Páginas principais",nome="Início")

# ---------- Diagnóstico ----------
pagina("diagnostico.html","Diagnóstico gratuito do Instagram da sua empresa | Northe","Responda 10 perguntas sobre o Instagram do seu negócio e receba na hora uma nota de 0 a 20 e os três primeiros pontos para arrumar.",'<div class="quiz" id="quiz"><h1>Diagnóstico do seu perfil</h1><p class="dica">O diagnóstico precisa de JavaScript ativo no navegador.</p></div>',[{"@type":"WebApplication","name":"Diagnóstico do Instagram para negócios locais","url":SITE+"/diagnostico.html","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"BRL"},"provider":{"@id":SITE+"/#empresa"}}],pri="0.9",grupo="Páginas principais",nome="Diagnóstico do perfil",limpo=True,extra='<script src="assets/diagnostico.js" defer></script>\n')

# ---------- Serviços e segmentos ----------
def bloco(t,c):
    if isinstance(c,list): c='<ul class="ideias">'+"".join("<li><strong>{}</strong>{}</li>".format(*i.split("|")) for i in c)+"</ul>"
    return f'<section class="bloco"><div class="wrap lado"><h2>{t}</h2><div>{c}</div></div></section>'
for s,g in [(s,"Serviços") for s in SERVICOS]+[(s,"Segmentos") for s in SEGMENTOS]:
    arq=s["slug"]+".html"; seg=g=="Segmentos"
    tr,tl=trilha(("Início","index.html"),(g,"index.html#segmentos" if seg else "index.html#piloto"),(s["nome"],None))
    outros=[x for x in (SEGMENTOS if seg else SERVICOS) if x is not s]
    c=f'<div class="capa-pagina"><div class="wrap">{tr}<h1>{s["h1"]}</h1><p class="intro">{s["intro"]}</p><div class="botoes"><a class="btn btn-1" href="diagnostico.html">Fazer diagnóstico gratuito</a><a class="btn btn-2" href="{zap(s["zap"])}" target="_blank" rel="noopener">Chamar no WhatsApp</a></div></div></div>'
    c+="".join(bloco(*b) for b in s["blocos"])
    if seg: c+=bloco("O que você recebe","<p>O <a href=\"piloto-conteudo-e-trafego.html\">piloto de 60 dias</a> traz 12 conteúdos de feed, 12 stories e até 4 criativos de anúncio por mês, com uma campanha acompanhada toda semana. O escopo é o mesmo para todos. A pauta é feita para o seu segmento.</p>")
    if s.get("faq"): c+=f'<section class="bloco"><div class="wrap lado"><h2>Perguntas frequentes</h2>{faq(s["faq"])}</div></section>'
    c+=f'<section class="secao faixa"><div class="wrap"><div class="topo-secao"><h2>{"Outros segmentos" if seg else "Veja também"}</h2></div><div class="links-seg">'+"".join(f'<a href="{x["slug"]}.html"><h3>{x["nome"]}</h3><p>{x["resumo"]}</p><img src="assets/simbolo-northe.svg" alt="" width="24" height="28"></a>' for x in outros)+'</div></div></section>'+final(z=s["zap"])
    ld=[{"@type":"Service","name":s["h1"] if seg else s["nome"],"description":s["desc"],"url":f"{SITE}/{arq}","serviceType":"Marketing digital","areaServed":{"@type":"City","name":"Curitiba"},"provider":{"@id":SITE+"/#empresa"}},tl]+([faqld(s["faq"])] if s.get("faq") else [])
    pagina(arq,s["titulo"],s["desc"],c,ld,atual="seg" if seg else "piloto",pri="0.8",grupo=g,nome=s["nome"])

# ---------- Blog ----------
cats=list(dict.fromkeys(a["cat"] for a in arts)); tr,tl=trilha(("Início","index.html"),("Blog",None))
pagina("blog.html","Blog de marketing para negócios locais | Northe","Guias práticos sobre perfil, conteúdo e anúncios no Instagram para quem tem um negócio local. Sem promessa milagrosa.",f'<div class="capa-pagina"><div class="wrap">{tr}<h1>Marketing explicado para quem tem um negócio para tocar</h1><p class="intro">Guias curtos sobre perfil, conteúdo e anúncios no Instagram.</p></div></div><div class="wrap" style="padding-bottom:110px"><div class="filtros" role="group" aria-label="Filtrar por assunto"><button data-cat="" aria-pressed="true">Todos</button>'+"".join(f'<button data-cat="{c}" aria-pressed="false">{c}</button>' for c in cats)+'</div><div class="posts">'+card(arts[0],"destaque","h2")+"".join(card(a,h="h2") for a in arts[1:])+'</div></div>'+final(),[{"@type":"Blog","@id":SITE+"/blog.html#blog","url":SITE+"/blog.html","name":"Blog da Northe","inLanguage":"pt-BR","publisher":{"@id":SITE+"/#empresa"},"blogPost":[{"@type":"BlogPosting","headline":a["titulo"],"url":f"{SITE}/{a['arq']}","datePublished":a["data"]} for a in arts]},tl],atual="blog",pri="0.7",freq="weekly",data=max(a["data"] for a in arts),grupo="Páginas principais",nome="Blog")
for a in arts:
    tr,tl=trilha(("Início","index.html"),("Blog","blog.html"),(a["curto"],None)); og=f"assets/og-{a['slug']}.jpg"
    if not (R/og).exists(): og="assets/og-northe.jpg"
    rel=[por[x.strip()] for x in a.get("rel","").split(",") if x.strip() in por]; rel+=[x for x in arts if x is not a and x not in rel]
    c=f'<article class="artigo">{tr}<h1>{a["titulo"]}</h1><div class="meta"><span>Por Northe Marketing</span><time datetime="{a["data"]}">{dt(a["data"])}</time><span>{a["min"]} min de leitura</span></div><img class="capa" src="{capa(a)}" alt="{alt(a)}" width="800" height="450"><div class="corpo">{a["corpo"]}</div><aside class="fecho"><h2 style="font-size:26px">Como está o seu perfil?</h2><p>Responda 10 perguntas e veja os três primeiros pontos para arrumar. O resultado aparece na hora.</p><div class="botoes"><a class="btn btn-1" href="diagnostico.html">Fazer diagnóstico gratuito</a></div></aside><nav class="relacionados" aria-label="Leia também"><h2>Leia também</h2>{"".join(f"""<a href="{x['arq']}">{x['curto']}</a>""" for x in rel[:3])}<a href="blog.html">Todos os artigos</a></nav></article>'
    pagina(a["arq"],f'{a["curto"]} | Northe',a["desc"],c,[{"@type":"BlogPosting","headline":a["titulo"],"description":a["desc"],"url":f"{SITE}/{a['arq']}","image":f"{SITE}/{og}","datePublished":a["data"],"dateModified":a.get("atualizado",a["data"]),"author":{"@id":SITE+"/#empresa"},"publisher":{"@id":SITE+"/#empresa"},"mainEntityOfPage":f"{SITE}/{a['arq']}","articleSection":a["cat"],"inLanguage":"pt-BR"},EMP,tl],atual="blog",og=og,tipo="article",pri="0.6",data=a.get("atualizado",a["data"]),grupo="Blog",nome=a["titulo"])

# ---------- Privacidade, obrigado, 404 ----------
tr,_=trilha(("Início","index.html"),("Política de privacidade",None))
pagina("politica-de-privacidade.html","Política de privacidade | Northe","Quais dados o site da Northe Marketing trata, para quê e como exercer os seus direitos previstos na LGPD.",f'''<article class="artigo legal">{tr}<h1>Política de privacidade</h1><div class="meta"><span>Atualizada em {dt(HOJE)}</span></div><div class="corpo">
<p>Esta página explica como a Northe Marketing, de Curitiba/PR, trata dados pessoais neste site, conforme a Lei Geral de Proteção de Dados (Lei 13.709/2018). Fale conosco sobre este assunto em <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>O que o site trata</h2>
<ul><li><strong>Formulário de contato.</strong> Nome, empresa, segmento e desafio servem para montar uma mensagem. O site não grava essas informações. Elas chegam até nós quando você envia a mensagem pelo WhatsApp.</li><li><strong>Diagnóstico do perfil.</strong> As respostas são calculadas no seu navegador e apagadas quando você fecha a aba. Só recebemos o resultado se você decidir enviá-lo.</li><li><strong>Registros técnicos.</strong> O serviço de hospedagem pode registrar endereço IP, data e página acessada, por segurança.</li></ul>
<h2>Para que usamos o que você envia</h2><p>Para responder ao seu contato e, se houver interesse, preparar uma proposta. A base legal é a execução de procedimentos preliminares a um contrato, a seu pedido (art. 7º, V, da LGPD). Não vendemos dados nem enviamos listas para terceiros.</p>
<h2>Cookies</h2><p>O site só usa cookies de medição, do Google Analytics, quando essa função está ativa e depois que você aceita no aviso. Sem o aceite, nenhum cookie de medição é criado. Para mudar de ideia, limpe os dados do site no seu navegador, e o aviso aparecerá de novo.</p>
<h2>Serviços de terceiros</h2><p>O WhatsApp e o Instagram pertencem à Meta e seguem as políticas da própria empresa. O Google Analytics, quando ativo, segue as políticas do Google. Esses serviços podem tratar dados fora do Brasil.</p>
<h2>Por quanto tempo guardamos</h2><p>Mantemos as conversas pelo tempo necessário para o atendimento e para cumprir obrigações legais. Você pode pedir a exclusão antes disso.</p>
<h2>Seus direitos</h2><p>Você pode pedir confirmação, acesso, correção, exclusão, portabilidade e informações sobre compartilhamento, além de se opor ao tratamento. Escreva para <a href="mailto:{EMAIL}">{EMAIL}</a>. Se não ficar satisfeito com a resposta, pode procurar a Autoridade Nacional de Proteção de Dados (ANPD).</p></div></article>''',pri="0.3",freq="yearly",grupo="Páginas principais",nome="Política de privacidade")
pagina("obrigado.html","Falta só enviar | Northe","Confirmação de contato.",f'<div class="quiz"><h1>Agora é só tocar em enviar</h1><p class="dica">A sua mensagem foi aberta no WhatsApp. Depois que você enviar, respondemos por lá.</p><p class="dica">O WhatsApp não abriu? Chame no {WHATS_TXT}.</p><div class="botoes"><a class="btn btn-1" href="{zap()}" target="_blank" rel="noopener">Abrir o WhatsApp</a><a class="btn btn-2" href="blog.html">Ler o blog enquanto isso</a></div></div>',robots="noindex, follow")
pagina("404.html","Página não encontrada | Northe","Esta página não existe.",'<div class="quiz"><h1>Esta rota não leva a lugar nenhum</h1><p class="dica">A página mudou de endereço ou nunca existiu. Volte para o início ou procure no blog.</p><div class="botoes"><a class="btn btn-1" href="index.html">Ir para o início</a><a class="btn btn-2" href="blog.html">Ver o blog</a></div></div>',robots="noindex, follow")

# ---------- Arquivos para buscadores ----------
(R/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n    <changefreq>{f}</changefreq>\n    <priority>{p}</priority>\n  </url>\n" for u,p,f,d,*_ in sorted(paginas,key=lambda x:-float(x[1])))+"</urlset>\n","utf8")
(R/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\nUser-agent: ClaudeBot\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n","utf8")
(R/"site.webmanifest").write_text(json.dumps({"name":"Northe Marketing","short_name":"Northe","lang":"pt-BR","start_url":"/","icons":[{"src":f"/android-chrome-{n}x{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in (192,512)],"theme_color":"#010e05","background_color":"#010e05","display":"standalone"},ensure_ascii=False,indent=1),"utf8")
cab="# Northe Marketing\n\n> Agência de marketing em Curitiba (PR) para negócios locais. Conteúdo para Instagram e tráfego pago no Meta Ads, em um piloto de 60 dias com escopo fechado.\n"
cont=f"\n## Contato\n\n- WhatsApp: {WHATS_TXT}\n- Instagram: {INSTA}\n- E-mail: {EMAIL}\n"
def lista(): return "".join(f"\n## {g}\n\n"+"".join(f"- [{n}]({u}): {d}\n" for u,_,_,_,n,d,gg in paginas if gg==g) for g in ("Páginas principais","Serviços","Segmentos","Blog"))
(R/"llms.txt").write_text(cab+lista()+cont,"utf8")
limpa=lambda h:html.unescape(re.sub(r"\n{3,}","\n\n",re.sub("<[^>]+>","",re.sub(r"<h([23])>",r"\n### ",re.sub("<li>","- ",re.sub("</t[dh]>"," | ",h)))))).strip()
(R/"llms-full.txt").write_text(cab+lista()+"\n## Perguntas frequentes\n\n"+"".join(f"### {q}\n{r}\n\n" for q,r in FAQ)+"".join(f"\n## {a['titulo']}\n\n{limpa(a['corpo'])}\n" for a in arts)+cont,"utf8")
print(len(list(R.glob("*.html"))),"páginas,",len(paginas),"no sitemap")
