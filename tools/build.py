"""Build the CCG Case Studies site from scripts/cases.py and scripts/meta.py.
Usage: python3 -I build.py <repo_dir>
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases import CASES
from meta import CATEGORIES, AR, AR_KEYWORDS, SOCIAL

REPO = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape

cs001 = {
  "id": "CCG-CS-001", "slug": "ccg-cs-001-singapore-sovereign-wealth-funds", "cat": "economics",
  "topic": "Economic Governance", "region": "Asia, Singapore",
  "title": "Can a Country Live Off Its Savings? Singapore's Wealth Funds",
  "summary": "How GIC, Temasek and a constitutional spending rule turned Singapore's national savings into 17% of government revenue.",
  "keywords": "sovereign wealth fund; fiscal rules; reserves; GIC; Temasek; public finance",
  "raw_body": open(os.path.join(HERE, "cs001_body.html")).read(),
}
ALL = [cs001] + CASES
CATNAME = {c[0]: (c[1], c[2]) for c in CATEGORIES}

IG_SVG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>'

def ig_link(cls, label=True):
    u = SOCIAL.get("instagram")
    if not u:
        return ""
    txt = '<span>@ccg.digital</span>' if label else ""
    return f'<a class="{cls}" href="{u}" target="_blank" rel="noopener" aria-label="CCG on Instagram">{IG_SVG}{txt}</a>'

def footer(prefix, copy_id=False, tagline=True):
    tl = '<em data-en="Your daily dose of digital intellect" data-ar="جرعتك اليومية من الفكر الرقمي">Your daily dose of digital intellect</em>' if tagline else ''
    cid = ' id="t-footer"' if copy_id else ""
    return f"""<footer class="site"><div class="wrap">
  <div class="f-brand"><img src="{prefix}assets/ccg-logo.png" alt="CCG" width="30" height="40" style="height:40px;width:auto"><div><strong data-en="Cataleya Council for Governance" data-ar="مجلس كاتاليا للحوكمة">Cataleya Council for Governance</strong>{tl}</div></div>
  <nav class="f-links"><a href="{prefix}index.html" data-en="Home" data-ar="الرئيسية">Home</a><a href="{prefix}case-studies/index.html" data-en="Case Studies" data-ar="دراسات الحالة">Case Studies</a><a href="{prefix}dialogues/index.html" data-en="Dialogues" data-ar="الحوارات">Dialogues</a>{ig_link("f-ig")}</nav>
  <div class="f-copy"><span{cid} data-en="© 2026 Cataleya Council for Governance (CCG). Published to inform decisions and shape policy." data-ar="© 2026 مجلس كاتاليا للحوكمة. يُنشر لتوجيه القرار وصناعة السياسات.">© 2026 Cataleya Council for Governance (CCG). Published to inform decisions and shape policy.</span></div>
</div></footer>"""

CARET = '<svg class="caret" width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 3.5 5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
SECTIONS = [("home", "index.html", "CCG Home", "الرئيسية"),
            ("cases", "case-studies/index.html", "CCG Case Studies", "دراسات الحالة"),
            ("dialogues", "dialogues/index.html", "CCG Dialogues", "حوارات مجلس كاتاليا للحوكمة")]

def switcher(prefix, current):
    cur = [x for x in SECTIONS if x[0] == current][0]
    items = "".join(
        f'<a class="sw-item{" active" if k == current else ""}" href="{prefix}{href}"{" aria-current=\"page\"" if k == current else ""} data-en="{en}" data-ar="{ar}">{en}</a>'
        for k, href, en, ar in SECTIONS)
    sid = ' id="t-eyebrow"' if current == "cases" else f' data-en="{cur[2]}" data-ar="{cur[3]}"'
    return f"""<details class="sw" id="sw"><summary class="eyebrow section"><span{sid}>{cur[2]}</span>{CARET}</summary>
    <nav class="sw-menu" aria-label="Sections">{items}</nav></details>
