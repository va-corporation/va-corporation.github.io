/* Newsletter sign-up: sends the address to Brevo and stays on the page. The person then confirms it in an e-mail (double opt-in).
   Texts come from the form's data-ok / data-bad / data-err. Without JavaScript the form opens Brevo's own page in a new tab. */
(function () {
  document.addEventListener('submit', function (e) {
    var f = e.target; if (!f.matches || !f.matches('form[data-nl]')) return;
    e.preventDefault();
    var s = f.querySelector('[data-nl-s]'), b = f.querySelector('button'), m = f.elements.EMAIL;
    function say(k) { s.textContent = f.getAttribute('data-' + k); s.setAttribute('data-k', k); }
    if (b.disabled) return; b.disabled = true; s.textContent = '';
    fetch(f.getAttribute('action') + '?isAjax=1', { method: 'POST', body: new FormData(f) })
      .then(function (r) { return r.json(); })
      .then(function (r) {
        if (r.success) { say('ok'); f.setAttribute('data-done', ''); m.value = ''; if (window.gtag) window.gtag('event', 'sign_up', { method: 'newsletter' }); }
        else { say(r.errors && r.errors.EMAIL ? 'bad' : 'err'); m.focus(); }
      })
      .catch(function () { say('err'); })
      .then(function () { b.disabled = false; });
  });
})();
