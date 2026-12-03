"""Brandimo static-site generator — shared layout + reusable components.

Every internal page is composed from these functions so the header, footer,
cards, heroes, forms, roadmaps, etc. exist exactly once. The approved homepage
(template/index.html) stays hand-written; only its header/footer are synced.
"""
from html import escape as esc

SITE = 'برندیمو'
BASE_URL = ''          # e.g. 'https://example.com' — enables canonical + sitemap absolute URLs

FA_DIGITS = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')


def fa(n):
    return str(n).translate(FA_DIGITS)


# ---------------------------------------------------------------- icons
# Homepage sprite symbols + additional Lucide-style symbols (stroke, 24px grid)
SPRITE_EXTRA = {
    'i-chev-d': '<path d="m6 9 6 6 6-6"/>',
    'i-book': '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5Z"/><path d="M4 19a2 2 0 0 1 2-2h13"/>',
    'i-rocket': '<path d="M5 15c-1.5 1.5-2 4-2 6 2 0 4.5-.5 6-2"/><path d="M9 15 6 12c1-3 4-8 12-9-1 8-6 11-9 12Z"/><circle cx="14.5" cy="9.5" r="1.5"/>',
    'i-flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
    'i-folder': '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7Z"/>',
    'i-tv': '<rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="m8 2 4 4 4-4"/>',
    'i-pen': '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4 12.5-12.5Z"/>',
    'i-palette': '<path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.5-.8 1.5-1.5 0-1.2-1-1.6-1-2.7 0-.9.7-1.6 1.6-1.6H16a5 5 0 0 0 5-5c0-4-4-7.2-9-7.2Z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
    'i-film': '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7 3v18M17 3v18M3 8h4M3 16h4M17 8h4M17 16h4M3 12h18"/>',
    'i-camera': '<path d="M4 8a2 2 0 0 1 2-2h2l1.5-2h5L16 6h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8Z"/><circle cx="12" cy="12.5" r="3.5"/>',
    'i-briefcase': '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    'i-target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    'i-check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    'i-info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8v.01"/>',
    'i-alert': '<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/>',
    'i-cpu': '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    'i-gear': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1Z"/>',
    'i-bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
    'i-image': '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
    'i-headphones': '<path d="M3 17v-4a9 9 0 0 1 18 0v4"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/>',
    'i-play': '<path d="M7 4.5v15l13-7.5-13-7.5Z"/>',
    'i-megaphone': '<path d="M3 11v2a1 1 0 0 0 1 1h3l6 4V6L7 10H4a1 1 0 0 0-1 1Z"/><path d="M17 8a5 5 0 0 1 0 8M19.5 5.5a8.5 8.5 0 0 1 0 13"/>',
    'i-handshake': '<path d="m11 17 2 2a1.4 1.4 0 0 0 2-2"/><path d="m14 14 2.5 2.5a1.4 1.4 0 0 0 2-2L15 11l-2 1.5a2 2 0 0 1-2.5-3L13 7.5a3 3 0 0 1 3.5-.3l1 .6L21 7v8l-2 1"/><path d="M3 7v8l5.5 5a1.4 1.4 0 0 0 2-2"/><path d="m3 7 3.5 1 3-1.5"/>',
    'i-compass': '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>',
    'i-eye': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    'i-heart': '<path d="M12 20s-7-4.4-9-9a5 5 0 0 1 9-3 5 5 0 0 1 9 3c-2 4.6-9 9-9 9Z"/>',
    'i-box': '<path d="m21 8-9-5-9 5 9 5 9-5Z"/><path d="M3 8v8l9 5 9-5V8M12 13v8"/>',
    'i-shield': '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6l-8-3Z"/>',
    'i-list': '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
    'i-link': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    'i-filter': '<path d="M4 5h16l-6 7.5V19l-4 2v-8.5L4 5Z"/>',
    'i-quote': '<path d="M9 8H5v5h4v-1a4 4 0 0 1-4 4M19 8h-4v5h4v-1a4 4 0 0 1-4 4"/>',
    'i-lock': '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    'i-chat': '<path d="M4 5h16v11H9l-5 4V5Z"/>',
    'i-star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9L12 3Z"/>',
    'i-wand': '<path d="m4 20 11-11M14 4v3M18.5 5.5l-2 2M20 10h-3M9 4l.5 1.5L11 6l-1.5.5L9 8l-.5-1.5L7 6l1.5-.5L9 4Z"/>',
}