<script>(function(){{var d=document.getElementById('sw');document.addEventListener('click',function(e){{if(d.open&&!d.contains(e.target))d.open=false;}});document.addEventListener('keydown',function(e){{if(e.key==='Escape')d.open=false;}});}})();</script>"""

def cover(c, kind_en, kind_ar, mins=None):
    ar_title, ar_summary, _ = AR[c["id"]]
    cat_en, cat_ar = CATNAME[c["cat"]]
    rt = f'<span data-en="About {mins} min read" data-ar="نحو {mins} {'دقائق' if mins <= 10 else 'دقيقة'} قراءة">About {mins} min read</span> · ' if mins else ""
    return f"""<div class="print-cover" aria-hidden="true">
  <div class="pc-top"><img src="../../assets/ccg-logo.png" alt=""><div><strong data-en="Cataleya Council for Governance" data-ar="مجلس كاتاليا للحوكمة">Cataleya Council for Governance</strong><span data-en="Your daily dose of digital intellect" data-ar="جرعتك اليومية من الفكر الرقمي">Your daily dose of digital intellect</span></div></div>
  <div class="pc-mid">
    <span class="pc-kind" data-en="{e(kind_en)} · {e(cat_en)}" data-ar="{e(kind_ar)} · {e(cat_ar)}">{e(kind_en)} · {e(cat_en)}</span>
    <h1 data-en="{e(c['title'])}" data-ar="{e(ar_title)}">{e(c['title'])}</h1>
    <div class="pc-rule"></div>
    <p data-en="{e(c['summary'])}" data-ar="{e(ar_summary)}">{e(c['summary'])}</p>
  </div>
  <div class="pc-foot"><span>{c['id']} · v1.0</span><span>{rt}<span data-en="4 December 2026" data-ar="4 ديسمبر 2026">4 December 2026</span></span><span>ccg-global.github.io/CCG.Digital</span></div>
</div>"""


def topbar(prefix, home):
    return f"""<header class="topbar"><div class="wrap">
  <a class="brand" href="{home}"><img class="logo" src="{prefix}assets/ccg-logo.png" alt="CCG" width="28" height="38" style="height:38px;width:auto;max-height:38px;flex:none"><span class="name solo"><span data-en="Cataleya Council for Governance" data-ar="مجلس كاتاليا للحوكمة" id="t-council">Cataleya Council for Governance</span></span></a>
  <div class="tb-actions">{ig_link("ig-btn", False)}<button class="lang-btn" id="lang" type="button">العربية</button></div>
