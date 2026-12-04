// Shared tour overlay (ring, bubble, cards, progress) injected into pages by the guide recorders.
module.exports = `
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
