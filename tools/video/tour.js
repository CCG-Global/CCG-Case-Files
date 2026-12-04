// Records the CCG navigation guide video. Usage: node tour.js <lang> <outdir>
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const lang = process.argv[2] || 'en';
const out = process.argv[3] || '/tmp/tour';
const BASE = 'file:///home/user/ccg-case-files/';
const AR = lang === 'ar';
// Optional narration timing: JSON array of 13 durations in ms (intro, 11 steps, outro)
const VO = process.argv[4] ? JSON.parse(fs.readFileSync(process.argv[4], 'utf8')) : null;
const H = (i, d, extra = 0) => VO ? Math.max(d, VO[i] + 450 - extra) : d;
const marks = [];

const T = {
  en: {
    introT: 'Navigation guide', introS: 'How to use CCG Case Studies, in one minute',
    search: 'Search by title, country or keyword, in English or Arabic.',
    cats: 'Categories: filter the library by Governance, Economics, Geopolitics, History, Law or Philosophy.',
    card: 'Every topic is a card: its category, title and a short summary.',
    brief: 'Read brief: a five-minute read covering what happened, why, how it worked, the results and the lessons.',
    long: 'Read Case Study: the full version, about 2,000 words in 10 parts.',
    facts: 'Key facts at a glance.',
    chart: 'Data and charts, always with their source.',
    pdf: 'Download PDF: every brief and Case Study downloads as a branded PDF.',
    cite: 'Using our work? Please cite CCG. Copy the citation at the end of every page.',
    follow: 'Follow @ccg.digital on Instagram for the daily stories. The icon is also at the top of every page.',
    lang: 'Switch between English and العربية at any time.',
    outroT: 'Real cases. Real lessons.', outroS: 'Published to inform decisions and shape policy.',
    step: 'Step',
  },
  ar: {
    introT: 'دليل التصفح', introS: 'كيف تستخدم دراسات الحالة من CCG في دقيقة واحدة',
    search: 'ابحث بالعنوان أو البلد أو الكلمة المفتاحية، بالعربية أو بالإنجليزية.',
    cats: 'الفئات: صنّف المكتبة حسب الحوكمة أو الاقتصاد أو الجغرافيا السياسية أو التاريخ أو القانون أو الفلسفة.',
    card: 'لكل موضوع بطاقة تعرض فئته وعنوانه وملخصًا قصيرًا.',
    brief: 'اقرأ الموجز: قراءة في خمس دقائق عن ماذا حدث، ولماذا، وكيف جرى، والنتائج والدروس.',
    long: 'اقرأ دراسة الحالة: النسخة الكاملة، نحو 2,000 كلمة في عشرة أجزاء.',
    facts: 'الحقائق الرئيسية في لمحة.',
    chart: 'بيانات ورسوم بيانية، مع مصادرها دائمًا.',
    pdf: 'تنزيل بصيغة PDF: يمكن تنزيل كل موجز وكل دراسة حالة بهوية المجلس.',
    cite: 'تستخدم أعمالنا؟ يُرجى الاستشهاد بالمجلس. انسخ صيغة الاستشهاد في نهاية كل صفحة.',
    follow: 'تابع ‎@ccg.digital على إنستغرام لقصصنا اليومية. تجد الأيقونة أيضًا أعلى كل صفحة.',
    lang: 'بدّل بين العربية وEnglish في أي وقت.',
    outroT: 'حالات واقعية. دروس واقعية.', outroS: 'يُنشر لتوجيه القرار وصناعة السياسات.',
    step: 'الخطوة',
  },
}[lang];

const INIT = require('./overlay.js');

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, recordVideo: { dir: out, size: { width: 1280, height: 720 } } });
  await ctx.addInitScript({ content: INIT });
  const p = await ctx.newPage();
  const t0 = Date.now(); const mark = () => marks.push(Date.now() - t0);
  const w = ms => p.waitForTimeout(ms);
  const ev = (fn, ...a) => p.evaluate(fn, ...a);
  const TOTAL = 11; let n = 0;
  const step = async (sel, text, hold) => { n++; mark(); hold = H(n, hold, n === 1 ? 2900 : n === 2 ? 2100 : 0); await ev(([s, t, l, f]) => { __tour.prog(f); __tour.show(s, t, l); }, [sel, text, AR ? `${T.step} ${n} من ${TOTAL}` : `${T.step} ${n} / ${TOTAL}`, n / TOTAL]); await w(hold); };
  const scrollTo = async (sel, frac, ms = 900) => { await ev(([s, f, m]) => __tour.scrollTo(__tour.yOf(s, f), m), [sel, frac, ms]); };

  await p.goto(BASE + 'case-studies/index.html?lang=' + lang);
  await p.evaluate(() => document.fonts.ready);
  await ev(([t, s]) => __tour.card(t, s, '../assets/ccg-logo.png'), [T.introT, T.introS]);
  mark(); await w(H(0, 2800, 900)); await ev(() => __tour.uncard()); await w(900);

  await scrollTo('.panel', 0.25); await w(500);
  await step('.search', T.search, 1500);
  await p.click('#q'); await p.keyboard.type(AR ? 'النفط' : 'oil', { delay: 180 }); await w(1500);
  await p.fill('#q', ''); await p.dispatchEvent('#q', 'input'); await w(500);

  await step('#chips', T.cats, 2600);
  await p.locator('#chips .chip').nth(2).click(); await w(1500); await p.locator('#chips .chip').nth(0).click(); await w(600);

  await ev(() => __tour.hide()); await scrollTo('#grid', 0.18); await w(600);
  await step('#grid .card', T.card, 3000);
  await step('#grid .card .btn.brief', T.brief, 4200);
  await step('#grid .card .btn.long', T.long, 3600);

  await ev(() => __tour.hide()); await w(300);
  await p.goto(BASE + 'case-studies/economics/ccg-cs-002-norway-oil-fund.html?lang=' + lang);
  await p.evaluate(() => document.fonts.ready); await w(700);
  await step('.hero .actions button.btn', T.pdf, 3800);

  const body = AR ? '#ar-body' : '#en-body';
  await ev(() => __tour.hide()); await scrollTo(body + ' .factbox', 0.15, 1400); await w(400);
  await step(body + ' .factbox', T.facts, 2600);
  await ev(() => __tour.hide()); await scrollTo(body + ' figure.chart', 0.12, 2200); await w(400);
  await step(body + ' figure.chart', T.chart, 2800);
  await ev(() => __tour.hide()); await scrollTo(body + ' .cite', 0.5, 2600); await w(400);
  await step(body + ' .cite', T.cite, 3800);
  await ev(() => __tour.hide()); await scrollTo('footer.site', 0.55, 1200); await w(400);
  await step('footer.site .f-ig', T.follow, 3600);
  await ev(() => __tour.hide()); await ev(() => __tour.scrollTo(0, 1600)); await w(400);
  await step('#lang', T.lang, 3000);
  await ev(() => { __tour.hide(); __tour.prog(1); });
  await ev(([t, s]) => __tour.card(t, s, '../../assets/ccg-logo.png'), [T.outroT, T.outroS]);
  mark(); await w(H(12, 3000) + 600);
  const vid = await p.video().path();
  await ctx.close(); await b.close();
  fs.renameSync(vid, path.join(out, `guide-${lang}.webm`));
  fs.writeFileSync(path.join(out, `marks-${lang}.json`), JSON.stringify(marks));
  console.log('done', path.join(out, `guide-${lang}.webm`));
})();
