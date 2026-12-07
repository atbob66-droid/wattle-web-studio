(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus();
      }
    });
  }
  // Photo viewer: links still open the image on their own if <dialog> isn't supported.
  var box = document.querySelector('.lightbox');
  if (!box || typeof box.showModal !== 'function') return;
  var big = document.createElement('img'), cap = box.querySelector('figcaption'), last = null;
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.zoom');
    if (!a) return;
    e.preventDefault();
    last = a;
    var small = a.querySelector('img');
    big.src = a.getAttribute('href');
    if (!big.parentNode) box.querySelector('figure').insertBefore(big, cap);
    big.alt = small ? small.alt : '';
    cap.textContent = a.getAttribute('data-cap') || '';
    box.showModal();
  });
  box.querySelector('.lb-close').addEventListener('click', function () { box.close(); });
  box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
  box.addEventListener('close', function () { if (big.parentNode) big.parentNode.removeChild(big); if (last) last.focus(); });
})();
