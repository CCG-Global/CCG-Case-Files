// Records the per-page navigation guides (Home, Dialogues).
// Usage: node tour_pages.js <home|dialogues> <en|ar> <outdir> [durations.json]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const INIT = require('./overlay.js');
const [page = 'home', lang = 'en', out = '/tmp/tour'] = process.argv.slice(2);
const VO = process.argv[5] ? JSON.parse(fs.readFileSync(process.argv[5], 'utf8')) : null;
const BASE = 'file:///home/user/ccg-case-files/';
const AR = lang === 'ar';
const H = (i, d) => (VO && VO[i] ? Math.max(d, VO[i] + 450) : d);
const L = (en, ar) => (AR ? ar : en);

const TOURS = {
  home: {
    intro: [L('Navigation guide', 'دليل التصفح'), L('The Cataleya Council for Governance, in ninety seconds', 'مجلس كاتاليا للحوكمة في تسعين ثانية')],
    outro: [L('Delivering Impact. Building Bridges.', 'نصنع الأثر. نبني الجسور.'), L('Circulating Value', 'تدوير القيمة')],
    label: L('Chapter', 'الفصل'),
    steps: [
      { go: 'index.html', sel: '#purpose', frac: 0.12, text: L('Home: who we are, our purpose and our fields.', 'الرئيسية: من نحن، وغايتنا، ومجالاتنا.') },
      { go: 'case-studies/index.html', sel: '#grid .card', frac: 0.15, text: L('Case Studies: a five-minute brief and a full ten-part study for every case.', 'دراسات الحالة: موجز في خمس دقائق ودراسة كاملة من عشرة أجزاء لكل حالة.') },
      { go: 'dialogues/index.html', sel: '.dlg-grid', frac: 0.15, text: L('CCG Dialogues: four formats, from closed roundtables to open debates.', 'حوارات المجلس: أربع صيغ، من الطاولات المغلقة إلى المناظرات المفتوحة.') },
      { sel: '#protocol .dlg-tiers', frac: 0.2, text: L('The CCG Protocol: On Record, Unattributed, or Closed Council.', 'بروتوكول المجلس: علني ومنسوب، أو دون نسبة، أو المجلس المغلق.') },
      { go: 'index.html', sel: '#independence', frac: 0.12, text: L('Independence Statement: evidence-based, non-partisan, global.', 'بيان الاستقلالية: قائم على الأدلة، غير منحاز، عالمي.') },
      { go: 'case-studies/index.html', sel: '.search', frac: 0.25, text: L('Search by title, country or keyword, or filter by category.', 'ابحث بالعنوان أو البلد أو الكلمة المفتاحية، أو صنّف حسب الفئة.'), type: L('oil', 'النفط') },
      { go: 'case-studies/economics/ccg-cs-002-norway-oil-fund.html', sel: '.hero .actions button.btn', text: L('Download any brief or Case Study as a PDF, and copy the citation.', 'نزّل أيّ موجز أو دراسة حالة بصيغة PDF، وانسخ صيغة الاستشهاد.') },
      { sel: '#lang', top: true, text: L('Switch language at the top, and follow @ccg.digital on Instagram.', 'بدّل اللغة من أعلى الصفحة، وتابع ‎@ccg.digital على إنستغرام.') },
    ],
  },
  dialogues: {
    intro: [L('CCG Dialogues', 'حوارات المجلس'), L('How our dialogue programme works, in one minute', 'كيف يعمل برنامج الحوارات، في دقيقة واحدة')],
    outro: [L('Where Policy Is Tested.', 'حيث تُختبر السياسات.'), L('Cataleya Council for Governance', 'مجلس كاتاليا للحوكمة')],
    label: L('Chapter', 'الفصل'),
    steps: [
      { go: 'dialogues/index.html', sel: '.dlg-hero h1', top: true, text: L('Leaders, policymakers and scholars, testing policy before it is made.', 'قادة وصنّاع سياسات وباحثون، يختبرون السياسات قبل أن تُصنع.') },
      { sel: '.dlg-grid', frac: 0.12, text: L('Four formats: Roundtable, Fireside Conversation, Grand Debate, Next Generation Dialogue.', 'أربع صيغ: الطاولة المستديرة، حديث المدفأة، المناظرة الكبرى، حوار الجيل القادم.') },
      { sel: '#protocol .dlg-tiers', frac: 0.2, text: L('The CCG Protocol: Tier I On Record, Tier II Unattributed, Tier III Closed Council.', 'بروتوكول المجلس: المستوى الأول علني، الثاني دون نسبة، الثالث المجلس المغلق.') },
      { sel: '.dlg-steps', frac: 0.12, text: L('One method: case, question, evidence, deliberation, Readout.', 'منهج واحد: الحالة، السؤال، الدليل، المداولة، الموجز الرسمي.') },
      { sel: '.dlg-prs', frac: 0.15, text: L('Our standards: evidence before opinion, candour with respect, non-partisan, two languages.', 'معاييرنا: الدليل قبل الرأي، صراحة مع احترام، عدم الانحياز، لغتان بمعيار واحد.') },
      { sel: '.dlg-cta', frac: 0.3, text: L('The Inaugural Season is by invitation. Follow @ccg.digital.', 'المشاركة في الموسم الافتتاحي بالدعوة. تابع ‎@ccg.digital.') },
    ],
  },
}[page];

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, recordVideo: { dir: out, size: { width: 1280, height: 720 } } });
  await ctx.addInitScript({ content: INIT });
  const p = await ctx.newPage();
  const marks = []; const t0 = Date.now(); const mark = () => marks.push(Date.now() - t0);
  const w = ms => p.waitForTimeout(ms);
  const ev = (fn, ...a) => p.evaluate(fn, ...a);
  const logo = rel => '../'.repeat(rel.split('/').length - 1) + 'assets/ccg-logo.png';
  let cur = TOURS.steps[0].go || 'index.html';
  const go = async rel => { cur = rel; await p.goto(BASE + rel + '?lang=' + lang); await p.evaluate(() => document.fonts.ready); await w(500); };

  await go(cur);
  await ev(([t, s, l]) => __tour.card(t, s, l), [...TOURS.intro, logo(cur)]);
  mark(); await w(H(0, 2600)); await ev(() => __tour.uncard()); await w(700);

  const N = TOURS.steps.length;
  for (let i = 0; i < N; i++) {
    const s = TOURS.steps[i];
    await ev(() => __tour.hide());
    if (s.go && s.go !== cur) await go(s.go);
    if (s.top) await ev(() => __tour.scrollTo(0, 700));
    else if (s.frac !== undefined) await ev(([q, f]) => __tour.scrollTo(__tour.yOf(q, f), 1000), [s.sel, s.frac]);
    await w(350);
    mark();
    let hold = H(i + 1, 3500);
    await ev(([q, t, l, f]) => { __tour.prog(f); __tour.show(q, t, l); }, [s.sel, s.text, `${TOURS.label} ${i + 1} / ${N}`, (i + 1) / N]);
    if (s.type) { await w(1200); await p.click('#q'); await p.keyboard.type(s.type, { delay: 180 }); hold -= 1200 + s.type.length * 180; }
    await w(Math.max(800, hold));
    if (s.type) { await p.fill('#q', ''); await p.dispatchEvent('#q', 'input'); }
  }
  await ev(() => { __tour.hide(); __tour.prog(1); });
  await ev(([t, s, l]) => __tour.card(t, s, l), [...TOURS.outro, logo(cur)]);
  mark(); await w(3200);
  const vid = await p.video().path();
  await ctx.close(); await b.close();
  fs.renameSync(vid, path.join(out, `guide-${page}-${lang}.webm`));
  fs.writeFileSync(path.join(out, `marks-${page}-${lang}.json`), JSON.stringify(marks));
  console.log('done', page, lang, marks);
})();
