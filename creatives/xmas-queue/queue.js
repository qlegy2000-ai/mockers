(function(){
document.querySelectorAll('[data-mkq]').forEach(function(root){
  if(root.__mkq) return; root.__mkq=1;
  var stage=root.querySelector('.mkq__stage');
  var ppl=[].slice.call(root.querySelectorAll('.mkq__p'));
  var items=[].slice.call(root.querySelectorAll('.mkq__item'));
  var menu=root.querySelector('.mkq__menu');
  var ticks=root.querySelector('.mkq__ticks');
  var n=ppl.length; if(!n) return;
  // random queue order every visit
  var order=ppl.map(function(_,i){return i});
  if(!window.MKQ_NOSHUFFLE){for(var i=n-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=order[i];order[i]=order[j];order[j]=t;}}
  if(menu) order.forEach(function(k){var it=items[k]; if(it) menu.appendChild(it.parentNode);});
  var cur=0, timer=null, ms=+root.dataset.interval||4500, paused=false, visible=true;
  var $=function(s){return root.querySelector(s)};
  var numEl=$('[data-q-num]'),nameEl=$('[data-q-name]'),metaEl=$('[data-q-meta]'),priceEl=$('[data-q-price]'),shopEl=$('[data-q-shop]'),tkEl=$('[data-q-tk]'),swap=$('.mkq__swap'),live=$('[data-q-live]');
  var pad=function(x){return (x<10?'0':'')+x};
  var tb=[];
  if(ticks){order.forEach(function(k,i){var b=document.createElement('button');b.type='button';b.className='mkq__tick';b.textContent=pad(i+1);b.setAttribute('aria-label','Show number '+(i+1));b.onclick=function(){go(i,true)};ticks.appendChild(b);tb.push(b);});}
  function slots(){
    var m=stage.clientWidth<700;
    // [centre x, scale, lift, blur, opacity]; front model sinks 7% so the photo's bottom edge stays below the frame
    return m?[[.62,1,-.05,0,1],[.30,.74,.06,2.5,1],[.10,.58,.11,4,.85],[-.04,.48,.15,5.5,.6]]
            :[[.70,1,-.07,0,1],[.535,.74,.06,2.5,1],[.43,.60,.11,4,1],[.355,.50,.145,5.5,.85],[.30,.42,.17,7,.6]];
  }
  function layout(anim){
    var cr=root.querySelector('.mkq__crowd'),W=cr.clientWidth,H=cr.clientHeight,S=slots();
    order.forEach(function(k,i){
      var el=ppl[k],s=(i-cur+n)%n,w=el.offsetWidth,cx,sc,dy,bl,op,z;
      if(s===n-1&&n>S.length){cx=1.08;sc=1.06;dy=0;bl=0;op=0;z=12;}
      else if(s<S.length){var q=S[s];cx=q[0];sc=q[1];dy=q[2];bl=q[3];op=q[4];z=10-s;}
      else{cx=-.08;sc=.36;dy=.13;bl=8;op=0;z=1;}
      if(!anim) el.style.transition='none';
      el.style.transform='translate('+(cx*W-w/2)+'px,'+(-dy*H)+'px) scale('+sc+')';
      el.style.filter=bl?'blur('+bl+'px) saturate(.8)':'none';
      el.style.opacity=op;el.style.zIndex=z;
      if(!anim){el.offsetWidth;el.style.transition='';}
    });
  }
  function text(){
    var el=ppl[order[cur]],d=el.dataset;
    var put=function(){
      numEl.textContent=pad(cur+1);nameEl.textContent=d.design;metaEl.textContent=d.meta;priceEl.textContent=d.price;
      shopEl.href=d.url;shopEl.setAttribute('aria-label','Shop '+d.design+' '+d.garment);
      if(tkEl) tkEl.textContent='No. '+pad(cur+1);
      if(live) live.textContent='Number '+(cur+1)+': '+d.design+', '+d.meta+', '+d.price;
    };
    if(swap){swap.classList.add('is-out');setTimeout(function(){put();swap.classList.remove('is-out')},300);}else put();
    tb.forEach(function(b,i){b.setAttribute('aria-current',i===cur)});
    items.forEach(function(it,k){it.setAttribute('aria-current',k===order[cur])});
    var a=items[order[cur]];
    if(a&&menu&&getComputedStyle(menu).display!=='none'){menu.scrollTop=a.parentNode.offsetTop-menu.offsetTop-8;}
  }
  function go(i,user){cur=(i+n)%n;layout(true);text();if(user)restart();}
  function tick(){if(!paused&&visible)go(cur+1);}
  function restart(){clearInterval(timer);timer=setInterval(tick,ms);}
  root.querySelector('[data-q-prev]').onclick=function(){go(cur-1,true)};
  root.querySelector('[data-q-next]').onclick=function(){go(cur+1,true)};
  stage.addEventListener('mouseenter',function(){paused=true});
  stage.addEventListener('mouseleave',function(){paused=false});
  var sx=null;
  stage.addEventListener('pointerdown',function(e){if(e.target.closest('a,button'))return;sx=e.clientX;});
  window.addEventListener('pointerup',function(e){if(sx===null)return;var dx=e.clientX-sx;sx=null;if(Math.abs(dx)>40)go(cur+(dx<0?1:-1),true);});
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){visible=es[0].isIntersecting}).observe(root);}
  var imgs=root.querySelectorAll('.mkq__p img'),left=imgs.length;
  var ready=function(){layout(false)};
  [].forEach.call(imgs,function(im){if(im.complete)return;im.addEventListener('load',ready);});
  window.addEventListener('resize',ready);
  layout(false);text();
  if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)) restart();
  root.__mkqGo=go;
});
})();
