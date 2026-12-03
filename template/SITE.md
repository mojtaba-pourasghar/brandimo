# وب‌سایت برندیمو — معماری و راهنمای توسعه

صفحهٔ اصلی تأییدشده (`index.html`) مرجع قطعی طراحی است و تغییر بصری نکرده است (مقایسهٔ پیکسلی قبل/بعد در روشن/تاریک و دسکتاپ/موبایل: صفر اختلاف).
بقیهٔ صفحات با یک سازندهٔ ایستای کوچک ساخته می‌شوند تا هدر، فوتر و کامپوننت‌ها فقط یک‌بار تعریف شوند.

## ساخت

```bash
python3 build/build.py
```

- `build/lib.py` — لایهٔ مشترک: head/SEO، هدر با زیرمنو، فوتر، اسپرایت آیکون، و همهٔ کامپوننت‌های قابل‌استفادهٔ مجدد.
- `build/content.py` — مدل‌های محتوا (دوره، بوت‌کمپ، رویداد، خبر، قسمت پادکست، پروژه، محصول، حوزه‌های فعالیت). افزودن یک آیتم = افزودن یک dict؛ صفحهٔ جزئیات، کارت فهرست، فیلتر و نمایهٔ جست‌وجو خودکار ساخته می‌شوند.
- `build/pages.py` — قالب هر صفحهٔ فهرست و جزئیات.
- خروجی: فایل‌های `.html` در `template/` + `js/search-index.js`. (اگر `BASE_URL` در `lib.py` تنظیم شود، `sitemap.xml` و canonical هم ساخته می‌شود.)
- از `index.html` فقط هدر/فوتر/اسپرایت/لینک فایل‌ها همگام می‌شود.

## فایل‌های استاتیک
| فایل | نقش |
|---|---|
| `css/style.css` | توکن‌ها و سبک صفحهٔ اصلی (منبع زبان طراحی) |
| `css/site.css` | کامپوننت‌های صفحات داخلی؛ فقط از توکن‌های `style.css` استفاده می‌کند |
| `js/main.js` | مشترک: زبان، تم، هدر، نوار شیشه‌ای منو، جست‌وجوی overlay (+ ویجت‌های صفحهٔ اصلی با guard) |
| `js/site.js` | فیلترها، فرم‌ها، جست‌وجوی یکپارچه، زیرمنوی موبایل، ویدئوی lazy، لایت‌باکس |
| `js/search-index.js` | تولیدشده — داده‌های جست‌وجو |

## مسیرها (Routes)
| بخش | فهرست | جزئیات |
|---|---|---|
| خانه | `index.html` | — |
| آکادمی | `academy.html` | — |
| دوره‌ها | `courses.html` (جست‌وجو + فیلتر دسته/شیوه/وضعیت) | `course-professional-skills.html` · `course-applied-ai.html` · `course-product-management.html` |
| بوت‌کمپ | `bootcamps.html` | `bootcamp-mechanics.html` · `bootcamp-electronics.html` · `bootcamp-ai.html` |
| رویداد | `events.html` (فیلتر وضعیت/نوع، `?status=upcoming|past`) | `event-sample-upcoming.html` · `event-sample-past.html` |
| خدمات | `services.html` | `program-production.html` · `software.html` · `content-production.html` · `graphic-design.html` · `video-motion.html` |
| محصولات | `products.html` | `product-sample.html` |
| رسانه | `media.html` · `podcast.html` · `news.html` | `episode-1..3.html` · `news-1..3.html` |
| پروژه‌ها | `projects.html` (فیلتر ۷ حوزه) | `project-sample-education.html` · `project-sample-events.html` · `project-sample-software.html` |
| شرکت | `about.html` · `contact.html` · `collaborate.html` | — |
| سایر | `search.html` · `terms.html` · `privacy.html` · `login.html` · `404.html` | — |

## کامپوننت‌ها (`lib.py` + `site.css`)
هدر/فوتر · `page_hero` + `hero_art` (ترکیب شیشه‌ای CSS/SVG، سازگار با تم و هر DPR) · breadcrumbs · کارت خدمت (`.area.svc`) · کارت دوره (همان `.course` صفحهٔ اصلی) · کارت عمومی (`post_card`: بوت‌کمپ/رویداد/خبر/محصول/پروژه/پادکست) · facts · roadmap · steps · برنامهٔ هفتگی · افراد (مدرس/سخنران) · agenda · FAQ · گالری · کارت ویدئو (بارگذاری فقط با کلیک) · پخش‌کنندهٔ صوتی · CTA band · فرم‌ها · فیلتر/جست‌وجو · empty state · نشان «نمونه/پیش‌نویس».

## قواعد
- **جهت شورون**: همان قرارداد صفحهٔ اصلی — شورون «جلو» در فارسی `<` و در انگلیسی `>`؛ بدون فلش دُم‌دار.
- **زبان**: محتوای صفحات داخلی فعلاً فقط فارسی است؛ با دکمهٔ EN هدر/فوتر ترجمه می‌شود و `<main>` فارسی و راست‌به‌چپ می‌ماند (`data-fa-only`).
- **صداقت داده**: هیچ مشتری، آمار، مدرس، تاریخ، قیمت، جایزه یا همکاری ساختگی منتشر نشده است. موارد ناموجود با نشان‌های «نمونهٔ قالب»، «پیش‌نویس — نیازمند تأیید» یا «اعلام می‌شود» مشخص‌اند. فهرست کامل: `CONTENT-REQUIREMENTS.md`.
- **فرم‌ها**: اعتبارسنجی کامل سمت کاربر؛ تا وقتی `data-endpoint` خالی است، پس از اعتبارسنجی پیام صادقانهٔ «به سرور متصل نیست؛ چیزی ارسال نشد» نمایش داده می‌شود. با تنظیم آدرس endpoint، ارسال واقعی (POST) با حالت‌های loading/success/error فعال می‌شود.
