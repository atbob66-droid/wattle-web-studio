// Mobile menu + simple photo lightbox (no libraries)
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        btn.setAttribute('aria-expanded', 'false');
        nav.classList.remove('open');
        btn.focus();
      }
    });
  }

  var links = Array.prototype.slice.call(document.querySelectorAll('a[data-lightbox]'));
  if (!links.length || typeof HTMLDialogElement === 'undefined') return;
  var dlg = document.createElement('dialog');
  dlg.className = 'lightbox';
  dlg.setAttribute('aria-label', 'Photo viewer');
  dlg.innerHTML = '<div class="lb-inner"><p class="lb-cap"></p></div>' +
    '<button type="button" class="lb-btn lb-close" aria-label="Close photo">&times;</button>' +
    '<button type="button" class="lb-btn lb-prev" aria-label="Previous photo">&#8249;</button>' +
    '<button type="button" class="lb-btn lb-next" aria-label="Next photo">&#8250;</button>';
  document.body.appendChild(dlg);
  var cap = dlg.querySelector('.lb-cap'), im = document.createElement('img');
  var group = [], idx = 0, opener = null;
  function show(i) {
    idx = (i + group.length) % group.length;
    var a = group[idx], t = a.querySelector('img');
    if (!im.parentNode) cap.parentNode.insertBefore(im, cap);
    im.src = a.getAttribute('href');
    im.alt = t ? t.alt : '';
    cap.textContent = (a.getAttribute('data-caption') || '') + '  (' + (idx + 1) + ' of ' + group.length + ')';
  }
  links.forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      opener = a;
      var g = a.getAttribute('data-lightbox');
      group = links.filter(function (x) { return x.getAttribute('data-lightbox') === g; });
      show(group.indexOf(a));
      dlg.showModal();
    });
  });
  dlg.querySelector('.lb-close').addEventListener('click', function () { dlg.close(); });
  dlg.querySelector('.lb-prev').addEventListener('click', function () { show(idx - 1); });
  dlg.querySelector('.lb-next').addEventListener('click', function () { show(idx + 1); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.classList.contains('lb-inner')) dlg.close(); });
  dlg.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') show(idx - 1);
    if (e.key === 'ArrowRight') show(idx + 1);
  });
  dlg.addEventListener('close', function () { if (im.parentNode) im.parentNode.removeChild(im); if (opener) opener.focus(); });
})();
