"""CCG Home (landing) page, bilingual."""
import html
from meta import SOCIAL
e = html.escape

def t(tag, en, ar, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} data-en="{e(en)}" data-ar="{e(ar)}">{e(en)}</{tag}>'

PURPOSE = [
 ("At CCG, we believe that the advancement of societies and institutions rests upon the strength of knowledge, the quality of governance, the integrity of leadership, and the capacity to translate ideas into meaningful action.",
  "نؤمن في مجلس كاتاليا للحوكمة بأن تقدّم المجتمعات والمؤسسات يقوم على قوة المعرفة، وجودة الحوكمة، ونزاهة القيادة، والقدرة على تحويل الأفكار إلى عمل ذي أثر."),
 ("Through research, analysis, knowledge dissemination, intellectual exchange and educational initiatives, we seek to contribute to a deeper understanding of the forces shaping our institutions, economies and societies.",
  "ومن خلال البحث والتحليل ونشر المعرفة والتبادل الفكري والمبادرات التعليمية، نسعى إلى الإسهام في فهم أعمق للقوى التي تشكّل مؤسساتنا واقتصاداتنا ومجتمعاتنا."),
 ("We regard knowledge not merely as an accumulation of information, but as a foundation for sound judgment, responsible decision-making and sustainable progress.",
  "ونرى المعرفة لا مجرد تراكم للمعلومات، بل أساسًا للحكم السديد، والقرار المسؤول، والتقدّم المستدام."),
 ("As a platform for intellectual inquiry and institutional advancement, CCG aspires to bridge the worlds of academia, government, business and society.",
  "وبوصفه منصة للبحث الفكري والارتقاء المؤسسي، يطمح مجلس كاتاليا للحوكمة إلى مدّ الجسور بين عوالم الأكاديميا والحكومة والأعمال والمجتمع."),
]
FIELDS = [("Governance","الحوكمة"),("Public affairs","الشؤون العامة"),("Public policy","السياسات العامة"),("Economics","الاقتصاد"),("Institutional development","التطوير المؤسسي"),("Leadership","القيادة"),("Education","التعليم"),("Strategic thought","الفكر الاستراتيجي")]
LETTER = [
 ("Cataleya Council for Governance (CCG) extends its best compliments to its local, regional and international valued stakeholders.",
  "يتقدّم مجلس كاتاليا للحوكمة بأطيب تحياته إلى شركائه الكرام على المستويات المحلية والإقليمية والدولية."),
 ("At CCG, we believe that the advancement of societies and institutions rests upon the strength of knowledge, the quality of governance, the integrity of leadership, and the capacity to translate ideas into meaningful action. In an increasingly interconnected and rapidly evolving world, addressing complex challenges requires more than conventional approaches; it demands informed perspectives, intellectual curiosity, institutional excellence, and a commitment to continuous learning.",
  "نؤمن في مجلس كاتاليا للحوكمة بأن تقدّم المجتمعات والمؤسسات يقوم على قوة المعرفة، وجودة الحوكمة، ونزاهة القيادة، والقدرة على تحويل الأفكار إلى عمل ذي أثر. وفي عالم يزداد ترابطًا ويتطوّر بسرعة، يتطلّب التصدّي للتحديات المعقّدة أكثر من المقاربات التقليدية؛ إنه يتطلّب رؤى مستنيرة، وفضولًا فكريًا، وتميّزًا مؤسسيًا، والتزامًا بالتعلّم المستمر."),
 ("Our vision extends across the interconnected fields of governance, public affairs, public policy, economics, institutional development, leadership, education, and strategic thought. Through research, analysis, knowledge dissemination, intellectual exchange, and educational initiatives, we seek to contribute to a deeper understanding of the forces shaping our institutions, economies, and societies.",
  "وتمتدّ رؤيتنا عبر مجالات مترابطة هي الحوكمة، والشؤون العامة، والسياسات العامة، والاقتصاد، والتطوير المؤسسي، والقيادة، والتعليم، والفكر الاستراتيجي. ومن خلال البحث والتحليل ونشر المعرفة والتبادل الفكري والمبادرات التعليمية، نسعى إلى الإسهام في فهم أعمق للقوى التي تشكّل مؤسساتنا واقتصاداتنا ومجتمعاتنا."),
 ("We regard knowledge not merely as an accumulation of information, but as a foundation for sound judgment, responsible decision-making, and sustainable progress. Accordingly, we strive to cultivate an environment in which ideas are examined critically, perspectives are challenged constructively, and knowledge is developed, shared, and applied with purpose.",
  "ونرى المعرفة لا مجرد تراكم للمعلومات، بل أساسًا للحكم السديد، والقرار المسؤول، والتقدّم المستدام. ولذلك نسعى إلى بناء بيئة تُفحص فيها الأفكار بعين ناقدة، وتُناقش فيها الرؤى بروح بنّاءة، وتُطوَّر فيها المعرفة وتُتبادل وتُطبَّق عن قصد."),
 ("As a platform for intellectual inquiry and institutional advancement, CCG aspires to bridge the worlds of academia, government, business, and society. We recognize the importance of constructive dialogue between public institutions and private organizations, policymakers and practitioners, scholars and emerging leaders. By bringing together diverse disciplines, experiences, and perspectives, we seek to encourage collaboration, identify common ground, and contribute to solutions that respond to the complexities of our time.",
  "وبوصفه منصة للبحث الفكري والارتقاء المؤسسي، يطمح مجلس كاتاليا للحوكمة إلى مدّ الجسور بين عوالم الأكاديميا والحكومة والأعمال والمجتمع. وندرك أهمية الحوار البنّاء بين المؤسسات العامة والقطاع الخاص، وبين صنّاع السياسات والممارسين، وبين الباحثين والقادة الصاعدين. ومن خلال الجمع بين تخصّصات وتجارب ورؤى متنوّعة، نسعى إلى تشجيع التعاون، وإيجاد أرضية مشتركة، والإسهام في حلول تستجيب لتعقيدات عصرنا."),
 ("Equally central to our mission is the pursuit of educational and professional excellence. We believe that capable institutions are built by capable people, and that developing the next generation of informed leaders, critical thinkers, and responsible professionals is essential to long-term societal advancement. Through our commitment to learning, intellectual development, and the exchange of expertise, we aspire to foster a culture of excellence that extends beyond conventional educational and professional boundaries.",
  "ومن صميم رسالتنا كذلك السعي إلى التميّز التعليمي والمهني. فنحن نؤمن بأن المؤسسات القادرة يبنيها أناس قادرون، وبأن إعداد جيل جديد من القادة الواعين والمفكّرين الناقدين والمهنيين المسؤولين ضرورة لتقدّم المجتمع على المدى البعيد. ومن خلال التزامنا بالتعلّم والتطوّر الفكري وتبادل الخبرات، نطمح إلى ترسيخ ثقافة تميّز تتجاوز الحدود التعليمية والمهنية التقليدية."),
 ("We recognize that meaningful progress is a collective undertaking. It requires the participation of governments, public authorities, international organizations, academic institutions, businesses, civil society, and individuals who share an appreciation for knowledge, integrity, and excellence. We therefore welcome opportunities for dialogue, cooperation, research partnerships, educational initiatives, and constructive engagement with all those committed to advancing these principles.",
  "وندرك أن التقدّم الحقيقي عمل جماعي، يتطلّب مشاركة الحكومات والسلطات العامة والمنظمات الدولية والمؤسسات الأكاديمية وقطاع الأعمال والمجتمع المدني والأفراد الذين يقدّرون المعرفة والنزاهة والتميّز. ولذلك نرحّب بفرص الحوار والتعاون والشراكات البحثية والمبادرات التعليمية والتواصل البنّاء مع كل من يلتزم بتعزيز هذه المبادئ."),
 ("As we continue to develop our institutional presence and broaden the scope of our work, we reaffirm our commitment to intellectual integrity, professional standards, independent thinking, and the pursuit of knowledge in the public interest.",
  "ومع مواصلة تطوير حضورنا المؤسسي وتوسيع نطاق عملنا، نجدّد التزامنا بالنزاهة الفكرية، والمعايير المهنية، والتفكير المستقل، والسعي إلى المعرفة خدمةً للمصلحة العامة."),
 ("At CCG, we seek not only to understand the world as it is, but to examine the possibilities of what it can become. We look forward to building meaningful relationships, exchanging knowledge, and contributing together to a more informed, capable, and progressive future.",
  "نسعى في مجلس كاتاليا للحوكمة لا إلى فهم العالم كما هو فحسب، بل إلى استكشاف ما يمكن أن يصير إليه. ونتطلّع إلى بناء علاقات ذات معنى، وتبادل المعرفة، والإسهام معًا في مستقبل أكثر وعيًا وقدرة وتقدّمًا."),
]
INDEPENDENCE = [
 ("CCG is an independent council. Its research, Case Studies and Dialogues are guided by intellectual integrity, professional standards and the public interest.",
  "مجلس كاتاليا للحوكمة مجلس مستقل. تسترشد أبحاثه ودراسات الحالة والحوارات التي يعقدها بالنزاهة الفكرية والمعايير المهنية والمصلحة العامة."),
 ("CCG takes no partisan position. Every publication rests on evidence and cited sources, presents competing views fairly, and leaves the reader to judge.",
  "لا يتبنّى المجلس موقفًا حزبيًا. ويستند كل ما ينشره إلى الأدلة والمصادر الموثّقة، ويعرض الآراء المتباينة بإنصاف، ويترك الحكم للقارئ."),
 ("CCG speaks to a global audience. Each Case Study is examined from the perspective of those it affects most, wherever they are.",
  "يخاطب المجلس جمهورًا عالميًا، وتُدرس كل حالة من منظور الأكثر تأثرًا بها، أينما كانوا."),
]
# Guide chapters in priority order: (en title, ar title, en text, ar text, href relative to root)
CHAPTERS = [
 ("Home and Statement of Purpose", "الرئيسية وبيان الغاية", "Who CCG is, what it stands for and the fields it serves.", "من هو المجلس، وما الذي يمثّله، والمجالات التي يخدمها.", "#purpose"),
 ("Case Studies", "دراسات الحالة", "Real decisions and reforms, each as a five-minute brief and a full 10-part Case Study.", "قرارات وإصلاحات حقيقية، لكلّ منها موجز في خمس دقائق ودراسة حالة كاملة من عشرة أجزاء.", "case-studies/index.html"),
 ("CCG Dialogues", "حوارات المجلس", "Roundtables, conversations and debates on governance and public policy.", "طاولات مستديرة وحوارات ومناظرات في الحوكمة والسياسات العامة.", "dialogues/index.html"),
 ("The CCG Protocol", "بروتوكول المجلس", "The charter for every dialogue: On Record, Unattributed or Closed Council.", "ميثاق كل حوار: علني ومنسوب، أو دون نسبة، أو المجلس المغلق.", "dialogues/index.html#protocol"),
 ("Independence Statement", "بيان الاستقلالية", "How CCG keeps its work evidence-based, non-partisan and global.", "كيف يحافظ المجلس على عمل قائم على الأدلة، غير منحاز، وعالمي.", "#independence"),
 ("Search and categories", "البحث والفئات", "Find any Case Study by title, country or keyword, in English or Arabic.", "اعثر على أيّ دراسة حالة بالعنوان أو البلد أو الكلمة المفتاحية، بالعربية أو بالإنجليزية.", "case-studies/index.html"),
 ("Downloads and citation", "التنزيل والاستشهاد", "Every brief and Case Study downloads as a branded PDF with a ready citation.", "يمكن تنزيل كل موجز ودراسة حالة بصيغة PDF مع صيغة استشهاد جاهزة.", "case-studies/index.html"),
 ("Follow CCG", "تابع المجلس", "Daily stories on Instagram at @ccg.digital.", "قصص يومية على إنستغرام عبر ‎@ccg.digital.", "IG"),
]

