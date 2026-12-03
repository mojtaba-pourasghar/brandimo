"""Page builders. Each returns a dict consumed by build.py:
   path, title, desc, section, body, [og_type], [scripts], [index]  (index = search entries)
"""
import lib as L
from lib import icon, chev, btn, link, pill, ph, fa, section, svc_card, svc_grid, cta_band, post_card, course_card
import content as C

PAGES = []


def register(fn):
    PAGES.append(fn)
    return fn


def cards(items):
    return '      <div class="card-grid">\n' + '\n'.join(items) + '\n      </div>'


def filters(*, q_ph, groups=(), selects=(), count=True):
    gs = []
    for key, label, opts in groups:
        bs = f'<button type="button" class="fchip" data-value="">همه</button>' + ''.join(
            f'<button type="button" class="fchip" data-value="{v}">{t}</button>' for v, t in opts)
        gs.append(f'<div class="fchips" role="group" aria-label="{label}" data-f-group="{key}">{bs}</div>')
    ss = []
    for key, label, opts in selects:
        o = f'<option value="">{label}: همه</option>' + ''.join(f'<option value="{v}">{t}</option>' for v, t in opts)
        ss.append(f'<select class="select" data-f-select="{key}" aria-label="{label}">{o}</select>')
    cnt = '<span class="f-count" data-f-count aria-live="polite"></span>' if count else ''
    return f'''      <div class="filters" role="search">
        <div class="filters-row">
          <label class="f-search"><span class="sr-only">جست‌وجو</span>{icon("i-search")}<input type="search" data-f-q placeholder="{q_ph}"></label>
          {"".join(ss)}{cnt}
        </div>
        {"".join(gs)}
      </div>'''


def related(title, items, more_href=None, more_label='مشاهدهٔ همه'):
    extra = f'\n        {pill(more_href, more_label)}' if more_href else ''
    return section(title, cards(items), head_extra=extra)


def page_notice(text='اطلاعات این صفحه نمونه/پیش‌نویس است و پس از تأیید نهایی با محتوای واقعی جایگزین می‌شود.'):
    return f'''  <div class="container" style="margin-top:6px">{L.notice(text)}</div>'''


# =================================================================== ACADEMY
@register
def academy():
    cats = [('i-users', 'مهارت‌های نرم', 'ارتباط، کار تیمی و آمادگی ورود به بازار کار.', 'courses.html?cat=soft'),
            ('i-cpu', 'هوش مصنوعی و فناوری', 'به‌کارگیری کاربردی ابزارهای نوین در کار و کسب‌وکار.', 'courses.html?cat=ai'),
            ('i-box', 'مدیریت محصول', 'چرخهٔ ساخت و مدیریت محصولات دیجیتال.', 'courses.html?cat=product'),
            ('i-gear', 'فنی و مهندسی', 'بوت‌کمپ‌های عملی مکانیک و الکترونیک.', 'bootcamps.html?cat=tech'),
            ('i-code', 'دیجیتال و نرم‌افزار', 'مهارت‌های دیجیتال برای مسیرهای شغلی فناوری.', 'courses.html'),
            ('i-palette', 'رسانه و طراحی', 'مهارت‌های تولید محتوا و ارتباط بصری.', 'courses.html')]
    bc = [post_card(href=f'{b["slug"]}.html', title=b['title'], text=b['summary'], ic=b['icon'], cv=b['cv'],
                    badge_items=[(b['cat_label'], '', ''), ('زمان‌بندی اعلام می‌شود', 'b-o', '')], more='جزئیات بوت‌کمپ')
          for b in C.BOOTCAMPS]
    method = [('یادگیری مفهومی کوتاه', 'مفاهیم ضروری، فشرده و کاربردی ارائه می‌شود.'),
              ('تمرین هدایت‌شده', 'هر مبحث با تمرین عملی و بازخورد همراه است.'),
              ('پروژهٔ واقعی', 'یادگیری با انجام پروژه‌هایی نزدیک به نیاز بازار کار.'),
              ('ارائه و بازخورد', 'نتیجهٔ کار ارائه و برای بهبود بازبینی می‌شود.')]
    path = [('شناخت مسیر', 'انتخاب حوزه و سنجش نقطهٔ شروع'), ('مهارت پایه', 'یادگیری مفاهیم و ابزارهای اصلی'),
            ('تمرین و پروژه', 'به‌کارگیری مهارت در پروژه‌های عملی'), ('نمونه‌کار', 'مستندسازی و ارائهٔ نتیجه'),
            ('ورود به بازار کار', 'آمادگی برای فرصت‌های حرفه‌ای')]
    body = '\n'.join([
        L.page_hero(title='آکادمی <em>برندیمو</em>',
                    lead='آموزش حرفه‌ای، مهارت‌محور و نزدیک به نیاز صنعت؛ از دوره‌های کوتاه تخصصی تا بوت‌کمپ‌های فشرده برای رشد شغلی.',
                    trail=[('آکادمی', None)], art=dict(core='i-grad', tiles=('i-book', 'i-route', 'i-rocket')),
                    ctas=btn('courses.html', 'مشاهدهٔ دوره‌ها') + link('bootcamps.html', 'بوت‌کمپ‌ها')),
        section('آموزش در برندیمو', f'''      <div class="two-col">
        <div class="prose">
          <p>آکادمی برندیمو بخش آموزشی مجموعه است که با تمرکز بر مهارت‌های کاربردی، تجربهٔ عملی و ارتباط با نیاز بازار کار طراحی شده است.</p>
          <p>دوره‌ها و بوت‌کمپ‌ها به‌صورت آنلاین، حضوری یا ترکیبی برگزار می‌شوند و هر برنامه با مسیر یادگیری، سرفصل و پروژه‌های مشخص معرفی می‌شود.</p>
        </div>
        {L.facts([("i-monitor", "شیوهٔ برگزاری", "آنلاین · حضوری · ترکیبی"), ("i-layers", "رویکرد", "مهارت‌محور و پروژه‌محور"), ("i-briefcase", "هدف", "رشد حرفه‌ای و شغلی")])}
      </div>''', sid='intro'),
        section('دسته‌بندی‌های آموزشی', svc_grid([svc_card(*c) for c in cats]), sid='cats', sub='حوزه‌های آموزشی آکادمی برندیمو'),
        section('دوره‌های تخصصی و پیشنهادی', cards([course_card(c, data=False) for c in C.COURSES]), sid='featured',
                sub='دوره‌های حرفه‌ای آکادمی', head_extra='\n        ' + pill('courses.html', 'همهٔ دوره‌ها')),
        section('بوت‌کمپ‌های تخصصی', cards(bc), sid='bootcamps', sub='برنامه‌های فشرده و عملی',
                head_extra='\n        ' + pill('bootcamps.html', 'همهٔ بوت‌کمپ‌ها')),
        section('برنامه‌های آموزشی پیش رو', L.empty('در حال حاضر برنامهٔ زمان‌بندی‌شده‌ای اعلام نشده است. برای اطلاع از زمان شروع دوره‌ها در خبرنامه عضو شوید.', 'i-cal'),
                sid='upcoming'),
        section('روش آموزشی ما', L.steps(method), sid='method', badge=ph(L.DRAFT)),
        section('مسیرهای یادگیری', L.roadmap(path), sid='paths', sub='مسیر پیشنهادی از شروع تا ورود به بازار کار', badge=ph(L.DRAFT)),
        cta_band('ثبت‌نام یا مشاوره آموزشی', 'برای اطلاع از زمان برگزاری، شرایط ثبت‌نام یا دریافت مشاورهٔ انتخاب مسیر، درخواست خود را ثبت کنید.',
                 btn('contact.html?topic=education#form', 'درخواست مشاوره') + link('courses.html', 'مشاهدهٔ دوره‌ها')),
    ])
    return dict(path='academy.html', title='آکادمی برندیمو', section='academy', body=body,
                desc='آکادمی برندیمو: دوره‌های تخصصی، بوت‌کمپ‌ها و مسیرهای یادگیری مهارت‌محور برای رشد حرفه‌ای.',
                index=[('pages', 'آکادمی برندیمو', 'دوره‌ها، بوت‌کمپ‌ها و مسیرهای یادگیری', 'academy education آموزش')])


# =================================================================== COURSES
@register
def courses():
    st = [(k, v[0]) for k, v in L.STATUS.items()]
    body = '\n'.join([
        L.page_hero(title='دوره‌های <em>آموزشی</em>', lead='دوره‌های تخصصی آکادمی برندیمو را بر اساس حوزه، شیوهٔ برگزاری و وضعیت ثبت‌نام جست‌وجو کنید.',
                    trail=[('آکادمی', 'academy.html'), ('دوره‌ها', None)], compact=True),
        f'''  <section class="section" id="list" aria-label="فهرست دوره‌ها">
    <div class="container" data-filter-scope>
{filters(q_ph="جست‌وجوی دوره…", groups=[("cat", "دسته‌بندی", C.COURSE_CATS)], selects=[("format", "شیوهٔ برگزاری", [(k, v) for k, v in L.FORMATS.items() if k != "tba"]), ("status", "وضعیت", st)])}
{cards([course_card(c) for c in C.COURSES])}
      {L.empty("دوره‌ای با این مشخصات پیدا نشد. فیلترها را تغییر دهید.", "i-search", hidden=True, attr=" data-f-empty")}
    </div>
  </section>''',
        cta_band('دورهٔ مورد نظرتان را پیدا نکردید؟', 'نیاز آموزشی خود یا سازمانتان را با ما در میان بگذارید.',
                 btn('contact.html?topic=education#form', 'ثبت درخواست') + link('bootcamps.html', 'بوت‌کمپ‌ها')),
    ])
    return dict(path='courses.html', title='دوره‌های آموزشی', section='academy', body=body,
                desc='فهرست دوره‌های آموزشی برندیمو با امکان جست‌وجو و فیلتر بر اساس دسته، شیوهٔ برگزاری و وضعیت.',
                index=[('pages', 'دوره‌های آموزشی', 'فهرست و جست‌وجوی دوره‌ها', 'courses')])