</div></header>"""

PAGE_JS = """<script>
(function(){var p=new URLSearchParams(location.search);var l=p.get('lang')||localStorage.getItem('ccg-lang')||'en';
function set(x){l=x;localStorage.setItem('ccg-lang',x);var r=document.documentElement;r.lang=x;r.dir=x==='ar'?'rtl':'ltr';
document.querySelectorAll('[data-en]').forEach(function(el){el.textContent=el.getAttribute('data-'+x);});
document.querySelectorAll('[data-href-en]').forEach(function(el){el.href=el.getAttribute('data-href-'+x);});
var n=document.getElementById('ar-notice');if(n)n.style.display=x==='ar'?'block':'none';var ab=document.getElementById('ar-body'),eb=document.getElementById('en-body');if(ab){ab.style.display=x==='ar'?'block':'none';eb.style.display=x==='ar'?'none':'block';}
document.getElementById('lang').textContent=x==='ar'?'English':'العربية';
var u=new URL(location.href);u.searchParams.set('lang',x);history.replaceState(null,'',u);}
document.getElementById('lang').onclick=function(){set(l==='en'?'ar':'en');};set(l);})();
</script>"""

def body_html(c):
    if "raw_body" in c:
        return c["raw_body"]
    out = []
    for h, content in c["sections"]:
        out.append(f"<h2>{e(h)}</h2>\n{content}")
    out.append("<h2>Sources</h2>\n<ul>" + "".join(f'<li><a href="{u}">{e(t)}</a></li>' for t, u in c["sources"]) + "</ul>")
    return "\n".join(out)

def ar_block(c, ar_title):
    f = os.path.join(HERE, "ar", c["id"] + ".html")
    if not os.path.exists(f):
        return '    <div class="notice" id="ar-notice" style="display:none" lang="ar" dir="rtl">النسخة العربية الكاملة من هذه الدراسة قيد الإعداد. النص أدناه بالإنجليزية.</div>'
    return ('    <div lang="ar" dir="rtl" id="ar-body" style="display:none">\n' + open(f).read() +
            f'\n    <div class="cite"><strong>طريقة الاستشهاد:</strong> مجلس كاتاليا للحوكمة (2026). <em>{e(ar_title)}</em>. دراسات الحالة، {c["id"]}، الإصدار 1.0 (موجز).</div>\n    </div>')

def long_url(c):
    if os.path.exists(os.path.join(REPO, "tools", "long", c["id"] + ".en.html")):
        return f"case-studies/{c['cat']}/{c['slug']}.html"
    return None

def long_btn(c):
    if long_url(c):
        h = f"../../case-studies/{c['cat']}/{c['slug']}.html"
        return f' <a class="btn long" href="{h}" data-href-en="{h}?lang=en" data-href-ar="{h}?lang=ar" data-en="Read Case Study" data-ar="اقرأ دراسة الحالة">Read Case Study</a>'
    return ' <span class="btn long soon" aria-disabled="true" data-en="Case Study coming soon" data-ar="الدراسة الكاملة قريبًا">Case Study coming soon</span>'

def case_page(c):
    ar_title, ar_summary, ar_region = AR[c["id"]]
    cat_en, cat_ar = CATNAME[c["cat"]]
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])} ({c['id']}) | CCG Case Studies</title>
<meta name="description" content="{e(c['summary'])}">
<meta name="citation_title" content="{e(c['title'])}">
<meta name="citation_author" content="Cataleya Council for Governance">
<meta name="citation_publication_date" content="2026/12/04">
<meta name="citation_publisher" content="Cataleya Council for Governance">
<meta name="citation_technical_report_number" content="{c['id']}">
<meta name="citation_language" content="en">
<meta name="citation_keywords" content="{e(c['keywords'])}">
<meta property="og:title" content="{e(c['title'])} | CCG Case Studies">
<meta property="og:description" content="{e(c['summary'])}">
<link rel="icon" type="image/png" sizes="32x32" href="../../assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="../../assets/icons/apple-touch-icon.png">
<link rel="manifest" href="../../manifest.webmanifest">
<meta name="theme-color" content="#1f2927">
<meta name="apple-mobile-web-app-title" content="CCG">
<link rel="stylesheet" href="../../assets/style.css?v=17">
</head>
<body class="brief">
{cover(c, "Brief", "موجز")}
{topbar('../../', '../../index.html')}
<section class="hero article-hero"><div class="wrap">
  <a class="crumbs" href="../../case-studies/index.html" data-href-en="../../case-studies/index.html?lang=en" data-href-ar="../../case-studies/index.html?lang=ar" data-en="← All case studies" data-ar="→ كل دراسات الحالة">← All case studies</a>
  <p style="margin:1.2rem 0 0"><span class="eyebrow" data-en="{e(cat_en)}" data-ar="{e(cat_ar)}">{e(cat_en)}</span></p>
  <h1 data-en="{e(c['title'])}" data-ar="{e(ar_title)}">{e(c['title'])}</h1>
  <p data-en="{e(c['summary'])}" data-ar="{e(ar_summary)}">{e(c['summary'])}</p>
  <div class="actions"><span class="btn current" data-en="Brief · you are here" data-ar="أنت هنا: الموجز">Brief · you are here</span>{long_btn(c)} <button class="btn brief" type="button" onclick="window.print()" data-en="Download PDF" data-ar="تنزيل بصيغة PDF">Download PDF</button></div>
</div></section>
<main class="wrap article">
  <article class="body">
{ar_block(c, ar_title)}
    <div lang="en" dir="ltr" id="en-body">
{body_html(c)}
    <div class="cite"><strong>How to cite:</strong> Cataleya Council for Governance (2026). <em>{e(c['title'])}</em>. CCG Case Studies, {c['id']}, version 1.0 (brief).</div>
    </div>
  </article>
  <aside class="aside"><div class="box"><dl>
    <dt data-en="Publication ID" data-ar="الرقم المرجعي">Publication ID</dt><dd>{c['id']}</dd>
    <dt data-en="Category" data-ar="الفئة">Category</dt><dd data-en="{e(cat_en)}" data-ar="{e(cat_ar)}">{e(cat_en)}</dd>
    <dt data-en="Region" data-ar="المنطقة">Region</dt><dd data-en="{e(c['region'])}" data-ar="{e(ar_region)}">{e(c['region'])}</dd>
    <dt data-en="Published" data-ar="تاريخ النشر">Published</dt><dd data-en="4 December 2026 · v1.0" data-ar="4 ديسمبر 2026 · الإصدار 1.0">4 December 2026 · v1.0</dd>
    <dt data-en="Keywords" data-ar="كلمات مفتاحية">Keywords</dt><dd data-en="{e(c['keywords'].replace(';', ','))}" data-ar="{e(AR_KEYWORDS.get(c['id'], c['keywords']))}">{e(c['keywords'].replace(';', ','))}</dd>
  </dl></div></aside>
</main>
{footer('../../')}
{PAGE_JS}
</body>
</html>
"""

