(function(){
var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});}
var c=document.querySelector('.chips [aria-current="page"]');
if(c&&c.scrollIntoView){var u=c.closest('ul');if(u){u.scrollLeft=c.offsetLeft-u.clientWidth/2+c.clientWidth/2;}}
})();
