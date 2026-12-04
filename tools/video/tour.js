// Records the CCG navigation guide video. Usage: node tour.js <lang> <outdir>
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const lang = process.argv[2] || 'en';
const out = process.argv[3] || '/tmp/tour';
const BASE = 'file:///home/user/ccg-case-files/';
const AR = lang === 'ar';
// Optional narration timing: JSON array of 14 durations in ms (intro, 12 steps, outro)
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
    longPage: 'A full Case Study includes key facts, a timeline, the key actors, how it worked, data and charts, criticisms, comparisons with a Gulf angle, lessons, discussion questions and references.',
    facts: 'Key facts at a glance.',
    chart: 'Data and charts, always with their source.',
    pdf: 'Download PDF: every brief and Case Study downloads as a branded PDF.',
    cite: 'Using our work? Please cite CCG. Copy the citation at the end of every page.',
    follow: 'Follow @ccg.digital on Instagram for the daily stories. The icon is also at the top of every page.',
    lang: 'Switch between English and العربية at any time.',
    outroT: 'Real cases. Real lessons.', outroS: 'Your daily dose of digital intellect',
    step: 'Step',
  },
  ar: {
    introT: 'دليل التصفح', introS: 'كيف تستخدم دراسات الحالة من CCG في دقيقة واحدة',
    search: 'ابحث بالعنوان أو البلد أو الكلمة المفتاحية، بالعربية أو بالإنجليزية.',
    cats: 'الفئات: صنّف المكتبة حسب الحوكمة أو الاقتصاد أو الجغرافيا السياسية أو التاريخ أو القانون أو الفلسفة.',
    card: 'لكل موضوع بطاقة تعرض فئته وعنوانه وملخصًا قصيرًا.',
    brief: 'اقرأ الموجز: قراءة في خمس دقائق عن ماذا حدث، ولماذا، وكيف جرى، والنتائج والدروس.',
    long: 'اقرأ دراسة الحالة: النسخة الكاملة، نحو 2,000 كلمة في عشرة أجزاء.',
    longPage: 'تضم دراسة الحالة الكاملة حقائق رئيسية، وتسلسلًا زمنيًا، والأطراف الرئيسية، وكيف عمل النظام، وبيانات ورسومًا، وانتقادات، ومقارنات ببعد خليجي، ودروسًا، وأسئلة للنقاش، ومراجع.',
    facts: 'الحقائق الرئيسية في لمحة.',
    chart: 'بيانات ورسوم بيانية، مع مصادرها دائمًا.',
    pdf: 'تنزيل بصيغة PDF: يمكن تنزيل كل موجز وكل دراسة حالة بهوية المجلس.',
    cite: 'تستخدم أعمالنا؟ يُرجى الاستشهاد بالمجلس. انسخ صيغة الاستشهاد في نهاية كل صفحة.',
    follow: 'تابع ‎@ccg.digital على إنستغرام لقصصنا اليومية. تجد الأيقونة أيضًا أعلى كل صفحة.',
    lang: 'بدّل بين العربية وEnglish في أي وقت.',
    outroT: 'حالات واقعية. دروس واقعية.', outroS: 'جرعتك اليومية من الفكر الرقمي',
    step: 'الخطوة',
  },
}[lang];