def course_detail(c):
    def _f(c=c):
        weeks = [(f'{m[0]}', m[1]) for m in c['modules']]
        while len(weeks) < c['weeks']:
            weeks.append(('ادامهٔ مباحث و تمرین', ['تمرین عملی', 'رفع اشکال']))
        rm = [(m[0], '، '.join(m[1][:2])) for m in c['modules']]
        if len(rm) > 6:
            rm = rm[:3] + rm[-3:]
        st = L.STATUS[c['status']]
        fx = L.facts([('i-clock', 'مدت دوره', f'{fa(c["weeks"])} هفته'), ('i-monitor', 'شیوهٔ برگزاری', L.FORMATS[c['format']]),
                      ('i-layers', 'رویکرد', c['mode']), ('i-cal', 'زمان شروع', L.TBA)])
        aside = f'''      <aside>
        <div class="panel">
          <h2 class="h3">{icon("i-list")}اطلاعات دوره</h2>
          {L.badges([(st[0], st[1], ''), (c["cat"], '', '')])}
          <ul class="list-check" style="margin-top:14px">
            <li>{icon("i-clock")}<span>{fa(c["weeks"])} هفته</span></li>
            <li>{icon("i-monitor")}<span>{L.FORMATS[c["format"]]}</span></li>
            <li>{icon("i-cal")}<span>تاریخ شروع: {L.TBA}</span></li>
            <li>{icon("i-info")}<span>شهریه: {L.TBA}</span></li>
          </ul>
          <div class="hero-cta" style="margin-top:18px">{btn("#register", "درخواست ثبت‌نام", size="")}</div>
        </div>
      </aside>'''
        main = f'''      <div class="stack">
        <section aria-labelledby="intro-h"><h2 class="h3" id="intro-h">{icon("i-book")}معرفی دوره</h2><div class="prose"><p>{c["summary"]}</p></div></section>
        <section aria-labelledby="obj-h"><h2 class="h3" id="obj-h">{icon("i-target")}اهداف یادگیری</h2>{lc(c["objectives"])}</section>
        <div class="grid g-2">
          <section class="panel" aria-labelledby="aud-h"><h2 class="h3" id="aud-h">{icon("i-users")}مخاطبان دوره</h2>{lc(c["audience"])}</section>
          <section class="panel" aria-labelledby="pre-h"><h2 class="h3" id="pre-h">{icon("i-check")}پیش‌نیازها</h2>{lc(c["prereq"])}</section>
        </div>
        <section aria-labelledby="fmt-h"><h2 class="h3" id="fmt-h">{icon("i-clock")}مدت و شیوهٔ برگزاری</h2>{fx}</section>
        <section aria-labelledby="cur-h"><h2 class="h3" id="cur-h">{icon("i-list")}سرفصل‌های دوره</h2>{L.faq([(f"بخش {fa(i + 1)}: {m[0]}", "، ".join(m[1])) for i, m in enumerate(c["modules"])])}</section>
      </div>'''
        body = '\n'.join([
            L.page_hero(title=c['title'], lead=c['summary'], trail=[('آکادمی', 'academy.html'), ('دوره‌ها', 'courses.html'), (c['title'], None)],
                        art=dict(core={'soft': 'i-users', 'ai': 'i-cpu', 'product': 'i-box'}[c['cat_key']], tiles=('i-cal', 'i-monitor', 'i-route'),
                                 color='blue' if c['cat_key'] == 'ai' else 'orange'),
                        chips=L.badges([(L.FORMATS[c['format']], '', 'i-monitor'), (f'{fa(c["weeks"])} هفته', '', 'i-clock'), (st[0], st[1], '')]),
                        ctas=btn('#register', 'درخواست ثبت‌نام') + link('#curriculum', 'سرفصل‌ها'),
                        note=ph('سرفصل، برنامهٔ هفتگی و مدرسان پیش‌نویس‌اند و پس از تأیید نهایی می‌شوند')),
            f'''  <section class="section" id="curriculum">
    <div class="container split">
{main}
{aside}
    </div>
  </section>''',
            section('نقشهٔ راه یادگیری', L.roadmap(rm), sid='roadmap', sub='مسیر گام‌به‌گام دوره', badge=ph(L.DRAFT)),
            section('برنامهٔ هفتگی', L.weeks(weeks[:c['weeks']]), sid='schedule', sub='زمان دقیق جلسات پس از اعلام زمان‌بندی درج می‌شود', badge=ph(L.DRAFT)),
            section('مدرسان دوره', L.people(2), sid='instructors', sub='معرفی مدرسان پس از تأیید نهایی'),
            section('تمرین‌ها و پروژه‌های عملی', svc_grid([svc_card('i-pen', p, 'انجام‌شده در طول دوره با راهنمایی و بازخورد.') for p in c['projects']]), sid='projects'),
            section('دستاوردهای مورد انتظار', f'<div class="panel">{lc(c["outcomes"])}</div>', sid='outcomes'),
            section('پرسش‌های متداول', L.faq([
                ('زمان شروع دوره چه زمانی است؟', 'زمان‌بندی دوره پس از قطعی‌شدن در همین صفحه و خبرنامهٔ برندیمو اعلام می‌شود.'),
                ('شهریه و شرایط پرداخت چگونه است؟', 'اطلاعات شهریه همراه با اعلام زمان‌بندی منتشر می‌شود. برای اطلاع زودتر درخواست خود را ثبت کنید.'),
                ('آیا گواهی پایان دوره ارائه می‌شود؟', 'جزئیات مربوط به گواهی پس از تأیید نهایی در این بخش درج می‌شود.'),
                ('در صورت غیبت در جلسات چه می‌شود؟', 'قوانین حضور و دسترسی به محتوای جلسات همراه با شرایط ثبت‌نام اعلام می‌شود.')]), sid='faq'),
            f'''  <section class="section" id="register" aria-label="درخواست ثبت‌نام">
    <div class="container">
      {L.form([L.field("name", "نام و نام خانوادگی", required=True, auto="name"), L.field("phone", "شمارهٔ تماس", "tel", required=True, auto="tel"),
               L.field("email", "ایمیل", "email", required=True, auto="email"), L.field("level", "سطح آشنایی فعلی", "select", options=[("none", "مبتدی"), ("some", "آشنایی مقدماتی"), ("pro", "تجربهٔ کاری")]),
               L.field("message", "توضیحات یا سؤال", "textarea", full=True)],
              "ثبت درخواست ثبت‌نام", "register-form", title="درخواست ثبت‌نام / اطلاع از زمان شروع", intro=f"دوره: {c['title']}")}
    </div>
  </section>''',
        ])
        return dict(path=f'{c["slug"]}.html', title=c['title'], section='academy', body=body, og_type='article',
                    desc=c['summary'], index=[('courses', c['title'], c['summary'], c['cat'])])
    _f.__name__ = c['slug']
    return _f


def lc(items):
    return '<ul class="list-check">' + ''.join(f'<li>{icon("i-check")}<span>{i}</span></li>' for i in items) + '</ul>'


for _c in C.COURSES:
    register(course_detail(_c))


# =================================================================== BOOTCAMPS
@register
def bootcamps():
    bc = [post_card(href=f'{b["slug"]}.html', title=b['title'], text=b['summary'], ic=b['icon'], cv=b['cv'],
                    badge_items=[(b['cat_label'], '', ''), ('زمان‌بندی اعلام می‌شود', 'b-o', '')], more='جزئیات بوت‌کمپ',
                    data=f'data-cat="{b["cat"]}"') for b in C.BOOTCAMPS]
    career = [('i-briefcase', 'آموزش شغل‌محور', 'سرفصل‌ها بر اساس مهارت‌های مورد نیاز مشاغل طراحی می‌شوند.'),
              ('i-pen', 'پروژهٔ عملی', 'بخش اصلی یادگیری با کار عملی و پروژه انجام می‌شود.'),
              ('i-folder', 'نمونه‌کار', 'شرکت‌کنندگان خروجی مستند برای ارائه در رزومه دارند.')]
    body = '\n'.join([
        L.page_hero(title='بوت‌کمپ‌های <em>تخصصی</em>', lead='برنامه‌های فشرده، عملی و پروژه‌محور برای یادگیری سریع مهارت‌های فنی و فناوری و آمادگی ورود به محیط کار.',
                    trail=[('آکادمی', 'academy.html'), ('بوت‌کمپ‌ها', None)], art=dict(core='i-rocket', tiles=('i-gear', 'i-bolt', 'i-cpu'), color='blue'),
                    ctas=btn('#list', 'مشاهدهٔ بوت‌کمپ‌ها') + link('contact.html?topic=bootcamp#form', 'درخواست مشاوره')),
        section('بوت‌کمپ در برندیمو چیست؟', '''      <div class="prose" style="max-width:820px"><p>بوت‌کمپ یک دورهٔ فشرده و متمرکز است که در زمان کوتاه، مهارت‌های عملی یک حوزهٔ مشخص را با تمرین، پروژه و همراهی مدرس آموزش می‌دهد. بوت‌کمپ‌های برندیمو در دو دستهٔ فنی‌ومهندسی و فناوری/هوش مصنوعی طراحی شده‌اند.</p></div>''', sid='intro'),
        f'''  <section class="section" id="list" aria-labelledby="list-title">
    <div class="container" data-filter-scope>
      <div class="section-head"><div><h2 class="section-title" id="list-title">دسته‌بندی بوت‌کمپ‌ها</h2></div></div>
{filters(q_ph="جست‌وجوی بوت‌کمپ…", groups=[("cat", "دسته‌بندی", [("tech", "فنی و مهندسی"), ("ai", "فناوری و هوش مصنوعی")])])}
{cards(bc)}
      {L.empty("بوت‌کمپی با این مشخصات پیدا نشد.", "i-search", hidden=True, attr=" data-f-empty")}
    </div>
  </section>''',
        section('آموزش شغل‌محور', svc_grid([svc_card(*c) for c in career]), sid='career', badge=ph(L.DRAFT)),
        section('ارتباط با صنعت و اشتغال', f'''      <div class="panel two-col">
        <div class="prose"><p>هدف بوت‌کمپ‌ها نزدیک‌کردن آموزش به نیاز واقعی صنعت است. همکاری‌های صنعتی، فرصت‌های کارآموزی و مسیرهای اشتغال تنها پس از قطعی‌شدن و تأیید در این بخش معرفی می‌شوند.</p></div>
        <div>{ph("همکاری‌های صنعتی پس از تأیید درج می‌شود")}</div>
      </div>''', sid='industry'),
        section('آرشیو بوت‌کمپ‌ها', L.empty('هنوز دوره‌ای در آرشیو ثبت نشده است. بوت‌کمپ‌های برگزارشده همراه با گزارش در این بخش قرار می‌گیرند.', 'i-folder'), sid='archive'),
        cta_band('برای شرکت در بوت‌کمپ آماده‌اید؟', 'برای اطلاع از زمان شروع و شرایط ثبت‌نام، درخواست خود را ثبت کنید.',
                 btn('contact.html?topic=bootcamp#form', 'ثبت درخواست') + link('courses.html', 'دوره‌های کوتاه')),
    ])
    return dict(path='bootcamps.html', title='بوت‌کمپ‌ها', section='academy', body=body,
                desc='بوت‌کمپ‌های فشرده و عملی برندیمو در حوزه‌های مکانیک، الکترونیک و هوش مصنوعی.',
                index=[('pages', 'بوت‌کمپ‌ها', 'بوت‌کمپ‌های فنی و فناوری', 'bootcamps')])


