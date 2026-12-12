(function(){document.querySelectorAll('[data-mkx]').forEach(function(root){
 var stage=root.querySelector('.mkx__stage'),s=[].slice.call(stage.querySelectorAll('.mkx__slide'));if(!s.length)return;
 for(var i=s.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=s[i];s[i]=s[j];s[j]=t}
 var dots=root.querySelector('.mkx__dots');dots.innerHTML=s.map(function(){return '<i></i>'}).join('');var d=[].slice.call(dots.children);
 var k=0,ms=+root.dataset.interval||4000;
 function show(n){s.forEach(function(e,x){e.classList.toggle('is-on',x===n);var im=e.querySelector('img');if(x===n||x===(n+1)%s.length)im.loading='eager'});d.forEach(function(e,x){e.classList.toggle('is-on',x===n)})}
 show(0);if(s.length<2)return;var tm=setInterval(function(){k=(k+1)%s.length;show(k)},ms);
 stage.addEventListener('mouseenter',function(){clearInterval(tm)});stage.addEventListener('mouseleave',function(){tm=setInterval(function(){k=(k+1)%s.length;show(k)},ms)});
})})();