def home_page(topbar, footer, switcher, ALL):
    p = ""
    ig = SOCIAL.get("instagram", "#")
    n = len(ALL)
    purpose = "".join(t("p", en, ar) for en, ar in PURPOSE)
    fields = "".join(t("span", en, ar, "chip") for en, ar in FIELDS)
    letter = "".join(t("p", en, ar) for en, ar in LETTER)
    indep = "".join(t("p", en, ar) for en, ar in INDEPENDENCE)
    chap = "".join(
        f'<li><a class="g-chap" href="{ig if h == "IG" else h}"{" target=\"_blank\" rel=\"noopener\"" if h == "IG" else ""} data-i="{i}"><span class="g-n">{i+1:02d}</span>{t("strong", te, ta)}{t("span", de, da)}</a></li>'
        for i, (te, ta, de, da, h) in enumerate(CHAPTERS))
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cataleya Council for Governance (CCG)</title>
<meta name="description" content="Cataleya Council for Governance (CCG): research, Case Studies and Dialogues on governance, public policy, economics and leadership.">
<meta property="og:title" content="Cataleya Council for Governance (CCG)">
<meta property="og:description" content="Delivering Impact. Building Bridges. Harnessing Synergies.">
<link rel="icon" type="image/png" sizes="32x32" href="assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="assets/icons/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#1f2927">
<meta name="apple-mobile-web-app-title" content="CCG">
<link rel="stylesheet" href="assets/style.css?v=17">
</head>
<body class="home">
{topbar(p, 'index.html')}
<section class="hero home-hero"><div class="wrap">
  {switcher(p, 'home')}
  <h1 class="home-motto"><span data-en="Delivering Impact." data-ar="نصنع الأثر.">Delivering Impact.</span> <span data-en="Building Bridges." data-ar="نبني الجسور.">Building Bridges.</span> <span data-en="Harnessing Synergies." data-ar="نُسخّر التكامل.">Harnessing Synergies.</span></h1>
  {t("p", "At CCG, we seek not only to understand the world as it is, but to examine the possibilities of what it can become.", "نسعى في مجلس كاتاليا للحوكمة لا إلى فهم العالم كما هو فحسب، بل إلى استكشاف ما يمكن أن يصير إليه.", "lead")}
  <div class="home-ctas">
    {t("a", "Explore the Case Studies", "استكشف دراسات الحالة", "btn long", ' href="case-studies/index.html"')}
    {t("a", "CCG Dialogues", "حوارات المجلس", "btn brief", ' href="dialogues/index.html"')}
    <button class="guide-btn" id="guide-open" type="button"><span class="play"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z" fill="currentColor"/></svg></span><span data-en="Navigation guide" data-ar="دليل التصفح">Navigation guide</span></button>
  </div>