def bootcamp_detail(b):
    def _f(b=b):
        rm = [(m, 'مرحلهٔ ' + fa(i + 1) + ' بوت‌کمپ') for i, m in enumerate(b['modules'])]
        wk = [(m, ['آموزش مفهومی', 'تمرین عملی هدایت‌شده', 'بازخورد و رفع اشکال']) for m in b['modules']]
        body = '\n'.join([
            L.page_hero(title=b['title'], lead=b['summary'], trail=[('آکادمی', 'academy.html'), ('بوت‌کمپ‌ها', 'bootcamps.html'), (b['title'], None)],
                        art=dict(core=b['icon'], tiles=('i-route', 'i-pen', 'i-briefcase'), color='blue' if b['cat'] == 'ai' else 'orange'),
                        chips=L.badges([(b['cat_label'], '', ''), ('زمان‌بندی اعلام می‌شود', 'b-o', '')]),
                        ctas=btn('#register', 'درخواست ثبت‌نام') + link('#roadmap', 'نقشهٔ راه'),
                        note=ph('ماژول‌ها و برنامهٔ هفتگی پیش‌نویس‌اند و پس از تأیید نهایی می‌شوند')),
            section('معرفی بوت‌کمپ', f'''      <div class="two-col">
        <div class="prose"><p>{b["summary"]}</p><p>این بوت‌کمپ با ترکیب آموزش مفهومی کوتاه، تمرین هدایت‌شده و پروژهٔ پایانی طراحی شده است.</p></div>
        {L.facts([("i-clock", "مدت", L.TBA), ("i-monitor", "شیوهٔ برگزاری", L.TBA), ("i-cal", "زمان شروع", L.TBA), ("i-users", "ظرفیت", L.TBA)])}
      </div>''', sid='intro'),
            section('نقشهٔ راه یادگیری', L.roadmap(rm), sid='roadmap', badge=ph(L.DRAFT)),
            section('ماژول‌های آموزشی', svc_grid([svc_card('i-layers', f'ماژول {fa(i + 1)}: {m}', 'شامل آموزش، تمرین و ارزیابی.') for i, m in enumerate(b['modules'])]), sid='modules'),
            section('برنامهٔ هفتگی', L.weeks(wk), sid='schedule', badge=ph(L.DRAFT)),
            section('مدرسان', L.people(2, 'مدرس بوت‌کمپ'), sid='instructors'),
            section('پروژه‌های عملی', svc_grid([svc_card('i-pen', p, 'با راهنمایی مدرس و ارائهٔ نتیجه.') for p in b['projects']]), sid='projects'),
            section('اطلاعات ثبت‌نام', f'''      <div class="panel">{lc(["زمان شروع، مدت و شیوهٔ برگزاری پس از قطعی‌شدن اعلام می‌شود.", "شرایط و هزینهٔ ثبت‌نام همراه با زمان‌بندی منتشر می‌شود.", "برای اطلاع زودهنگام، فرم زیر را تکمیل کنید."])}</div>''', sid='info'),
            section('دستاوردهای شغلی', f'<div class="panel">{ph("تنها پس از تأیید منتشر می‌شود")}<p class="muted" style="margin-top:10px">نتایج و مسیرهای شغلی شرکت‌کنندگان فقط بر اساس داده‌های تأییدشده در این بخش درج خواهد شد.</p></div>', sid='career'),
            f'''  <section class="section" id="register" aria-label="درخواست ثبت‌نام">
    <div class="container">
      {L.inquiry_form(title="درخواست ثبت‌نام در " + b["title"], submit="ثبت درخواست", fid="bootcamp-form")}
    </div>
  </section>''',
        ])
        return dict(path=f'{b["slug"]}.html', title=b['title'], section='academy', body=body, og_type='article',
                    desc=b['summary'], index=[('bootcamps', b['title'], b['summary'], b['cat_label'] + ' bootcamp')])
    _f.__name__ = b['slug']
    return _f


for _b in C.BOOTCAMPS:
    register(bootcamp_detail(_b))


# =================================================================== EVENTS
def event_card(e):
    t = dict((k, v) for k, v, _ in C.EVENT_TYPES)[e['type']]
    up = e['status'] == 'upcoming'
    return post_card(href=f'{e["slug"]}.html', title=e['title'], text=e['summary'], ic=e['icon'], cv=e['cv'],
                     badge_items=[('پیش رو', 'b-live', '') if up else ('برگزار شده', 'b-g', ''), (t, '', ''), (L.SAMPLE, 'b-o', '')],
                     foot=f'{icon("i-cal")} تاریخ: {L.TBA if up else "—"}', past=not up,
                     data=f'data-type="{e["type"]}" data-status="{e["status"]}"', more='جزئیات رویداد')


@register
def events():
    produce = [('i-spark', 'ایده‌پردازی و مفهوم', 'طراحی ایده و مفهوم رویداد متناسب با هدف سازمان.'),
               ('i-list', 'برنامه‌ریزی و محتوا', 'طراحی برنامه، دستور جلسه و محتوای رویداد.'),
               ('i-palette', 'هویت بصری رویداد', 'طراحی گرافیک، فضاسازی و اقلام تبلیغاتی.'),
               ('i-flag', 'اجرا و مدیریت', 'هماهنگی و اجرای رویداد در روز برگزاری.'),
               ('i-camera', 'پوشش رسانه‌ای', 'عکاسی، فیلم‌برداری و تیزر رویداد.'),
               ('i-news', 'گزارش و پیگیری', 'تهیهٔ گزارش و محتوای پس از رویداد.')]
    body = '\n'.join([
        L.page_hero(title='رویدادها و <em>تجربه‌ها</em>', lead='همایش‌ها، سمینارها، کارگاه‌ها، نمایشگاه‌ها و رویدادهای تخصصی صنعت؛ فضایی برای یادگیری، ارتباط و تجربهٔ واقعی.',
                    trail=[('رویدادها', None)], art=dict(core='i-cal', tiles=('i-mic', 'i-users', 'i-flag')),
                    ctas=btn('#list', 'مشاهدهٔ رویدادها') + link('#produce', 'برگزاری رویداد سازمانی')),
        section('انواع رویدادها', svc_grid([svc_card(i, t, 'مشاهدهٔ رویدادهای این دسته.', f'events.html?type={k}#list') for k, t, i in C.EVENT_TYPES], 3), sid='types'),
        f'''  <section class="section" id="list" aria-labelledby="list-title">
    <div class="container" data-filter-scope>
      <div class="section-head"><div><h2 class="section-title" id="list-title">رویدادهای پیش رو و آرشیو</h2><p class="section-sub">رویدادهای پیش رو با نشان «پیش رو» و رویدادهای برگزارشده با نشان «برگزار شده» مشخص می‌شوند.</p></div></div>
{filters(q_ph="جست‌وجوی رویداد…", groups=[("status", "وضعیت", [("upcoming", "پیش رو"), ("past", "برگزار شده")]), ("type", "نوع رویداد", [(k, t) for k, t, _ in C.EVENT_TYPES])])}
{cards([event_card(e) for e in C.EVENTS])}
      {L.empty("رویدادی با این مشخصات پیدا نشد.", "i-cal", hidden=True, attr=" data-f-empty")}
    </div>
  </section>''',
        section('طراحی و اجرای رویداد برای سازمان‌ها', svc_grid([svc_card(*p) for p in produce]), sid='produce',
                sub='ایده‌پردازی، طراحی مفهوم و اجرای رویداد', head_extra='\n        ' + pill('collaborate.html?topic=events#form', 'درخواست همکاری')),
        cta_band('از رویدادهای بعدی باخبر شوید', 'اطلاع‌رسانی رویدادها از طریق خبرنامه و صفحهٔ اخبار انجام می‌شود.',
                 btn('news.html', 'اخبار و اطلاعیه‌ها') + link('contact.html?topic=events#form', 'تماس با ما')),
    ])
    return dict(path='events.html', title='رویدادها', section='events', body=body,
                desc='رویدادهای برندیمو: همایش، سمینار، کارگاه، نمایشگاه و رویدادهای تخصصی؛ پیش رو و آرشیو.',
                index=[('pages', 'رویدادها', 'همایش، سمینار، کارگاه و نمایشگاه', 'events')])


def event_detail(e):
    def _f(e=e):
        up = e['status'] == 'upcoming'
        t = dict((k, v) for k, v, _ in C.EVENT_TYPES)[e['type']]
        status_b = ('پیش رو', 'b-live', '') if up else ('برگزار شده', 'b-g', '')
        reg = (L.inquiry_form(title='ثبت‌نام / اعلام حضور', submit='ثبت درخواست', fid='event-form') if up else
               f'<div class="panel">{L.badges([("ثبت‌نام بسته شده", "b-g", "i-lock")])}<p class="muted" style="margin-top:10px">این رویداد برگزار شده است. گزارش، تصاویر و ویدئوها در همین صفحه قرار می‌گیرد.</p></div>')
        body = '\n'.join([
            L.page_hero(title=e['title'], lead=e['summary'], trail=[('رویدادها', 'events.html'), (e['title'], None)],
                        art=dict(core=e['icon'], tiles=('i-mic', 'i-users', 'i-camera'), color='orange' if up else 'blue'),
                        chips=L.badges([status_b, (t, '', ''), (L.SAMPLE, 'b-o', '')]),
                        ctas=(btn('#register', 'ثبت‌نام در رویداد') if up else btn('#report', 'گزارش رویداد')) + link('#agenda', 'برنامهٔ رویداد')),
            section('معرفی رویداد', f'''      <div class="two-col">
        <div class="prose"><p>{e["summary"]}</p></div>
        {L.facts([("i-cal", "تاریخ", L.TBA if up else "—"), ("i-clock", "ساعت", L.TBA if up else "—"), ("i-pin", "محل برگزاری", L.TBA if up else "—"), ("i-flag", "نوع رویداد", t)])}
      </div>''', sid='intro'),
            f'''  <section class="section">
    <div class="container grid g-2">
      <section class="panel" aria-labelledby="goal-h"><h2 class="h3" id="goal-h">{icon("i-target")}اهداف رویداد</h2>{lc(["هدف ۱ رویداد (پس از تأیید)", "هدف ۲ رویداد (پس از تأیید)", "هدف ۳ رویداد (پس از تأیید)"])}</section>
      <section class="panel" aria-labelledby="aud-h"><h2 class="h3" id="aud-h">{icon("i-users")}مخاطبان</h2>{lc(["گروه مخاطب ۱ (پس از تأیید)", "گروه مخاطب ۲ (پس از تأیید)"])}</section>
    </div>
  </section>''',
            section('برنامهٔ رویداد', f'<div class="panel">{L.agenda([("بخش ۱", "پذیرش و افتتاحیه", "زمان دقیق پس از اعلام"), ("بخش ۲", "سخنرانی / پنل اصلی", "عنوان پس از تأیید"), ("بخش ۳", "کارگاه یا گفت‌وگو", "عنوان پس از تأیید"), ("بخش ۴", "جمع‌بندی و شبکه‌سازی", "")])}</div>', sid='agenda', badge=ph(L.SAMPLE)),
            section('سخنرانان و مهمانان', L.people(3, 'سخنران'), sid='speakers'),
            section('ثبت‌نام', reg, sid='register'),
            section('حامیان و همکاران', f'<div class="panel">{ph("تنها پس از تأیید درج می‌شود")}<p class="muted" style="margin-top:10px">نام و لوگوی حامیان و همکاران رویداد فقط پس از تأیید رسمی در این بخش منتشر می‌شود.</p></div>', sid='sponsors'),
            section('گالری تصاویر', L.gallery([('i-camera', 'cv-2', 'تصویر ۱'), ('i-users', 'cv-1', 'تصویر ۲'), ('i-mic', 'cv-3', 'تصویر ۳'), ('i-image', 'cv-1', 'تصویر ۴'), ('i-camera', 'cv-2', 'تصویر ۵')]), sid='gallery', badge=ph('تصاویر واقعی جایگزین می‌شود')),
            section('گزارش ویدئویی', f'<div class="grid g-2">{L.video_card("گزارش ویدئویی رویداد")}{L.video_card("تیزر رویداد", cv="cv-3")}</div>', sid='videos'),
            section('نتایج و گزارش رویداد', f'<div class="panel">{ph("پس از برگزاری تکمیل می‌شود") if up else ph("گزارش تأییدشده درج می‌شود")}<p class="muted" style="margin-top:10px">خلاصهٔ دستاوردها و گزارش رویداد پس از برگزاری و تأیید در این بخش منتشر می‌شود.</p></div>', sid='report'),
            related('رویدادهای دیگر', [event_card(x) for x in C.EVENTS if x is not e], 'events.html', 'همهٔ رویدادها'),
        ])
        return dict(path=f'{e["slug"]}.html', title=e['title'], section='events', body=body, og_type='article', desc=e['summary'],
                    index=[('events', e['title'], e['summary'], t + (' upcoming پیش رو' if up else ' past آرشیو'))])
    _f.__name__ = e['slug']
    return _f


