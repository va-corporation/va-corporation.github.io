/* Start animation of the installed app (home screen icon). Loaded only in app mode, see the first script in <head>.
   The first frame is the same logo, in the same place and size, as the phone's own loading screen. A tap skips it. */
(function(){
  var H=document.documentElement,W=innerWidth,V=innerHeight,calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var css=document.createElement('style');
  css.textContent='html.vi-on{overflow:hidden!important;background:#070A22}'+
  '#vi{position:fixed;inset:0;z-index:2147483000;background:#070A22;overflow:hidden;color:#fff;font-family:Montserrat,Inter,system-ui,sans-serif;text-align:center;-webkit-tap-highlight-color:transparent;transition:opacity .42s ease}'+
  '#vi .e,#vi .w,#vi .s,#vi i{position:absolute;left:50%;will-change:transform,opacity}'+
  '#vi .e{width:240px;height:240px;margin:-120px 0 0 -120px;opacity:0;transition:opacity .12s}'+
  '#vi .e img{display:block;width:100%;height:100%;-webkit-mask:radial-gradient(circle closest-side,#000 86%,transparent 99%);mask:radial-gradient(circle closest-side,#000 86%,transparent 99%)}'+
  '#vi .w{width:100%;left:0;font-weight:800;font-size:clamp(26px,8.4vw,44px);line-height:1.15;letter-spacing:-.01em;opacity:0;background:linear-gradient(100deg,#fff 0 38%,#FFE7A8 46%,#FFC83D 50%,#FFE7A8 54%,#fff 62% 100%) 120% 0/260% 100%;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}'+
  '#vi .s{width:100%;left:0;font-weight:700;font-size:clamp(12px,3.4vw,17px);letter-spacing:.34em;text-indent:.34em;color:#FFC83D;opacity:0}'+
  '#vi i{width:2px;height:2px;border-radius:50%;margin:0;opacity:0}'+
  '#vi.go .e{animation:viE 1.9s cubic-bezier(.22,.8,.24,1) both}'+
  '#vi.go .w{animation:viW .8s cubic-bezier(.2,.9,.25,1) .55s both,viG 1.1s ease-in-out .75s both}'+
  '#vi.go .s{animation:viW .7s cubic-bezier(.2,.9,.25,1) .85s both}'+
  '#vi.go i{animation:viS 2.6s cubic-bezier(.3,.1,.6,1) both}#vi.go i.b{animation-delay:.18s}'+
  '#vi.end{opacity:0;pointer-events:none}#vi.end .e{animation:viX .46s cubic-bezier(.5,0,.9,.5) both}#vi.end .w,#vi.end .s{transition:opacity .16s;animation:none;opacity:0}'+
  '@keyframes viE{0%{transform:scale(1)}100%{transform:scale(var(--k))}}'+
  '@keyframes viX{0%{transform:scale(var(--k))}100%{transform:scale(calc(var(--k)*2.7))}}'+
  '@keyframes viW{0%{opacity:0;transform:translateY(16px) scale(.94)}100%{opacity:1;transform:none}}'+
  '@keyframes viG{0%{background-position:120% 0}100%{background-position:-30% 0}}'+
  '@keyframes viS{0%{opacity:0;transform:scale(.35)}25%{opacity:.95}100%{opacity:.75;transform:scale(1.9)}}';
  H.appendChild(css);H.classList.add('vi-on');
  var box=document.createElement('div');box.id='vi';box.setAttribute('aria-hidden','true');
  /* centre of the whole screen, as on the phone's loading screen (the page starts below the status bar) */
  var sh=screen.height||V,cy=V-sh/2;if(cy<V*.42||cy>V*.56||W>V)cy=V/2;
  var k=Math.min(1.62,W*1.02/240,V*.62/240),n='',i,r=Math.random;
  function sky(c,m,z){var a=[];for(var j=0;j<m;j++)a.push(((r()-.5)*W*1.1|0)+'px '+((r()-.5)*V*1.1|0)+'px '+(r()<.25?1:0)+'px '+(r()<.18?'#FFD98A':r()<.3?'#9BE3FF':'#fff'));return '<i class="'+c+'" style="top:'+cy+'px;width:'+z+'px;height:'+z+'px;box-shadow:'+a.join(',')+'"></i>'}
  if(!calm)n=sky('a',46,1.6)+sky('b',22,2.4);
  box.innerHTML=n+'<div class="e" style="top:'+cy+'px;--k:'+k.toFixed(3)+'"><img alt="" width="600" height="600"></div><div class="w" style="top:'+(cy+240*k*.40).toFixed(0)+'px">VA Corporation</div><div class="s" style="top:'+(cy+240*k*.40+Math.min(44,Math.max(26,W*.084))*1.32).toFixed(0)+'px">AI · GAMES · WEB</div>';
  H.appendChild(box);
  var img=box.querySelector('img'),t0=0,over=false;
  function end(){if(over)return;over=true;var e=box.querySelector('.e');try{e.style.setProperty('--k',new DOMMatrix(getComputedStyle(e).transform).a)}catch(x){}box.classList.add('end');setTimeout(function(){H.classList.remove('vi-on');box.remove();css.remove()},470)}
  function start(){if(t0||over)return;t0=1;box.querySelector('.e').style.opacity=1;if(calm){setTimeout(end,700);return}box.classList.add('go');setTimeout(end,1980)}
  box.addEventListener('click',end);
  img.onload=start;img.onerror=end;
  img.src=calm?'/assets/app/logo3-512.png':'/assets/app/intro3.avif';
  setTimeout(function(){if(!t0)end()},1600);            /* slow network: never keep people waiting for a logo */
  setTimeout(end,4000);
})();
