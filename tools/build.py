"""Build the CCG Case Studies site from scripts/cases.py and scripts/meta.py.
Usage: python3 -I build.py <repo_dir>
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases import CASES
from meta import CATEGORIES, AR, AR_KEYWORDS

REPO = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape

cs001 = {
  "id": "CCG-CS-001", "slug": "ccg-cs-001-singapore-sovereign-wealth-funds", "cat": "economics",
  "topic": "Economic Governance", "region": "Asia, Singapore",
  "title": "Singapore's Sovereign Wealth Funds",
  "summary": "How GIC, Temasek and a constitutional spending rule turned Singapore's national savings into 17% of government revenue.",
  "keywords": "sovereign wealth fund; fiscal rules; reserves; GIC; Temasek; public finance",
  "raw_body": open(os.path.join(HERE, "cs001_body.html")).read(),
}
ALL = [cs001] + CASES
CATNAME = {c[0]: (c[1], c[2]) for c in CATEGORIES}

FOOT = """<footer class="site"><div class="wrap"><span data-en="© 2026 Cataleya Council for Governance (CCG). Published for education and research." data-ar="© 2026 مجلس كاتاليا للحوكمة (CCG). يُنشر لأغراض التعليم والبحث.">© 2026 Cataleya Council for Governance (CCG). Published for education and research.</span><span>ccg-global.github.io</span></div></footer>"""

def topbar(prefix, home):
    return f"""<header class="topbar"><div class="wrap">
  <a class="brand" href="{home}"><img class="logo" src="{prefix}assets/ccg-logo.png" alt="CCG" width="28" height="38" style="height:38px;width:auto;max-height:38px;flex:none"><span class="name"><small data-en="Cataleya Council for Governance" data-ar="مجلس كاتاليا للحوكمة" id="t-council">Cataleya Council for Governance</small><strong data-en="Case Studies" data-ar="دراسات الحالة" id="t-site">Case Studies</strong></span></a>
  <button class="lang-btn" id="lang" type="button">العربية</button>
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
    return ' <span class="btn long soon" aria-disabled="true" data-en="Case Study coming soon" data-ar="دراسة الحالة قريبًا">Case Study coming soon</span>'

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
<link rel="stylesheet" href="../../assets/style.css?v=5">
</head>
<body>
{topbar('../../', '../../index.html')}
<section class="hero article-hero"><div class="wrap">
  <a class="crumbs" href="../../index.html" data-href-en="../../index.html?lang=en" data-href-ar="../../index.html?lang=ar" data-en="← All case studies" data-ar="→ كل دراسات الحالة">← All case studies</a>
  <p style="margin:1.2rem 0 0"><span class="eyebrow" data-en="{e(cat_en)}" data-ar="{e(cat_ar)}">{e(cat_en)}</span></p>
  <h1 data-en="{e(c['title'])}" data-ar="{e(ar_title)}">{e(c['title'])}</h1>
  <p data-en="{e(c['summary'])}" data-ar="{e(ar_summary)}">{e(c['summary'])}</p>
  <div class="actions"><span class="btn current" data-en="Brief · you are here" data-ar="الموجز · أنت هنا">Brief · you are here</span>{long_btn(c)}</div>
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
    <dt data-en="Publication ID" data-ar="رقم الإصدار">Publication ID</dt><dd>{c['id']}</dd>
    <dt data-en="Category" data-ar="الفئة">Category</dt><dd data-en="{e(cat_en)}" data-ar="{e(cat_ar)}">{e(cat_en)}</dd>
    <dt data-en="Region" data-ar="المنطقة">Region</dt><dd data-en="{e(c['region'])}" data-ar="{e(ar_region)}">{e(c['region'])}</dd>
    <dt data-en="Published" data-ar="تاريخ النشر">Published</dt><dd data-en="4 December 2026 · v1.0" data-ar="4 ديسمبر 2026 · الإصدار 1.0">4 December 2026 · v1.0</dd>
    <dt data-en="Keywords" data-ar="كلمات مفتاحية">Keywords</dt><dd data-en="{e(c['keywords'].replace(';', ','))}" data-ar="{e(AR_KEYWORDS.get(c['id'], c['keywords']))}">{e(c['keywords'].replace(';', ','))}</dd>
  </dl></div></aside>
</main>
{FOOT}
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
            "url": f"case-files/{c['cat']}/{c['slug']}.html", "longUrl": long_url(c),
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
<link rel="stylesheet" href="assets/style.css?v=5">
</head>
<body>
{topbar('', 'index.html')}
<section class="hero"><div class="wrap">
  <span class="eyebrow" id="t-eyebrow">CCG Case Studies</span>
  <h1 id="t-title">Real cases. Real lessons.</h1>
  <p class="tagline" id="t-tagline">Your daily dose of digital intellect</p>
  <p class="lead" id="t-lead"></p>
</div></section>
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
<footer class="site"><div class="wrap"><span id="t-footer"></span><span>ccg-global.github.io</span></div></footer>
<script>window.CCG_DATA = {js};</script>
<script src="assets/app.js?v=5"></script>
</body>
</html>
"""

for c in ALL:
    d = os.path.join(REPO, "case-files", c["cat"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, c["slug"] + ".html"), "w").write(case_page(c))
open(os.path.join(REPO, "index.html"), "w").write(index_page())
print("built", len(ALL), "case files")
