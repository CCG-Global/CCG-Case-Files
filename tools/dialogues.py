"""CCG Dialogues landing page (bilingual)."""
import html
from meta import SOCIAL
e = html.escape
CHR = "https://www.chathamhouse.org/about-us/chatham-house-rule"

def t(tag, en, ar, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} data-en="{e(en)}" data-ar="{e(ar)}">{e(en)}</{tag}>'

TIERS = [
 ("I", "On Record", "علني ومنسوب",
  "Public and attributable. Speakers may be quoted by name, and the session may be recorded and published.",
  "جلسة علنية تُنسب فيها الأقوال إلى أصحابها. يجوز الاقتباس بالاسم، وقد تُسجَّل الجلسة وتُنشر."),
 ("II", "Unattributed", "دون نسبة",
  "Held under the Chatham House Rule: what is said may be used, but no speaker or participant may be identified.",
  "تُعقد وفق قاعدة تشاتام هاوس: يجوز استخدام ما يُقال، دون الكشف عن هوية المتحدث أو أيّ مشارك."),
 ("III", "Closed Council", "المجلس المغلق",
  "Nothing said leaves the room. No recording, no publication and no devices.",
  "لا يغادر القاعةَ شيءٌ مما يُقال. لا تسجيل، ولا نشر، ولا أجهزة."),
]
FORMATS = [
 ("01", "The Council Roundtable", "طاولة المجلس المستديرة", "Tier II", "المستوى الثاني",
  "Senior decision makers and experts examine a single policy question in depth.",
  "صنّاع قرار وخبراء بارزون يتعمّقون في مسألة واحدة من مسائل السياسات العامة."),
 ("02", "The Fireside Conversation", "حديث المدفأة", "Tier I", "المستوى الأول",
  "A distinguished guest in conversation with a CCG moderator on a decision they led or studied.",
  "ضيف مرموق في حوار مع محاور من المجلس حول قرار قاده أو درسه."),
 ("03", "The Grand Debate", "المناظرة الكبرى", "Tier I", "المستوى الأول",
  "Two teams argue a policy motion. The audience votes before and after, and the shift is published.",
  "فريقان يتناظران حول مقترح في السياسات العامة. يصوّت الحضور قبل المناظرة وبعدها، ويُنشر التحوّل في الآراء."),
 ("04", "The Next Generation Dialogue", "حوار الجيل القادم", "Tier I or II", "المستوى الأول أو الثاني",
  "Emerging leaders analyse a real case in teams and present recommendations to a senior panel.",
  "قادة صاعدون يحلّلون حالة حقيقية في فرق، ويقدّمون توصياتهم إلى لجنة من كبار المختصين."),
]
STEPS = [
 ("The case", "الحالة", "Each session is grounded in a CCG Case Study, circulated to participants in advance.", "ترتكز كل جلسة على دراسة حالة من المجلس، تُرسل إلى المشاركين مسبقًا."),
 ("The question", "السؤال", "A single policy question defines the agenda.", "مسألة واحدة من مسائل السياسات العامة تحدّد جدول الأعمال."),
 ("The evidence", "الدليل", "Opening remarks set out the facts, the data and the competing positions.", "مداخلات افتتاحية تعرض الحقائق والبيانات والمواقف المتباينة."),
 ("The deliberation", "المداولة", "Participants test each argument under the tier of the CCG Protocol announced for the session.", "يختبر المشاركون كل حجة وفق مستوى بروتوكول مجلس كاتاليا للحوكمة المعلن للجلسة."),
 ("The Readout", "الموجز الرسمي", "CCG publishes an official Readout of the ideas and conclusions, in Arabic and English.", "يصدر المجلس موجزًا رسميًا بالأفكار والخلاصات، بالعربية والإنجليزية."),
]
PRINCIPLES = [
 ("Evidence before opinion", "الدليل قبل الرأي", "Every position must rest on facts and sources.", "يجب أن يستند كل موقف إلى الحقائق والمصادر."),
 ("Candour with respect", "صراحة مع احترام", "Ideas are challenged; participants are respected.", "تُختبر الأفكار، ويُحترم المشاركون."),
 ("Non-partisan", "عدم الانحياز", "Every view is examined on its merits.", "يُنظر في كل رأي بحسب وجاهته."),
 ("Two languages, one standard", "لغتان ومعيار واحد", "Arabic and English, with equal rigour.", "العربية والإنجليزية، بالدقة ذاتها."),
]

