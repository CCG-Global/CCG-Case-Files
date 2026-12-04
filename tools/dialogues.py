"""CCG Dialogues landing page (bilingual)."""
import html
from meta import SOCIAL
e = html.escape

def t(tag, en, ar, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} data-en="{e(en)}" data-ar="{e(ar)}">{e(en)}</{tag}>'

FORMATS = [
 ("01", "The Council Roundtable", "طاولة المجلس المستديرة",
  "Decision makers and experts, in confidence. Held under the Chatham House Rule, so that candour comes first.",
  "صنّاع قرار وخبراء، في سرية تامة. تُعقد وفق قاعدة تشاتام هاوس، لتكون الصراحة أولًا."),
 ("02", "The Fireside Conversation", "حديث المدفأة",
  "One distinguished guest. One decision that mattered. An unhurried conversation, recorded for the record.",
  "ضيف مرموق واحد. قرار واحد صنع الفارق. حوار متأنٍّ يُسجَّل للتاريخ."),
 ("03", "The Grand Debate", "المناظرة الكبرى",
  "One motion. Two sides. A vote before and after. Arguments are tested in the open, and the strongest prevails.",
  "مقترح واحد. فريقان. تصويت قبل المناظرة وبعدها. تُختبر الحجج علنًا، والأقوى يسود."),
 ("04", "The Next Generation Dialogue", "حوار الجيل القادم",
  "Tomorrow's leaders take on a real case and defend their answer before a panel.",
  "قادة الغد يتصدّون لحالة حقيقية، ويدافعون عن إجاباتهم أمام لجنة."),
]
STEPS = [
 ("The case", "الحالة", "Every dialogue rests on a CCG Case Study, read in full beforehand.", "يرتكز كل حوار على دراسة حالة من المجلس تُقرأ كاملة مسبقًا."),
 ("The question", "السؤال", "One decisive question frames the session.", "سؤال حاسم واحد يؤطّر الجلسة."),
 ("The evidence", "الدليل", "Facts and data first. Opinion follows.", "الحقائق والبيانات أولًا، ثم يأتي الرأي."),
 ("The debate", "النقاش", "Every argument is tested, without fear or favour.", "تُختبر كل حجة، بلا محاباة ولا تردّد."),
 ("The record", "الخلاصة", "Conclusions are published in Arabic and English, for those who decide.", "تُنشر الخلاصات بالعربية والإنجليزية، لمن يصنعون القرار."),
]
PRINCIPLES = [
 ("Evidence over rhetoric", "الدليل قبل البلاغة", "No argument stands without proof.", "لا تقوم حجة بلا برهان."),
 ("Candour with respect", "صراحة مع احترام", "Ideas are challenged. People are honoured.", "نتحدّى الأفكار، ونُكرم أصحابها."),
 ("The Gulf in focus", "الخليج في الصدارة", "Every lesson is measured against our region's future.", "يُقاس كل درس بمستقبل منطقتنا."),
 ("Two languages, one standard", "لغتان ومعيار واحد", "Arabic and English, with equal rigour.", "العربية والإنجليزية، بالدقة ذاتها."),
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
<meta name="description" content="CCG Dialogues convene leaders, policymakers and scholars around the decisions that shape nations. By the Cataleya Council for Governance.">
<meta property="og:title" content="CCG Dialogues">
<meta property="og:description" content="Where great decisions are debated.">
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
  {t("h1", "Where great decisions are debated.", "حيث تُناقَش القرارات الكبرى.")}
  {t("p", "Your daily dose of digital intellect", "جرعتك اليومية من الفكر الرقمي", "tagline")}
  {t("p", "CCG Dialogues convene leaders, policymakers and scholars around the decisions that shape nations. Each dialogue begins with evidence and ends with insight for the Gulf.", "تجمع حوارات CCG القادة وصنّاع السياسات والعلماء حول القرارات التي تصنع الأمم. يبدأ كل حوار بالدليل، وينتهي برؤية للخليج.", "lead")}
  <span class="dlg-soon">{t("span", "Inaugural season · By invitation", "الموسم الافتتاحي · بالدعوة")}</span>
</div></section>
<main class="wrap dlg">
  <section>{t("h2", "The Formats", "صيغ الحوار")}<div class="dlg-grid">{fmts}</div></section>
  <section>{t("h2", "The Method", "المنهج")}<ol class="dlg-steps">{steps}</ol></section>
  <section>{t("h2", "Our Standards", "معاييرنا")}<div class="dlg-prs">{prin}</div></section>
  <section class="dlg-cta">
    {t("h2", "The Inaugural Season", "الموسم الافتتاحي")}
    {t("p", "Participation is by invitation. Dates, themes and invitations will be announced through the Council’s official channels.", "المشاركة بالدعوة. تُعلَن المواعيد والموضوعات والدعوات عبر القنوات الرسمية للمجلس.")}
    <div class="dlg-btns"><a class="btn long" href="{ig}" target="_blank" rel="noopener" data-en="Follow @ccg.digital" data-ar="تابع ‎@ccg.digital">Follow @ccg.digital</a>{t("a", "Explore the Case Studies", "استكشف دراسات الحالة", "btn", f' href="{p}index.html"')}</div>
  </section>
</main>
{footer(p)}
{page_js}
</body>
</html>
"""