def sprite(home_svg):
    """Homepage sprite + extra symbols (single <svg>)."""
    extra = ''.join(f'\n  <symbol id="{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in SPRITE_EXTRA.items() if f'id="{k}"' not in home_svg)
    return home_svg.replace('\n</svg>', extra + '\n</svg>', 1)


def icon(name, cls='icon', label=None):
    aria = f' role="img" aria-label="{esc(label)}"' if label else ' aria-hidden="true"'
    return f'<svg class="{cls}"{aria}><use href="#{name}"/></svg>'


def chev():
    # Forward chevron (homepage convention: points along reading direction)
    return '<svg class="icon icon-chev" aria-hidden="true"><use href="#i-chev-l"/></svg>'


def btn(href, label, kind='primary', size='lg', extra=''):
    k = {'primary': 'btn btn-primary', 'ghost': 'btn btn-ghost'}[kind]
    s = {'lg': ' btn-lg', 'sm': ' btn-sm', '': ''}[size]
    return f'<a class="{k}{s}" href="{href}"{extra}><span>{label}</span>{chev()}</a>'


def link(href, label):
    return f'<a class="btn-link" href="{href}"><span>{label}</span>{chev()}</a>'


def pill(href, label):
    return f'<a class="pill-link" href="{href}"><span>{label}</span>{chev()}</a>'


def ph(text='محتوای نمونه'):
    return f'<span class="ph-badge">{icon("i-info")}{text}</span>'


DRAFT = 'پیش‌نویس — نیازمند تأیید'
SAMPLE = 'نمونهٔ قالب'
TBA = 'اعلام می‌شود'


# ---------------------------------------------------------------- navigation
NAV = [
    ('home', 'index.html', 'nav.home', 'صفحه اصلی', []),
    ('academy', 'academy.html', 'nav.academy', 'آکادمی', [
        ('academy.html', 'sub.academy', 'معرفی آکادمی', 'i-grad'),
        ('courses.html', 'sub.courses', 'دوره‌ها', 'i-book'),
        ('bootcamps.html', 'sub.bootcamps', 'بوت‌کمپ‌ها', 'i-rocket')]),
    ('events', 'events.html', 'nav.events', 'رویداد', [
        ('events.html', 'sub.events', 'همهٔ رویدادها', 'i-cal'),
        ('events.html?status=upcoming#list', 'sub.upcoming', 'رویدادهای پیش رو', 'i-flag'),
        ('events.html?status=past#list', 'sub.past', 'آرشیو رویدادها', 'i-folder')]),
    ('services', 'services.html', 'nav.services', 'خدمات', [
        ('services.html', 'sub.services', 'همهٔ خدمات', 'i-layers'),
        ('program-production.html', 'sub.program', 'تولید برنامه', 'i-tv'),
        ('software.html', 'sub.software', 'توسعهٔ نرم‌افزار', 'i-code'),
        ('content-production.html', 'sub.content', 'تولید محتوا و رسانه', 'i-pen'),
        ('graphic-design.html', 'sub.design', 'طراحی گرافیک', 'i-palette'),
        ('video-motion.html', 'sub.video', 'ویدئو، تیزر و موشن', 'i-film')]),
    ('products', 'products.html', 'nav.products', 'محصولات', []),
    ('media', 'media.html', 'nav.media', 'رسانه و پادکست', [
        ('media.html', 'sub.media', 'مرکز رسانه', 'i-playsq'),
        ('podcast.html', 'sub.podcast', 'پادکست', 'i-headphones'),
        ('news.html', 'sub.news', 'اخبار و اطلاعیه‌ها', 'i-news')]),
    ('about', 'about.html', 'nav.about', 'درباره ما', [
        ('about.html', 'sub.about', 'دربارهٔ برندیمو', 'i-building'),
        ('projects.html', 'sub.projects', 'پروژه‌ها و تجربه‌ها', 'i-folder'),
        ('collaborate.html', 'sub.collab', 'همکاری با برندیمو', 'i-handshake'),
        ('contact.html', 'sub.contact', 'تماس با ما', 'i-mail')]),
]


def header(section, page):
    items = []
    for key, href, i18n, label, subs in NAV:
        cur = ''
        if href == page:
            cur = ' aria-current="page"'
        elif key == section:
            cur = ' aria-current="true"'
        li = f'<a href="{href}"{cur} data-i18n="{i18n}">{label}</a>'
        if subs:
            sid = f'sub-{key}'
            links = ''.join(
                f'<a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{icon(ic)}<span data-i18n="{k}">{t}</span></a>'
                for h, k, t, ic in subs)
            li = (f'<li class="has-sub">{li}'
                  f'<button class="sub-toggle" type="button" aria-expanded="false" aria-controls="{sid}" aria-label="نمایش زیرمنو" data-i18n-aria="aria.sub">{icon("i-chev-d")}</button>'
                  f'<div class="sub" id="{sid}">{links}</div></li>')
        else:
            li = f'<li>{li}</li>'
        items.append('        ' + li)
    nav = '\n'.join(items)
    return f'''<header class="header" id="header">
  <div class="container header-row">
    <a class="logo" href="index.html" aria-label="برندیمو">
      <img class="logo-light" src="assets/logo/horizontal-color.png" alt="برندیمو Brandimo" width="115" height="44">
      <img class="logo-dark" src="assets/logo/horizontal-white.png" alt="" width="115" height="44">
    </a>

    <nav class="nav" id="nav" aria-label="منوی اصلی">
      <span class="nav-glow" aria-hidden="true"></span>
      <ul>
{nav}
      </ul>
    </nav>

    <div class="tools">
      <button class="icon-btn" id="searchOpen" type="button" aria-label="جست‌وجو" data-i18n-aria="aria.search" aria-haspopup="dialog">
        <svg class="icon"><use href="#i-search"/></svg>
      </button>
      <button class="icon-btn lang-btn" id="langBtn" type="button" aria-label="تغییر زبان" data-i18n-aria="aria.lang">
        <svg class="icon"><use href="#i-globe"/></svg><span id="langLabel">EN</span>
      </button>
      <button class="icon-btn theme-btn" id="themeBtn" type="button" aria-label="تغییر حالت روشن و تاریک" data-i18n-aria="aria.theme">
        <svg class="icon i-moon"><use href="#i-moon"/></svg>
        <svg class="icon i-sun"><use href="#i-sun"/></svg>
      </button>
      <span class="head-sep" aria-hidden="true"></span>
      <a class="login" href="login.html" data-i18n="nav.login">ورود</a>
      <a class="btn btn-primary btn-sm head-cta" href="academy.html"><span data-i18n="nav.cta">شروع یادگیری</span><svg class="icon icon-chev" aria-hidden="true"><use href="#i-chev-l"/></svg></a>
      <button class="icon-btn menu-btn" id="menuBtn" type="button" aria-label="منو" data-i18n-aria="aria.menu" aria-expanded="false" aria-controls="nav">
        <svg class="icon i-open"><use href="#i-menu"/></svg>
      </button>
    </div>
  </div>
</header>'''


SEARCH_OVERLAY = '''<!-- Search overlay (no permanent box in the header) -->
<div class="search-overlay" id="searchOverlay" role="dialog" aria-modal="true" aria-label="جست‌وجو" data-i18n-aria="aria.search" aria-hidden="true">
  <div class="search-box">
    <form class="search-form" action="search.html" role="search">
      <svg class="icon" aria-hidden="true"><use href="#i-search"/></svg>
      <input type="search" name="q" id="searchInput" placeholder="جست‌وجو در دوره‌ها، رویدادها، خدمات…" data-i18n-ph="search.ph" autocomplete="off">
      <button class="icon-btn" type="button" id="searchClose" aria-label="بستن" data-i18n-aria="aria.close"><svg class="icon"><use href="#i-close"/></svg></button>
    </form>
    <div class="search-hints">
      <a class="chip" href="search.html?q=academy" data-i18n="nav.academy">آکادمی</a>
      <a class="chip" href="search.html?q=events" data-i18n="nav.events">رویداد</a>
      <a class="chip" href="search.html?q=services" data-i18n="nav.services">خدمات</a>
      <a class="chip" href="search.html?q=podcast" data-i18n="nav.media">رسانه و پادکست</a>
    </div>
  </div>
</div>'''


FOOTER = '''<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img src="assets/logo/horizontal-white.png" alt="برندیمو Brandimo" width="120" height="46">
        <p data-i18n="f.about">برندیمو مجموعه‌ای فعال در حوزهٔ آموزش، رویداد، محصولات دیجیتال، خدمات تخصصی و رسانه است.</p>
        <span class="slogan" data-i18n="hero.eyebrow">آیندهٔ بهتر با آموزش و نوآوری</span>
      </div>
      <div>
        <h4 data-i18n="f.quick">دسترسی سریع</h4>
        <ul>
          <li><a href="index.html" data-i18n="nav.home">صفحه اصلی</a></li>
          <li><a href="academy.html" data-i18n="nav.academy">آکادمی</a></li>
          <li><a href="events.html" data-i18n="nav.events">رویداد</a></li>
          <li><a href="services.html" data-i18n="nav.services">خدمات</a></li>
          <li><a href="products.html" data-i18n="nav.products">محصولات</a></li>
          <li><a href="media.html" data-i18n="nav.media">رسانه و پادکست</a></li>
          <li><a href="about.html" data-i18n="nav.about">درباره ما</a></li>
        </ul>
      </div>
      <div>
        <h4 data-i18n="f.services">خدمات</h4>
        <ul>
          <li><a href="software.html" data-i18n="f.s1">برنامه‌نویسی</a></li>
          <li><a href="content-production.html" data-i18n="f.s2">تولید محتوا</a></li>
          <li><a href="graphic-design.html" data-i18n="f.s3">طراحی گرافیک</a></li>
          <li><a href="products.html" data-i18n="f.s4">راهکارهای دیجیتال</a></li>
        </ul>
      </div>
      <div>
        <h4 data-i18n="f.contact">ارتباط با ما</h4>
        <!-- Verified phone / e-mail / address go here (see CONTENT-REQUIREMENTS.md) -->
        <ul class="contact">
          <li><svg class="icon"><use href="#i-phone"/></svg><a href="contact.html" data-i18n="f.phone">شماره تماس</a></li>
          <li><svg class="icon"><use href="#i-mail"/></svg><a href="contact.html" data-i18n="f.mail">ایمیل</a></li>
          <li><svg class="icon"><use href="#i-pin"/></svg><span data-i18n="f.addr">آدرس</span></li>
        </ul>
        <div class="socials">
          <a href="contact.html#social" aria-label="Instagram"><svg class="icon"><use href="#i-instagram"/></svg></a>
          <a href="contact.html#social" aria-label="LinkedIn"><svg class="icon"><use href="#i-linkedin"/></svg></a>
          <a href="contact.html#social" aria-label="Telegram"><svg class="icon"><use href="#i-telegram"/></svg></a>
          <a href="contact.html#social" aria-label="YouTube"><svg class="icon"><use href="#i-youtube"/></svg></a>
        </div>
      </div>
    </div>

    <div class="footer-bar">
      <div class="newsletter">
        <div><strong data-i18n="nl.t">خبرنامه برندیمو</strong><p data-i18n="nl.p">از جدیدترین دوره‌ها و رویدادها باخبر شوید.</p></div>
        <form id="nlForm" novalidate>
          <label class="sr-only" for="nlEmail" data-i18n="nl.label">ایمیل</label>
          <input id="nlEmail" type="email" name="email" inputmode="email" autocomplete="email" placeholder="ایمیل" data-i18n-ph="nl.ph" required>
          <button class="btn btn-primary btn-sm" type="submit" data-i18n="nl.btn">عضویت</button>
          <p class="msg" id="nlMsg" role="status" aria-live="polite"></p>
        </form>
      </div>
      <div class="legal">
        <ul>
          <li><a href="terms.html" data-i18n="f.terms">قوانین و مقررات</a></li>
          <li><a href="privacy.html" data-i18n="f.privacy">حریم خصوصی</a></li>
        </ul>
        <span data-i18n="f.copy">© تمامی حقوق برای برندیمو محفوظ است.</span>
      </div>
    </div>
  </div>
</footer>'''


BLOBS = '''<div class="bg-blobs" aria-hidden="true">
  <i style="--x:4%;--y:40px;--w:520px;--h:420px;--c:rgba(74,134,247,.30)"></i>
  <i style="--x:74%;--y:-60px;--w:600px;--h:440px;--c:rgba(125,165,255,.30)"></i>
  <i style="--x:-8%;--y:340px;--w:420px;--h:420px;--c:rgba(255,135,45,.28)"></i>
  <i style="--x:84%;--y:640px;--w:380px;--h:460px;--c:rgba(74,134,247,.30)"></i>
  <i style="--x:30%;--y:900px;--w:520px;--h:280px;--c:rgba(120,160,255,.26)"></i>
  <i style="--x:-4%;--y:1300px;--w:360px;--h:340px;--c:rgba(255,150,80,.22)"></i>
  <i style="--x:70%;--y:1700px;--w:480px;--h:380px;--c:rgba(110,150,255,.24)"></i>
  <i style="--x:-6%;--y:2300px;--w:420px;--h:380px;--c:rgba(255,150,80,.18)"></i>
  <i style="--x:76%;--y:2900px;--w:480px;--h:380px;--c:rgba(110,150,255,.22)"></i>
  <i style="--x:10%;--y:3600px;--w:480px;--h:360px;--c:rgba(120,160,255,.20)"></i>
</div>'''

THEME_SCRIPT = '''<script>
    /* Set theme before paint to avoid a flash */
    (function () {
      try {
        var t = localStorage.getItem('bm-theme');
        if (!t) t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
        document.documentElement.setAttribute('data-theme', t);
        document.documentElement.classList.add('js');
      } catch (e) { document.documentElement.classList.add('js'); }
    })();
  </script>'''


def head(title, desc, path, og_type='website', extra=''):
    full = f'{title} | {SITE}' if title != SITE else 'برندیمو | آیندهٔ بهتر با آموزش و نوآوری'
    canon = f'\n  <link rel="canonical" href="{BASE_URL}/{path}">' if BASE_URL else ''
    return f'''<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{esc(full)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="theme-color" content="#0B1F4D">
  <meta property="og:title" content="{esc(full)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="fa_IR">
  <meta property="og:site_name" content="{SITE}">{canon}
  <link rel="icon" href="assets/logo/vertical-color.png" type="image/png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800&family=Vazirmatn:wght@400;500;700;800;900&display=swap">
  <link rel="stylesheet" href="css/style.css">
  <link rel="stylesheet" href="css/site.css">
  {THEME_SCRIPT}{extra}
</head>'''


def page(*, path, title, desc, section, body, sprite_svg, og_type='website', scripts=()):
    js = ''.join(f'\n<script src="{s}"></script>' for s in ('js/main.js', *scripts, 'js/site.js'))
    return f'''<!doctype html>
<html lang="fa" dir="rtl">
{head(title, desc, path, og_type)}
<body>
{BLOBS}

<!-- ============ SVG icon sprite ============ -->
{sprite_svg}

<a class="skip-link" href="#main" data-i18n="skip">پرش به محتوای اصلی</a>

{header(section, path)}

{SEARCH_OVERLAY}

<main id="main" lang="fa" dir="rtl" data-fa-only>
{body}
</main>

{FOOTER}
{js}
</body>
</html>
'''


# ---------------------------------------------------------------- components
def crumbs(trail):
    """trail: [(label, href|None), ...] — home is prepended."""
    items = [('صفحه اصلی', 'index.html')] + trail
    lis = []
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li><span aria-current="page">{label}</span></li>')
        else:
            lis.append(f'<li><a href="{href}">{label}</a></li>')
    return f'<nav class="crumbs" aria-label="مسیر صفحه"><ol>{"".join(lis)}</ol></nav>'


def hero_art(core='i-grad', tiles=('i-cal', 'i-layers', 'i-route'), color='orange'):
    gid = 'rb' + core.replace('i-', '')
    return f'''<div class="hero-art art-{color}" aria-hidden="true">
        <span class="ha-glow g1"></span><span class="ha-glow g2"></span>
        <svg class="ha-ribbon" viewBox="0 0 500 400" preserveAspectRatio="none">
          <defs>
            <linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4A86F7" stop-opacity=".75"/><stop offset=".55" stop-color="#8FB3FA" stop-opacity=".45"/><stop offset="1" stop-color="#FF7A1A" stop-opacity=".7"/></linearGradient>
            <linearGradient id="{gid}h" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
          </defs>
          <path d="M18 300 C 120 120, 250 420, 360 210 S 470 70, 490 120" fill="none" stroke="url(#{gid})" stroke-width="34" stroke-linecap="round"/>
          <path d="M22 292 C 124 112, 254 412, 362 202 S 470 62, 488 112" fill="none" stroke="url(#{gid}h)" stroke-width="5" stroke-linecap="round"/>
        </svg>
        <div class="ha-panel"><span class="ha-core">{icon(core)}</span><span class="ha-bar"></span></div>
        <span class="ha-tile t1">{icon(tiles[0])}</span>
        <span class="ha-tile t2">{icon(tiles[1])}</span>
        <span class="ha-tile t3">{icon(tiles[2])}</span>
      </div>'''


def page_hero(*, title, lead, trail, ctas='', art=None, chips='', compact=False, note=''):
    vis = '' if compact or not art else f'\n      {hero_art(**art)}'
    cls = 'page-hero compact' if compact or not art else 'page-hero'
    cta = f'\n        <div class="hero-cta">{ctas}</div>' if ctas else ''
    ch = f'\n        <div class="chips-row">{chips}</div>' if chips else ''
    nt = f'\n        <div class="chips-row">{note}</div>' if note else ''
    return f'''  <section class="{cls}" aria-labelledby="page-title">
    <div class="container page-hero-grid">
      <div>
        {crumbs(trail)}
        <h1 id="page-title">{title}</h1>
        <p class="lead">{lead}</p>{ch}{cta}{nt}
      </div>{vis}
    </div>
  </section>'''


def section(title, body, *, sub='', center=False, head_extra='', sid='', lead='', badge=''):
    s = f'\n          <p class="section-sub">{sub}</p>' if sub else ''
    l = f'\n          <p class="section-lead">{lead}</p>' if lead else ''
    b = f' {badge}' if badge else ''
    hid = f'{sid}-title' if sid else ''
    idattr = f' id="{sid}"' if sid else ''
    lab = f' aria-labelledby="{hid}"' if sid else ''
    return f'''  <section class="section"{idattr}{lab}>
    <div class="container">
      <div class="section-head{" center" if center else ""}">
        <div>
          <h2 class="section-title"{f' id="{hid}"' if hid else ''}>{title}</h2>{b}{s}{l}
        </div>{head_extra}
      </div>
{body}
    </div>
  </section>'''


def svc_card(ic, title, text, href=None):
    if href:
        return f'''      <a class="area svc" href="{href}">
        <span class="ic">{icon(ic)}</span>
        <h3>{title}</h3>
        <p>{text}</p>
        <span class="go" aria-hidden="true">{chev()}</span>
      </a>'''
    return f'''      <div class="area svc nolink">
        <span class="ic">{icon(ic)}</span>
        <h3>{title}</h3>
        <p>{text}</p>
      </div>'''


def svc_grid(cards, cols=3):
    return f'      <div class="areas g-{cols}">\n' + '\n'.join(cards) + '\n      </div>'


def badges(items):
    return '<div class="badges">' + ''.join(f'<span class="badge {c}">{icon(i) if i else ""}{t}</span>' for t, c, i in items) + '</div>'


def cover(ic, cv='cv-2', img=None, play=False):
    im = f'<img src="{img}" alt="" loading="lazy" width="720" height="405">' if img else f'<span class="tile">{icon(ic)}</span>'
    pl = f'<span class="play">{icon("i-play")}</span>' if play else ''
    return f'<div class="art-cover {cv}">{im}{pl}</div>'


def post_card(*, href, title, text, ic='i-news', cv='cv-2', img=None, badge_items=(), foot='', data='', past=False, play=False, more='مشاهده'):
    b = badges(badge_items) if badge_items else ''
    cls = 'post is-past' if past else 'post'
    return f'''        <article class="{cls}" data-item {data}>
          {cover(ic, cv, img, play)}
          <div class="post-body">
            {b}
            <h3><a href="{href}">{title}</a></h3>
            <p>{text}</p>
            <div class="post-foot"><span>{foot}</span><span class="more">{more}{chev()}</span></div>
          </div>
        </article>'''


def course_card(c, data=True):
    d = f' data-item data-cat="{c["cat_key"]}" data-format="{c["format"]}" data-status="{c["status"]}"' if data else ''
    fmt_label = FORMATS[c['format']]
    return f'''        <article class="course"{d}>
          <a class="course-cover" href="{c["slug"]}.html" aria-label="{c["title"]}"><img src="{c["img"]}" alt="" loading="lazy" width="720" height="195"><span class="tag {c["tag"]}">{c["cat"]}</span></a>
          <div class="course-body">
            {badges([(fmt_label, '', 'i-monitor'), (STATUS[c["status"]][0], STATUS[c["status"]][1], '')])}
            <h3><a href="{c["slug"]}.html">{c["title"]}</a></h3>
            <ul class="course-meta">
              <li>{icon("i-cal")}<span>{fa(c["weeks"])} هفته</span></li>
              <li>{icon("i-monitor")}<span>{fmt_label}</span></li>
              <li>{icon("i-layers")}<span>{c["mode"]}</span></li>
            </ul>
          </div>
        </article>'''


FORMATS = {'online': 'آنلاین', 'onsite': 'حضوری', 'hybrid': 'ترکیبی', 'tba': 'اعلام می‌شود'}
STATUS = {
    'open': ('ثبت‌نام باز', 'b-live'),
    'soon': ('به‌زودی', 'b-o'),
    'running': ('در حال برگزاری', ''),
    'done': ('پایان‌یافته', 'b-g'),
    'tba': ('زمان‌بندی اعلام می‌شود', 'b-o'),
}


def facts(items):
    return '<div class="facts">' + ''.join(
        f'<div class="fact">{icon(i)}<div><small>{l}</small><b>{v}</b></div></div>' for i, l, v in items) + '</div>'


def roadmap(steps):
    return '<ol class="roadmap">' + ''.join(
        f'<li class="rm-step"><span class="rm-node">{fa(n + 1)}</span><div class="rm-card"><b>{t}</b><span>{d}</span></div></li>'
        for n, (t, d) in enumerate(steps)) + '</ol>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li class="step"><b>{t}</b><span>{d}</span></li>' for t, d in items) + '</ol>'


