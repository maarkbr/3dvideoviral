/* Comum às demos: revelar seções, mapa sob demanda, horário de hoje. Sem bibliotecas. */
(function () {

  /* Revela cada bloco .rv uma única vez, quando entra na tela */
  var rv = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window)) {
    rv.forEach(function (e) { e.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    rv.forEach(function (e) { io.observe(e); });
  }

  /* Mapa: só carrega o iframe quando a pessoa pede */
  var mb = document.querySelector('.map-btn');
  if (mb) mb.addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.className = 'map';
    f.title = mb.getAttribute('aria-label').replace('Carregar mapa', 'Mapa');
    f.loading = 'lazy';
    f.referrerPolicy = 'no-referrer-when-downgrade';
    f.src = mb.dataset.src;
    document.getElementById('mapa').replaceWith(f);
  });

  /* Horário: marca o dia de hoje e diz se está aberto (fuso da Bahia) */
  var linhas = document.querySelectorAll('.hrs tr[data-d]');
  if (linhas.length) {
    var partes = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Bahia', weekday: 'short', hour: 'numeric', minute: 'numeric', hour12: false }).formatToParts(new Date());
    var p = {}; partes.forEach(function (x) { p[x.type] = x.value; });
    var dia = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday);
    var agora = (parseInt(p.hour, 10) % 24) + parseInt(p.minute, 10) / 60;
    var aberto = false, achou = false;
    linhas.forEach(function (tr) {
      if (tr.dataset.d.split(' ').indexOf(String(dia)) < 0) return;
      achou = true; tr.classList.add('hoje');
      (tr.dataset.h || '').split(',').forEach(function (faixa) {
        var ab = faixa.split('-').map(parseFloat);
        if (ab.length === 2 && agora >= ab[0] && agora < ab[1]) aberto = true;
      });
    });
    var est = document.getElementById('estado');
    if (est && achou) {
      est.hidden = false;
      est.classList.toggle('aberto', aberto);
      est.querySelector('span').textContent = aberto ? 'Aberto agora' : 'Fechado agora';
    }
  }
})();
