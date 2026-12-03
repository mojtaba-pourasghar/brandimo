/* Brandimo — shared site behaviour: i18n, theme, header, nav, search overlay (+ homepage widgets). Vanilla JS. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.documentElement;
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  /* ---------------- i18n (FA default, EN dictionary) ---------------- */
  var EN = {
    skip: 'Skip to main content',
    'nav.home': 'Home', 'nav.academy': 'Academy', 'nav.events': 'Events', 'nav.services': 'Services',
    'nav.products': 'Products', 'nav.media': 'Media & Podcast', 'nav.about': 'About us', 'nav.login': 'Log in', 'nav.cta': 'Start learning',
    'aria.search': 'Search', 'aria.lang': 'Change language', 'aria.theme': 'Toggle light / dark mode',
    'aria.menu': 'Menu', 'aria.close': 'Close', 'aria.prev': 'Previous', 'aria.next': 'Next',
    'search.ph': 'Search courses, events, services…',
    'hero.eyebrow': 'A better future through education & innovation',
    'hero.t1': 'Turn learning into', 'hero.t2': 'a lasting experience', 'hero.t3': '',
    'hero.lead': 'Your professional growth path — through training, events and real-world experience.',
    'hero.cta1': 'Explore learning paths', 'hero.cta2': 'Get to know Brandimo',
    'chip.1': 'Project-based learning', 'chip.1s': 'Real skills, not just theory',
    'chip.2': 'Events & experiences', 'chip.2s': 'Gatherings and interaction',
    'chip.3': 'Digital products', 'chip.3s': 'Solutions for real needs',
    'stats.label': 'Brandimo in numbers', 'stats.1': 'Learners', 'stats.2': 'Events & experiences', 'stats.3': 'Learning paths',
    'areas.title': 'From learning to execution', 'areas.sub': "Brandimo's four core areas in one connected journey",
    'areas.1.t': 'Academy & Bootcamps', 'areas.1.p': 'Skill-based courses to enter the job market.',
    'areas.2.t': 'Events & Experiences', 'areas.2.p': 'Sessions, conferences and specialized events.',
    'areas.3.t': 'Digital Products', 'areas.3.p': 'Practical solutions and platforms for learning and employment.',
    'areas.4.t': 'Media & Creativity', 'areas.4.p': 'Content, motion and design for education and brands.',
    more: 'View page',
    'courses.title': 'Recommended paths', 'courses.sub': "Brandimo's latest courses and learning paths",
    'courses.all': 'View all courses', 'courses.region': 'Courses',
    'c1.cat': 'Soft skills', 'c2.cat': 'Artificial intelligence', 'c3.cat': 'Product management',
    'c1.t': 'Professional skills for the job market', 'c2.t': 'Applied AI in business', 'c3.t': 'Complete product management course',
    'c1.w': '4 weeks', 'c2.w': '6 weeks', 'c3.w': '8 weeks', 'c.online': 'Online',
    'c1.m': 'Hands-on', 'c2.m': 'Applied', 'c3.m': 'Project-based',
    'news.title': 'Latest news from Brandimo', 'news.sub': 'Announcements, reports and expert articles', 'news.all': 'All news',
    'n.cat1': 'Brandimo news', 'n.cat2': 'Education news', 'n.cat3': 'Event news',
    'n1.t': 'Sample news title 1', 'n2.t': 'Sample news title 2', 'n3.t': 'Sample news title 3',
    'n.p': 'A short news summary appears here and can be edited from the admin panel.',
    'partners.title': 'Brandimo partners & allies', 'partners.sub': 'Companies, universities and research centers beside us',
    'p.1': 'Partner company', 'p.2': 'Partner university', 'p.3': 'Research center', 'p.4': 'Business partner',
    'f.about': 'Brandimo is active in education, events, digital products, specialized services and media.',
    'f.quick': 'Quick links', 'f.services': 'Services', 'f.s1': 'Software development', 'f.s2': 'Content production', 'f.s3': 'Graphic design', 'f.s4': 'Digital solutions',
    'f.contact': 'Contact us', 'f.phone': 'Phone', 'f.mail': 'Email', 'f.addr': 'Address',
    'nl.t': 'Brandimo newsletter', 'nl.p': 'Stay up to date with new courses and events.', 'nl.label': 'Email', 'nl.ph': 'Email', 'nl.btn': 'Subscribe',
    'f.terms': 'Terms & conditions', 'f.privacy': 'Privacy policy', 'f.copy': '© Brandimo. All rights reserved.',
    'msg.ok': 'Thank you! You are subscribed.', 'msg.err': 'Please enter a valid email address.',
    title: 'Brandimo | A better future through education & innovation',
    'sub.courses': 'Courses', 'sub.bootcamps': 'Bootcamps', 'sub.academy': 'Academy overview',
    'sub.events': 'All events', 'sub.upcoming': 'Upcoming events', 'sub.past': 'Event archive',
    'sub.services': 'All services', 'sub.program': 'Program production', 'sub.software': 'Software development',
    'sub.content': 'Content & media production', 'sub.design': 'Graphic design', 'sub.video': 'Video, teaser & motion',
    'sub.products': 'Digital products', 'sub.media': 'Media hub', 'sub.podcast': 'Podcast', 'sub.news': 'News & announcements',
    'sub.about': 'About Brandimo', 'sub.projects': 'Projects & experiences', 'sub.collab': 'Work with us', 'sub.contact': 'Contact us',
    'aria.sub': 'Show sub-menu', 'f.more': 'More', 'f.search': 'Search', 'f.collab': 'Work with Brandimo', 'f.projects': 'Projects'
  };
  var FA_MSG = { 'msg.ok': 'ممنون! عضویت شما ثبت شد.', 'msg.err': 'لطفاً یک ایمیل معتبر وارد کنید.' };

  var nodes = $$('[data-i18n]'), aria = $$('[data-i18n-aria]'), phs = $$('[data-i18n-ph]');
  var faText = new Map(), faAria = new Map(), faPh = new Map(), faTitle = document.title;
  nodes.forEach(function (n) { faText.set(n, n.textContent); });
  aria.forEach(function (n) { faAria.set(n, n.getAttribute('aria-label')); });
  phs.forEach(function (n) { faPh.set(n, n.getAttribute('placeholder')); });

  var lang = 'fa';
  function setLang(l) {
    lang = l;
    root.lang = l; root.dir = l === 'fa' ? 'rtl' : 'ltr';
    nodes.forEach(function (n) { n.textContent = l === 'fa' ? faText.get(n) : (EN[n.dataset.i18n] !== undefined ? EN[n.dataset.i18n] : faText.get(n)); });
    aria.forEach(function (n) { n.setAttribute('aria-label', l === 'fa' ? faAria.get(n) : (EN[n.dataset.i18nAria] || faAria.get(n))); });
    phs.forEach(function (n) { n.setAttribute('placeholder', l === 'fa' ? faPh.get(n) : (EN[n.dataset.i18nPh] || faPh.get(n))); });
    document.title = l === 'fa' || !root.hasAttribute('data-home') ? faTitle : EN.title;
    $('#langLabel').textContent = l === 'fa' ? 'EN' : 'FA';
    store.set('bm-lang', l);
    var fwd = l === 'fa' ? '#i-chev-l' : '#i-chev-r', back = l === 'fa' ? '#i-chev-r' : '#i-chev-l';
    var faOnly = function (u) { return u.closest('[data-fa-only]'); };
    $$('.icon-chev use, .icon-fwd use').forEach(function (u) { u.setAttribute('href', faOnly(u) ? '#i-chev-l' : fwd); });
    $$('.icon-back use').forEach(function (u) { u.setAttribute('href', faOnly(u) ? '#i-chev-r' : back); });
    if (typeof refreshGlow === 'function') requestAnimationFrame(refreshGlow);
  }
  $('#langBtn').addEventListener('click', function () { setLang(lang === 'fa' ? 'en' : 'fa'); });
  if (store.get('bm-lang') === 'en') setLang('en');

  /* ---------------- Theme ---------------- */
  $('#themeBtn').addEventListener('click', function () {
    var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next); store.set('bm-theme', next);
  });

  /* ---------------- Sticky header ---------------- */
  var header = $('#header');
  function onScroll() { header.classList.toggle('is-scrolled', window.scrollY > 16); }
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------------- Mobile menu ---------------- */
  var nav = $('#nav'), menuBtn = $('#menuBtn');
  function setMenu(open) {
    nav.classList.toggle('is-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.querySelector('use').setAttribute('href', open ? '#i-close' : '#i-menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  menuBtn.addEventListener('click', function () { setMenu(!nav.classList.contains('is-open')); });
  $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  window.matchMedia('(min-width: 961px)').addEventListener('change', function (e) { if (e.matches) setMenu(false); refreshGlow(); });

  /* ---------------- Nav liquid-glass highlight ---------------- */
  var glow = $('.nav-glow'), navList = $('.nav > ul'), curLink = $('.nav > ul > li > a[aria-current]');
  var desktopMq = window.matchMedia('(min-width: 961px)');
  function moveGlow(a, instant) {
    if (!glow) return;
    if (!a || !desktopMq.matches) { glow.classList.remove('is-on'); return; }
    var nr = nav.getBoundingClientRect(), r = a.getBoundingClientRect();
    if (instant) glow.style.transition = 'none';
    glow.style.setProperty('--gx', (r.left - nr.left) + 'px');
    glow.style.setProperty('--gy', (r.top - nr.top) + 'px');
    glow.style.setProperty('--gw', r.width + 'px');
    glow.style.setProperty('--gh', r.height + 'px');
    glow.classList.add('is-on');
    if (instant) { void glow.offsetWidth; glow.style.transition = ''; }
  }
  function refreshGlow() { if (glow) moveGlow(curLink, true); }
  if (glow && navList) {
    $$('.nav > ul > li > a').forEach(function (a) {
      a.addEventListener('mouseenter', function () { moveGlow(a); });
      a.addEventListener('focus', function () { moveGlow(a); });
    });
    navList.addEventListener('mouseleave', function () { moveGlow(curLink); });
    navList.addEventListener('focusout', function (e) { if (!navList.contains(e.relatedTarget)) moveGlow(curLink); });
    window.addEventListener('resize', refreshGlow);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(refreshGlow);
    window.addEventListener('load', refreshGlow);
    refreshGlow();
  }

  /* ---------------- Search overlay ---------------- */
  var so = $('#searchOverlay'), si = $('#searchInput'), lastFocus;
  function openSearch() {
    lastFocus = document.activeElement; so.classList.add('is-open'); so.setAttribute('aria-hidden', 'false');
    setTimeout(function () { si.focus(); }, 60);
  }
  function closeSearch() {
    so.classList.remove('is-open'); so.setAttribute('aria-hidden', 'true');
    if (lastFocus) lastFocus.focus();
  }
  $('#searchOpen').addEventListener('click', openSearch);
  $('#searchClose').addEventListener('click', closeSearch);
  so.addEventListener('mousedown', function (e) { if (e.target === so) closeSearch(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { if (so.classList.contains('is-open')) closeSearch(); setMenu(false); }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); openSearch(); }
  });

  /* ---------------- Courses slider ---------------- */
  var slider = $('#slider'), prev = $('#sPrev'), next = $('#sNext');
  if (slider && prev && next) {
  function step() { var c = $('.course', slider); return c ? c.getBoundingClientRect().width + 20 : 300; }
  function dirSign() { return root.dir === 'rtl' ? -1 : 1; }
  function updateArrows() {
    var max = slider.scrollWidth - slider.clientWidth - 2, pos = Math.abs(slider.scrollLeft);
    prev.disabled = pos <= 2; next.disabled = pos >= max;
  }
  // prev/next follow document direction; in RTL "next" reveals content to the left
  prev.addEventListener('click', function () { slider.scrollBy({ left: -step() * (root.dir === 'rtl' ? -1 : 1), behavior: 'smooth' }); });
  next.addEventListener('click', function () { slider.scrollBy({ left: step() * (root.dir === 'rtl' ? -1 : 1), behavior: 'smooth' }); });
  slider.addEventListener('scroll', updateArrows, { passive: true });
  slider.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') slider.scrollBy({ left: -step(), behavior: 'smooth' });
    if (e.key === 'ArrowRight') slider.scrollBy({ left: step(), behavior: 'smooth' });
  });
  window.addEventListener('resize', updateArrows); updateArrows();
  }

  /* ---------------- Reveal on scroll ---------------- */
  var items = $$('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (i) { io.observe(i); });
  } else { items.forEach(function (i) { i.classList.add('is-in'); }); }

  /* ---------------- Stat counters (only when a real number is set) ---------------- */
  var fmt = function (n) { var s = String(n); return lang === 'fa' ? s.replace(/\d/g, function (d) { return '۰۱۲۳۴۵۶۷۸۹'[d]; }) : s; };
  $$('[data-count]').forEach(function (el) {
    var target = parseInt(el.dataset.count, 10);
    if (!target) return; // placeholder stays "—" until the CMS provides a value
    var obs = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return; obs.disconnect();
      var t0 = performance.now();
      (function tick(t) {
        var p = Math.min((t - t0) / 1200, 1);
        el.textContent = '+' + fmt(Math.round(target * (1 - Math.pow(1 - p, 3))));
        if (p < 1) requestAnimationFrame(tick);
      })(t0);
    }); obs.observe(el);
  });

  /* ---------------- Newsletter form ---------------- */
  var form = $('#nlForm'), msg = $('#nlMsg'), email = $('#nlEmail');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim());
    msg.className = 'msg' + (ok ? '' : ' err');
    msg.textContent = (lang === 'fa' ? FA_MSG : EN)[ok ? 'msg.ok' : 'msg.err'];
    email.setAttribute('aria-invalid', String(!ok));
    if (ok) { /* TODO: POST to the newsletter endpoint */ form.reset(); }
  });
})();