def chart_svg(spec, lang):
    """Horizontal bar chart from tools/long/<ID>.chart.json."""
    rows = spec["data"]
    if spec.get("label_" + lang):
        rows = [(l, v) for l, (_, v) in zip(spec["label_" + lang], rows)]
    mx = max(v for _, v in rows)
    lw = spec.get("label_width", 120 if not spec.get("label_en") else 170)
    W, rh = 640, 30; H = rh * len(rows) + 16; hl = spec.get("highlight")
    title = spec["title_" + lang]; unit = spec.get("unit_" + lang, "")
    rtl = False
    out = [f'<figure class="chart"><svg viewBox="0 0 {W} {H}" role="img" direction="ltr" style="direction:ltr" aria-label="{e(title)}" xmlns="http://www.w3.org/2000/svg">']
    for i, (lab, v) in enumerate(rows):
        y = 10 + i * rh; bw = (W - lw - 90) * v / mx
        if rtl:
            x0 = W - lw - 8
            out.append(f'<text x="{W-4}" y="{y+18}" text-anchor="end" class="lab">{e(str(lab))}</text>')
            out.append(f'<rect x="{x0-bw:.1f}" y="{y+4}" width="{bw:.1f}" height="{rh-10}" rx="3" class="bar"/>')
            out.append(f'<text x="{x0-bw-6:.1f}" y="{y+18}" text-anchor="end" class="val">{v:,}</text>')
        else:
            out.append(f'<text x="0" y="{y+18}" class="lab">{e(str(lab))}</text>')
            out.append(f'<rect x="{lw}" y="{y+4}" width="{bw:.1f}" height="{rh-10}" rx="3" class="bar{' hl' if i == hl else ''}"/>')
            out.append(f'<text x="{lw+bw+6:.1f}" y="{y+18}" class="val">{v:,}</text>')
    out.append(f'</svg><figcaption><strong>{e(title)}</strong> {e(unit)}. {spec["source_" + lang]}</figcaption></figure>')
    return "".join(out)

def long_body(c, lang):
    import re
    f = os.path.join(HERE, "long", f"{c['id']}.{lang}.html")
    body = open(f).read()
    cj = os.path.join(HERE, "long", f"{c['id']}.chart.json")
    if os.path.exists(cj):
        body = body.replace("<!--CHART-->", chart_svg(json.load(open(cj)), lang))
    # wide comparison tables scroll sideways on phones instead of stretching the page
    body = re.sub(r'(<table class="compare".*?</table>)', r'<div class="tscroll">\1</div>', body, flags=re.S)
    return body

def words(c):
    import re
    t = re.sub(r"<[^>]+>", " ", open(os.path.join(HERE, "long", f"{c['id']}.en.html")).read())
    return len(t.split())

