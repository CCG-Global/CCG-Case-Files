"""CCG Dialogues landing page (bilingual)."""
import html
from meta import SOCIAL
e = html.escape

def t(tag, en, ar, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} data-en="{e(en)}" data-ar="{e(ar)}">{e(en)}</{tag}>'

FORMATS = [
 ("01", "Council Roundtable", "طاولة المجلس المستديرة",
  "A closed-door session of 8 to 12 decision makers and experts under the Chatham House Rule: what is said may be used, but not attributed.",
  "جلسة مغلقة تضم من 8 إلى 12 من صانعي القرار والخبراء وفق قاعدة تشاتام هاوس: يجوز استخدام ما يُقال دون نسبته إلى قائله."),
 ("02", "Fireside Conversation", "حديث المدفأة",
  "One guest in a long-form conversation with a CCG moderator about a decision they made or studied. Recorded and published.",
  "ضيف واحد في حوار مطوّل مع محاور من المجلس حول قرار اتخذه أو درسه. يُسجَّل ويُنشر."),
 ("03", "Majlis Debate", "مناظرة المجلس",
  "Two sides argue a motion drawn from a Case Study. The audience votes before and after, so we can see who changed their mind.",
  "فريقان يتناظران حول مقترح مستمد من دراسة حالة. يصوّت الحضور قبل المناظرة وبعدها لنرى من غيّر رأيه."),
 ("04", "Next Generation Dialogue", "حوار الجيل القادم",
  "Students and young professionals work through a real case in teams, then present their answer to a panel.",
  "يعمل الطلاب والمهنيون الشباب في فرق على حالة حقيقية، ثم يعرضون إجابتهم أمام لجنة."),
]
STEPS = [
 ("Start from a case", "ننطلق من حالة", "Every dialogue begins with a CCG Case Study that all participants read in advance.", "يبدأ كل حوار بدراسة حالة من المجلس يقرأها جميع المشاركين مسبقًا."),
 ("Ask the hook question", "نطرح السؤال المحوري", "One clear question frames the session, such as: could this work in the Gulf?", "سؤال واحد واضح يؤطّر الجلسة، مثل: هل ينجح هذا في الخليج؟"),
 ("Hear the evidence", "نستمع إلى الأدلة", "Short opening remarks set out the facts, the data and the competing views.", "مداخلات افتتاحية قصيرة تعرض الحقائق والبيانات ووجهات النظر المختلفة."),
 ("Debate openly", "نتحاور بصراحة", "Participants test the arguments, disagree respectfully and look for what would work.", "يختبر المشاركون الحجج، ويختلفون باحترام، ويبحثون عمّا ينجح فعلًا."),
 ("Publish the takeaways", "ننشر الخلاصات", "Key insights are published in English and Arabic on this portal and on @ccg.digital.", "تُنشر أبرز الخلاصات بالعربية والإنجليزية على هذه البوابة وعلى ‎@ccg.digital."),
]
PRINCIPLES = [
 ("Evidence first", "الدليل أولًا", "Arguments start from facts and sources, not slogans.", "تنطلق الحجج من الحقائق والمصادر، لا من الشعارات."),
 ("Respectful disagreement", "اختلاف يحترم الآخر", "Ideas are challenged; people are not.", "نناقش الأفكار، لا الأشخاص."),
 ("The Gulf angle", "البعد الخليجي", "Every dialogue asks what the lesson means for our region.", "يسأل كل حوار ماذا يعني الدرس لمنطقتنا."),
 ("Two languages", "لغتان", "Dialogues and their outputs are in Arabic and English.", "الحوارات ومخرجاتها بالعربية والإنجليزية."),
]

def dialogues_page(topbar, footer, switcher, page_js):
    p = "../"
    ig = SOCIAL.get("instagram", "#")
    fmts = "".join(f'<article class="dlg-card"><span class="dlg-n">{n}</span>{t("h3", en, ar)}{t("p", den, dar)}</article>' for n, en, ar, den, dar in FORMATS)
    steps = "".join(f'<li>{t("strong", en, ar)}{t("span", den, dar)}</li>' for en, ar, den, dar in STEPS)
    prin = "".join(f'<div class="dlg-pr">{t("h3", en, ar)}{t("p", den, dar)}</div>' for en, ar, den, dar in PRINCIPLES)
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CCG Dialogues | Cataleya Council for Governance</title>
<meta name="description" content="CCG Dialogues: roundtables, conversations and debates on governance, built on real Case Studies, by the Cataleya Council for Governance.">
<meta property="og:title" content="CCG Dialogues">
<meta property="og:description" content="Real cases. Open dialogue. Roundtables, conversations and debates on governance.">
<link rel="icon" type="image/png" sizes="32x32" href="{p}assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="{p}assets/icons/apple-touch-icon.png">
<link rel="manifest" href="{p}manifest.webmanifest">
<meta name="theme-color" content="#1f2927">
<link rel="stylesheet" href="{p}assets/style.css?v=15">
</head>
<body class="dialogues">
{topbar(p, p + 'index.html')}
<section class="hero"><div class="wrap">
  {switcher(p, 'dialogues')}
  {t("h1", "Real cases. Open dialogue.", "حالات واقعية. حوار مفتوح.")}
  {t("p", "Your daily dose of digital intellect", "جرعتك اليومية من الفكر الرقمي", "tagline")}
  {t("p", "CCG Dialogues bring decision makers, scholars, practitioners and young leaders to one table to debate the questions behind our Case Studies, and to ask what the lessons mean for the Gulf.", "تجمع حوارات CCG صانعي القرار والباحثين والممارسين والقادة الشباب حول طاولة واحدة لمناقشة الأسئلة التي تطرحها دراسات الحالة، ولنسأل ماذا تعني دروسها للخليج.", "lead")}
  <span class="dlg-soon">{t("span", "First programme coming soon", "البرنامج الأول قريبًا")}</span>
</div></section>
<main class="wrap dlg">
  <section>{t("h2", "Formats", "الصيغ")}<div class="dlg-grid">{fmts}</div></section>
  <section>{t("h2", "How a dialogue works", "كيف يجري الحوار")}<ol class="dlg-steps">{steps}</ol></section>
  <section>{t("h2", "Our principles", "مبادئنا")}<div class="dlg-prs">{prin}</div></section>
  <section class="dlg-cta">
    {t("h2", "Be part of the first dialogue", "كن جزءًا من الحوار الأول")}
    {t("p", "Dates, themes and invitations for the first CCG Dialogues programme will be announced on Instagram. Follow us to be the first to know.", "سيُعلن عن مواعيد برنامج حوارات CCG الأول وموضوعاته ودعواته عبر إنستغرام. تابعنا لتكون أول من يعلم.")}
    <div class="dlg-btns"><a class="btn long" href="{ig}" target="_blank" rel="noopener" data-en="Follow @ccg.digital" data-ar="تابع ‎@ccg.digital">Follow @ccg.digital</a>{t("a", "Browse the Case Studies", "تصفّح دراسات الحالة", "btn", f' href="{p}index.html"')}</div>
  </section>
</main>
{footer(p)}
{page_js}
</body>
</html>
"""