const INIT = `
(() => {
  const css = \`
  #tour-ring{position:fixed;z-index:99998;border:3px solid #d9b98a;border-radius:14px;box-shadow:0 0 0 9999px rgba(10,14,13,.55),0 0 24px rgba(217,185,138,.8);transition:all .55s cubic-bezier(.2,.8,.2,1);pointer-events:none;opacity:0}
  #tour-bub{position:fixed;z-index:99999;max-width:430px;background:#1f2927;color:#f7f3ec;border:1.5px solid #d9b98a;border-radius:14px;padding:14px 18px 15px;font:500 17px/1.5 'DM Sans','IBM Plex Sans Arabic',sans-serif;box-shadow:0 20px 40px -12px rgba(0,0,0,.6);transition:opacity .35s, transform .35s;opacity:0;transform:translateY(8px);pointer-events:none}
  #tour-bub.on{opacity:1;transform:none}
  #tour-bub .k{display:block;color:#d9b98a;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;margin-bottom:4px}
  html[lang=ar] #tour-bub{font-family:'IBM Plex Sans Arabic',sans-serif;font-size:18px}
  html[lang=ar] #tour-bub .k{letter-spacing:0;font-size:14px}
  #tour-card{position:fixed;inset:0;z-index:100000;background:radial-gradient(700px 400px at 80% 0%,#3a4a47,transparent 70%),linear-gradient(180deg,#1f2927,#2b3634);color:#f7f3ec;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;transition:opacity .6s;font-family:'DM Sans','IBM Plex Sans Arabic',sans-serif}
  #tour-card img{height:90px}
  #tour-card h1{font:400 64px/1.05 Anton,'Noto Naskh Arabic',sans-serif;text-transform:uppercase;margin:6px 0 0}
  html[lang=ar] #tour-card h1{font-weight:700;text-transform:none;font-family:'Noto Naskh Arabic',serif;font-size:56px}
  #tour-card p{color:#d9b98a;font-size:22px;margin:0;font-style:italic}
  #tour-card .bar{width:80px;height:2px;background:linear-gradient(90deg,#b8894f,#e8cfa3,#b8894f)}
  #tour-prog{position:fixed;left:0;bottom:0;height:5px;background:linear-gradient(90deg,#b8894f,#e8cfa3);z-index:100001;transition:width .6s}
  \`;
  const add = () => {
    if (document.getElementById('tour-style')) return;
    const st = document.createElement('style'); st.id='tour-style'; st.textContent = css; document.head.appendChild(st);
    for (const id of ['tour-ring','tour-bub','tour-prog']) { const d=document.createElement('div'); d.id=id; document.body.appendChild(d); }
    document.documentElement.style.scrollBehavior='auto';
  };
  window.__tour = {
    add,
    card(title, sub, logo){ add(); let c=document.getElementById('tour-card'); if(!c){c=document.createElement('div');c.id='tour-card';document.body.appendChild(c);} c.innerHTML='<img src="'+logo+'"><h1></h1><div class="bar"></div><p></p>'; c.querySelector('h1').textContent=title; c.querySelector('p').textContent=sub; c.style.opacity=1; },
    uncard(){ const c=document.getElementById('tour-card'); if(c){c.style.opacity=0; setTimeout(()=>c.remove(),650);} },
    prog(f){ add(); document.getElementById('tour-prog').style.width=(f*100)+'%'; },
    show(sel, text, label){ add();
      const el = typeof sel==='string' ? document.querySelector(sel) : sel; const r = el.getBoundingClientRect(); const pad=8;
      const ring=document.getElementById('tour-ring'); Object.assign(ring.style,{left:(r.left-pad)+'px',top:(r.top-pad)+'px',width:(r.width+2*pad)+'px',height:(r.height+2*pad)+'px',opacity:1});
      const b=document.getElementById('tour-bub'); b.classList.remove('on'); b.innerHTML='<span class="k"></span><span class="t"></span>'; b.querySelector('.k').textContent=label; b.querySelector('.t').textContent=text;
      const bw=Math.min(430, innerWidth-40); b.style.maxWidth=bw+'px';
      requestAnimationFrame(()=>{ const bh=b.offsetHeight; const bwi=b.offsetWidth;
        let top = r.bottom+pad+16; if (top+bh > innerHeight-20) top = r.top-pad-16-bh; if (top < 20) top = Math.min(innerHeight-bh-20, r.top+20);
        let left = r.left + r.width/2 - bwi/2; left = Math.max(20, Math.min(innerWidth-bwi-20, left));
        b.style.top=top+'px'; b.style.left=left+'px'; b.classList.add('on'); });
    },
    hide(){ const ring=document.getElementById('tour-ring'); if(ring) ring.style.opacity=0; const b=document.getElementById('tour-bub'); if(b) b.classList.remove('on'); },
    scrollTo(y, ms){ return new Promise(res=>{ const s=scrollY, d=y-s, t0=performance.now(); const f=t=>{ const k=Math.min(1,(t-t0)/ms); const e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2; scrollTo(0,s+d*e); k<1?requestAnimationFrame(f):res(); }; requestAnimationFrame(f); }); },
    yOf(sel, frac){ const el=document.querySelector(sel); const r=el.getBoundingClientRect(); return Math.max(0, scrollY + r.top - innerHeight*(frac??0.3)); },
  };
})();`;

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, recordVideo: { dir: out, size: { width: 1280, height: 720 } } });
  await ctx.addInitScript({ content: INIT });
  const p = await ctx.newPage();
  const t0 = Date.now(); const mark = () => marks.push(Date.now() - t0);
  const w = ms => p.waitForTimeout(ms);
  const ev = (fn, ...a) => p.evaluate(fn, ...a);
  const TOTAL = 12; let n = 0;
  const step = async (sel, text, hold) => { n++; mark(); hold = H(n, hold, n === 1 ? 2900 : n === 2 ? 2100 : 0); await ev(([s, t, l, f]) => { __tour.prog(f); __tour.show(s, t, l); }, [sel, text, AR ? `${T.step} ${n} من ${TOTAL}` : `${T.step} ${n} / ${TOTAL}`, n / TOTAL]); await w(hold); };
  const scrollTo = async (sel, frac, ms = 900) => { await ev(([s, f, m]) => __tour.scrollTo(__tour.yOf(s, f), m), [sel, frac, ms]); };

  await p.goto(BASE + 'index.html?lang=' + lang);
  await p.evaluate(() => document.fonts.ready);
  await ev(([t, s]) => __tour.card(t, s, 'assets/ccg-logo.png'), [T.introT, T.introS]);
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
  await step('.hero .actions .btn.current', T.longPage, 6500);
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
  mark(); await w(H(13, 3000) + 600);
  const vid = await p.video().path();
  await ctx.close(); await b.close();
  fs.renameSync(vid, path.join(out, `guide-${lang}.webm`));
  fs.writeFileSync(path.join(out, `marks-${lang}.json`), JSON.stringify(marks));
  console.log('done', path.join(out, `guide-${lang}.webm`));
})();