def long_page(c):
    ar_title, ar_summary, ar_region = AR[c["id"]]
    cat_en, cat_ar = CATNAME[c["cat"]]
    brief = f"../../case-files/{c['cat']}/{c['slug']}.html"
    mins = max(5, round(words(c) / 220))
    has_ar = os.path.exists(os.path.join(HERE, "long", f"{c['id']}.ar.html"))
    ar_html = (f'    <div lang="ar" dir="rtl" id="ar-body" style="display:none">\n{long_body(c, "ar")}\n'
               f'    <div class="cite"><strong>طريقة الاستشهاد:</strong> مجلس كاتاليا للحوكمة (2026). <em>{e(ar_title)}: دراسة حالة</em>. دراسات الحالة، {c["id"]}، الإصدار 1.0.</div>\n    </div>') if has_ar else \
              '    <div class="notice" id="ar-notice" style="display:none" lang="ar" dir="rtl">النسخة العربية من دراسة الحالة الكاملة قيد الإعداد. النص أدناه بالإنجليزية.</div>'
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])}: Case Study ({c['id']}) | CCG Case Studies</title>
<meta name="description" content="{e(c['summary'])}">
<meta name="citation_title" content="{e(c['title'])}: Case Study">
<meta name="citation_author" content="Cataleya Council for Governance">
<meta name="citation_publication_date" content="2026/12/04">
<meta name="citation_publisher" content="Cataleya Council for Governance">
<meta name="citation_technical_report_number" content="{c['id']}">
<meta name="citation_keywords" content="{e(c['keywords'])}">
<meta property="og:title" content="{e(c['title'])}: Case Study | CCG">
<meta property="og:description" content="{e(c['summary'])}">
<link rel="icon" type="image/png" sizes="32x32" href="../../assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="../../assets/icons/apple-touch-icon.png">
<link rel="manifest" href="../../manifest.webmanifest">
<meta name="theme-color" content="#1f2927">
<meta name="apple-mobile-web-app-title" content="CCG">
<link rel="stylesheet" href="../../assets/style.css?v=17">
</head>
<body class="long">
{cover(c, "Case Study", "دراسة حالة", mins)}
{topbar('../../', '../../index.html')}
<section class="hero article-hero"><div class="wrap">
  <a class="crumbs" href="../../case-studies/index.html" data-href-en="../../case-studies/index.html?lang=en" data-href-ar="../../case-studies/index.html?lang=ar" data-en="← All case studies" data-ar="→ كل دراسات الحالة">← All case studies</a>
  <p style="margin:1.2rem 0 0"><span class="eyebrow" data-en="{e(cat_en)} · Full Case Study" data-ar="{e(cat_ar)} · دراسة حالة كاملة">{e(cat_en)} · Full Case Study</span></p>
  <h1 data-en="{e(c['title'])}" data-ar="{e(ar_title)}">{e(c['title'])}</h1>
  <p data-en="{e(c['summary'])}" data-ar="{e(ar_summary)}">{e(c['summary'])}</p>
  <div class="actions"><a class="btn brief" href="{brief}" data-href-en="{brief}?lang=en" data-href-ar="{brief}?lang=ar" data-en="Read brief" data-ar="اقرأ الموجز">Read brief</a> <span class="btn current" data-en="Case Study · you are here" data-ar="أنت هنا: دراسة الحالة">Case Study · you are here</span> <button class="btn brief" type="button" onclick="window.print()" data-en="Download PDF" data-ar="تنزيل بصيغة PDF">Download PDF</button></div>
</div></section>
<main class="wrap article">
  <article class="body">
{ar_html}
    <div lang="en" dir="ltr" id="en-body">
{long_body(c, "en")}
    <div class="cite"><strong>How to cite:</strong> Cataleya Council for Governance (2026). <em>{e(c['title'])}: Case Study</em>. CCG Case Studies, {c['id']}, version 1.0.</div>
    </div>
  </article>
  <aside class="aside"><div class="box"><dl>
    <dt data-en="Publication ID" data-ar="الرقم المرجعي">Publication ID</dt><dd>{c['id']}</dd>
    <dt data-en="Format" data-ar="نوع المنشور">Format</dt><dd data-en="Full Case Study" data-ar="دراسة حالة كاملة">Full Case Study</dd>
    <dt data-en="Reading time" data-ar="مدة القراءة">Reading time</dt><dd data-en="About {mins} minutes" data-ar="نحو {mins} {'دقائق' if mins <= 10 else 'دقيقة'}">About {mins} minutes</dd>
    <dt data-en="Category" data-ar="الفئة">Category</dt><dd data-en="{e(cat_en)}" data-ar="{e(cat_ar)}">{e(cat_en)}</dd>
    <dt data-en="Region" data-ar="المنطقة">Region</dt><dd data-en="{e(c['region'])}" data-ar="{e(ar_region)}">{e(c['region'])}</dd>
    <dt data-en="Published" data-ar="تاريخ النشر">Published</dt><dd data-en="4 December 2026 · v1.0" data-ar="4 ديسمبر 2026 · الإصدار 1.0">4 December 2026 · v1.0</dd>
    <dt data-en="Keywords" data-ar="كلمات مفتاحية">Keywords</dt><dd data-en="{e(c['keywords'].replace(';', ','))}" data-ar="{e(AR_KEYWORDS.get(c['id'], c['keywords']))}">{e(c['keywords'].replace(';', ','))}</dd>
  </dl></div></aside>