for _e in C.EVENTS:
    register(event_detail(_e))


# =================================================================== SERVICES HUB
@register
def services():
    how = [('شناخت نیاز', 'گفت‌وگو برای درک هدف، مخاطب و محدودیت‌ها.'), ('طراحی راهکار', 'پیشنهاد ترکیبی از آموزش، رویداد، رسانه یا فناوری.'),
           ('اجرا', 'اجرای پروژه با تیم متخصص هر حوزه.'), ('تحویل و پیگیری', 'تحویل خروجی، گزارش و پشتیبانی پس از اجرا.')]
    body = '\n'.join([
        L.page_hero(title='خدمات <em>یکپارچهٔ</em> برندیمو', lead='برندیمو ایده‌ها را به تجربه‌های آموزشی، رسانه‌ای، دیجیتال و واقعی تبدیل می‌کند؛ از آموزش و رویداد تا نرم‌افزار، محتوا و طراحی.',
                    trail=[('خدمات', None)], art=dict(core='i-layers', tiles=('i-code', 'i-film', 'i-palette'), color='blue'),
                    ctas=btn('collaborate.html#form', 'شروع همکاری') + link('projects.html', 'پروژه‌ها و تجربه‌ها')),
        section('حوزه‌های فعالیت', svc_grid([svc_card(*a) for a in C.AREAS]), sid='areas', sub='یازده حوزهٔ فعالیت برندیمو'),
        section('چگونه کار می‌کنیم', L.steps(how), sid='how', badge=ph(L.DRAFT)),
        cta_band('پروژه‌ای در ذهن دارید؟', 'نیاز خود را شرح دهید تا ترکیب مناسب خدمات را پیشنهاد کنیم.',
                 btn('collaborate.html#form', 'ثبت درخواست همکاری') + link('contact.html', 'تماس با ما')),
    ])
    return dict(path='services.html', title='خدمات', section='services', body=body,
                desc='خدمات برندیمو: آموزش، بوت‌کمپ، رویداد، تولید برنامه، نرم‌افزار، محصولات دیجیتال، محتوا، طراحی گرافیک و ویدئو.',
                index=[('services', 'همهٔ خدمات برندیمو', 'حوزه‌های فعالیت و راهکارهای سازمانی', 'services')] +
                      [('services', t, d, '') for _, t, d, _h in C.AREAS])


def service_page(*, path, title, h1, lead, trail_label, art, subs, process=None, process_badge=L.DRAFT, extra='', topic, gallery_title=None,
                 videos=False, proj_cat=None, desc, form=True):
    parts = [
        L.page_hero(title=h1, lead=lead, trail=[('خدمات', 'services.html'), (trail_label, None)], art=art,
                    ctas=btn('#form', 'ثبت درخواست پروژه') + link(f'projects.html?cat={proj_cat}#list' if proj_cat else 'projects.html', 'نمونه پروژه‌ها')),
        section('خدمات این حوزه', svc_grid([svc_card(*s) for s in subs]), sid='services'),
    ]
    if process:
        parts.append(section('فرایند کار', L.steps(process), sid='process', badge=ph(process_badge)))
    if extra:
        parts.append(extra)
    if gallery_title:
        parts.append(section(gallery_title, L.gallery([('i-image', 'cv-2', 'نمونه‌کار ۱'), ('i-palette', 'cv-3', 'نمونه‌کار ۲'), ('i-pen', 'cv-1', 'نمونه‌کار ۳'),
                                                       ('i-camera', 'cv-2', 'نمونه‌کار ۴'), ('i-image', 'cv-3', 'نمونه‌کار ۵')]),
                             sid='gallery', badge=ph('نمونه‌کارهای واقعی جایگزین می‌شود')))
    if videos:
        parts.append(section('نمونه ویدئوها', f'<div class="grid g-3">{L.video_card("نمونه ویدئو ۱")}{L.video_card("نمونه ویدئو ۲", cv="cv-3")}{L.video_card("نمونه ویدئو ۳", cv="cv-1")}</div>',
                             sid='videos'))
    proj = [p for p in C.PROJECTS if p['cat'] == proj_cat]
    parts.append(section('پروژه‌های منتخب', cards([project_card(p) for p in proj]) if proj else
                         L.empty('پروژه‌های منتخب این حوزه پس از تأیید در این بخش نمایش داده می‌شوند.', 'i-folder'),
                         sid='projects', head_extra='\n        ' + pill('projects.html', 'همهٔ پروژه‌ها')))
    if form:
        parts.append(f'''  <section class="section" id="form" aria-label="فرم درخواست">
    <div class="container">
      {L.inquiry_form(title="فرم درخواست پروژه", fid="project-form").replace('data-endpoint=""', f'data-endpoint="" data-preset="{topic}"')}
    </div>
  </section>''')
    return dict(path=path, title=title, section='services', body='\n'.join(parts), desc=desc,
                index=[('services', title, lead, ' '.join(s[1] for s in subs))])


@register
def program_production():
    return service_page(
        path='program-production.html', title='طراحی و تولید برنامه', trail_label='تولید برنامه', topic='program', proj_cat='program',
        h1='طراحی و <em>تولید برنامه</em>', lead='از ایده و طراحی مفهوم تا نگارش، ضبط و پس‌تولید؛ تولید برنامه‌های آموزشی، گفت‌وگومحور و تخصصی برای سازمان‌ها و رسانه‌ها.',
        art=dict(core='i-tv', tiles=('i-mic', 'i-camera', 'i-pen')),
        subs=[('i-spark', 'ایده‌پردازی و طراحی مفهوم', 'تعریف ایده، قالب و لحن برنامه.'), ('i-list', 'طراحی برنامه', 'ساختار قسمت‌ها و مسیر روایت.'),
              ('i-grad', 'برنامه‌های آموزشی', 'تولید برنامه با هدف انتقال دانش و مهارت.'), ('i-mic', 'برنامه‌های مصاحبه‌محور', 'گفت‌وگو با متخصصان و چهره‌های حوزه.'),
              ('i-users', 'تاک‌شو', 'برنامه‌های گفت‌وگومحور چندنفره.'), ('i-briefcase', 'برنامه‌های تخصصی و صنعتی', 'محتوای حرفه‌ای برای مخاطب تخصصی.'),
              ('i-film', 'تولید ویدئویی برنامه', 'تصویربرداری و تولید نسخهٔ ویدئویی.'), ('i-cal', 'برنامه‌ریزی تولید', 'زمان‌بندی، منابع و هماهنگی تولید.'),
              ('i-pen', 'فیلم‌نامه و محتوا', 'نگارش متن، سؤالات و محتوای برنامه.'), ('i-video', 'ضبط و پس‌تولید', 'ضبط، تدوین، صدا و گرافیک نهایی.')],
        process=[('ایده و مفهوم', 'شناخت هدف و مخاطب و طراحی ایدهٔ برنامه.'), ('پیش‌تولید', 'فیلم‌نامه، برنامه‌ریزی و آماده‌سازی.'),
                 ('تولید', 'ضبط برنامه در استودیو یا لوکیشن.'), ('پس‌تولید', 'تدوین، صداگذاری و گرافیک.'), ('انتشار', 'تحویل نسخه‌های نهایی برای انتشار.')],
        videos=True, desc='طراحی و تولید برنامه: ایده‌پردازی، برنامه‌های آموزشی، مصاحبه، تاک‌شو، فیلم‌نامه، ضبط و پس‌تولید.')


@register
def software():
    process_panel = section('فرایند توسعه و فناوری‌ها', f'''      <div class="panel two-col">
        <div class="prose"><p>فرایند توسعه، فناوری‌ها و ابزارهای مورد استفاده پس از تأیید تیم فنی در این بخش معرفی می‌شود.</p></div>
        <div>{ph("پس از تأیید منتشر می‌شود")}</div>
      </div>''', sid='process')
    return service_page(
        path='software.html', title='توسعهٔ نرم‌افزار و برنامه‌نویسی', trail_label='توسعهٔ نرم‌افزار', topic='software', proj_cat='software',
        h1='توسعهٔ <em>نرم‌افزار</em> و برنامه‌نویسی', lead='طراحی و توسعهٔ وب‌سایت، وب‌اپلیکیشن، پلتفرم‌های دیجیتال و نرم‌افزارهای سفارشی با تمرکز بر تجربهٔ کاربری و نیاز واقعی کسب‌وکار.',
        art=dict(core='i-code', tiles=('i-monitor', 'i-layers', 'i-box'), color='blue'),
        subs=[('i-monitor', 'طراحی و توسعهٔ وب‌سایت', 'وب‌سایت‌های سازمانی، معرفی و محتوامحور.'), ('i-code', 'وب‌اپلیکیشن', 'سامانه‌های تحت وب برای فرایندهای کسب‌وکار.'),
              ('i-layers', 'پلتفرم‌های دیجیتال', 'پلتفرم‌های آموزشی، رویدادی و خدماتی.'), ('i-gear', 'نرم‌افزار سفارشی', 'راهکار اختصاصی متناسب با نیاز سازمان.'),
              ('i-box', 'توسعهٔ محصول', 'همراهی از ایده تا محصول قابل عرضه.'), ('i-wand', 'طراحی UI/UX', 'طراحی رابط و تجربهٔ کاربری.')],
        extra=process_panel, desc='توسعهٔ نرم‌افزار برندیمو: وب‌سایت، وب‌اپلیکیشن، پلتفرم دیجیتال، نرم‌افزار سفارشی، توسعهٔ محصول و UI/UX.')


