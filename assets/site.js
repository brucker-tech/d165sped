/* D165 Special Education site behavior. Settings live in config.js. */
(function () {
  var C = window.D165SPED || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  // Only http(s), mailto: and tel: links are ever written into the page.
  var safeUrl = function (u) { return /^(https?:|mailto:|tel:)/i.test(String(u || '')) ? String(u) : ''; };

  // ---- Embedded in Edlio (iframe): mark page + report height to parent ----
  var embedded = window.self !== window.top;
  if (embedded) {
    document.documentElement.classList.add('embedded');
    var lastH = 0;
    var sendH = function () {
      var h = document.documentElement.scrollHeight;
      if (Math.abs(h - lastH) > 2) {
        lastH = h;
        window.parent.postMessage({ d165sped: 'height', height: h, page: location.pathname }, '*');
      }
    };
    if (window.ResizeObserver) new ResizeObserver(sendH).observe(document.body);
    window.addEventListener('load', function () {
      sendH();
      window.parent.postMessage({ d165sped: 'nav', page: location.pathname }, '*');
    });
    setInterval(sendH, 1000);
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (a && a.target === '_top') return;
      if (a && /^https?:/.test(a.getAttribute('href')) && a.host !== location.host) a.target = '_blank';
    });
  }

  // ---- Small helpers --------------------------------------------------
  // Fill every [data-x] with text; hide the element (or its [data-hide-with] ancestor) when blank.
  var fill = function (sel, value) {
    $$('[' + sel + ']').forEach(function (el) {
      var v = String(value == null ? '' : value);
      if (!v) { var h = el.closest('[data-hide-with="' + sel + '"]') || el; h.hidden = true; return; }
      el.textContent = v;
    });
  };
  var link = function (sel, href, text) {
    $$('[' + sel + ']').forEach(function (el) {
      var u = safeUrl(href);
      if (!u || !text) { var h = el.closest('[data-hide-with="' + sel + '"]') || el; h.hidden = true; return; }
      el.setAttribute('href', u);
      if (!el.hasAttribute('data-keep-text')) el.textContent = text;
    });
  };

  var d = C.director || {}, i = C.interpreter || {}, p = C.preschool || {}, dist = C.district || {};

  // ---- Director -------------------------------------------------------
  fill('data-dir-name', d.name);
  fill('data-dir-title', d.title);
  link('data-dir-phone', d.phoneHref || (d.phone ? 'tel:' + String(d.phone).replace(/[^0-9+]/g, '') : ''), d.phone);
  link('data-dir-email', d.email ? 'mailto:' + d.email : '', 'Email the director');
  $$('[data-dir-photo]').forEach(function (el) {
    var src = String(d.photo || '');
    // Local asset paths only — never a remote image.
    if (!src || /^[a-z]+:/i.test(src)) return;
    el.innerHTML = '<img src="' + esc(src) + '" alt="' + esc(d.name || '') + '">';
  });

  // ---- Interpreter ----------------------------------------------------
  fill('data-int-name', i.name);
  fill('data-int-title', i.title);
  link('data-int-phone', i.phoneHref || '', i.phone);
  fill('data-int-es', i.es);
  // "contact your child's case manager, or call <name>" sentences
  $$('[data-int-sentence]').forEach(function (el) {
    el.hidden = !i.name;
  });

  // ---- Preschool (Child Find) -----------------------------------------
  fill('data-pre-name', p.name);
  fill('data-pre-title', p.title);
  fill('data-pre-building', p.building);
  link('data-pre-phone', p.phoneHref || '', p.phone);
  link('data-pre-email', p.email ? 'mailto:' + p.email : '', p.email);
  fill('data-screening', (C.screening || {}).text);

  // ---- Timelines ------------------------------------------------------
  var t = C.timelines || {};
  fill('data-contact-days', t.contactDays);
  fill('data-eval-days', t.evaluationDays);
  fill('data-reeval-years', t.reevaluationYears);

  // ---- District footer ------------------------------------------------
  fill('data-dist-name', dist.name);
  fill('data-dist-address', dist.address);
  link('data-dist-map', dist.mapUrl || '', dist.address);
  link('data-dist-phone', dist.phoneHref || '', dist.phone);
  fill('data-dist-fax', dist.fax);
  link('data-dist-staff', dist.staffDirectory || '', 'District staff directory');

  // ---- Alert band -----------------------------------------------------
  var alertEl = $('[data-alert]');
  if (alertEl) {
    var a = C.alert || {};
    if (a.text) {
      var html = '<p>' + esc(a.text);
      var au = safeUrl(a.link);
      if (au && a.linkText) html += ' <a href="' + esc(au) + '">' + esc(a.linkText) + '</a>';
      html += '</p><button type="button" aria-label="Dismiss notice">\u00d7</button>';
      $('.wrap', alertEl).innerHTML = html;
      alertEl.hidden = false;
      $('button', alertEl).addEventListener('click', function () { alertEl.hidden = true; });
    }
  }

  // ---- Documents ------------------------------------------------------
  var docIcon = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg>';
  var docsEl = $('[data-documents]');
  if (docsEl) {
    var docs = (C.documents || []).filter(function (x) { return x && x.title; });
    if (!docs.length) { var dsec = docsEl.closest('section') || docsEl; dsec.hidden = true; }
    docsEl.innerHTML = docs.map(function (doc) {
      var links = (doc.links || []).map(function (l) {
        var u = safeUrl(l.url);
        if (!u) return '';
        return '<a class="btn btn-outline" href="' + esc(u) + '"' +
          (l.lang ? ' lang="' + esc(l.lang) + '"' : '') + '>' + esc(l.label || 'Open') + '</a>';
      }).join('');
      return '<li><div class="t">' + docIcon + '<div><strong>' + esc(doc.title) + '</strong>' +
        (doc.note ? '<span>' + esc(doc.note) + '</span>' : '') + '</div></div>' +
        (links ? '<div class="l">' + links + '</div>' : '') + '</li>';
    }).join('');
  }

  // ---- Community resources --------------------------------------------
  var resEl = $('[data-resources]');
  if (resEl) {
    var res = (C.resources || []).filter(function (x) { return x && x.title && safeUrl(x.url); });
    if (!res.length) { var rsec = resEl.closest('section') || resEl; rsec.hidden = true; }
    resEl.innerHTML = res.map(function (r) {
      return '<a class="card" href="' + esc(safeUrl(r.url)) + '"><h3>' + esc(r.title) + '</h3>' +
        (r.note ? '<p>' + esc(r.note) + '</p>' : '') + '</a>';
    }).join('');
  }
})();
