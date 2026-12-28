/* Golden 3D heart = the way to Radio VA, our own radio. A plain link does the work; this file only brings the heart to life: the 3D model,
   a double beat every few seconds, a small heart in the corner when the big one is out of sight. Markup, styles and texts: tools/radio.py */
(function () {
  'use strict';
  var root = document.getElementById('rh'); if (!root) return;
  var $ = function (s) { return root.querySelector(s); }, link = $('a'), cv = $('canvas'), img = $('img'), glow = $('.rg'), rings = root.querySelectorAll('.rr'), slot = root.parentNode;
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  link.addEventListener('click', function () { if (window.gtag) gtag('event', 'radio_open'); });

  /* ---- motion: draws only while something moves, a resting heart costs nothing */
  var REST = -.2, draw = null, raf = 0, last = 0, yaw = REST, pitch = .1, tilt = [0, 0], hitAt = -9, near = false, turn = 0, timer;
  function run() { if (!raf) raf = requestAnimationFrame(frame); }
  function bump(a, up, down) { return a < 0 ? 0 : a < up ? a / up : Math.exp((up - a) / down); }
  function knock() {      /* lub-dub, a heart-shaped wave, now and then a full turn */
    hitAt = performance.now() / 1000; var r = rings[++turn % rings.length];
    if (r && r.animate) r.animate([{ transform: 'scale(.8)', opacity: .8 }, { transform: 'scale(1.6)', opacity: 0 }], { duration: 950, easing: 'cubic-bezier(.2,.6,.4,1)' });
    if (!near && turn % 5 === 0) yaw -= 2 * Math.PI; run();
  }
  function plan() { clearTimeout(timer); timer = setTimeout(function () { if (!document.hidden) knock(); plan(); }, near ? 940 : 4600); }
  function frame(ms) {
    raf = 0; var t = ms / 1000, dt = last ? Math.min(.05, t - last) : .016, P = 2 * Math.PI, p = t - hitAt, beat = Math.max(bump(p, .06, .14), .6 * bump(p - .26, .06, .17)), goal; last = t;
    goal = Math.round((yaw - REST) / P) * P + REST + tilt[0]; yaw += (goal - yaw) * (1 - Math.exp(-dt * 3.2)); pitch += (.1 + tilt[1] - pitch) * (1 - Math.exp(-dt * 5));
    if (draw) draw(yaw, pitch, beat); else img.style.transform = 'scale(' + (1 + .17 * beat).toFixed(3) + ')';
    glow.style.opacity = (.35 + .65 * beat).toFixed(3); glow.style.transform = 'scale(' + (1 + .3 * beat).toFixed(3) + ')';
    if (p < 1.4 || Math.abs(goal - yaw) > .002 || Math.abs(.1 + tilt[1] - pitch) > .002) run(); else last = 0;
  }
  if (!calm) {
    link.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { near = true; knock(); plan(); } });      /* beats without a pause under the mouse and looks at it */
    link.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse') return; var r = link.getBoundingClientRect(); tilt = [((e.clientX - r.left) / r.width - .5) * 1.1, ((e.clientY - r.top) / r.height - .5) * .6]; run(); });
    link.addEventListener('pointerleave', function () { near = false; tilt = [0, 0]; plan(); run(); });
  }

  /* ---- out of sight: a small heart in the corner */
  if ('IntersectionObserver' in window) {
    var hd = document.querySelector('header'), top = hd && /sticky|fixed/.test(getComputedStyle(hd).position) ? hd.offsetHeight : 0;
    new IntersectionObserver(function (es) { root.classList.toggle('mini', !es[es.length - 1].isIntersecting); }, { rootMargin: -top + 'px 0px 0px 0px', threshold: .25 }).observe(slot);
  }

  /* the heart itself: a 3D model computed from a formula, polished gold lit by a small photo studio */
  function Heart3D(cv) {
    var gl = cv.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: true, powerPreference: 'low-power' });
    if (!gl) return null;
    var U = 96, V = 72, E = .003, P = [], N = [], A = [], I = [], Q = [], i, j, k;
    for (j = 0; j <= V; j++) for (i = 0; i <= U; i++) {
      var th = Math.PI * j / V, ph = 2 * Math.PI * i / U, dx = Math.sin(th) * Math.cos(ph), dy = Math.sin(th) * Math.sin(ph), dz = Math.cos(th);
      /* A - cbrt(x² + 0.1125y² + e)·z = 0, the classic heart surface; e rounds the tip and the dent */
      var q = dx * dx + 2.25 * dy * dy + dz * dz, m = dx * dx + .1125 * dy * dy, c, r = j ? Q[(j - 1) * (U + 1)] : 1.24;
      for (k = 0; k < 4; k++) { c = Math.cbrt(r * r * m + E); r -= (r * r * q - 1 - c * r * dz) / (2 * r * q - dz * (c + 2 * r * r * m / (3 * c * c))); }
      Q.push(r);
      var x = r * dx, y = r * dy, z = r * dz, w = x * x + .1125 * y * y + E, g = z / 3 / Math.cbrt(w * w), nx = 2 * x * (1 - g), ny = 4.5 * y - .225 * y * g, nz = 2 * z - Math.cbrt(w), l = Math.hypot(nx, ny, nz);
      P.push(x, z * 1.04 - .12, y * 1.12); N.push(nx / l, nz / l, ny / l / 1.12);
      A.push(z > 0 ? 1 - .8 * Math.exp(-(x * x * 22 + (1.04 - z) * (1.04 - z) * 5)) : 1);     /* the dent between the halves is darker */
      if (i < U && j < V) { var o = j * (U + 1) + i; I.push(o, o + 1, o + U + 1, o + 1, o + U + 2, o + U + 1); }
    }
    var VS = 'attribute vec3 p,n;attribute float a;uniform mat3 R;uniform float b;varying vec3 vN,vP,vO;varying float vA;void main(){vO=p;float u=smoothstep(-1.1,1.,p.y);vec3 q=p*(1.+b*(.085+.105*u));q.z*=1.+b*.16;vec3 w=R*q;vN=R*n;vP=w;vA=a;float d=6.;gl_Position=vec4(w.x*3.7,w.y*3.7*ASP,(d-w.z)*.2-1.,d-w.z);}';
    var FS = 'precision highp float;varying vec3 vN,vP,vO;varying float vA;uniform float b;uniform sampler2D T;' +
      'float box(vec3 d,vec3 c,vec2 h,float s){c=normalize(c);float k=dot(d,c);if(k<=.02)return 0.;vec3 q=d/k,x=normalize(cross(vec3(0.,1.,.001),c)),y=cross(c,x);vec2 e=abs(vec2(dot(q,x),dot(q,y)))-h;return smoothstep(s,-s,length(max(e+.06,0.))-.06+min(max(e.x,e.y)+.06,0.));}' +
      'vec3 env(vec3 d,float s){' +
        'float y=d.y+.03*sin(d.x*5.+d.z*2.),g=-y;vec3 c=mix(vec3(.60,.38,.18),vec3(.09,.050,.025),smoothstep(0.,.6,y));' +      /* bright horizon, dark sky */
      'c=mix(c,vec3(.014,.005,.001),smoothstep(.015,-.02,y)*smoothstep(-.52,-.07,y));' +                                              /* sharp dark line under it: that is what makes metal */
      'c+=vec3(1.,.54,.17)*(smoothstep(.18,.55,g)*.90-smoothstep(.56,.95,g)*.68);' +                                                  /* warm floor with a dark far end */
      'c+=vec3(1.,.96,.88)*4.2*box(d,vec3(-.60,.74,.66),vec2(.40,.27),.03*s);' +      /* main window */
        'c+=vec3(1.,.90,.74)*1.7*box(d,vec3(.42,1.,-.05),vec2(.62,.16),.10*s);' +       /* top light */
        'c+=vec3(1.,.94,.82)*3.*box(d,vec3(1.,.16,.30),vec2(.10,.80),.035*s);' +        /* strip on the right */
        'c+=vec3(1.,.90,.72)*1.1*box(d,vec3(1.,.10,.62),vec2(.022,.62),.02*s);' +       /* and its thin twin */
        'c+=vec3(1.,.62,.26)*1.3*box(d,vec3(-1.,-.18,.10),vec2(.12,.75),.07*s);' +      /* amber strip on the left */
        'c+=vec3(1.,.84,.56)*1.35*box(d,vec3(-.30,-.80,.62),vec2(.42,.10),.06*s);' +    /* low front reflector */
        'c+=vec3(1.,.70,.36)*.8*box(d,vec3(.70,-.62,.40),vec2(.16,.22),.10*s);' +
        'return c;}' +
      'void main(){vec3 n=normalize(vN),v=normalize(vec3(0.,0.,6.)-vP);if(dot(n,v)<0.)n=-n;float nv=max(dot(n,v),0.),f=pow(1.-nv,5.);' +
        'vec3 r=reflect(-v,n),e=env(r,1.)*.74+env(r,7.)*.26;' +
        'vec3 c=e*mix(vec3(1.,.70,.235),vec3(1.,.91,.64),f);' +
        'c+=vec3(.16,.062,.007)*(.45+.55*max(0.,n.y*.5+.5));' +                         /* light bounced inside the gold */
        'c*=mix(vec3(.36,.16,.05),vec3(1.),vA)*(.62+.38*smoothstep(0.,.55,nv));' +       /* dent and edges fall into shade: volume */
        'c+=vec3(1.,.40,.08)*b*(.03+.60*pow(1.-nv,2.));c*=1.+.16*b;' +                   /* glows from inside on every beat */
        'c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));' +
      'if(vO.z>0.){vec2 q=vec2((vO.x-.02)/1.62+.5,.5-(vO.y-.12)/.81);vec4 s=texture2D(T,q),h=texture2D(T,q-vec2(.010,.030));' +       /* letters and their soft shadow on the gold */
      'c*=1.-.60*h.a*(1.-s.a);c=mix(c,min(vec3(1.),pow(s.rgb/max(s.a,.01),vec3(.55))*vec3(1.06,1.03,.96)*(.97+.10*n.y+.08*b)),s.a);}' +
      'gl_FragColor=vec4(c,1.);}';
    function sh(ty, src) { var s = gl.createShader(ty); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(s)); return s; }
    var asp = cv.width / cv.height, pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS.replace('ASP', asp.toFixed(4)))); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw Error('link'); gl.useProgram(pr);
    function buf(name, arr, n) { gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(arr), gl.STATIC_DRAW); var l = gl.getAttribLocation(pr, name); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, n, gl.FLOAT, false, 0, 0); }
    buf('p', P, 3); buf('n', N, 3); buf('a', A, 1);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), gl.STATIC_DRAW);
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4));
    gl.enable(gl.DEPTH_TEST); gl.clearColor(0, 0, 0, 0); gl.viewport(0, 0, cv.width, cv.height);
    var uR = gl.getUniformLocation(pr, 'R'), uB = gl.getUniformLocation(pr, 'b');
    function show(yaw, pitch, beat) {
      var cy = Math.cos(yaw), sy = Math.sin(yaw), cx = Math.cos(pitch), sx = Math.sin(pitch);
      gl.uniformMatrix3fv(uR, false, [cy, sx * sy, -cx * sy, 0, cx, sx, sy, -sx * cy, cx * cy]); gl.uniform1f(uB, beat);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.drawElements(gl.TRIANGLES, I.length, gl.UNSIGNED_SHORT, 0);
    }
    show.letters = function (im) {
      gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    };
    return show;
  }

  function build() {
    var k = Math.min(3, window.devicePixelRatio || 1), w = slot.offsetWidth * 1.43, va = new Image(); if (!w) return;
    cv.width = Math.min(900, Math.round(w * k)); cv.height = Math.round(cv.width * .92);
    va.onload = function () {
      try { draw = Heart3D(cv); if (draw) draw.letters(va); } catch (e) { draw = null; }
      if (draw) { img.style.transform = ''; draw(yaw, pitch, 0); root.classList.add('gl'); }      /* no WebGL: the still picture stays and beats */
      if (calm) return; if (draw) yaw = REST - 2 * Math.PI; knock(); plan();                        /* one turn to say hello */
    };
    va.src = '/assets/radio/va.webp';
  }
  cv.addEventListener('webglcontextlost', function (e) { e.preventDefault(); draw = null; root.classList.remove('gl'); });
  cv.addEventListener('webglcontextrestored', build);
  function later() { (window.requestIdleCallback || setTimeout)(build, { timeout: 1500 }); }
  if (document.readyState === 'complete') later(); else addEventListener('load', later);
})();
