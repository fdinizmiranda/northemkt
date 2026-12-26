/* Diagnóstico do perfil: 10 perguntas, nota de 0 a 20. Tudo roda no navegador. */
(function () {
  var P = [
    ['Quem abre seu perfil entende em 2 segundos o que você vende?', ['Não, precisa procurar', 'Mais ou menos', 'Sim, está na primeira linha da bio'], 'A bio não diz o que você vende', 'Coloque o serviço principal na primeira linha, com a palavra que o cliente usa.'],
    ['A bio diz para quem é e onde você atende?', ['Nem um, nem outro', 'Só um dos dois', 'Sim, público e região'], 'Falta público e região na bio', 'Quem mora perto precisa ver o bairro ou a cidade antes de rolar a página.'],
    ['Existe um caminho direto para chamar vocês?', ['Não tem link nem botão', 'Tem, mas passa por várias etapas', 'Sim, um toque e abre a conversa'], 'O caminho até a conversa é longo', 'Deixe um único link, que abra o WhatsApp ou o agendamento em um toque.'],
    ['A foto do perfil é fácil de reconhecer no tamanho pequeno?', ['Não, está ilegível ou desatualizada', 'Dá para reconhecer com esforço', 'Sim, logo ou rosto bem visível'], 'A foto do perfil não identifica a empresa', 'Use só o símbolo da marca ou um rosto, com fundo liso.'],
    ['Os destaques respondem preço, como funciona ou localização?', ['Não temos destaques úteis', 'Temos, mas estão antigos', 'Sim, e estão atualizados'], 'Os destaques não tiram dúvidas', 'Comece com três: como funciona, onde fica e perguntas frequentes.'],
    ['Com que frequência vocês publicam no feed?', ['Está parado há mais de um mês', 'Quando sobra tempo', 'Toda semana, com calendário'], 'O perfil não tem ritmo', 'Um perfil parado gera dúvida se o negócio está aberto. Defina um número de posts que cabe na rotina.'],
    ['Os posts mostram uma oferta e pedem uma ação?', ['Quase nunca', 'Às vezes', 'Sim, cada post tem um objetivo'], 'Os posts não pedem nada ao cliente', 'Feche cada legenda com um próximo passo claro: chamar, agendar ou salvar.'],
    ['Existe prova real no perfil, como avaliações e bastidores?', ['Não', 'Pouca ou antiga', 'Sim, com frequência e autorização'], 'Falta prova de que o serviço é bom', 'Peça autorização e mostre avaliações, equipe e trabalho sendo feito.'],
    ['Em quanto tempo vocês respondem quem chama?', ['No dia seguinte ou depois', 'No mesmo dia', 'Em até uma hora, no horário comercial'], 'A resposta demora', 'Quem chama costuma chamar mais de uma empresa. Defina uma pessoa e um horário para responder.'],
    ['Vocês sabem quantos clientes vieram do Instagram no último mês?', ['Não fazemos ideia', 'Temos uma noção', 'Sim, anotamos a origem'], 'Ninguém mede o que vem do Instagram', 'Pergunte "como nos conheceu?" em todo atendimento e anote. Sem isso, não dá para saber o que funciona.']
  ];
  var FAIXAS = [
    [8, 'Primeiro, arrume a casa', 'Seu perfil ainda deixa o cliente sem resposta. Anunciar agora levaria gente para uma página confusa. A boa notícia: quase tudo aqui se resolve com organização.'],
    [15, 'Tem base, falta direção', 'Parte do caminho está pronta. Faltam alguns ajustes para quem visita o perfil virar conversa, e eles vêm antes de aumentar a verba de anúncio.'],
    [20, 'Pronto para acelerar', 'O perfil responde o que o cliente precisa saber. Daqui em diante, o ganho vem de constância, anúncio com objetivo claro e acompanhamento.']
  ];
  var raiz = document.getElementById('quiz'), n = 0, r = [];
  try { var s = JSON.parse(sessionStorage.getItem('northe_quiz')); if (s && s.r) { r = s.r; n = Math.min(s.n, P.length); } } catch (e) {}
  function guardar() { try { sessionStorage.setItem('northe_quiz', JSON.stringify({ n: n, r: r })); } catch (e) {} }

  function pergunta(foco) {
    var q = P[n];
    raiz.innerHTML = '<div class="passo"><span>Pergunta ' + (n + 1) + ' de 10</span></div><div class="trilho"><i style="width:' + ((n + 1) * 10) + '%"></i></div>' +
      '<h1 tabindex="-1" id="q">' + q[0] + '</h1>' + (n === 0 ? '<p class="dica">Abra o Instagram da sua empresa em outra tela e responda olhando para ele.</p>' : '') +
      '<div class="opcoes" role="radiogroup" aria-labelledby="q">' + q[1].map(function (t, i) { return '<label><input type="radio" name="o" value="' + i + '"' + (r[n] === i ? ' checked' : '') + '>' + t + '</label>'; }).join('') + '</div>' +
      '<div class="nav"><button class="btn btn-2" id="volta"' + (n ? '' : ' style="visibility:hidden"') + '>Voltar</button><button class="btn btn-1" id="vai"' + (r[n] == null ? ' disabled' : '') + '>' + (n === 9 ? 'Ver meu resultado' : 'Próxima') + '</button></div>';
    raiz.querySelectorAll('input').forEach(function (i) { i.addEventListener('change', function () { r[n] = +i.value; document.getElementById('vai').disabled = false; guardar(); }); });
    document.getElementById('volta').addEventListener('click', function () { n--; guardar(); pergunta(true); });
    document.getElementById('vai').addEventListener('click', function () { n++; guardar(); n < P.length ? pergunta(true) : resultado(true); });
    if (foco) { document.getElementById('q').focus({ preventScroll: true }); scrollTo(0, 0); }
  }

  function resultado(foco) {
    var t = r.reduce(function (a, b) { return a + b; }, 0);
    var f = FAIXAS.find(function (x) { return t <= x[0]; });
    var g = P.map(function (q, i) { return { q: q, v: r[i] }; }).filter(function (x) { return x.v < 2; }).sort(function (a, b) { return a.v - b.v; }).slice(0, 3);
    var msg = 'Oi, fiz o diagnóstico no site da Northe e tirei ' + t + ' de 20.' + (g.length ? ' O que apareceu para arrumar: ' + g.map(function (x) { return x.q[2].toLowerCase(); }).join('; ') + '.' : '') + ' Quero conversar sobre isso.';
    var tic = ''; for (var i = 0; i <= 20; i++) tic += '<path d="M100 12v' + (i % 5 ? 7 : 13) + '" stroke="' + (i <= t ? '#3ddc61' : '#2d5a3a') + '" stroke-width="3" transform="rotate(' + (-120 + i * 12) + ' 100 100)"/>';
    raiz.innerHTML = '<div class="nota-final"><svg viewBox="0 0 200 165" aria-hidden="true">' + tic + '<g class="agulha-nota" style="transform:rotate(-120deg)"><path d="M100 34 82 118l18-13z" fill="#178a31"/><path d="M100 34v71l18 13z" fill="#0f5a22"/><path d="M100 34 82 118l18-13 18 13z" fill="none" stroke="#3ddc61" stroke-width="2.500"/></g></svg>' +
      '<div class="num">' + t + ' <small>de 20</small></div></div>' +
      '<h1 tabindex="-1" id="q">' + f[1] + '</h1><p class="dica">' + f[2] + '</p>' +
      (g.length ? '<h2 style="font-size:24px;margin-top:44px">' + (g.length > 1 ? 'Comece por aqui' : 'O ponto que falta') + '</h2><ol class="lacunas">' + g.map(function (x) { return '<li><strong>' + x.q[2] + '</strong>' + x.q[3] + '</li>'; }).join('') + '</ol>' : '') +
      '<div class="botoes"><a class="btn btn-1" target="_blank" rel="noopener" href="https://wa.me/' + window.NORTHE.whats + '?text=' + encodeURIComponent(msg) + '">Levar meu resultado para o WhatsApp</a><button class="btn btn-2" id="refaz">Refazer</button></div>' +
      '<p class="legenda">A nota é um ponto de partida, calculada só com as suas respostas. Elas ficam neste navegador e só chegam até nós se você enviar a mensagem.</p>';
    var a = raiz.querySelector('.agulha-nota'); a.getBoundingClientRect(); a.style.transform = 'rotate(' + (-120 + t * 12) + 'deg)';
    document.getElementById('refaz').addEventListener('click', function () { n = 0; r = []; guardar(); pergunta(true); });
    if (window.gtag) gtag('event', 'diagnostico_concluido', { nota: t });
    if (foco) { document.getElementById('q').focus({ preventScroll: true }); scrollTo(0, 0); }
  }
  n < P.length ? pergunta() : resultado();
})();
