/* Brandimo — shared behaviour for internal pages (vanilla JS, no dependencies)
   Filters · forms · unified search · mobile sub-menus · video · lightbox */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var isFa = function () { return document.documentElement.lang !== 'en'; };
  var faDigits = function (s) { return String(s).replace(/\d/g, function (d) { return '۰۱۲۳۴۵۶۷۸۹'[d]; }); };
  var norm = function (s) {
    return String(s || '').toLowerCase()
      .replace(/[ي]/g, 'ی').replace(/[ك]/g, 'ک').replace(/[ً-ٟ‌]/g, '')
      .replace(/[۰-۹]/g, function (d) { return '۰۱۲۳۴۵۶۷۸۹'.indexOf(d); }).trim();
  };
  var params = new URLSearchParams(location.search);

  /* ---------------- Mobile sub-menus ---------------- */
  $$('.sub-toggle').forEach(function (b) {
    b.addEventListener('click', function () {
      var sub = document.getElementById(b.getAttribute('aria-controls'));
      var open = b.getAttribute('aria-expanded') !== 'true';
      b.setAttribute('aria-expanded', String(open));
      if (sub) sub.classList.toggle('is-open', open);
    });
  });

  /* ---------------- Listing filters ---------------- */
  $$('[data-filter-scope]').forEach(function (scope) {
    var q = $('[data-f-q]', scope), items = $$('[data-item]', scope);
    var count = $('[data-f-count]', scope), empty = $('[data-f-empty]', scope);
    var state = {};
    $$('[data-f-group]', scope).forEach(function (g) {
      var key = g.dataset.fGroup, btns = $$('button', g);
      var init = params.get(key);
      state[key] = '';
      btns.forEach(function (b) {
        if (init !== null && b.dataset.value === init) state[key] = init;
        b.addEventListener('click', function () { state[key] = b.dataset.value; sync(); apply(); });
      });
      function sync() { btns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.value === state[key])); }); }
      g._sync = sync; sync();
    });
    $$('[data-f-select]', scope).forEach(function (s) {
      var key = s.dataset.fSelect, init = params.get(key);
      if (init !== null && $('option[value="' + init + '"]', s)) s.value = init;
      state[key] = s.value;
      s.addEventListener('change', function () { state[key] = s.value; apply(); });
    });
    if (q) { if (params.get('q')) q.value = params.get('q'); q.addEventListener('input', apply); }
    function apply() {
      var term = norm(q ? q.value : ''), n = 0;
      items.forEach(function (it) {
        var ok = Object.keys(state).every(function (k) {
          if (!state[k]) return true;
          return (' ' + (it.dataset[k] || '') + ' ').indexOf(' ' + state[k] + ' ') > -1;
        });
        if (ok && term) ok = norm(it.textContent).indexOf(term) > -1;
        it.hidden = !ok; if (ok) n++;
      });
      if (count) count.textContent = isFa() ? faDigits(n) + ' مورد' : n + (n === 1 ? ' item' : ' items');
      if (empty) empty.hidden = n > 0;
    }
    apply();
  });

  /* ---------------- Forms: validation + honest states ---------------- */
  var T = {
    fa: { req: 'این فیلد الزامی است.', email: 'ایمیل معتبر وارد کنید.', tel: 'شمارهٔ تماس معتبر وارد کنید.', url: 'آدرس معتبر (با https://) وارد کنید.',
      fix: 'لطفاً خطاهای مشخص‌شده را برطرف کنید.', ok: 'پیام شما با موفقیت ارسال شد. به‌زودی با شما تماس می‌گیریم.',
      fail: 'ارسال انجام نشد. اتصال اینترنت را بررسی و دوباره تلاش کنید.',
      offline: 'اطلاعات فرم معتبر است، اما این فرم هنوز به سرور متصل نشده و پیامی ارسال نشد. تا آن زمان از راه‌های ارتباطی صفحهٔ «تماس با ما» استفاده کنید.' },
    en: { req: 'This field is required.', email: 'Enter a valid email.', tel: 'Enter a valid phone number.', url: 'Enter a valid URL (https://…).',
      fix: 'Please fix the highlighted fields.', ok: 'Your message was sent. We will get back to you soon.',
      fail: 'Sending failed. Check your connection and try again.',
      offline: 'The form is valid, but it is not connected to a server yet, so nothing was sent. Please use the contact details on the Contact page.' }
  };
  var ICON = { ok: 'i-check', err: 'i-alert', info: 'i-info' };
  $$('form[data-form]').forEach(function (form) {
    var msg = $('.form-msg', form), btn = $('button[type="submit"]', form);
    function t(k) { return T[isFa() ? 'fa' : 'en'][k]; }
    function show(kind, text) {
      msg.className = 'form-msg is-' + kind;
      msg.innerHTML = '<svg class="icon" aria-hidden="true"><use href="#' + ICON[kind] + '"/></svg><span></span>';
      msg.lastChild.textContent = text;
    }
    function check(el) {
      var v = (el.value || '').trim(), e = '';
      if (el.required && !v) e = t('req');
      else if (v && el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) e = t('email');
      else if (v && el.type === 'tel' && !/^[+\d۰-۹][\d۰-۹\s\-()]{6,}$/.test(v)) e = t('tel');
      else if (v && el.type === 'url' && !/^https?:\/\/[^\s.]+\.[^\s]{2,}$/.test(v)) e = t('url');
      var box = document.getElementById(el.id + '-err');
      if (box) box.textContent = e;
      el.setAttribute('aria-invalid', String(!!e));
      return !e;
    }
    $$('input, select, textarea', form).forEach(function (el) {
      el.addEventListener('blur', function () { if (el.value) check(el); });
      el.addEventListener('input', function () { if (el.getAttribute('aria-invalid') === 'true') check(el); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var fields = $$('input, select, textarea', form).filter(function (el) { return el.type !== 'hidden'; });
      var bad = fields.filter(function (el) { return !check(el); });
      if (bad.length) { show('err', t('fix')); bad[0].focus(); return; }
      var endpoint = form.dataset.endpoint;
      if (!endpoint) { show('info', t('offline')); return; }
      btn.classList.add('is-loading'); btn.disabled = true;
      fetch(endpoint, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); show('ok', t('ok')); form.reset(); })
        .catch(function () { show('err', t('fail')); })
        .then(function () { btn.classList.remove('is-loading'); btn.disabled = false; });
    });
    var pre = params.get('topic') || form.dataset.preset;
    var sel = $('select[name="category"]', form);
    if (pre && sel && $('option[value="' + pre + '"]', sel)) sel.value = pre;
  });

  /* ---------------- Video: load player only on demand ---------------- */
  $$('.video-card [data-src]').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = document.createElement('video');
      v.controls = true; v.playsInline = true; v.preload = 'metadata'; v.src = b.dataset.src;
      if (b.dataset.poster) v.poster = b.dataset.poster;
      b.replaceWith(v); v.play().catch(function () {});
    });
  });

  /* ---------------- Lightbox for real images ---------------- */
  var lb;
  $$('a[data-lightbox]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (!window.HTMLDialogElement) return;
      e.preventDefault();
      if (!lb) {
        lb = document.createElement('dialog'); lb.className = 'lightbox';
        lb.innerHTML = '<img alt=""><button class="icon-btn" type="button" aria-label="بستن"><svg class="icon"><use href="#i-close"/></svg></button>';
        document.body.appendChild(lb);
        lb.querySelector('button').addEventListener('click', function () { lb.close(); });
        lb.addEventListener('click', function (ev) { if (ev.target === lb) lb.close(); });
      }
      var img = lb.querySelector('img'); img.src = a.href; img.alt = a.dataset.alt || '';
      lb.showModal();
    });
  });

  /* ---------------- Unified search page ---------------- */
  var out = $('#searchResults');
  if (out && window.BM_INDEX) {
    var input = $('#q'), status = $('#searchStatus');
    var GROUPS = window.BM_GROUPS || {};
    var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
    var hl = function (text, term) {
      if (!term) return esc(text);
      var n = norm(text), i = n.indexOf(term);
      if (i < 0) return esc(text);
      return esc(text.slice(0, i)) + '<mark>' + esc(text.slice(i, i + term.length)) + '</mark>' + esc(text.slice(i + term.length));
    };
    function run() {
      var raw = input.value.trim(), term = norm(raw);
      var url = new URL(location.href);
      if (raw) url.searchParams.set('q', raw); else url.searchParams.delete('q');
      history.replaceState(null, '', url);
      if (!term) { out.innerHTML = ''; status.textContent = isFa() ? 'عبارتی برای جست‌وجو وارد کنید.' : 'Type something to search.'; return; }
      var words = term.split(/\s+/);
      var hits = window.BM_INDEX.filter(function (r) {
        var hay = norm(r.t + ' ' + r.d + ' ' + (r.k || ''));
        return words.every(function (w) { return hay.indexOf(w) > -1; });
      });
      var by = {};
      hits.forEach(function (r) { (by[r.g] = by[r.g] || []).push(r); });
      var order = Object.keys(GROUPS).filter(function (g) { return by[g]; });
      out.innerHTML = order.map(function (g) {
        var G = GROUPS[g];
        return '<section class="result-group"><h2><svg class="icon" aria-hidden="true"><use href="#' + G.i + '"/></svg>' + esc(G.t) +
          ' <small>(' + faDigits(by[g].length) + ')</small></h2>' +
          by[g].map(function (r) { return '<a class="result" href="' + r.u + '"><b>' + hl(r.t, words[0]) + '</b><span>' + hl(r.d, words[0]) + '</span></a>'; }).join('') +
          '</section>';
      }).join('');
      status.textContent = hits.length
        ? (isFa() ? faDigits(hits.length) + ' نتیجه برای «' + raw + '»' : hits.length + ' results for “' + raw + '”')
        : (isFa() ? 'نتیجه‌ای برای «' + raw + '» پیدا نشد. عبارت دیگری را امتحان کنید.' : 'No results for “' + raw + '”.');
      if (!hits.length) out.innerHTML = '<div class="empty"><svg class="icon" aria-hidden="true"><use href="#i-search"/></svg><b>' + (isFa() ? 'نتیجه‌ای یافت نشد' : 'Nothing found') + '</b></div>';
    }
    input.value = params.get('q') || '';
    var tmr; input.addEventListener('input', function () { clearTimeout(tmr); tmr = setTimeout(run, 120); });
    $('#searchPageForm').addEventListener('submit', function (e) { e.preventDefault(); run(); });
    $$('[data-q]').forEach(function (c) { c.addEventListener('click', function () { input.value = c.dataset.q; run(); input.focus(); }); });
    run();
  }
})();
