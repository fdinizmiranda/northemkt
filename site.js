/* Northe Marketing: comportamento comum a todas as páginas */
(function () {
  var CFG = window.NORTHE || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function evento(nome, dados) { if (window.gtag) window.gtag('event', nome, dados || {}); }

  // Menu no celular
  var abre = $('.abre'), menu = $('.menu');
  function menuAberto(v) { menu.classList.toggle('aberto', v); abre.setAttribute('aria-expanded', v); }
  abre.addEventListener('click', function () { menuAberto(!menu.classList.contains('aberto')); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) menuAberto(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') menuAberto(false); });

  // Barra de progresso da leitura
  var prog = $('.progresso');
  function medir() { var h = document.documentElement; prog.style.transform = 'scaleX(' + (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')'; }
  addEventListener('scroll', medir, { passive: true }); medir();

  // Janela de contato: monta a mensagem e abre o WhatsApp. Nada é gravado no site.
  var jan = $('#contato-janela');
  if (jan) {
    var form = $('form', jan), pronto = $('.pronto', jan), link = $('.pronto a.btn', jan);
    $$('[data-contato]').forEach(function (b) {
      b.addEventListener('click', function (e) { e.preventDefault(); form.hidden = false; pronto.hidden = true; jan.showModal(); });
    });
    $('.fecha', jan).addEventListener('click', function () { jan.close(); });
    jan.addEventListener('click', function (e) { if (e.target === jan) jan.close(); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ruim = null;
      $$('.campo', form).forEach(function (c) {
        var i = $('input,select', c), falta = !i.value.trim();
        c.classList.toggle('invalido', falta); i.setAttribute('aria-invalid', falta);
        if (falta && !ruim) ruim = i;
      });
      if (ruim) return ruim.focus();
      var v = function (n) { return form.elements[n].value.trim(); };
      link.href = 'https://wa.me/' + CFG.whats + '?text=' + encodeURIComponent('Oi, sou ' + v('nome') + ', da ' + v('empresa') + ' (' + v('segmento') + '). Vim pelo site da Northe. Hoje, o que mais pega é: ' + v('desafio') + '. Podemos conversar?');
      form.hidden = true; pronto.hidden = false; link.focus();
    });
    link.addEventListener('click', function () { evento('contato_whatsapp'); setTimeout(function () { location.href = 'obrigado.html'; }, 600); });
  }

  // Filtro do blog
  var filtros = $$('.filtros button');
  filtros.forEach(function (b) {
    b.addEventListener('click', function () {
      filtros.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      $$('.posts .post').forEach(function (p) { p.hidden = b.dataset.cat !== '' && p.dataset.cat !== b.dataset.cat; });
    });
  });

  // Google Analytics só carrega com ID configurado e depois do aceite (LGPD)
  function analytics() {
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + CFG.ga; document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('js', new Date()); gtag('config', CFG.ga);
  }
  if (CFG.ga) {
    var escolha = null, faixa = $('.cookies');
    try { escolha = localStorage.getItem('northe_cookies'); } catch (e) {}
    if (escolha === 'sim') analytics(); else if (escolha !== 'nao') faixa.hidden = false;
    $$('button', faixa).forEach(function (b) {
      b.addEventListener('click', function () {
        try { localStorage.setItem('northe_cookies', b.value); } catch (e) {}
        faixa.hidden = true; if (b.value === 'sim') analytics();
      });
    });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    if (/wa\.me/.test(a.href)) evento('whatsapp_click', { pagina: location.pathname });
    else if (/diagnostico/.test(a.getAttribute('href'))) evento('cta_diagnostico_click', { pagina: location.pathname });
  });
})();