@register
def content_production():
    return service_page(
        path='content-production.html', title='تولید محتوا و رسانه', trail_label='تولید محتوا و رسانه', topic='content', proj_cat='content',
        h1='تولید <em>محتوا</em> و رسانه', lead='محتوای راهبردی، آموزشی و سازمانی؛ از برنامه‌ریزی و استراتژی رسانه تا تولید ویدئو، عکس، مستند و کمپین‌های خلاق.',
        art=dict(core='i-pen', tiles=('i-camera', 'i-megaphone', 'i-video')),
        subs=[('i-target', 'تولید محتوای راهبردی', 'محتوا بر اساس هدف و پیام برند.'), ('i-grad', 'محتوای آموزشی', 'محتوای مناسب یادگیری و آموزش.'),
              ('i-building', 'محتوای سازمانی', 'معرفی سازمان، گزارش و ارتباطات داخلی.'), ('i-chat', 'محتوای شبکه‌های اجتماعی', 'پست، استوری و محتوای کوتاه.'),
              ('i-video', 'تولید ویدئو', 'ویدئوهای معرفی، آموزشی و گزارشی.'), ('i-camera', 'عکاسی', 'عکاسی رویداد، محصول و سازمانی.'),
              ('i-mic', 'مصاحبه و مستند', 'تولید مصاحبه و روایت مستند.'), ('i-megaphone', 'کمپین‌های خلاق', 'ایده و اجرای کمپین‌های محتوایی.'),
              ('i-compass', 'استراتژی رسانه', 'تعیین کانال‌ها، لحن و تقویم محتوا.'), ('i-list', 'برنامه‌ریزی و اجرای محتوا', 'تقویم محتوا و اجرای منظم.')],
        process=[('شناخت برند و هدف', 'بررسی پیام، مخاطب و کانال‌ها.'), ('استراتژی و تقویم', 'برنامهٔ محتوا و قالب‌ها.'),
                 ('تولید', 'نگارش، عکاسی، فیلم‌برداری و طراحی.'), ('انتشار و ارزیابی', 'انتشار و بازبینی بر اساس بازخورد.')],
        gallery_title='نمونه‌کارها', desc='تولید محتوا و رسانه: محتوای راهبردی، آموزشی، سازمانی، شبکه‌های اجتماعی، ویدئو، عکاسی و کمپین‌های خلاق.')


@register
def graphic_design():
    return service_page(
        path='graphic-design.html', title='طراحی گرافیک', trail_label='طراحی گرافیک', topic='design', proj_cat='design',
        h1='طراحی <em>گرافیک</em> و ارتباط بصری', lead='هویت بصری، طراحی سازمانی و تبلیغاتی، هویت رویداد، پوستر، بنر و طراحی کمپین‌های دیجیتال با زبان بصری یکپارچه.',
        art=dict(core='i-palette', tiles=('i-pen', 'i-image', 'i-star')),
        subs=[('i-star', 'هویت برند و ارتباط بصری', 'لوگو، رنگ، تایپوگرافی و راهنمای برند.'), ('i-building', 'طراحی سازمانی', 'اوراق اداری و اقلام سازمانی.'),
              ('i-megaphone', 'گرافیک تبلیغاتی', 'طراحی آگهی و اقلام تبلیغاتی.'), ('i-flag', 'هویت بصری رویداد', 'طراحی یکپارچه برای رویدادها.'),
              ('i-image', 'پوستر و بنر', 'طراحی چاپی و محیطی.'), ('i-monitor', 'طراحی کمپین دیجیتال', 'بنر و محتوای بصری دیجیتال.'),
              ('i-book', 'ارائه و نشریه', 'طراحی پرزنتیشن، کاتالوگ و نشریه.')],
        process=[('بریف و شناخت', 'دریافت نیاز و بررسی برند.'), ('ایده و طرح اولیه', 'ارائهٔ مسیرهای طراحی.'), ('توسعه و اصلاح', 'تکمیل طرح بر اساس بازخورد.'), ('تحویل فایل‌ها', 'خروجی‌های نهایی برای چاپ و دیجیتال.')],
        gallery_title='گالری نمونه‌کارها', desc='طراحی گرافیک برندیمو: هویت برند، طراحی سازمانی و تبلیغاتی، هویت رویداد، پوستر، بنر و کمپین دیجیتال.')


@register
def video_motion():
    return service_page(
        path='video-motion.html', title='ویدئو، تیزر و موشن', trail_label='ویدئو، تیزر و موشن', topic='video', proj_cat='content',
        h1='ویدئو، تیزر و <em>موشن‌گرافیک</em>', lead='ویدئوهای تبلیغاتی، تیزر رویداد، موشن‌گرافیک، انیمیشن توضیحی و ویدئوهای آموزشی با روایت بصری اثرگذار.',
        art=dict(core='i-film', tiles=('i-video', 'i-wand', 'i-camera'), color='blue'),
        subs=[('i-megaphone', 'ویدئوی تبلیغاتی', 'معرفی محصول، خدمت یا برند.'), ('i-flag', 'تیزر رویداد', 'تیزر پیش و پس از رویداد.'),
              ('i-wand', 'موشن‌گرافیک', 'گرافیک متحرک برای پیام‌های کوتاه.'), ('i-spark', 'انیمیشن توضیحی', 'توضیح ساده و جذاب یک مفهوم.'),
              ('i-video', 'تبلیغات ویدئویی', 'نسخه‌های مناسب پلتفرم‌های مختلف.'), ('i-grad', 'ویدئوی آموزشی', 'ویدئو برای دوره‌ها و آموزش سازمانی.'),
              ('i-book', 'روایت بصری', 'داستان‌گویی تصویری برای برندها.')],
        process=[('ایده و سناریو', 'تعریف پیام و نگارش سناریو.'), ('استوری‌بورد', 'طراحی قاب‌ها و سبک بصری.'), ('تولید', 'فیلم‌برداری یا ساخت انیمیشن.'), ('تدوین و تحویل', 'صدا، رنگ و نسخه‌های نهایی.')],
        videos=True, desc='ویدئو، تیزر و موشن‌گرافیک: ویدئوی تبلیغاتی، تیزر رویداد، انیمیشن توضیحی، ویدئوی آموزشی و روایت بصری.')


# =================================================================== PRODUCTS
def product_card(p):
    return post_card(href=f'{p["slug"]}.html', title=p['title'], text=p['summary'], ic=p['icon'], cv=p['cv'],
                     badge_items=[(dict((k, v) for k, v, _ in C.PRODUCT_CATS)[p['cat']], '', ''), ('وضعیت: اعلام نشده', 'b-o', '')],
                     data=f'data-cat="{p["cat"]}"', more='جزئیات محصول')


@register
def products():
    body = '\n'.join([
        L.page_hero(title='محصولات و <em>راهکارهای دیجیتال</em>', lead='پلتفرم‌ها و راهکارهای دیجیتال برندیمو برای یادگیری، اشتغال و نیازهای سازمانی.',
                    trail=[('محصولات', None)], art=dict(core='i-box', tiles=('i-layers', 'i-briefcase', 'i-monitor'), color='blue'),
                    ctas=btn('#list', 'مشاهدهٔ محصولات') + link('contact.html?topic=products#form', 'درخواست دمو یا مشاوره')),
        section('معرفی', '''      <div class="prose" style="max-width:820px"><p>برندیمو در کنار آموزش و رسانه، محصولات و پلتفرم‌های دیجیتال را برای حل نیازهای واقعی طراحی و توسعه می‌دهد. وضعیت هر محصول (در حال توسعه، آزمایشی یا فعال) فقط پس از تأیید در صفحهٔ آن اعلام می‌شود.</p></div>''', sid='intro'),
        section('دسته‌بندی محصولات', svc_grid([svc_card(i, t, 'مشاهدهٔ محصولات این دسته.', f'products.html?cat={k}#list') for k, t, i in C.PRODUCT_CATS]), sid='cats'),
        f'''  <section class="section" id="list" aria-labelledby="list-title">
    <div class="container" data-filter-scope>
      <div class="section-head"><div><h2 class="section-title" id="list-title">محصولات</h2></div></div>
{filters(q_ph="جست‌وجوی محصول…", groups=[("cat", "دسته‌بندی", [(k, t) for k, t, _ in C.PRODUCT_CATS])])}
{cards([product_card(p) for p in C.PRODUCTS])}
      {L.empty("محصولی در این دسته ثبت نشده است.", "i-box", hidden=True, attr=" data-f-empty")}
    </div>
  </section>''',
        cta_band('به راهکار دیجیتال نیاز دارید؟', 'برای دریافت دمو، اطلاعات دسترسی یا توسعهٔ راهکار اختصاصی با ما در تماس باشید.',
                 btn('contact.html?topic=products#form', 'درخواست اطلاعات') + link('software.html', 'توسعهٔ نرم‌افزار سفارشی')),
    ])
    return dict(path='products.html', title='محصولات دیجیتال', section='products', body=body,
                desc='محصولات و پلتفرم‌های دیجیتال برندیمو برای یادگیری، اشتغال و سازمان‌ها.',
                index=[('pages', 'محصولات دیجیتال', 'پلتفرم‌ها و راهکارهای دیجیتال', 'products')])


def product_detail(p):
    def _f(p=p):
        body = '\n'.join([
            L.page_hero(title=p['title'], lead=p['summary'], trail=[('محصولات', 'products.html'), (p['title'], None)],
                        art=dict(core=p['icon'], tiles=('i-monitor', 'i-layers', 'i-gear'), color='blue'),
                        chips=L.badges([('وضعیت: اعلام نشده', 'b-o', ''), (L.SAMPLE, 'b-o', '')]),
                        ctas=btn('#access', 'درخواست دسترسی / اطلاعات') + link('#features', 'ویژگی‌ها')),
            section('معرفی محصول', f'<div class="panel prose"><p>{p["summary"]}</p><p>{ph("توضیح محصول پس از تأیید درج می‌شود")}</p></div>', sid='intro'),
            section('ویژگی‌ها', svc_grid([svc_card('i-check', f'ویژگی {fa(i)}', 'شرح ویژگی پس از تأیید.') for i in range(1, 4)]), sid='features', badge=ph('ویژگی‌های تأییدشده جایگزین می‌شود')),
            section('تصاویر محصول', L.gallery([('i-monitor', 'cv-2', 'تصویر صفحهٔ ۱'), ('i-layers', 'cv-1', 'تصویر صفحهٔ ۲'), ('i-image', 'cv-2', 'تصویر صفحهٔ ۳'), ('i-box', 'cv-1', 'تصویر صفحهٔ ۴'), ('i-gear', 'cv-3', 'تصویر صفحهٔ ۵')]), sid='screens', badge=ph('اسکرین‌شات واقعی جایگزین می‌شود')),
            section('موارد استفاده', svc_grid([svc_card('i-users', 'یادگیرندگان', 'مورد استفاده پس از تأیید.'), svc_card('i-building', 'سازمان‌ها', 'مورد استفاده پس از تأیید.'), svc_card('i-briefcase', 'کارجویان و کارفرمایان', 'مورد استفاده پس از تأیید.')]), sid='uses'),
            f'''  <section class="section" id="access" aria-label="درخواست دسترسی">
    <div class="container">
      {L.inquiry_form(title="درخواست دسترسی یا اطلاعات محصول", fid="product-form").replace('data-endpoint=""', 'data-endpoint="" data-preset="products"')}
    </div>
  </section>''',
        ])
        return dict(path=f'{p["slug"]}.html', title=p['title'], section='products', body=body, desc=p['summary'], og_type='article',
                    index=[('products', p['title'], p['summary'], 'product')])
    _f.__name__ = p['slug']
    return _f


