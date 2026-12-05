(function(){
  var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');
  if(b&&n){
    b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});
  }
  var links=document.querySelectorAll('a[data-lightbox]');
  if(!links.length||typeof HTMLDialogElement!=='function')return;
  var d=document.createElement('dialog');d.className='lightbox';d.setAttribute('aria-label','Photo');
  d.innerHTML='<button type="button" aria-label="Close photo">&times;</button><p></p>';
  document.body.appendChild(d);
  var im=document.createElement('img'),cap=d.querySelector('p');var added=false;
  d.querySelector('button').addEventListener('click',function(){d.close();});
  d.addEventListener('click',function(e){if(e.target===d)d.close();});
  links.forEach(function(a){a.addEventListener('click',function(e){
    e.preventDefault();var i=a.querySelector('img');if(!added){d.insertBefore(im,cap);added=true;}im.src=a.getAttribute('href');im.alt=i?i.alt:'';cap.textContent=i?i.alt:'';d.showModal();
  });});
})();