</div></section>
<dialog class="guide" id="guide" aria-labelledby="guide-title">
  <div class="guide-head"><h2 id="guide-title" data-en="Navigation guide" data-ar="دليل التصفح">Navigation guide</h2><button class="guide-close" id="guide-close" type="button" aria-label="Close">&times;</button></div>
  <video id="guide-video" controls playsinline preload="none" poster="assets/guide-home-en.jpg?v=1"></video>
  <ol class="guide-steps g-chapters">{chap}</ol>
</dialog>
<main class="wrap home-main">
  <section id="purpose" class="h-sec">
    {t("h2", "Statement of Purpose", "بيان الغاية")}
    <div class="h-cols"><div class="h-text">{purpose}</div>
    <aside class="h-fields">{t("h3", "Our fields", "مجالاتنا")}<div class="chips">{fields}</div></aside></div>
  </section>
  <section class="h-sec">
    {t("h2", "Our Work", "أعمالنا")}
    <div class="dlg-grid h-work">
      <a class="dlg-card" href="case-studies/index.html"><span class="dlg-n">{n}</span>{t("h3", "Case Studies", "دراسات الحالة")}{t("p", "Real institutions, reforms and decisions, each as a brief and a full 10-part study, in English and Arabic.", "مؤسسات وإصلاحات وقرارات حقيقية، لكلّ منها موجز ودراسة كاملة من عشرة أجزاء، بالعربية والإنجليزية.")}</a>
      <a class="dlg-card" href="dialogues/index.html"><span class="dlg-n">04</span>{t("h3", "CCG Dialogues", "حوارات المجلس")}{t("p", "Four formats of dialogue on governance and public policy, from closed roundtables to open debates.", "أربع صيغ للحوار في الحوكمة والسياسات العامة، من الطاولات المغلقة إلى المناظرات المفتوحة.")}</a>
      <a class="dlg-card" href="dialogues/index.html#protocol"><span class="dlg-n">III</span>{t("h3", "The CCG Protocol", "بروتوكول المجلس")}{t("p", "Three tiers that govern every session: On Record, Unattributed and Closed Council.", "ثلاثة مستويات تحكم كل جلسة: علني ومنسوب، ودون نسبة، والمجلس المغلق.")}</a>
    </div>
  </section>
  <section id="independence" class="h-sec h-indep">
    {t("h2", "Independence Statement", "بيان الاستقلالية")}
    {indep}
  </section>
  <section class="h-sec h-letter">
    {t("h2", "A Message to Our Stakeholders", "رسالة إلى شركائنا")}
    {t("p", "To our esteemed stakeholders and the wider community,", "إلى شركائنا الكرام والمجتمع الأوسع،", "h-salute")}
    <details class="h-more"><summary data-en="Read the full message" data-ar="اقرأ الرسالة كاملة">Read the full message</summary>
    {letter}
    {t("p", "With highest regards,", "مع خالص التقدير،")}
    </details>
    <p class="h-sign"><strong data-en="Cataleya Council for Governance (CCG)" data-ar="مجلس كاتاليا للحوكمة">Cataleya Council for Governance (CCG)</strong><br><em data-en="Delivering Impact. Building Bridges. Harnessing Synergies." data-ar="نصنع الأثر. نبني الجسور. نُسخّر التكامل.">Delivering Impact. Building Bridges. Harnessing Synergies.</em><br><span class="h-cv" data-en="Circulating Value" data-ar="تدوير القيمة">Circulating Value</span></p>
  </section>