CHAPTERS = [
 ("Purpose", "الغاية", "Leaders, policymakers and scholars, testing policy before it is made.", "قادة وصنّاع سياسات وباحثون يختبرون السياسات قبل أن تُصنع.", "#"),
 ("The Formats", "صيغ الحوار", "Roundtable, Fireside Conversation, Grand Debate and Next Generation Dialogue.", "الطاولة المستديرة، وحديث المدفأة، والمناظرة الكبرى، وحوار الجيل القادم.", "#formats"),
 ("The CCG Protocol", "بروتوكول المجلس", "Tier I On Record, Tier II Unattributed, Tier III Closed Council.", "المستوى الأول علني ومنسوب، والثاني دون نسبة، والثالث المجلس المغلق.", "#protocol"),
 ("The Method and the Readout", "المنهج والموجز الرسمي", "Case, question, evidence, deliberation, and the official Readout.", "الحالة، والسؤال، والدليل، والمداولة، ثم الموجز الرسمي.", "#method"),
 ("Our Standards", "معاييرنا", "Evidence before opinion, candour with respect, non-partisan, two languages.", "الدليل قبل الرأي، وصراحة مع احترام، وعدم الانحياز، ولغتان بمعيار واحد.", "#standards"),
 ("The Inaugural Season", "الموسم الافتتاحي", "Participation by invitation. Follow @ccg.digital for announcements.", "المشاركة بالدعوة. تابع ‎@ccg.digital للإعلانات.", "#season"),
]

def dialogues_page(topbar, footer, switcher, page_js):
    p = "../"
    ig = SOCIAL.get("instagram", "#")
    chap = "".join(f'<li><a class="g-chap" href="{h}" data-i="{i}"><span class="g-n">{i+1:02d}</span>{t("strong", te, ta)}{t("span", de, da)}</a></li>' for i, (te, ta, de, da, h) in enumerate(CHAPTERS))
    tiers = "".join(f'<article class="dlg-tier"><span class="dlg-n" data-en="Tier {n}" data-ar="المستوى {["الأول","الثاني","الثالث"][i]}">Tier {n}</span>{t("h3", en, ar)}{t("p", den, dar)}</article>' for i, (n, en, ar, den, dar) in enumerate(TIERS))
    fmts = "".join(f'<article class="dlg-card"><span class="dlg-n">{n}</span>{t("h3", en, ar)}{t("span", ten, tar, "dlg-tag")}{t("p", den, dar)}</article>' for n, en, ar, ten, tar, den, dar in FORMATS)
    steps = "".join(f'<li>{t("strong", en, ar)}{t("span", den, dar)}</li>' for en, ar, den, dar in STEPS)
    prin = "".join(f'<div class="dlg-pr">{t("h3", en, ar)}{t("p", den, dar)}</div>' for en, ar, den, dar in PRINCIPLES)
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CCG Dialogues | Cataleya Council for Governance</title>
<meta name="description" content="CCG Dialogues: convenings on governance, public policy and leadership, held under the CCG Protocol by the Cataleya Council for Governance.">
<meta property="og:title" content="CCG Dialogues">
<meta property="og:description" content="Dialogue on governance, public policy and leadership, held under the CCG Protocol.">
<link rel="icon" type="image/png" sizes="32x32" href="{p}assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="{p}assets/icons/apple-touch-icon.png">
<link rel="manifest" href="{p}manifest.webmanifest">
<meta name="theme-color" content="#1f2927">
<link rel="stylesheet" href="{p}assets/style.css?v=17">
</head>
<body class="dialogues">
{topbar(p, p + 'index.html')}
<section class="hero dlg-hero"><div class="wrap">
  {switcher(p, 'dialogues')}
  {t("h1", "Where Policy Is Tested.", "حيث تُختبر السياسات.")}
  {t("p", "CCG Dialogues convene leaders, policymakers, practitioners and scholars to examine the decisions that shape institutions and societies. Every session is grounded in a CCG Case Study and conducted under the CCG Protocol.", "تجمع حوارات مجلس كاتاليا للحوكمة القادة وصنّاع السياسات والممارسين والباحثين لدراسة القرارات التي تشكّل المؤسسات والمجتمعات. ترتكز كل جلسة على دراسة حالة من المجلس، وتُعقد وفق بروتوكول مجلس كاتاليا للحوكمة.", "lead")}
  <span class="dlg-soon">{t("span", "Inaugural season · By invitation", "الموسم الافتتاحي · بالدعوة")}</span>
  <div class="home-ctas"><button class="guide-btn" id="guide-open" type="button"><span class="play"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z" fill="currentColor"/></svg></span><span data-en="Dialogues guide" data-ar="دليل الحوارات">Dialogues guide</span></button></div>