def weeks(items, unit='هفته'):
    out = []
    for n, (title, topics) in enumerate(items):
        lis = ''.join(f'<li>{t}</li>' for t in topics)
        out.append(f'<article class="week"><header><b>{unit} {fa(n + 1)}</b><span class="w-num">{fa(n + 1)}</span></header>'
                   f'<p class="muted" style="font-size:14px">{title}</p><ul>{lis}</ul></article>')
    return '<div class="weeks">' + ''.join(out) + '</div>'


def people(n, role='مدرس دوره'):
    cards = ''.join(
        f'<article class="person"><span class="avatar">{icon("i-user")}</span><b>{role} {fa(i + 1)}</b>'
        f'<span>معرفی پس از تأیید نهایی</span>{ph("در انتظار اطلاعات")}</article>' for i in range(n))
    return f'<div class="people">{cards}</div>'


def agenda(items):
    return '<ol class="agenda">' + ''.join(f'<li><span class="t">{t}</span><div><b>{h}</b><span>{d}</span></div></li>' for t, h, d in items) + '</ol>'


def faq(items):
    return '<div class="faq">' + ''.join(
        f'<details><summary>{q}{icon("i-chev-d")}</summary><p>{a}</p></details>' for q, a in items) + '</div>'


def gallery(items):
    figs = ''.join(f'<figure class="art-cover {cv}" style="margin:0"><span class="tile">{icon(ic)}</span><figcaption>{cap}</figcaption></figure>'
                   for ic, cv, cap in items)
    return f'<div class="gallery">{figs}</div>'


