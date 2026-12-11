(function(){
  var d=document;
  /* mobile menu */
  var b=d.querySelector('.menu-btn'),n=d.getElementById('site-nav');
  if(b&&n){b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});}

  /* order list (kept in this browser only) */
  var KEY='pbs-order-list';
  function load(){try{return JSON.parse(localStorage.getItem(KEY))||[];}catch(e){return [];}}
  function save(l){try{localStorage.setItem(KEY,JSON.stringify(l));}catch(e){}}
  var list=load();
  function codeOf(li){var c=li.querySelector('.code');return c&&!c.classList.contains('code-none')?c.textContent:'';}
  function keyOf(li){return codeOf(li)||li.querySelector('.tt').textContent;}
  function has(k){for(var i=0;i<list.length;i++){if(list[i].k===k)return i;}return -1;}
  function mark(btn,on){btn.setAttribute('aria-pressed',on?'true':'false');btn.firstChild.nodeValue=on?'Added':'Add';}
  function addBtn(li){if(li._b)return;li._b=1;var c=codeOf(li),btn=d.createElement('button');btn.type='button';btn.className='add';
    btn.innerHTML='Add<span class="sr"> '+(c?c+' ':'')+'to order list</span>';
    if(list.length&&has(keyOf(li))>-1)mark(btn,true);li.appendChild(btn);}
  /* add the buttons in small chunks so long pages stay responsive */
  var pending=[].slice.call(d.querySelectorAll('.items li'));
  function chunk(dl){var n=0;while(pending.length&&(dl&&dl.timeRemaining?dl.timeRemaining()>2:n<150)){addBtn(pending.shift());n++;}if(pending.length)later(chunk);}
  var later=window.requestIdleCallback||function(fn){return setTimeout(fn,30);};
  if(pending.length)later(chunk);
  function refresh(){
    var c=list.length;
    d.querySelectorAll('[data-count]').forEach(function(el){el.textContent=c;el.hidden=!c;});
    var fab=d.querySelector('[data-fab]');if(fab)fab.hidden=!c||!!d.querySelector('[data-order-items]');
  }
  d.addEventListener('click',function(e){
    var btn=e.target.closest&&e.target.closest('.items .add');if(!btn)return;
    var li=btn.closest('li'),k=keyOf(li),i=has(k);
    if(i>-1){list.splice(i,1);mark(btn,false);}else{var pr=li.querySelector('.pr');list.push({k:k,c:codeOf(li),t:li.querySelector('.tt').textContent,p:pr?pr.textContent:''});mark(btn,true);}
    save(list);refresh();
  });
  var ta=d.querySelector('[data-order-items]');
  if(ta&&list.length&&!ta.value){
    ta.value=list.map(function(x){return (x.c?x.c+'  ':'')+'x1  '+x.t+(x.p?'  '+x.p:'');}).join('\n');
    var act=d.querySelector('[data-order-actions]');if(act)act.hidden=false;
    var h=d.querySelector('[data-order-hint]');if(h)h.textContent='These came from your order list. Change the quantities (x1) if you need more than one.';
  }
  var clr=d.querySelector('[data-order-clear]');
  if(clr)clr.addEventListener('click',function(){list=[];save(list);if(ta)ta.value='';clr.parentNode.hidden=true;refresh();});

  /* filter within a page */
  function norm(s){return s.toLowerCase().replace(/[-\s.,/]+/g,'');}
  var f=d.querySelector('[data-filter]');
  if(f){
    var rows=[].slice.call(d.querySelectorAll('.cat-body .items li')),msg=d.querySelector('[data-filter-msg]'),secs=[].slice.call(d.querySelectorAll('.cat-body .cat-sec')),t;
    f.addEventListener('input',function(){clearTimeout(t);t=setTimeout(function(){
      var terms=f.value.trim().split(/\s+/).map(norm).filter(Boolean),shown=0;
      rows.forEach(function(r){if(!r._t)r._t=norm(r.querySelector('.it').textContent+' '+(r.querySelector('.code')||{textContent:''}).textContent);var ok=terms.every(function(w){return r._t.indexOf(w)>-1;});r.hidden=!ok;if(ok)shown++;});
      secs.forEach(function(s){s.hidden=!s.querySelector('.items li:not([hidden])');});
      msg.textContent=terms.length?(shown?shown+' matching '+(shown===1?'item':'items')+'.':'Nothing matches. Try fewer words, or search the whole catalogue.'):'';
    },120);});
  }

  /* whole-catalogue search */
  var res=d.querySelector('[data-results]');
  if(res){
    var wrap=d.querySelector('[data-results-wrap]'),hd=d.querySelector('[data-results-h]'),more=d.querySelector('[data-results-more]'),inp=d.querySelector('.search input'),idx=null,tm;
    function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
    function run(q){
      var terms=q.trim().split(/\s+/).map(norm).filter(Boolean);
      if(!terms.length||terms.join('').length<2){wrap.hidden=true;return;}
      var go=function(){
        var out=[],total=0;
        for(var i=0;i<idx.r.length;i++){var r=idx.r[i];if(!r._t)r._t=norm(r[0]+' '+r[1]);
          if(terms.every(function(w){return r._t.indexOf(w)>-1;})){total++;if(out.length<150)out.push(r);}}
        res.innerHTML=out.map(function(r){
          var subs=r[5].map(function(s){return '<a class="xlink" href="catalogue/'+s+'.html'+(r[0]?'#'+r[0]:'')+'">'+esc(idx.s[s])+'</a>';}).join(' ');
          var meta=(r[3]?'<span class="tag tag-in">'+esc(r[3])+'</span> ':'')+'<span>'+esc(r[4])+'</span> '+subs;
          return '<li>'+(r[0]?'<span class="code">'+r[0]+'</span>':'<span class="code code-none">s/h</span>')+'<span class="it"><span class="tt">'+esc(r[1])+'</span><span class="meta">'+meta+'</span></span><span class="pr">'+esc(r[2])+'</span></li>';
        }).join('');
        hd.textContent=total?(total+' '+(total===1?'item':'items')+' found for “'+q.trim()+'”'):'Nothing found for “'+q.trim()+'”';
        more.textContent=total>150?'Showing the first 150. Add another word to narrow it down.':(total?'':'Try fewer words, a different spelling, or a model number with and without a hyphen.');
        wrap.hidden=false;res.querySelectorAll('li').forEach(addBtn);
      };
      if(idx)go();else{hd.textContent='Searching…';wrap.hidden=false;fetch('catalogue/search.json').then(function(r){return r.json();}).then(function(j){idx=j;go();}).catch(function(){hd.textContent='Search could not load. Please browse the subjects below.';});}
    }
    var q=new URLSearchParams(location.search).get('q');
    if(q&&inp){inp.value=q;run(q);}
    if(inp){inp.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(function(){run(inp.value);},250);});
      var sb=inp.closest('[data-search]');function now(e){e.preventDefault();run(inp.value);try{history.replaceState(null,'','?q='+encodeURIComponent(inp.value));}catch(x){}}
      sb.querySelector('[data-search-go]').addEventListener('click',now);inp.addEventListener('keydown',function(e){if(e.key==='Enter')now(e);});}
  }
  /* search boxes: Enter or the button goes to the catalogue search (or searches in place) */
  d.querySelectorAll('[data-search]').forEach(function(box){
    var i=box.querySelector('input'),a=box.querySelector('[data-search-go]'),tgt=box.getAttribute('data-target');
    function go(e){var v=i.value.trim();if(!v){if(e)e.preventDefault();i.focus();return;}
      if(res&&box.closest('.page-hero')){if(e)e.preventDefault();return;}
      if(e)e.preventDefault();location.href=tgt+'?q='+encodeURIComponent(v);}
    a.addEventListener('click',go);
    i.addEventListener('keydown',function(e){if(e.key==='Enter')go(e);});
  });
  refresh();
})();