</div></section>
<dialog class="guide" id="guide" aria-labelledby="guide-title">
  <div class="guide-head"><h2 id="guide-title" data-en="Dialogues guide" data-ar="دليل الحوارات">Dialogues guide</h2><button class="guide-close" id="guide-close" type="button" aria-label="Close">&times;</button></div>
  <video id="guide-video" controls playsinline preload="none" poster="{p}assets/guide-dialogues-en.jpg?v=1"></video>
  <ol class="guide-steps g-chapters">{chap}</ol>
</dialog>
<main class="wrap dlg">
  <section id="protocol">
    {t("h2", "The CCG Protocol", "بروتوكول مجلس كاتاليا للحوكمة")}
    {t("p", "The Council’s charter for candid and accountable dialogue. Every session is held under one of three tiers, announced in advance.", "ميثاق المجلس لحوار صريح ومسؤول. تُعقد كل جلسة وفق أحد ثلاثة مستويات يُعلن عنه مسبقًا.", "dlg-intro")}
    <div class="dlg-tiers">{tiers}</div>
    <ul class="dlg-rules">
      <li>{t("strong", "The CCG Readout.", "الموجز الرسمي لمجلس كاتاليا للحوكمة.")} {t("span", "After Tier I and Tier II sessions, CCG publishes an official Readout of the ideas and conclusions. Tier II Readouts attribute nothing to any participant.", "بعد جلسات المستويين الأول والثاني، يصدر المجلس موجزًا رسميًا بالأفكار والخلاصات. ولا تنسب موجزات المستوى الثاني أيّ قول إلى أيّ مشارك.")}</li>
      <li>{t("strong", "Acceptance.", "القبول.")} {t("span", "Participants accept the CCG Protocol on registration.", "يقبل المشاركون بروتوكول مجلس كاتاليا للحوكمة عند التسجيل.")}</li>
    </ul>
    <p class="dlg-src"><span data-en="On the Chatham House Rule, see" data-ar="حول قاعدة تشاتام هاوس، انظر">On the Chatham House Rule, see</span> <a href="{CHR}" target="_blank" rel="noopener">chathamhouse.org</a></p>
  </section>
  <section id="formats">{t("h2", "The Formats", "صيغ الحوار")}<div class="dlg-grid">{fmts}</div></section>
  <section id="method">{t("h2", "The Method", "المنهج")}<ol class="dlg-steps">{steps}</ol></section>
  <section id="standards">{t("h2", "Our Standards", "معاييرنا")}<div class="dlg-prs">{prin}</div></section>
  <section class="dlg-cta" id="season">
    {t("h2", "The Inaugural Season", "الموسم الافتتاحي")}
    {t("p", "Participation is by invitation. Dates, themes and invitations will be announced through the Council’s official channels.", "المشاركة بالدعوة. تُعلَن المواعيد والموضوعات والدعوات عبر القنوات الرسمية للمجلس.")}
    <div class="dlg-btns"><a class="btn long" href="{ig}" target="_blank" rel="noopener" data-en="Follow @ccg.digital" data-ar="تابع ‎@ccg.digital">Follow @ccg.digital</a>{t("a", "Explore the Case Studies", "استكشف دراسات الحالة", "btn", f' href="{p}index.html"')}</div>
  </section>
</main>
{footer(p, tagline=False)}
{page_js}
<script>
(function(){{var g=document.getElementById('guide'),v=document.getElementById('guide-video');
var CH={{en:[8.6,17.6,27.9,42.5,54.1,64.9],ar:[9.8,18.5,28.8,45,56.2,66.4]}};
function lg(){{return document.documentElement.lang==='ar'?'ar':'en';}}
function load(){{var x=lg();v.poster='{p}assets/guide-dialogues-'+x+'.jpg?v=1';if(v.dataset.lang!==x){{v.dataset.lang=x;v.src='{p}assets/guide-dialogues-'+x+'.mp4?v=1';}}}}
document.getElementById('lang').addEventListener('click',function(){{setTimeout(load,0);}});
document.querySelectorAll('a.g-chap').forEach(function(a){{a.addEventListener('click',function(e){{e.preventDefault();load();v.currentTime=CH[lg()][+a.dataset.i];v.play();}});}});
document.getElementById('guide-open').onclick=function(){{load();g.showModal();v.currentTime=0;v.play().catch(function(){{}});}};
document.getElementById('guide-close').onclick=function(){{v.pause();g.close();}};
g.addEventListener('click',function(e){{if(e.target===g){{v.pause();g.close();}}}});load();}})();
</script>
</body>
</html>
"""
