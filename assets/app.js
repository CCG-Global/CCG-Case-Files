(function () {
  var data = window.CCG_DATA;
  var params = new URLSearchParams(location.search);
  var lang = params.get("lang") || localStorage.getItem("ccg-lang") || "en";
  var state = { q: "", cat: "all" };

  var T = {
    en: {
      eyebrow: "CCG Case Files", title: "Real cases. Real lessons.", tagline: "Your daily dose of digital intellect",
      lead: "Each Case File unpacks one real institution, reform or decision: what happened, why, how it worked, what resulted, and the lesson for governance today.",
      search: "Search case files by title, country or keyword", all: "All",
      count: function (n) { return n + (n === 1 ? " case file" : " case files"); },
      empty: "No case files match your search.", read: "Read case file", tag: "Case File",
      council: "Cataleya Council for Governance", site: "Case Files", toggle: "العربية",
      footer: "© 2026 Cataleya Council for Governance (CCG). Published for education and research."
    },
    ar: {
      eyebrow: "ملفات الحالة", title: "حالات حقيقية. دروس حقيقية.", tagline: "جرعتك اليومية من الفكر الرقمي",
      lead: "يتناول كل ملف حالة مؤسسة أو إصلاحًا أو قرارًا حقيقيًا: ماذا حدث، ولماذا، وكيف عمل، وما النتائج، وما الدرس للحوكمة اليوم.",
      search: "ابحث في ملفات الحالة بالعنوان أو البلد أو الكلمة المفتاحية", all: "الكل",
      count: function (n) { return n + " ملف حالة"; },
      empty: "لا توجد ملفات تطابق بحثك.", read: "اقرأ الملف", tag: "ملف حالة",
      council: "مجلس كاتاليا للحوكمة", site: "ملفات الحالة", toggle: "English",
      footer: "© 2026 مجلس كاتاليا للحوكمة (CCG). يُنشر لأغراض التعليم والبحث."
    }
  };

  function $(id) { return document.getElementById(id); }
  function norm(s) { return (s || "").toLowerCase().normalize("NFKD").replace(/[ً-ٰٟ]/g, ""); }

  function setLang(l) {
    lang = l; localStorage.setItem("ccg-lang", l);
    var t = T[l];
    document.documentElement.lang = l;
    document.documentElement.dir = l === "ar" ? "rtl" : "ltr";
    document.title = (l === "ar" ? "ملفات الحالة | مجلس كاتاليا للحوكمة" : "CCG Case Files | Cataleya Council for Governance");
    ["eyebrow", "title", "tagline", "lead", "council", "site", "footer"].forEach(function (k) { var el = $("t-" + k); if (el) el.textContent = t[k]; });
    $("q").placeholder = t.search;
    $("lang").textContent = t.toggle;
    $("empty").textContent = t.empty;
    var u = new URL(location.href); u.searchParams.set("lang", l); history.replaceState(null, "", u);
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
      var href = (lang === "ar" && c.arUrl) ? c.arUrl : c.url + (lang === "ar" ? "?lang=ar" : "");
      var a = document.createElement("a");
      a.className = "card"; a.href = href;
      a.innerHTML = '<span class="cat"></span><span class="tag"></span><h3></h3><p></p>' +
        '<div class="foot"><span class="id"></span><span class="go"></span></div>';
      a.querySelector(".cat").textContent = catName(c.cat);
      a.querySelector(".tag").textContent = t.tag;
      a.querySelector("h3").textContent = L.title;
      a.querySelector("p").textContent = L.summary;
      a.querySelector(".id").textContent = c.id + " · " + L.region;
      a.querySelector(".go").textContent = t.read + (lang === "ar" ? " ←" : " →");
      grid.appendChild(a);
    });
    $("count").textContent = t.count(list.length);
    $("empty").style.display = list.length ? "none" : "block";
  }

  $("q").addEventListener("input", function (e) { state.q = e.target.value.trim(); render(); });
  $("lang").addEventListener("click", function () { setLang(lang === "en" ? "ar" : "en"); });
  setLang(lang);
})();
