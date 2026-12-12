(function(){
var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');
if(b&&n){b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});}
var P=window.SM_PRICES,S=window.SM_SIZES,picks=document.querySelectorAll('.pick');
if(!P||!picks.length)return;
function sel(i){
  picks.forEach(function(p){p.setAttribute('aria-pressed',String(+p.dataset.i===i));});
  document.getElementById('pick-name').textContent=S[i][0];
  document.getElementById('pick-kg').textContent=S[i][1].replace('Under ','under ').replace('Over ','over ');
  document.querySelectorAll('#pick-list b[data-s]').forEach(function(el){el.textContent='From $'+P[el.dataset.s][i];});
  document.querySelectorAll('.ptable tr[data-i]').forEach(function(r){r.classList.toggle('on',+r.dataset.i===i);});
}
picks.forEach(function(p){p.addEventListener('click',function(){sel(+p.dataset.i);});});
sel(1);
})();