for _p in C.PRODUCTS:
    register(product_detail(_p))


# =================================================================== MEDIA HUB / PODCAST / NEWS
def news_card(n, data=True):
    cat = dict(C.NEWS_CATS)[n['cat']]
    return post_card(href=f'{n["slug"]}.html', title=n['title'], text=C.NEWS_SUMMARY, ic=n['icon'], cv=n['cv'],
                     badge_items=[(cat, '', ''), (L.SAMPLE, 'b-o', '')], foot=f'{icon("i-cal")} تاریخ انتشار: —',
                     data=f'data-cat="{n["cat"]}"' if data else '', more='ادامهٔ خبر')


def episode_card(e, data=True):
    cat = dict(C.POD_CATS)[e['cat']]
    return post_card(href=f'{e["slug"]}.html', title=e['title'], text='توضیح کوتاه قسمت پس از انتشار درج می‌شود.', ic='i-headphones', cv=e['cv'],
                     badge_items=[(f'قسمت {fa(e["n"])}', '', 'i-mic'), (cat, '', ''), (L.SAMPLE, 'b-o', '')], play=True,
                     foot=f'{icon("i-clock")} مدت: —', data=f'data-cat="{e["cat"]}"' if data else '', more='شنیدن قسمت')


@register
def media():
    body = '\n'.join([
        L.page_hero(title='رسانه و <em>پادکست</em>', lead='پادکست، اخبار، ویدئو و محتوای تخصصی برندیمو در یک مرکز رسانه‌ای.',
                    trail=[('رسانه و پادکست', None)], art=dict(core='i-playsq', tiles=('i-headphones', 'i-news', 'i-film')),
                    ctas=btn('podcast.html', 'پادکست برندیمو') + link('news.html', 'اخبار و اطلاعیه‌ها')),
        section('بخش‌های رسانه', svc_grid([svc_card('i-headphones', 'پادکست', 'گفت‌وگوهای تخصصی دربارهٔ مسیر شغلی، فناوری و کسب‌وکار.', 'podcast.html'),
                                          svc_card('i-news', 'اخبار و اطلاعیه‌ها', 'اطلاعیه‌ها، گزارش رویدادها و اخبار مجموعه.', 'news.html'),
                                          svc_card('i-film', 'ویدئو و موشن', 'نمونه ویدئوها، تیزرها و موشن‌گرافیک.', 'video-motion.html'),
                                          svc_card('i-pen', 'تولید محتوا', 'خدمات تولید محتوا و رسانه برای برندها.', 'content-production.html')], 4), sid='hub'),
        related('تازه‌ترین قسمت‌های پادکست', [episode_card(e, False) for e in C.EPISODES], 'podcast.html', 'همهٔ قسمت‌ها'),
        related('آخرین اخبار', [news_card(n, False) for n in C.NEWS], 'news.html', 'همهٔ اخبار'),
    ])
    return dict(path='media.html', title='رسانه و پادکست', section='media', body=body,
                desc='مرکز رسانهٔ برندیمو: پادکست، اخبار، ویدئو و محتوای تخصصی.',
                index=[('pages', 'رسانه و پادکست', 'مرکز رسانهٔ برندیمو', 'media')])


@register
def podcast():
    feat = C.EPISODES[0]
    body = '\n'.join([
        L.page_hero(title='پادکست <em>برندیمو</em>', lead='گفت‌وگوهای تخصصی دربارهٔ یادگیری، مسیر شغلی، فناوری و کسب‌وکار.',
                    trail=[('رسانه و پادکست', 'media.html'), ('پادکست', None)], art=dict(core='i-headphones', tiles=('i-mic', 'i-play', 'i-chat'), color='blue'),
                    ctas=btn('#list', 'فهرست قسمت‌ها') + link('#subscribe', 'دنبال‌کردن پادکست')),
        section('قسمت ویژه', f'''      <div class="panel two-col" style="align-items:center">
        {L.cover("i-headphones", feat["cv"], play=True).replace('class="art-cover', 'style="border-radius:var(--radius-card)" class="art-cover')}
        <div>
          {L.badges([(f"قسمت {fa(feat['n'])}", "", "i-mic"), (L.SAMPLE, "b-o", "")])}
          <h3 class="h3" style="margin-top:10px">{feat["title"]}</h3>
          <p class="muted">توضیح قسمت ویژه پس از انتشار درج می‌شود.</p>
          <div class="hero-cta" style="margin-top:16px">{btn(feat["slug"] + ".html", "شنیدن قسمت", size="")}</div>
        </div>
      </div>''', sid='featured'),
        f'''  <section class="section" id="list" aria-labelledby="list-title">
    <div class="container" data-filter-scope>
      <div class="section-head"><div><h2 class="section-title" id="list-title">همهٔ قسمت‌ها</h2></div></div>
{filters(q_ph="جست‌وجوی قسمت…", groups=[("cat", "دسته‌بندی", C.POD_CATS)])}
{cards([episode_card(e) for e in C.EPISODES])}
      {L.empty("قسمتی با این مشخصات پیدا نشد.", "i-headphones", hidden=True, attr=" data-f-empty")}
    </div>
  </section>''',
        section('دنبال‌کردن پادکست', f'<div class="panel">{ph("لینک پلتفرم‌های پادکست پس از تأیید درج می‌شود")}<p class="muted" style="margin-top:10px">پیوند پادکست در پلتفرم‌های شنیداری پس از انتشار رسمی در این بخش قرار می‌گیرد.</p></div>', sid='subscribe'),
    ])
    return dict(path='podcast.html', title='پادکست', section='media', body=body,
                desc='پادکست برندیمو: گفت‌وگوهای تخصصی دربارهٔ مسیر شغلی، فناوری و کسب‌وکار.',
                index=[('pages', 'پادکست برندیمو', 'قسمت‌ها و دسته‌بندی‌ها', 'podcast')])


def episode_detail(e):
    def _f(e=e):
        cat = dict(C.POD_CATS)[e['cat']]
        body = '\n'.join([
            L.page_hero(title=e['title'], lead='توضیح کوتاه این قسمت پس از انتشار درج می‌شود.',
                        trail=[('رسانه و پادکست', 'media.html'), ('پادکست', 'podcast.html'), (e['title'], None)],
                        art=dict(core='i-headphones', tiles=('i-mic', 'i-play', 'i-chat'), color='blue'),
                        chips=L.badges([(f'قسمت {fa(e["n"])}', '', 'i-mic'), (cat, '', ''), (L.SAMPLE, 'b-o', '')])),
            section('شنیدن قسمت', L.audio_box(), sid='player'),
            section('دربارهٔ این قسمت', f'<div class="panel prose"><p>{ph("توضیحات قسمت")}</p><p>شرح کامل موضوع، مهمانان و نکات کلیدی این قسمت پس از انتشار در این بخش قرار می‌گیرد.</p></div>', sid='about'),
            related('قسمت‌های دیگر', [episode_card(x, False) for x in C.EPISODES if x is not e], 'podcast.html', 'همهٔ قسمت‌ها'),
        ])
        return dict(path=f'{e["slug"]}.html', title=e['title'], section='media', body=body, og_type='article',
                    desc=f'{e["title"]} — پادکست برندیمو', index=[('podcast', e['title'], 'قسمت ' + fa(e['n']) + ' پادکست برندیمو', cat + ' podcast')])
    _f.__name__ = e['slug']
    return _f


for _ep in C.EPISODES:
    register(episode_detail(_ep))


@register
def news():
    body = '\n'.join([
        L.page_hero(title='اخبار و <em>اطلاعیه‌ها</em>', lead='اطلاعیه‌ها، اخبار مجموعه، اخبار آموزشی، گزارش رویدادها و اعلام همکاری‌ها.',
                    trail=[('رسانه و پادکست', 'media.html'), ('اخبار', None)], compact=True),
        f'''  <section class="section" id="list" aria-label="فهرست اخبار">
    <div class="container" data-filter-scope>
{filters(q_ph="جست‌وجوی خبر…", groups=[("cat", "دسته‌بندی", C.NEWS_CATS)])}
{cards([news_card(n) for n in C.NEWS])}
      {L.empty("خبری در این دسته منتشر نشده است.", "i-news", hidden=True, attr=" data-f-empty")}
    </div>
  </section>''',
    ])
    return dict(path='news.html', title='اخبار و اطلاعیه‌ها', section='media', body=body,
                desc='اخبار، اطلاعیه‌ها و گزارش‌های برندیمو با امکان جست‌وجو و فیلتر بر اساس دسته.',
                index=[('pages', 'اخبار و اطلاعیه‌ها', 'آخرین اخبار و اطلاعیه‌ها', 'news')])


def news_detail(n):
    def _f(n=n):
        cat = dict(C.NEWS_CATS)[n['cat']]
        body = '\n'.join([
            L.page_hero(title=n['title'], lead=C.NEWS_SUMMARY, trail=[('رسانه و پادکست', 'media.html'), ('اخبار', 'news.html'), (n['title'], None)],
                        compact=True, chips=L.badges([(cat, '', ''), ('تاریخ انتشار: —', 'b-g', 'i-cal'), (L.SAMPLE, 'b-o', '')])),
            f'''  <section class="section">
    <div class="container" style="max-width:860px">
      <article class="stack">
        <div class="art-cover {n["cv"]}" style="border-radius:var(--radius-card);aspect-ratio:16/8"><span class="tile">{icon(n["icon"])}</span></div>
        <div class="prose">
          <p>{ph("متن کامل خبر")}</p>
          <p>این صفحه قالب نمایش خبر است. متن کامل خبر، نقل‌قول‌ها، تصاویر و پیوندهای مرتبط از پنل مدیریت محتوا در این بخش منتشر می‌شود.</p>
          <h2>میان‌تیتر نمونه</h2>
          <p>بخش‌های بلندتر خبر با میان‌تیتر از هم جدا می‌شوند تا خواندن متن ساده‌تر شود.</p>
        </div>
        {L.gallery([("i-image", "cv-2", "تصویر مرتبط ۱"), ("i-camera", "cv-1", "تصویر مرتبط ۲"), ("i-image", "cv-3", "تصویر مرتبط ۳")])}
      </article>
    </div>
  </section>''',
            related('اخبار مرتبط', [news_card(x, False) for x in C.NEWS if x is not n], 'news.html', 'همهٔ اخبار'),
        ])
        return dict(path=f'{n["slug"]}.html', title=n['title'], section='media', body=body, og_type='article', desc=C.NEWS_SUMMARY,
                    index=[('news', n['title'], C.NEWS_SUMMARY, cat + ' news')])
    _f.__name__ = n['slug']
    return _f


