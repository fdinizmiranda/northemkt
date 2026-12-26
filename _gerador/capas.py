# Ilustrações das capas do blog, desenhadas em SVG (800x450)
V,E,M,B,L="#3ddc61","#178a31","#0b3a1b","#ffffff","#2d6b40"
def seta(x,y,s,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0-65-56 65 0 24z" fill="{E}"/><path d="M0-65V24L58 65z" fill="#0b4019"/><path d="M0-65-56 65 0 24 58 65zM0-65V24" fill="none" stroke="{V}" stroke-width="3" stroke-linejoin="round"/></g>'
def boleto():
    w=[6,3,9,3,5,12,4,3,8,4,10,3,6,3,12,5,3,8,3,10,4,6,3,9]; x=150; s=''
    for i,k in enumerate(w*2):
        if x>640: break
        s+=f'<rect x="{x}" y="230" width="{k}" height="{150 if i%6 else 170}" fill="{B}"/>'; x+=k+(6 if i%3 else 9)
    return f'<rect x="110" y="70" width="580" height="340" rx="18" fill="{M}"/><path d="M110 190H690" stroke="{V}" stroke-width="3" stroke-dasharray="12 12"/><path d="M182 158c-34-24-44-38-44-52 0-22 30-28 44-7 14-21 44-15 44 7 0 14-10 28-44 52z" fill="{V}"/><rect x="258" y="100" width="190" height="16" rx="8" fill="{B}"/><rect x="258" y="132" width="120" height="12" rx="6" fill="{L}"/>{s}'
def confusa():
    ondas=''.join(f'<path d="M{430+i*58} {225-60-i*34}Q{490+i*62} 225 {430+i*58} {225+60+i*34}" fill="none" stroke="{V}" stroke-width="{9-i}" stroke-linecap="round" opacity="{1-i*.13}"/>' for i in range(5))
    return f'<path d="M210 185 390 100V350L210 265z" fill="{V}"/><rect x="120" y="185" width="90" height="80" rx="14" fill="{E}"/><path d="M160 265h52l22 92h-50z" fill="{E}"/><path d="M135 225c10-24 22 22 32 0s20 22 30 0" fill="none" stroke="{B}" stroke-width="6" stroke-linecap="round"/>{ondas}'
def checklist():
    s=''
    for i in range(5):
        y=75+i*75; ok=i<4
        s+=f'<rect x="190" y="{y-25}" width="50" height="50" rx="13" fill="{V if ok else "none"}" stroke="{V}" stroke-width="4"/>'+(f'<path d="M202 {y}l10 11 18-22" fill="none" stroke="#010e05" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' if ok else '')
        s+=f'<rect x="272" y="{y-10}" width="{[300,220,270,190,250][i]}" height="20" rx="10" fill="{B if ok else L}"/>'
    return s
def pagoorg():
    return f'<path d="M90 380H720" stroke="{L}" stroke-width="3"/><path d="M110 370C300 360 470 300 690 110" fill="none" stroke="{B}" stroke-width="9" stroke-linecap="round"/><path d="M110 370C200 340 220 190 330 170H520" fill="none" stroke="{V}" stroke-width="9" stroke-linecap="round"/><path d="M520 170C560 172 566 330 610 370" fill="none" stroke="{V}" stroke-width="7" stroke-dasharray="4 18" stroke-linecap="round"/><circle cx="520" cy="170" r="14" fill="{V}"/>{seta(698,92,.5,44)}'
def bio():
    return f'<rect x="150" y="60" width="500" height="330" rx="26" fill="{M}"/><circle cx="235" cy="145" r="48" fill="#010e05" stroke="{V}" stroke-width="5"/>{seta(235,143,.4)}<rect x="315" y="112" width="180" height="22" rx="11" fill="{B}"/><rect x="315" y="152" width="120" height="14" rx="7" fill="{L}"/>'+''.join(f'<rect x="190" y="{222+i*36}" width="{w}" height="18" rx="9" fill="{V}"/>' for i,w in enumerate([360,280,320]))+f'<rect x="190" y="336" width="420" height="30" rx="10" fill="{B}"/>'
def verba():
    s=''
    for i,h in enumerate([2,3,4,6,7,9]):
        for j in range(h): s+=f'<g transform="translate({150+i*100} {370-j*27})"><path d="M-38 0v18a38 12 0 0 0 76 0V0z" fill="{E}"/><ellipse rx="38" ry="12" fill="{V}" stroke="#010e05" stroke-width="3"/></g>'
    return s
def escolher():
    s=''
    for i in range(7):
        x=130+i*90; y=300-[0,34,62,84,100,110,116][i]
        s+=f'<circle cx="{x}" cy="{y}" r="24" fill="{V if i<6 else B}"/><path d="M{x-9} {y}l7 8 12-15" fill="none" stroke="#010e05" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<path d="M130 300C300 230 480 190 670 184" fill="none" stroke="{L}" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>{s}{seta(670,96,.55)}'
CAPAS={"como-escolher-agencia-de-marketing-em-curitiba":(escolher,"Caminho com sete pontos marcados até a seta da Northe"),"instagram-bonito-nao-paga-boleto":(boleto,"Boleto com um coração de curtida e um código de barras"),"anuncio-nao-salva-oferta-confusa":(confusa,"Megafone ampliando um rabisco"),"checklist-antes-de-anunciar":(checklist,"Lista com quatro de cinco itens marcados"),"trafego-pago-ou-organico":(pagoorg,"Duas linhas: uma sobe rápido e cai, outra sobe aos poucos"),"bio-do-instagram-para-negocio-local":(bio,"Perfil com três linhas de bio em destaque"),"quanto-investir-em-anuncios-no-instagram":(verba,"Pilhas de moedas crescendo da esquerda para a direita")}
def svg(slug):
    circ=''.join(f'<circle cx="400" cy="225" r="{r}" fill="none" stroke="#0f3f1f" stroke-width="2"/>' for r in (150,250,350,450))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450"><rect width="800" height="450" fill="#06200f"/>{circ}{CAPAS[slug][0]()}</svg>'
