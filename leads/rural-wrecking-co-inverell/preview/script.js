// Mobile menu
(function () {
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) btn.addEventListener('click', function () {
    var open = btn.getAttribute('aria-expanded') === 'true';
    btn.setAttribute('aria-expanded', String(!open));
    nav.classList.toggle('open', !open);
  });
})();

// Model search on the Now wrecking page
(function () {
  var q = document.getElementById('q');
  if (!q) return;
  var makes = Array.prototype.slice.call(document.querySelectorAll('[data-make]'));
  var out = document.getElementById('q-out'), none = document.getElementById('no-match');
  var norm = function (s) { return s.toLowerCase().replace(/[^a-z0-9]/g, ''); };
  makes.forEach(function (m) {
    Array.prototype.forEach.call(m.querySelectorAll('li'), function (li) { li.dataset.k = norm(li.textContent); });
  });
  q.addEventListener('input', function () {
    var v = norm(q.value), total = 0;
    makes.forEach(function (m) {
      var n = 0;
      Array.prototype.forEach.call(m.querySelectorAll('li'), function (li) {
        var hit = !v || li.dataset.k.indexOf(v) > -1;
        li.hidden = !hit; if (hit) n++;
      });
      m.hidden = n === 0; total += n;
    });
    out.textContent = v ? (total ? total + (total === 1 ? ' model matches' : ' models match') : '') : '';
    none.hidden = !(v && total === 0);
  });
})();

// Yard tour video: load YouTube only when asked
(function () {
  var a = document.querySelector('[data-yt]');
  if (!a) return;
  a.addEventListener('click', function (e) {
    e.preventDefault();
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.yt + '?autoplay=1&rel=0';
    f.title = 'Rural Wrecking Co yard tour';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    a.parentNode.replaceChild(f, a);
  });
})();