for _n in C.NEWS:
    register(news_detail(_n))


# =================================================================== PROJECTS
def project_card(p, data=True):
    cat = dict((k, v) for k, v, _ in C.PROJECT_CATS)[p['cat']]
    return post_card(href=f'{p["slug"]}.html', title=p['title'], text='معرفی کوتاه پروژه پس از تأیید درج می‌شود.', ic=p['icon'], cv=p['cv'],
                     badge_items=[(cat, '', ''), (L.SAMPLE, 'b-o', '')], data=f'data-cat="{p["cat"]}"' if data else '', more='مطالعهٔ پروژه')


@register
def projects():
    body = '\n'.join([
        L.page_hero(title='پروژه‌ها و <em>تجربه‌ها</em>', lead='پروژه‌ها و تجربه‌های برندیمو در آموزش، بوت‌کمپ، رویداد، تولید برنامه، محتوا، نرم‌افزار و طراحی.',
                    trail=[('درباره ما', 'about.html'), ('پروژه‌ها', None)], art=dict(core='i-folder', tiles=('i-grad', 'i-cal', 'i-code')),
                    ctas=btn('#list', 'مشاهدهٔ پروژه‌ها') + link('collaborate.html#form', 'شروع پروژهٔ جدید')),
        f'''  <section class="section" id="list" aria-labelledby="list-title">
    <div class="container" data-filter-scope>
      <div class="section-head"><div><h2 class="section-title" id="list-title">نمونه پروژه‌ها</h2><p class="section-sub">فقط پروژه‌ها، ارقام و اطلاعات تأییدشده منتشر می‌شود.</p></div></div>
{filters(q_ph="جست‌وجوی پروژه…", groups=[("cat", "حوزه", [(k, t) for k, t, _ in C.PROJECT_CATS])])}
{cards([project_card(p) for p in C.PROJECTS])}
      {L.empty("پروژه‌ای در این حوزه ثبت نشده است.", "i-folder", hidden=True, attr=" data-f-empty")}
    </div>
  </section>''',
        cta_band('پروژهٔ بعدی را با هم بسازیم', 'ایده یا نیاز خود را با ما در میان بگذارید.',
                 btn('collaborate.html#form', 'درخواست همکاری') + link('services.html', 'خدمات برندیمو')),
    ])
    return dict(path='projects.html', title='پروژه‌ها و تجربه‌ها', section='about', body=body,
                desc='پروژه‌ها و تجربه‌های برندیمو در آموزش، رویداد، تولید برنامه، محتوا، نرم‌افزار و طراحی.',
                index=[('pages', 'پروژه‌ها و تجربه‌ها', 'نمونه پروژه‌ها و کیس‌استادی‌ها', 'projects portfolio')])


def project_detail(p):
    def _f(p=p):
        cat = dict((k, v) for k, v, _ in C.PROJECT_CATS)[p['cat']]
        blocks = [('i-book', 'معرفی پروژه'), ('i-alert', 'زمینه و چالش'), ('i-target', 'اهداف'), ('i-compass', 'راهبرد و رویکرد'), ('i-list', 'فرایند اجرا')]
        inner = ''.join(f'<section class="panel"><h2 class="h3">{icon(i)}{t}</h2><p class="muted">{ph("در انتظار اطلاعات تأییدشده")}</p></section>' for i, t in blocks)
        body = '\n'.join([
            L.page_hero(title=p['title'], lead='قالب کیس‌استادی پروژه؛ اطلاعات واقعی و تأییدشدهٔ پروژه جایگزین این متن می‌شود.',
                        trail=[('درباره ما', 'about.html'), ('پروژه‌ها', 'projects.html'), (p['title'], None)],
                        art=dict(core=p['icon'], tiles=('i-target', 'i-list', 'i-check')), chips=L.badges([(cat, '', ''), (L.SAMPLE, 'b-o', '')])),
            f'''  <section class="section"><div class="container stack">{inner}</div></section>''',
            section('مستندات تصویری', L.gallery([('i-image', p['cv'], 'تصویر ۱'), ('i-camera', 'cv-1', 'تصویر ۲'), ('i-image', 'cv-3', 'تصویر ۳'), ('i-film', 'cv-2', 'تصویر ۴'), ('i-image', 'cv-1', 'تصویر ۵')]), sid='visuals', badge=ph('تصاویر واقعی جایگزین می‌شود')),
            section('خروجی‌ها و نتایج', f'<div class="panel">{ph("فقط ارقام و نتایج تأییدشده")}<p class="muted" style="margin-top:10px">خروجی‌ها و دستاوردهای پروژه تنها بر اساس اطلاعات تأییدشده درج می‌شود.</p></div>', sid='outcomes'),
            related('پروژه‌های دیگر', [project_card(x, False) for x in C.PROJECTS if x is not p], 'projects.html', 'همهٔ پروژه‌ها'),
        ])
        return dict(path=f'{p["slug"]}.html', title=p['title'], section='about', body=body, og_type='article',
                    desc='کیس‌استادی پروژهٔ برندیمو', index=[('projects', p['title'], 'کیس‌استادی ' + cat, cat + ' project')])
    _f.__name__ = p['slug']
    return _f


for _pr in C.PROJECTS:
    register(project_detail(_pr))


# =================================================================== ABOUT
@register
def about():
    values = [('i-target', 'کاربردی‌بودن', 'هر برنامه باید به نتیجه‌ای واقعی منجر شود.'), ('i-heart', 'کیفیت و دقت', 'توجه به جزئیات در طراحی و اجرا.'),
              ('i-users', 'همکاری', 'کار تیمی با مخاطبان، سازمان‌ها و متخصصان.'), ('i-spark', 'نوآوری', 'استفاده از ایده‌ها و ابزارهای تازه.')]
    method = [('شنیدن', 'شناخت دقیق نیاز و مخاطب.'), ('طراحی', 'تبدیل نیاز به ایده و برنامهٔ اجرایی.'), ('اجرا', 'اجرای منسجم با تیم‌های تخصصی.'), ('سنجش', 'بازبینی نتیجه و بهبود مستمر.')]
    body = '\n'.join([
        L.page_hero(title='دربارهٔ <em>برندیمو</em>', lead='برندیمو مجموعه‌ای یکپارچه است که ایده‌ها را به تجربه‌های آموزشی، رسانه‌ای، دیجیتال و واقعی تبدیل می‌کند.',
                    trail=[('درباره ما', None)], art=dict(core='i-spark', tiles=('i-grad', 'i-cal', 'i-code')),
                    ctas=btn('collaborate.html#form', 'همکاری با برندیمو') + link('projects.html', 'پروژه‌ها و تجربه‌ها')),
        section('برندیمو چیست؟', '''      <div class="prose" style="max-width:860px">
        <p>برندیمو فقط یک آکادمی یا برگزارکنندهٔ رویداد نیست؛ مجموعه‌ای است که آموزش و توسعهٔ مهارت، رویداد و همایش، تولید برنامه و رسانه، توسعهٔ نرم‌افزار و محصولات دیجیتال، تولید محتوا، طراحی گرافیک و ویدئو را در کنار هم ارائه می‌دهد.</p>
        <p>این ترکیب به ما امکان می‌دهد برای یک نیاز، راهکاری کامل طراحی کنیم؛ از ایده تا اجرا.</p>
      </div>''', sid='intro'),
        section('داستان برند', f'<div class="panel prose"><p>{ph("داستان برند پس از تأیید درج می‌شود")}</p><p>روایت شکل‌گیری برندیمو، مسیر رشد و نقاط عطف آن پس از تأیید مدیریت در این بخش منتشر می‌شود.</p></div>', sid='story'),
        f'''  <section class="section" aria-label="مأموریت و چشم‌انداز">
    <div class="container grid g-2">
      <section class="panel"><h2 class="h3">{icon("i-compass")}مأموریت {ph(L.DRAFT)}</h2><p class="muted">ایجاد مسیرهای یادگیری و تجربه‌های کاربردی که افراد و سازمان‌ها را برای آینده آماده کند.</p></section>
      <section class="panel"><h2 class="h3">{icon("i-eye")}چشم‌انداز {ph(L.DRAFT)}</h2><p class="muted">آینده‌ای بهتر با آموزش و نوآوری؛ جایی که یادگیری به تجربه‌ای ماندگار تبدیل می‌شود.</p></section>
    </div>
  </section>''',
        section('ارزش‌ها', svc_grid([svc_card(*v) for v in values], 4), sid='values', badge=ph(L.DRAFT)),
        section('حوزه‌های فعالیت', svc_grid([svc_card(*a) for a in C.AREAS]), sid='areas'),
        section('روش کار', L.steps(method), sid='method', badge=ph(L.DRAFT)),
        section('رویکرد صنعتی', '''      <div class="panel prose"><p>برنامه‌های برندیمو با نگاه به نیاز واقعی صنعت و بازار کار طراحی می‌شوند؛ آموزش‌ها مهارت‌محورند، رویدادها بر ارتباط و تبادل تجربه تمرکز دارند و راهکارهای دیجیتال و رسانه‌ای برای حل مسئلهٔ مشخص ساخته می‌شوند.</p></div>''', sid='industry'),
        section('تجربه‌های منتخب', cards([project_card(p, False) for p in C.PROJECTS]), sid='experiences', head_extra='\n        ' + pill('projects.html', 'همهٔ پروژه‌ها')),
        cta_band('فرصت‌های همکاری', 'سازمان‌ها، دانشگاه‌ها، متخصصان و مدرسان می‌توانند در حوزه‌های مختلف با برندیمو همکاری کنند.',
                 btn('collaborate.html#form', 'درخواست همکاری') + link('contact.html', 'تماس با ما')),
    ])
    return dict(path='about.html', title='دربارهٔ برندیمو', section='about', body=body,
                desc='دربارهٔ برندیمو: مجموعه‌ای یکپارچه در آموزش، رویداد، رسانه، نرم‌افزار و محصولات دیجیتال.',
                index=[('pages', 'دربارهٔ برندیمو', 'معرفی، مأموریت، چشم‌انداز و ارزش‌ها', 'about')])