def video_card(title, src=None, cv='cv-2', ic='i-film'):
    if src:
        inner = f'<button class="art-cover {cv}" type="button" data-src="{src}" aria-label="پخش ویدئو: {title}"><span class="tile">{icon(ic)}</span><span class="play">{icon("i-play")}</span></button>'
        lab = ''
    else:
        inner = f'<div class="art-cover {cv}"><span class="tile">{icon(ic)}</span></div>'
        lab = f'<span class="vc-label">{ph("ویدئو به‌زودی")}</span>'
    return f'<figure class="video-card" style="margin:0">{inner}{lab}<figcaption class="sr-only">{title}</figcaption></figure>'


def audio_box(src=None, title=''):
    if src:
        return f'<div class="audio-box">{icon("i-headphones")}<audio controls preload="none" src="{src}"><a href="{src}">دانلود فایل صوتی</a></audio></div>'
    return (f'<div class="audio-box">{icon("i-headphones")}<div><b>پخش‌کنندهٔ صوتی</b>'
            f'<p class="muted" style="font-size:14px">فایل صوتی این قسمت پس از انتشار در همین‌جا قابل پخش است.</p></div>{ph("فایل صوتی در دسترس نیست")}</div>')


def cta_band(title, text, ctas):
    return f'''  <section class="section">
    <div class="container">
      <div class="cta-band">
        <div><h2>{title}</h2><p>{text}</p></div>
        <div class="hero-cta">{ctas}</div>
      </div>
    </div>
  </section>'''


