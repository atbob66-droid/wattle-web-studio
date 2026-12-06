(function () {
  var nav = document.querySelector('.nav');
  var btn = document.querySelector('.menu-btn');
  if (nav && btn) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  var dlg = document.querySelector('.viewer');
  var tiles = Array.prototype.slice.call(document.querySelectorAll('.tile'));
  if (!dlg || !tiles.length || typeof dlg.showModal !== 'function') return;
  var big = dlg.querySelector('img');
  var cap = dlg.querySelector('.viewer-cap');
  var cur = 0;
  function largest(im) {
    var s = im.getAttribute('srcset');
    if (!s) return im.currentSrc || im.src;
    var parts = s.split(',').map(function (p) { return p.trim().split(/\s+/); });
    parts.sort(function (a, b) { return parseInt(a[1], 10) - parseInt(b[1], 10); });
    return parts[parts.length - 1][0];
  }
  function show(i) {
    cur = (i + tiles.length) % tiles.length;
    var im = tiles[cur].querySelector('img');
    big.src = largest(im);
    big.alt = im.alt;
    cap.textContent = im.alt;
  }
  tiles.forEach(function (t, i) {
    t.addEventListener('click', function () { show(i); dlg.showModal(); });
  });
  dlg.querySelector('.v-close').addEventListener('click', function () { dlg.close(); });
  dlg.querySelector('.v-prev').addEventListener('click', function () { show(cur - 1); });
  dlg.querySelector('.v-next').addEventListener('click', function () { show(cur + 1); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
  });
  dlg.addEventListener('close', function () { tiles[cur].focus(); });
})();