# =================================================================== CONTACT / COLLABORATE
@register
def contact():
    items = [('i-phone', 'تلفن', 'پس از تأیید درج می‌شود'), ('i-mail', 'ایمیل', 'پس از تأیید درج می‌شود'), ('i-pin', 'نشانی', 'پس از تأیید درج می‌شود')]
    ci = ''.join(f'<div class="contact-item"><span class="ic">{icon(i)}</span><div><small>{l}</small><b>{v}</b></div></div>' for i, l, v in items)
    soc = ''.join(f'<div class="contact-item"><span class="ic">{icon(i)}</span><div><small>{n}</small><b>{ph("لینک تأییدشده درج می‌شود")}</b></div></div>'
                  for i, n in [('i-instagram', 'اینستاگرام'), ('i-linkedin', 'لینکدین'), ('i-telegram', 'تلگرام'), ('i-youtube', 'یوتیوب')])
    body = '\n'.join([
        L.page_hero(title='تماس با <em>ما</em>', lead='برای پرسش، مشاوره یا درخواست همکاری با ما در ارتباط باشید.', trail=[('درباره ما', 'about.html'), ('تماس با ما', None)], compact=True),
        f'''  <section class="section" id="form">
    <div class="container two-col">
      {L.form([L.field("name", "نام و نام خانوادگی", required=True, auto="name"), L.field("phone", "شمارهٔ تماس", "tel", auto="tel"),
               L.field("email", "ایمیل", "email", required=True, auto="email"), L.field("category", "موضوع پیام", "select", required=True, options=L.INQUIRY_CATEGORIES),
               L.field("message", "متن پیام", "textarea", required=True, full=True)], "ارسال پیام", "contact-form", title="فرم تماس")}
      <div class="stack" style="gap:20px">
        <section aria-labelledby="ci-h"><h2 class="h3" id="ci-h">{icon("i-info")}اطلاعات تماس</h2><div class="contact-list">{ci}</div></section>
        <section id="social" aria-labelledby="so-h"><h2 class="h3" id="so-h">{icon("i-link")}شبکه‌های اجتماعی</h2><div class="contact-list">{soc}</div></section>
      </div>
    </div>
  </section>''',
    ])
    return dict(path='contact.html', title='تماس با ما', section='about', body=body,
                desc='تماس با برندیمو: فرم تماس، موضوعات درخواست و راه‌های ارتباطی.',
                index=[('pages', 'تماس با ما', 'فرم تماس و اطلاعات ارتباطی', 'contact')])


@register
def collaborate():
    cats = [(k, v) for k, v in L.INQUIRY_CATEGORIES if k in ('education', 'events', 'software', 'content', 'program')] + [('other', 'سایر خدمات')]
    types = [('i-building', 'سازمان‌ها و شرکت‌ها', 'آموزش سازمانی، رویداد، رسانه و راهکارهای دیجیتال.'),
             ('i-grad', 'مدرسان و متخصصان', 'همکاری در طراحی و تدریس دوره‌ها و بوت‌کمپ‌ها.'),
             ('i-handshake', 'شرکا و حامیان', 'مشارکت در رویدادها و برنامه‌های مشترک.')]
    body = '\n'.join([
        L.page_hero(title='همکاری با <em>برندیمو</em>', lead='سازمان، متخصص یا شریک تجاری هستید؟ زمینهٔ همکاری خود را مشخص کنید تا با شما تماس بگیریم.',
                    trail=[('درباره ما', 'about.html'), ('همکاری با برندیمو', None)], art=dict(core='i-handshake', tiles=('i-building', 'i-users', 'i-briefcase'), color='blue'),
                    ctas=btn('#form', 'تکمیل فرم همکاری')),
        section('زمینه‌های همکاری', svc_grid([svc_card(*t) for t in types]), sid='types'),
        f'''  <section class="section" id="form" aria-label="فرم همکاری">
    <div class="container">
      {L.form([L.field("name", "نام و نام خانوادگی", required=True, auto="name"), L.field("org", "سازمان / شرکت", auto="organization"),
               L.field("phone", "شمارهٔ تماس", "tel", required=True, auto="tel"), L.field("email", "ایمیل", "email", required=True, auto="email"),
               L.field("category", "زمینهٔ همکاری", "select", required=True, options=cats + [("corporate", "راهکارهای سازمانی")]),
               L.field("website", "وب‌سایت یا نمونه‌کار", "url", hint="مثال: https://example.com"),
               L.field("message", "شرح پروژه یا پیشنهاد همکاری", "textarea", required=True, full=True),
               L.field("extra", "اطلاعات تکمیلی", "textarea", full=True)], "ارسال درخواست همکاری", "collab-form", title="فرم همکاری")}
    </div>
  </section>''',
    ])
    return dict(path='collaborate.html', title='همکاری با برندیمو', section='about', body=body,
                desc='فرم همکاری با برندیمو در حوزه‌های آموزش، رویداد، نرم‌افزار، تولید محتوا و تولید برنامه.',
                index=[('pages', 'همکاری با برندیمو', 'فرم درخواست همکاری', 'collaborate work with us')])


# =================================================================== SEARCH / LEGAL / LOGIN / 404
@register
def search():
    chips = ''.join(f'<button type="button" class="fchip" data-q="{q}">{q}</button>' for q in ['دوره', 'بوت‌کمپ', 'رویداد', 'پادکست', 'طراحی', 'نرم‌افزار'])
    body = '\n'.join([
        L.page_hero(title='جست‌وجو', lead='جست‌وجو در دوره‌ها، بوت‌کمپ‌ها، رویدادها، محصولات، اخبار، پادکست، پروژه‌ها و خدمات.', trail=[('جست‌وجو', None)], compact=True),
        f'''  <section class="section">
    <div class="container">
      <form class="filters" id="searchPageForm" role="search">
        <div class="filters-row">
          <label class="f-search"><span class="sr-only">عبارت جست‌وجو</span>{icon("i-search")}<input type="search" id="q" name="q" placeholder="چه چیزی را جست‌وجو می‌کنید؟" autocomplete="off"></label>
          <button class="btn btn-primary" type="submit"><span>جست‌وجو</span></button>
        </div>
        <div class="fchips">{chips}</div>
      </form>
      <p class="f-count" id="searchStatus" role="status" aria-live="polite" style="margin-bottom:14px"></p>
      <div id="searchResults"></div>
    </div>
  </section>''',
    ])
    return dict(path='search.html', title='جست‌وجو', section='', body=body, desc='جست‌وجوی یکپارچه در سایت برندیمو.', scripts=('js/search-index.js',))


def legal(path, title, sections, intro):
    toc = ''.join(f'<a href="#s{i}">{fa(i + 1)}. {t}</a>' for i, (t, _) in enumerate(sections))
    secs = ''.join(f'<section id="s{i}" class="panel"><h2 class="h3">{fa(i + 1)}. {t}</h2><div class="prose">{b}</div></section>' for i, (t, b) in enumerate(sections))
    body = '\n'.join([
        L.page_hero(title=title, lead=intro, trail=[(title, None)], compact=True, chips=ph('متن رسمی پس از تأیید حقوقی منتشر می‌شود')),
        f'''  <section class="section">
    <div class="container split" style="grid-template-columns:minmax(0,1fr) 280px">
      <div class="stack" style="gap:16px">{secs}</div>
      <aside><nav class="toc" aria-label="فهرست مطالب">{toc}</nav></aside>
    </div>
  </section>''',
    ])
    return dict(path=path, title=title, section='', body=body, desc=intro, index=[('pages', title, intro, 'legal')])


PENDING = f'<p>{ph("در انتظار متن تأییدشده")}</p><p>متن این بخش پس از بررسی و تأیید حقوقی درج می‌شود.</p>'


@register
def terms():
    return legal('terms.html', 'قوانین و مقررات', [('پذیرش شرایط', PENDING), ('استفاده از خدمات و دوره‌ها', PENDING),
                                                 ('ثبت‌نام، پرداخت و انصراف', PENDING), ('مالکیت معنوی محتوا', PENDING),
                                                 ('مسئولیت‌ها', PENDING), ('تغییرات در قوانین', PENDING)],
                 'شرایط استفاده از وب‌سایت و خدمات برندیمو.')


@register
def privacy():
    tech = ('<p>این وب‌سایت برای به‌خاطر سپردن انتخاب شما در <b>زبان</b> و <b>حالت روشن/تاریک</b>، این دو تنظیم را در حافظهٔ محلی مرورگر (localStorage) ذخیره می‌کند. '
            'این اطلاعات روی دستگاه شما می‌ماند و به سرور ارسال نمی‌شود.</p>'
            '<p>فرم‌های سایت در حال حاضر به سرور متصل نیستند و اطلاعاتی از طریق آن‌ها ارسال یا ذخیره نمی‌شود.</p>')
    return legal('privacy.html', 'حریم خصوصی', [('اطلاعاتی که در مرورگر ذخیره می‌شود', tech), ('اطلاعاتی که جمع‌آوری می‌شود', PENDING),
                                              ('نحوهٔ استفاده از اطلاعات', PENDING), ('اشتراک‌گذاری با اشخاص ثالث', PENDING),
                                              ('حقوق کاربران', PENDING), ('ارتباط با ما دربارهٔ حریم خصوصی', PENDING)],
                 'نحوهٔ برخورد برندیمو با اطلاعات کاربران.')


@register
def login():
    body = '\n'.join([
        L.page_hero(title='ورود به حساب کاربری', lead='بخش حساب کاربری برندیمو در حال آماده‌سازی است.', trail=[('ورود', None)], compact=True),
        f'''  <section class="section">
    <div class="container" style="max-width:560px">
      <div class="form-card" style="text-align:center;display:grid;gap:14px;justify-items:center">
        <span class="avatar">{icon("i-lock")}</span>
        <h2 class="h3" style="margin:0">حساب کاربری به‌زودی فعال می‌شود</h2>
        <p class="muted">ورود، ثبت‌نام و پنل کاربری پس از اتصال به سامانهٔ برندیمو در این صفحه در دسترس خواهد بود. تا آن زمان برای ثبت‌نام در دوره‌ها از فرم درخواست هر دوره استفاده کنید.</p>
        <div class="hero-cta" style="justify-content:center;margin:0">{btn("courses.html", "مشاهدهٔ دوره‌ها", size="")}{link("contact.html", "تماس با ما")}</div>
      </div>
    </div>
  </section>''',
    ])
    return dict(path='login.html', title='ورود', section='', body=body, desc='ورود به حساب کاربری برندیمو.')


@register
def not_found():
    body = f'''  <section class="section" style="padding-block:clamp(60px,10vw,120px)">
    <div class="container" style="max-width:640px;text-align:center;display:grid;gap:16px;justify-items:center">
      {L.hero_art(core="i-search", tiles=("i-route", "i-compass", "i-info"), color="blue").replace('class="hero-art', 'style="max-width:320px" class="hero-art')}
      <h1 style="font-size:clamp(28px,4vw,44px);font-weight:900">صفحه پیدا نشد</h1>
      <p class="muted">صفحه‌ای که دنبال آن هستید وجود ندارد یا جابه‌جا شده است.</p>
      <div class="hero-cta" style="justify-content:center;margin:0">{btn("index.html", "بازگشت به صفحه اصلی")}{link("search.html", "جست‌وجو در سایت")}</div>
    </div>
  </section>'''
    return dict(path='404.html', title='صفحه پیدا نشد', section='', body=body, desc='صفحه پیدا نشد.')