</main>
{footer(p)}
<script>
(function(){{var p=new URLSearchParams(location.search);var l=p.get('lang')||localStorage.getItem('ccg-lang')||'en';
var g=document.getElementById('guide'),v=document.getElementById('guide-video');
function set(x){{l=x;localStorage.setItem('ccg-lang',x);var r=document.documentElement;r.lang=x;r.dir=x==='ar'?'rtl':'ltr';
document.querySelectorAll('[data-en]').forEach(function(el){{el.textContent=el.getAttribute('data-'+x);}});
document.getElementById('lang').textContent=x==='ar'?'English':'العربية';
document.title=x==='ar'?'مجلس كاتاليا للحوكمة':'Cataleya Council for Governance (CCG)';
v.poster='assets/guide-home-'+x+'.jpg?v=1';if(v.dataset.lang!==x){{v.dataset.lang=x;v.src='assets/guide-home-'+x+'.mp4?v=1';}}
document.querySelectorAll('a.g-chap').forEach(function(a){{var h=a.getAttribute('href');if(h.indexOf('http')!==0&&h.charAt(0)!=='#'){{a.href=h.split('?')[0].split('#')[0]+'?lang='+x+(h.indexOf('#')>0?h.slice(h.indexOf('#')):'');}}}});
var u=new URL(location.href);u.searchParams.set('lang',x);history.replaceState(null,'',u);}}
document.getElementById('lang').onclick=function(){{set(l==='en'?'ar':'en');}};
/* chapter start times in the guide video (seconds) */
var CH={{en:[7.8,17.2,30,40.7,51.7,62.5,70.4,78.5],ar:[8.4,18,33.2,45.1,56.4,66.8,75.7,84.2]}};
document.querySelectorAll('a.g-chap').forEach(function(a){{a.addEventListener('click',function(e){{var i=+a.dataset.i,t=(CH[l]||[])[i];
if(typeof t==='number'){{e.preventDefault();v.currentTime=t;v.play();return;}}
var h=a.getAttribute('href');if(h.charAt(0)==='#'){{e.preventDefault();v.pause();g.close();var el=document.querySelector(h);if(el)el.scrollIntoView({{behavior:'smooth'}});}}}});}});
document.getElementById('guide-open').onclick=function(){{g.showModal();}};
document.getElementById('guide-close').onclick=function(){{v.pause();g.close();}};
g.addEventListener('click',function(e){{if(e.target===g){{v.pause();g.close();}}}});
set(l);}})();
</script>
</body>
</html>
"""
