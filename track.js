/* VA Corporation — retargeting (Meta Pixel + Google tag) with GDPR consent.
   Nothing loads and no banner shows until an ID below is filled in.
   After the visitor clicks "Accept", the Meta Pixel and/or Google tag load; "Decline" keeps the site tracker-free.
   The choice is remembered in localStorage ("va-consent"). */
(function () {
  var CFG = {
    metaPixel: '1173640052020235',      // Meta (Facebook/Instagram) Pixel ID, e.g. '123456789012345'
    googleTag: 'G-840KNQ92BN'     // Google Ads / GA4 tag ID, e.g. 'AW-123456789' or 'G-XXXXXXX'
  };
  if (!CFG.metaPixel && !CFG.googleTag) return;

  var KEY = 'va-consent';
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  function load() {
    if (CFG.metaPixel) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments) };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0;
        t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s) }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      fbq('init', CFG.metaPixel); fbq('track', 'PageView');
      document.addEventListener('click', function (ev) {
        var a = ev.target.closest && ev.target.closest('a[href*="wa.me"],a[href*="t.me"]');
        if (a) fbq('track', 'Contact');
      });
    }
    if (CFG.googleTag) {
      var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + CFG.googleTag;
      document.head.appendChild(s);
      window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', CFG.googleTag);
      document.addEventListener('click', function (ev) {
        var a = ev.target.closest && ev.target.closest('a[href*="wa.me"],a[href*="t.me"]');
        if (a) gtag('event', 'generate_lead', { method: a.href.indexOf('wa.me') > -1 ? 'whatsapp' : 'telegram', link_url: a.href });
      });
    }
  }

  var c = get();
  if (c === 'yes') { load(); return; }
  if (c === 'no') return;

  var L = (document.documentElement.lang || 'en').slice(0, 2);
  var TX = {
    en: ['Cookies for statistics and ads (Google, Meta)?', 'Accept', 'Decline', 'Privacy'],
    de: ['Cookies für Statistik und Werbung (Google, Meta)?', 'Akzeptieren', 'Ablehnen', 'Datenschutz'],
    ru: ['Cookie для статистики и рекламы (Google, Meta)?', 'Принять', 'Отклонить', 'Подробнее']
  }[L];
  if (!TX) TX = ['Cookies for statistics and ads (Google, Meta)?', 'Accept', 'Decline', 'Privacy'];
  var priv = L === 'de' ? '/de/privacy/' : L === 'ru' ? '/ru/privacy/' : '/privacy/';

  var b = document.createElement('div');
  b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Cookies');
  b.style.cssText = 'position:fixed;left:8px;right:8px;bottom:8px;z-index:9999;max-width:620px;margin:auto;background:#0B1033;color:#F2F5FA;border:1px solid rgba(125,211,252,.4);border-radius:14px;padding:8px 12px;font:13px/1.3 Inter,system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.4);display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px';
  var bs = 'flex:1 1 90px;min-height:38px;border-radius:9px;padding:0 12px;font:700 13px Inter,system-ui,sans-serif;cursor:pointer;background:#1B2356;color:#F2F5FA;border:1px solid rgba(242,245,250,.45)';
  b.innerHTML = '<span style="flex:1 1 250px"><span></span> <a style="color:#7DD3FC;white-space:nowrap"></a></span><span style="display:flex;gap:8px;flex:1 1 210px"><button data-a="no" style="' + bs + '"></button><button data-a="yes" style="' + bs + '"></button></span>';
  b.querySelector('span span').textContent = TX[0];
  b.querySelector('[data-a="yes"]').textContent = TX[1];
  b.querySelector('[data-a="no"]').textContent = TX[2];
  var a = b.querySelector('a'); a.textContent = TX[3]; a.href = priv;
  b.addEventListener('click', function (ev) {
    var v = ev.target.getAttribute && ev.target.getAttribute('data-a');
    if (!v) return; set(v); b.remove(); lift(); if (v === 'yes') load();
  });
  // while the bar is open, the music and chat buttons stand above it (it covers them on phones)
  function lift() { document.documentElement.style.setProperty('--ckb', b.isConnected && innerWidth < 900 ? (b.offsetHeight + 8) + 'px' : '0px'); }
  addEventListener('resize', lift);
  (document.body ? Promise.resolve() : new Promise(function (r) { addEventListener('DOMContentLoaded', r); })).then(function () { document.body.appendChild(b); lift(); });
})();
