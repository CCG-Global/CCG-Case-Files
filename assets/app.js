(function () {
  var data = window.CCG_DATA;
  var params = new URLSearchParams(location.search);
  var lang = params.get("lang") || localStorage.getItem("ccg-lang") || "en";
  var state = { q: "", cat: "all" };

  var T = {
    en: {
      eyebrow: "CCG Case Studies", title: "Real cases. Real lessons.", tagline: "Your daily dose of digital intellect",
      lead: "Each Case Study unpacks one real institution, reform or decision:\nwhat happened, why, how it worked, what resulted, and the lesson for governance today.",
      search: "Search case studies by title, country or keyword", all: "All",
      count: function (n) { return n + (n === 1 ? " case study" : " case studies"); },
      empty: "No case studies match your search.", brief: "Read brief", long: "Read Case Study", soon: "Case Study coming soon", tag: "Case Study",
      council: "Cataleya Council for Governance", site: "Case Studies", toggle: "العربية",
      footer: "© 2026 Cataleya Council for Governance (CCG). Published to inform decisions and shape policy.",
      guide: "Navigation guide",
      steps: [["Search", "Type a title, country or keyword, in English or Arabic."], ["Categories", "Filter by Governance, Economics, Geopolitics, History, Law or Philosophy."], ["Brief", "A five-minute read: what happened, why, how it worked, results and lessons."], ["Full Case Study", "A 10-part study: key facts, timeline, actors, data and charts, criticisms, comparisons and a perspective from those most affected, lessons, questions and references."], ["Downloads", "Every brief and Case Study downloads as a branded PDF."], ["Cite CCG", "Using our work? Copy the citation at the end of each page."], ["Follow us", "Follow @ccg.digital on Instagram for the daily stories."]]
    },
    ar: {
      eyebrow: "دراسات الحالة", title: "حالات واقعية. دروس واقعية.", tagline: "جرعتك اليومية من الفكر الرقمي",
      lead: "تتناول كل دراسة حالة مؤسسة أو إصلاحًا أو قرارًا حقيقيًا:\nماذا حدث، ولماذا، وكيف جرى، وما النتائج، وما الدرس المستفاد للحوكمة اليوم.",
      search: "ابحث في دراسات الحالة بالعنوان أو البلد أو الكلمة المفتاحية", all: "الكل",
      count: function (n) { if (n === 0) return "لا توجد دراسات حالة"; if (n === 1) return "دراسة حالة واحدة"; if (n === 2) return "دراستا حالة"; return n + (n <= 10 ? " دراسات حالة" : " دراسة حالة"); },
      empty: "لا توجد دراسات حالة تطابق بحثك.", brief: "اقرأ الموجز", long: "اقرأ دراسة الحالة", soon: "الدراسة الكاملة قريبًا", tag: "دراسة حالة",
      council: "مجلس كاتاليا للحوكمة", site: "دراسات الحالة", toggle: "English",
      footer: "© 2026 مجلس كاتاليا للحوكمة. يُنشر لتوجيه القرار وصناعة السياسات.",
      guide: "دليل التصفح",
      steps: [["البحث", "اكتب عنوانًا أو بلدًا أو كلمة مفتاحية، بالعربية أو بالإنجليزية."], ["الفئات", "صنّف حسب الحوكمة أو الاقتصاد أو الجغرافيا السياسية أو التاريخ أو القانون أو الفلسفة."], ["الموجز", "قراءة في خمس دقائق: ماذا حدث، ولماذا، وكيف جرى، وما النتائج والدروس."], ["دراسة الحالة الكاملة", "دراسة من عشرة أجزاء: حقائق رئيسية، وتسلسل زمني، وأطراف، وبيانات ورسوم، وانتقادات، ومقارنات ومنظور الأكثر تأثرًا، ودروس، وأسئلة، ومراجع."], ["التنزيل", "يمكن تنزيل كل موجز وكل دراسة حالة بصيغة PDF بهوية المجلس."], ["الاستشهاد بالمجلس", "تستخدم أعمالنا؟ انسخ صيغة الاستشهاد في نهاية كل صفحة."], ["تابعنا", "تابع ‎@ccg.digital على إنستغرام لقصصنا اليومية."]]
    }
  };

  function $(id) { return document.getElementById(id); }
  function norm(s) { return (s || "").toLowerCase().normalize("NFKD").replace(/[ً-ٰٟ]/g, ""); }

  function setLang(l) {
    lang = l; localStorage.setItem("ccg-lang", l);
    var t = T[l];
    document.documentElement.lang = l;
    document.documentElement.dir = l === "ar" ? "rtl" : "ltr";
    document.title = (l === "ar" ? "دراسات الحالة | مجلس كاتاليا للحوكمة" : "CCG Case Studies | Cataleya Council for Governance");
    ["eyebrow", "title", "tagline", "lead", "council", "site", "footer", "guide"].forEach(function (k) { var el = $("t-" + k); if (el) el.textContent = t[k]; });
    document.querySelectorAll("[data-en]").forEach(function (el) { if (!el.id || !t[el.id.replace("t-", "")]) el.textContent = el.getAttribute("data-" + l); });
    $("q").placeholder = t.search;
    $("lang").textContent = t.toggle;
    $("empty").textContent = t.empty;
    var u = new URL(location.href); u.searchParams.set("lang", l); history.replaceState(null, "", u);
    $("guide-title").textContent = t.guide;
    var v = $("guide-video"); v.poster = (window.CCG_BASE || "") + "assets/guide-" + l + ".jpg?v=4";
    if (v.dataset.lang !== l) { v.dataset.lang = l; v.src = (window.CCG_BASE || "") + "assets/guide-" + l + ".mp4?v=4"; }
    $("guide-steps").innerHTML = t.steps.map(function (x) { return "<li><strong></strong><span></span></li>"; }).join("");
    Array.prototype.forEach.call($("guide-steps").children, function (li, i) { li.firstChild.textContent = t.steps[i][0]; li.lastChild.textContent = t.steps[i][1]; });
    renderChips(); render();
  }

  function catName(id) {
    var c = data.categories.find(function (c) { return c.id === id; });
    return c ? c[lang] : id;
  }

  function matches(c) {
    if (state.cat !== "all" && c.cat !== state.cat) return false;
    if (!state.q) return true;
    var hay = norm([c.id, c.en.title, c.en.summary, c.en.region, c.ar.title, c.ar.summary, c.ar.region, c.keywords, catName(c.cat)].join(" "));
    return norm(state.q).split(/\s+/).every(function (w) { return hay.indexOf(w) > -1; });
  }

  function renderChips() {
    var box = $("chips"); box.innerHTML = "";
    var list = [{ id: "all", en: T.en.all, ar: T.ar.all }].concat(data.categories);
    list.forEach(function (c) {
      var n = c.id === "all" ? data.cases.length : data.cases.filter(function (x) { return x.cat === c.id; }).length;
      var b = document.createElement("button");
      b.className = "chip"; b.type = "button";
      b.setAttribute("aria-pressed", state.cat === c.id ? "true" : "false");
      b.innerHTML = c[lang] + '<span class="n">' + n + "</span>";
      b.onclick = function () { state.cat = c.id; renderChips(); render(); };
      box.appendChild(b);
    });
  }

  function render() {
    var t = T[lang], grid = $("grid"); grid.innerHTML = "";
    var list = data.cases.filter(matches);
    list.forEach(function (c) {
      var L = c[lang];
      var q = lang === "ar" ? "?lang=ar" : "";
      var a = document.createElement("div");
      a.className = "card";
      a.innerHTML = '<span class="cat"></span><span class="tag"></span><h3><a class="title"></a></h3><p></p>' +
        '<div class="actions"><a class="btn brief"></a></div><div class="foot"><span class="id"></span></div>';
      a.querySelector(".cat").textContent = catName(c.cat);
      a.querySelector(".tag").textContent = t.tag;
      var ttl = a.querySelector("h3 a"); ttl.textContent = L.title; ttl.href = c.url + q;
      a.querySelector("p").textContent = L.summary;
      a.querySelector(".id").textContent = c.id + " · " + L.region;
      var b1 = a.querySelector(".brief"); b1.href = c.url + q; b1.textContent = t.brief;
      var b2;
      if (c.longUrl) { b2 = document.createElement("a"); b2.href = c.longUrl + q; b2.className = "btn long"; b2.textContent = t.long; }
      else { b2 = document.createElement("span"); b2.className = "btn long soon"; b2.textContent = t.soon; b2.setAttribute("aria-disabled", "true"); }
      a.querySelector(".actions").appendChild(b2);
      grid.appendChild(a);
    });
    $("count").textContent = t.count(list.length);
    $("empty").style.display = list.length ? "none" : "block";
  }

  $("q").addEventListener("input", function (e) { state.q = e.target.value.trim(); render(); });
  $("guide-open").addEventListener("click", function () { var d = $("guide"); d.showModal(); var v = $("guide-video"); v.currentTime = 0; v.muted = false; v.play().catch(function () { v.muted = true; v.play().catch(function () {}); }); });
  $("guide-close").addEventListener("click", function () { $("guide-video").pause(); $("guide").close(); });
  $("guide").addEventListener("click", function (e) { if (e.target === this) { $("guide-video").pause(); this.close(); } });
  $("lang").addEventListener("click", function () { setLang(lang === "en" ? "ar" : "en"); });
  setLang(lang);
})();