def empty(text, ic='i-folder', hidden=False, attr=''):
    h = ' hidden' if hidden else ''
    return f'<div class="empty"{h}{attr}>{icon(ic)}<b>{text}</b></div>'


def notice(text):
    return f'<div class="form-msg is-info" style="display:flex;margin-bottom:20px">{icon("i-info")}<span>{text}</span></div>'


# ---------------------------------------------------------------- forms
def field(name, label, kind='text', required=False, full=False, options=None, hint='', auto=''):
    fid = f'f-{name}'
    req = ' required' if required else ''
    star = ' <span class="req" aria-hidden="true">*</span>' if required else ''
    ac = f' autocomplete="{auto}"' if auto else ''
    desc = f' aria-describedby="{fid}-err{" " + fid + "-hint" if hint else ""}"'
    if kind == 'select':
        opts = '<option value="">انتخاب کنید</option>' + ''.join(f'<option value="{v}">{t}</option>' for v, t in options)
        ctl = f'<select class="input select" id="{fid}" name="{name}"{req}{desc}>{opts}</select>'
    elif kind == 'textarea':
        ctl = f'<textarea class="input" id="{fid}" name="{name}"{req}{desc}></textarea>'
    else:
        dirattr = ' dir="ltr"' if kind in ('email', 'tel', 'url') else ''
        im = {'email': ' inputmode="email"', 'tel': ' inputmode="tel"', 'url': ' inputmode="url"'}.get(kind, '')
        ctl = f'<input class="input" id="{fid}" name="{name}" type="{kind}"{req}{ac}{im}{dirattr}{desc}>'
    h = f'<span class="hint" id="{fid}-hint">{hint}</span>' if hint else ''
    return (f'<div class="field{" full" if full else ""}"><label for="{fid}">{label}{star}</label>{ctl}{h}'
            f'<span class="err" id="{fid}-err" aria-live="polite"></span></div>')


