(function(){
var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});}
var d=document.querySelector('dialog.lightbox');
if(d&&d.showModal){var di=d.querySelector('img'),dp=d.querySelector('p');
document.querySelectorAll('.gal button').forEach(function(btn){btn.addEventListener('click',function(){var im=btn.querySelector('img');di.src=im.currentSrc||im.src;di.alt=im.alt;di.width=im.naturalWidth||800;di.height=im.naturalHeight||600;dp.textContent=im.alt;d.showModal();});});
d.querySelector('.close').addEventListener('click',function(){d.close();});
d.addEventListener('click',function(e){if(e.target===d)d.close();});}
})();
