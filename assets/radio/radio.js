/* Golden heart = radio button of vacorpai.com. A tap plays the live stream of Ibiza 1 Radio on the page itself, the heart beats to the music.
   Nothing is loaded from the station before the tap. Markup, styles and texts: tools/radio.py */
(function () {
  'use strict';
  var root = document.getElementById('rh'); if (!root) return;
  /* the station's main stream; if it does not answer, its House channel */
  var STREAMS = ['https://stream.rcs.revma.com/8412d256nd3vv', 'https://stream.rcs.revma.com/nd02b4krcwzuv'], VOLUME = .8;
  var $ = function (s) { return root.querySelector(s); }, btn = $('button'), cv = $('canvas'), img = $('img'), lab = $('.rl'), glow = $('.rg'), rings = root.querySelectorAll('.rr');
  var T = JSON.parse(root.getAttribute('data-t')), slot = root.parentNode, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var apple = /^Apple/.test(navigator.vendor || '');      /* Safari plays the stream directly: through WebAudio it can stay silent */
  var state = 'off', a, ctx, gain, ear, bins, n = 0, timer, beatOf = null;

  function set(s) {
    state = s; root.setAttribute('data-s', s); var live = s === 'on' || s === 'wait';
    btn.setAttribute('aria-pressed', live); btn.setAttribute('aria-label', live ? T.stop : T.play);
    lab.textContent = s === 'on' ? 'Ibiza 1 Radio' : s === 'wait' ? T.wait : s === 'fail' ? T.fail : T.name; run();
  }
  function fade(to, tau) { if (!gain) return; var g = gain.gain, t = ctx.currentTime; g.cancelScheduledValues(t); g.setValueAtTime(g.value, t); g.setTargetAtTime(to, t, tau); }
  function start() {
    if (!a) {
      a = new Audio(); a.preload = 'none';
      a.addEventListener('playing', function () { clearTimeout(timer); if (state === 'wait') { beatOf = Beat(); set('on'); fade(VOLUME, .35); } });
      a.addEventListener('waiting', function () { if (state === 'on') { clearTimeout(timer); timer = setTimeout(again, 9000); } });
      a.addEventListener('ended', function () { if (state !== 'off') again(); });
      a.addEventListener('error', function () { if ((state === 'on' || state === 'wait') && a.getAttribute('src')) next(); });
      a.addEventListener('pause', function () { if (state === 'on' && !a.ended && a.getAttribute('src')) stop(); });      /* a phone call, or pause on the lock screen */
      var A = window.AudioContext;
      if (A && !apple) {
        a.crossOrigin = 'anonymous'; ctx = new A(); gain = ctx.createGain(); gain.gain.value = 0;
        ear = ctx.createAnalyser(); ear.fftSize = 1024; ear.smoothingTimeConstant = 0; bins = new Float32Array(ear.frequencyBinCount);
        var s = ctx.createMediaElementSource(a); s.connect(gain); s.connect(ear); gain.connect(ctx.destination);
      } else a.volume = VOLUME;
      if ('mediaSession' in navigator) try {
        navigator.mediaSession.metadata = new MediaMetadata({ title: 'Ibiza 1 Radio', artist: 'vacorpai.com', artwork: [{ src: '/assets/radio/cover.jpg', sizes: '512x512', type: 'image/jpeg' }] });
        navigator.mediaSession.setActionHandler('play', start); navigator.mediaSession.setActionHandler('pause', stop); navigator.mediaSession.setActionHandler('stop', stop);
      } catch (e) {}
      /* a video on the page starts with sound: the radio gives way */
      ['play', 'volumechange'].forEach(function (ev) { document.addEventListener(ev, function (e) { var v = e.target; if (v !== a && v.volume && !v.muted && !v.paused && (state === 'on' || state === 'wait')) stop(); }, true); });
    }
    if (ctx) ctx.resume(); again();
    if (window.gtag) gtag('event', 'radio_play');
  }
  function again() { n = 0; set('wait'); tune(); }
  function tune() { clearTimeout(timer); timer = setTimeout(next, 9000); a.src = STREAMS[n]; var p = a.play(); if (p) p.catch(function (e) { if (e.name === 'NotAllowedError') stop(); }); }
  function next() { if (state === 'off' || state === 'fail') return; if (++n < STREAMS.length) { set('wait'); return tune(); } stop(); set('fail'); setTimeout(function () { if (state === 'fail') set('off'); }, 3500); }
  function stop() {
    clearTimeout(timer); set('off'); fade(0, .07);
    setTimeout(function () { if (state === 'on' || state === 'wait') return; a.pause(); a.removeAttribute('src'); a.load(); if (ctx) ctx.suspend(); }, gain ? 300 : 0);
  }
  btn.addEventListener('click', function () { (state === 'on' || state === 'wait' ? stop : start)(); });

  /* ---- the beat. Every drum = sudden growth of sound in several bands. A comb over the last 7 seconds finds tempo and phase, so the heart
     keeps time like a dancer. Speech or a quiet part: a calm human pulse */
  function Beat() {
    var HZ = 100, N = 700, on = new Float32Array(N), sm = new Float32Array(N), B = [1, 3, 8, 24, 72, 200], step = [1, 1, 2, 4, 8], prev = [0, 0, 0, 0, 0], mean = [1, 1, 1, 1, 1];
    var PN = 55, row = new Float32Array(PN), acc = new Float32Array(PN);      /* 55 tempos from 88 to 146 beats a minute */
    var idx = -1, seen = 0, per = 48, zero = 0, lastP = 0, lastX = 0, sure = 0, votes = 0, look = 0, t0 = -1, calm = 0, phase = 0, was = false;
    function mod(a, p) { return ((a % p) + p) % p; }
    function gap(x, z, p) { return mod(x - z + p / 2, p) - p / 2; }
    function comb(p, x) { var s = 0, n = 0; for (; x >= 0; x -= p) { s += sm[(x + .5) | 0]; n++; } return n ? s / n : 0; }
    function tempo() {                                                                                                 /* sm[N-1] is now, sm[0] is 7 s ago; the newer, the heavier */
      var i, p, x, s, m = 0, best = 0, bp = 48, bx = 0, a, b, c, k = 0, e = 0, e2 = 0, z, cz;
      for (i = 0; i < N; i++) { a = on[(idx + i) % N]; b = on[(idx + 1 + i) % N]; c = on[(idx + 2 + i) % N]; sm[i] = (i && i < N - 1 ? .25 * a + .5 * b + .25 * c : b) * (.55 + .45 * i / N); m += sm[i]; }
      if (seen < 220 || !m) return;
      for (i = 0; i < PN; i++) { p = 41 + i / 2; for (b = 0, x = 0; x < p; x += 2) { s = comb(p, N - 1 - x); k++; e += s; e2 += s * s; if (s > b) b = s; } row[i] = b; }
      e /= k; e2 = Math.sqrt(Math.max(1e-9, e2 / k - e * e));                                                             /* z: how far the best comb stands out of all others */
      for (i = 0; i < PN; i++) { acc[i] += ((row[i] - e) / e2 - acc[i]) * (seen < 700 ? .5 : .3); s = acc[i] - Math.abs(41 + i / 2 - 48.5) * .09; if (s > best) { best = s; bp = 41 + i / 2; } }
      best = 0; a = bp; for (p = a - .5; p <= a + .51; p += .1) for (x = 0; x < p; x++) if ((s = comb(p, N - 1 - x)) > best) { best = s; bp = p; bx = N - 1 - x; }
      z = (best - e) / e2; cz = sure ? (comb(per, N - 1 - mod(idx - zero, per)) - e) / e2 : 0; bx += idx - N + 1; b = gap(bx, zero, per);
      votes = z > 3.4 && Math.abs(bp - lastP) < 1.2 && Math.abs(gap(bx, lastX, bp)) < 6 ? votes + 1 : 0; lastP = bp; lastX = bx;    /* the same answer again and again = music, not speech */
      if (sure && Math.abs(b) < 6 && Math.abs(bp - per) < 1.2) { zero = bx - b * .6; per += (bp - per) * .4; sure = z > 3.4 ? 6 : sure - 1; }     /* follows small changes smoothly */
      else if (sure ? votes > 1 && z > cz + 1 : votes > (z > 6 ? 0 : 1)) { per = bp; zero = bx; sure = 6; }                      /* the first or another track */
      else if (sure && cz < 1.5) sure--;
    }
    function bump(a, up, down) { return a < 0 ? 0 : a < up ? a / up : Math.exp((up - a) / down); }
    /* t: seconds, db: spectrum, late: delay of the loudspeaker. Returns v = push of the heart 0..1, hit = a new beat has begun */
    return function (t, db, late) {
      if (t0 < 0) t0 = t; t -= t0; var i, j, a, s, c = 0, now = Math.floor(t * HZ), ph;
      if (now - idx > N) { on.fill(0); seen = 0; idx = now - 1; }
      while (idx < now) { idx++; seen++; on[idx % N] = 0; }
      for (i = 0; i < 5; i++) {
        for (a = s = 0, j = B[i]; j < B[i + 1]; j += step[i]) { a += Math.pow(10, db[j] / 20); s++; }
        a = Math.log(1 + 1000 * a / s); s = Math.max(0, a - prev[i]); prev[i] = a; mean[i] += (s - mean[i]) * .004; c += [2.5, 1.5, 1, .8, .5][i] * Math.min(12, s / (mean[i] + .02));
      }
      if (c > on[now % N]) on[now % N] = c;
      if (now > look) { look = now + 60; tempo(); }
      if (sure) {
        ph = mod((t - late) * HZ + 5 - zero, per); a = ph < phase - 9 || !was; phase = ph; was = true;                                /* starts 50 ms early and peaks on the beat */
        return { v: bump(ph / HZ, .05, .15), hit: a, beat: true };
      }
      if (was) { calm = t; was = false; phase = 9; }
      ph = (t - calm) % .94; a = ph < phase; phase = ph;
      return { v: Math.max(.75 * bump(ph, .06, .13), .45 * bump(ph - .22, .06, .16)), hit: a, beat: false };
    };
  }

  /* ---- motion: draws only while something moves, a resting heart costs nothing */
  var REST = -.32, draw = null, raf = 0, last = 0, yaw = REST, pitch = .1, beat = 0, tilt = [0, 0], since = 0, turn = 0;
  function run() { if (!raf) raf = requestAnimationFrame(frame); }
  function wave() {      /* a heart-shaped wave on every second beat */
    if (calm || ++turn % 2) return; var r = rings[(turn / 2) % rings.length];
    if (r && r.animate) r.animate([{ transform: 'scale(.8)', opacity: .8 }, { transform: 'scale(1.6)', opacity: 0 }], { duration: 950, easing: 'cubic-bezier(.2,.6,.4,1)' });
  }
  function frame(ms) {
    raf = 0; var t = ms / 1000, dt = last ? Math.min(.05, t - last) : .016, live = state === 'on', P = 2 * Math.PI, goal, r; last = t;
    if (live) {
      if (!since) since = t;
      if (ear) { ear.getFloatFrequencyData(bins); r = beatOf(t, bins, Math.min(.4, ctx.outputLatency || 0)); }
      else { r = (t - since) % .484; r = { v: r < .05 ? r / .05 : Math.exp((.05 - r) / .15), hit: Math.floor((t - since) / .484) > Math.floor((t - since - dt) / .484) }; }
      if (r.hit) wave(); beat = r.v * (calm ? .35 : 1);
    } else { since = 0; beat *= Math.exp(-dt / .12); }
    if (state === 'wait' && !calm) yaw += dt * 5;                                    /* turns while the station answers */
    else {
      goal = Math.round((yaw - REST) / P + (live ? .35 : 0)) * P + (live && !calm ? .5 * Math.sin((t - since) * .85) - .08 : REST) + tilt[0];
      yaw += (goal - yaw) * (1 - Math.exp(-dt * 3.2));
    }
    pitch += (.1 + tilt[1] - pitch) * (1 - Math.exp(-dt * 5));
    if (draw) draw(yaw, pitch, beat); else img.style.transform = 'scale(' + (1 + .17 * beat).toFixed(3) + ')';
    glow.style.opacity = (.35 + .65 * beat).toFixed(3); glow.style.transform = 'scale(' + (1 + .3 * beat).toFixed(3) + ')';
    if (live || (state === 'wait' && !calm) || beat > .004 || Math.abs((goal || 0) - yaw) > .002 || Math.abs(.1 + tilt[1] - pitch) > .002) run(); else last = 0;
  }
  if (!calm) {
    btn.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse') return; var r = btn.getBoundingClientRect(); tilt = [((e.clientX - r.left) / r.width - .5) * 1.1, ((e.clientY - r.top) / r.height - .5) * .6]; run(); });
    btn.addEventListener('pointerleave', function () { tilt = [0, 0]; run(); });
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
    var VS = 'attribute vec3 p,n;attribute float a;uniform mat3 R;uniform float b;varying vec3 vN,vP;varying float vA;void main(){float u=smoothstep(-1.1,1.,p.y);vec3 q=p*(1.+b*(.085+.105*u));q.z*=1.+b*.16;vec3 w=R*q;vN=R*n;vP=w;vA=a;float d=6.;gl_Position=vec4(w.x*3.7,w.y*3.7*ASP,(d-w.z)*.2-1.,d-w.z);}';
    var FS = 'precision highp float;varying vec3 vN,vP;varying float vA;uniform float b;' +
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
        'c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);gl_FragColor=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}';
    function sh(ty, src) { var s = gl.createShader(ty); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(s)); return s; }
    var asp = cv.width / cv.height, pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS.replace('ASP', asp.toFixed(4)))); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw Error('link'); gl.useProgram(pr);
    function buf(name, arr, n) { gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(arr), gl.STATIC_DRAW); var l = gl.getAttribLocation(pr, name); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, n, gl.FLOAT, false, 0, 0); }
    buf('p', P, 3); buf('n', N, 3); buf('a', A, 1);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), gl.STATIC_DRAW);
    gl.enable(gl.DEPTH_TEST); gl.clearColor(0, 0, 0, 0); gl.viewport(0, 0, cv.width, cv.height);
    var uR = gl.getUniformLocation(pr, 'R'), uB = gl.getUniformLocation(pr, 'b');
    return function (yaw, pitch, beat) {
      var cy = Math.cos(yaw), sy = Math.sin(yaw), cx = Math.cos(pitch), sx = Math.sin(pitch);
      gl.uniformMatrix3fv(uR, false, [cy, sx * sy, -cx * sy, 0, cx, sx, sy, -sx * cy, cx * cy]); gl.uniform1f(uB, beat);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.drawElements(gl.TRIANGLES, I.length, gl.UNSIGNED_SHORT, 0);
    };
  }

  function build() {
    var k = Math.min(3, window.devicePixelRatio || 1), w = slot.offsetWidth * 1.43; if (!w) return;
    cv.width = Math.min(900, Math.round(w * k)); cv.height = Math.round(cv.width * .92);
    try { draw = Heart3D(cv); } catch (e) { draw = null; }
    if (!draw) return;                                                              /* no WebGL: the still picture stays and beats */
    img.style.transform = ''; draw(yaw, pitch, 0); root.classList.add('gl'); if (!calm && state === 'off') yaw = REST - 2 * Math.PI; run();      /* one turn to say hello */
  }
  cv.addEventListener('webglcontextlost', function (e) { e.preventDefault(); draw = null; root.classList.remove('gl'); });
  cv.addEventListener('webglcontextrestored', build);
  function later() { (window.requestIdleCallback || setTimeout)(build, { timeout: 1500 }); }
  if (document.readyState === 'complete') later(); else addEventListener('load', later);
})();