INQUIRY_CATEGORIES = [
    ('education', 'آموزش و دوره‌ها'), ('bootcamp', 'بوت‌کمپ‌ها'), ('events', 'رویداد و همایش'),
    ('program', 'تولید برنامه'), ('software', 'توسعهٔ نرم‌افزار'), ('content', 'تولید محتوا و رسانه'),
    ('design', 'طراحی گرافیک'), ('video', 'ویدئو، تیزر و موشن'), ('products', 'محصولات دیجیتال'),
    ('corporate', 'راهکارهای سازمانی'), ('other', 'سایر موارد'),
]


def form(fields, submit, form_id, title='', intro=''):
    t = f'<h2 class="h3">{icon("i-chat")}{title}</h2>' if title else ''
    i = f'<p class="muted" style="margin:-6px 0 18px">{intro}</p>' if intro else ''
    return f'''<div class="form-card" id="{form_id}">
        {t}{i}
        <form class="form" data-form="{form_id}" data-endpoint="" novalidate>
          {"".join(fields)}
          <div class="actions"><button class="btn btn-primary" type="submit"><span>{submit}</span></button><span class="muted" style="font-size:13px">فیلدهای ستاره‌دار الزامی هستند.</span></div>
          <div class="form-msg" role="status" aria-live="polite"></div>
        </form>
      </div>'''


def inquiry_form(preset='', title='فرم درخواست و مشاوره', submit='ارسال درخواست', fid='inquiry'):
    return form([
        field('name', 'نام و نام خانوادگی', required=True, auto='name'),
        field('org', 'سازمان / شرکت', auto='organization'),
        field('phone', 'شمارهٔ تماس', 'tel', required=True, auto='tel'),
        field('email', 'ایمیل', 'email', required=True, auto='email'),
        field('category', 'موضوع درخواست', 'select', required=True, full=True, options=INQUIRY_CATEGORIES),
        field('message', 'شرح درخواست', 'textarea', required=True, full=True),
    ], submit, fid, title)