</main>
{footer('../../')}
{PAGE_JS}
</body>
</html>
"""

def index_page():
    data = {"categories": [{"id": i, "en": en, "ar": ar} for i, en, ar in CATEGORIES], "cases": []}
    for c in ALL:
        t, s, r = AR[c["id"]]
        data["cases"].append({
            "id": c["id"], "cat": c["cat"], "keywords": c["keywords"] + " " + AR_KEYWORDS.get(c["id"], ""),
            "url": f"../case-files/{c['cat']}/{c['slug']}.html", "longUrl": ("../" + long_url(c)) if long_url(c) else None,
            "en": {"title": c["title"], "summary": c["summary"], "region": c["region"]},
            "ar": {"title": t, "summary": s, "region": r},
        })
    data["cases"].sort(key=lambda x: x["id"], reverse=True)
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CCG Case Studies | Cataleya Council for Governance</title>
<meta name="description" content="CCG Case Studies: real institutions, reforms and decisions, unpacked as short case studies by the Cataleya Council for Governance.">
<meta property="og:title" content="CCG Case Studies">
<meta property="og:description" content="Real cases. Real lessons. Case studies on governance, economics, geopolitics, history, law and ideas.">
<link rel="icon" type="image/png" sizes="32x32" href="../assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="../assets/icons/apple-touch-icon.png">
<link rel="manifest" href="../manifest.webmanifest">
<meta name="theme-color" content="#1f2927">
<meta name="apple-mobile-web-app-title" content="CCG">
<link rel="stylesheet" href="../assets/style.css?v=17">
</head>
<body>
{topbar('../', '../index.html')}
<section class="hero"><div class="wrap">
  {switcher('../', 'cases')}
  <h1 id="t-title">Real cases. Real lessons.</h1>
  <p class="tagline" id="t-tagline">Your daily dose of digital intellect</p>
  <p class="lead" id="t-lead"></p>
  <button class="guide-btn" id="guide-open" type="button"><span class="play"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z" fill="currentColor"/></svg></span><span id="t-guide">Navigation guide</span></button>
</div></section>
<dialog class="guide" id="guide" aria-labelledby="guide-title">
  <div class="guide-head"><h2 id="guide-title">Navigation guide</h2><button class="guide-close" id="guide-close" type="button" aria-label="Close">&times;</button></div>
  <video id="guide-video" controls playsinline preload="none" poster="../assets/guide-en.jpg?v=3"></video>
  <ol class="guide-steps" id="guide-steps"></ol>
</dialog>
<main class="wrap">
  <div class="controls"><div class="panel">
    <label class="search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input id="q" type="search" autocomplete="off"></label>
    <div class="chips" id="chips"></div>
  </div></div>
  <p class="results-meta" id="count"></p>
  <div class="grid" id="grid"></div>
  <p class="empty" id="empty"></p>
</main>
{footer('../', True)}
<script>window.CCG_DATA = {js}; window.CCG_BASE = "../";</script>
<script src="../assets/app.js?v=17"></script>
</body>
</html>
"""

for c in ALL:
    d = os.path.join(REPO, "case-files", c["cat"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, c["slug"] + ".html"), "w").write(case_page(c))
    if long_url(c):
        d2 = os.path.join(REPO, "case-studies", c["cat"]); os.makedirs(d2, exist_ok=True)
        open(os.path.join(d2, c["slug"] + ".html"), "w").write(long_page(c))
os.makedirs(os.path.join(REPO, "case-studies"), exist_ok=True)
open(os.path.join(REPO, "case-studies", "index.html"), "w").write(index_page())
from home import home_page
open(os.path.join(REPO, "index.html"), "w").write(home_page(topbar, footer, switcher, ALL))
from dialogues import dialogues_page
os.makedirs(os.path.join(REPO, "dialogues"), exist_ok=True)
open(os.path.join(REPO, "dialogues", "index.html"), "w").write(dialogues_page(topbar, footer, switcher, PAGE_JS))
print("built", len(ALL), "case files")
