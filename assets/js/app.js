/* Kemer Klima – site betiği (bağımlılık yok). Dil verisi: window.KK (data-xx.js). */
(function () {
  "use strict";
  var d = document, w = window, K = w.KK || {};
  d.documentElement.classList.add("js");
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }
  var store = {
    get: function (k) { try { return w.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { w.localStorage.setItem(k, v); } catch (e) {} },
    del: function (k) { try { w.localStorage.removeItem(k); } catch (e) {} }
  };

  /* ---- dil tercihi ---- */
  $$("[data-lang]").forEach(function (a) {
    a.addEventListener("click", function () { store.set("kk-lang", a.getAttribute("data-lang")); });
  });
  if (d.body.getAttribute("data-home") === "1" && K.lang === "tr") {
    var pref = store.get("kk-lang");
    if (pref && pref !== "tr") {
      var alt = $('link[rel="alternate"][hreflang="' + pref + '"]');
      if (alt && alt.href) { w.location.replace(alt.href); return; }
    }
  }

  /* ---- header ---- */
  var hdr = $(".site-header");
  function onScroll() { if (hdr) hdr.classList.toggle("scrolled", w.scrollY > 8); }
  onScroll(); w.addEventListener("scroll", onScroll, { passive: true });

  var nav = $("#nav"), mbtn = $("#menu-btn");
  function setMenu(open) {
    if (!nav || !mbtn) return;
    nav.classList.toggle("open", open);
    mbtn.setAttribute("aria-expanded", open ? "true" : "false");
    mbtn.querySelector("use").setAttribute("href", open ? "#i-x-lg" : "#i-list");
    d.body.classList.toggle("lock", open);
  }
  if (mbtn) mbtn.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
  if (nav) $$("a", nav).forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  $$(".dd > button").forEach(function (b) {
    b.addEventListener("click", function () { b.parentNode.classList.toggle("open"); b.setAttribute("aria-expanded", b.parentNode.classList.contains("open")); });
  });
  var lm = $(".lang-m");
  if (lm) {
    var lb = $("button", lm);
    lb.addEventListener("click", function (e) { e.stopPropagation(); lm.classList.toggle("open"); lb.setAttribute("aria-expanded", lm.classList.contains("open")); });
  }
  d.addEventListener("click", function (e) {
    if (lm && !lm.contains(e.target)) lm.classList.remove("open");
    $$(".dd.open").forEach(function (x) { if (!x.contains(e.target) && w.innerWidth > 960) x.classList.remove("open"); });
  });
  d.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { setMenu(false); if (lm) lm.classList.remove("open"); $$(".dd.open").forEach(function (x) { x.classList.remove("open"); }); }
  });

  /* ---- görünürlük animasyonu ---- */
  var rv = $$(".rv");
  if ("IntersectionObserver" in w && rv.length) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add("in"); }); }

  /* ---- sabit WhatsApp düğmesi (masaüstü) ---- */
  if (K.wa) {
    var fab = d.createElement("a");
    fab.className = "wa-fab"; fab.href = "https://wa.me/" + K.wa; fab.target = "_blank"; fab.rel = "noopener";
    fab.setAttribute("data-wa-open", ""); fab.setAttribute("aria-label", "WhatsApp");
    fab.innerHTML = '<svg class="ic" aria-hidden="true"><use href="#i-whatsapp"/></svg>';
    d.body.appendChild(fab);
  }

  /* ---- sayaç animasyonu ---- */
  var cnt = $$(".count");
  if (cnt.length && "IntersectionObserver" in w && !(w.matchMedia && w.matchMedia("(prefers-reduced-motion:reduce)").matches)) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return; co.unobserve(en.target);
        var el = en.target, to = parseInt(el.getAttribute("data-to"), 10), suf = el.getAttribute("data-suffix") || "", t0 = null;
        function step(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1200, 1); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) w.requestAnimationFrame(step); }
        w.requestAnimationFrame(step);
      });
    }, { threshold: 0.5 });
    cnt.forEach(function (el) { co.observe(el); });
  }

  /* ---- WhatsApp servis formu ---- */
  var S = K.form || {}, M = K.msg || {};
  var dlg = $("#wa-dialog");

  function isTouch() { return w.matchMedia && w.matchMedia("(pointer:coarse)").matches; }
  function digits(s) { return (s || "").replace(/\D/g, ""); }
  function clean(s, max) { return (s || "").replace(/[\u0000-\u001f\u007f]+/g, " ").replace(/\s+/g, " ").trim().slice(0, max || 300); }

  function initForm(form) {
    var t0 = Date.now(), status = $(".form-status", form);
    var dateEl = form.elements.date;
    if (dateEl) { var n = new Date(); dateEl.min = n.getFullYear() + "-" + ("0" + (n.getMonth() + 1)).slice(-2) + "-" + ("0" + n.getDate()).slice(-2); }
    function field(name) { return form.elements[name]; }
    function setErr(name, msg) {
      var el = field(name); if (!el) return;
      var box = el.closest(".field") || el.closest(".check");
      if (box) { box.classList.toggle("bad", !!msg); var e = $(".err", box); if (e) e.textContent = msg || ""; }
      el.setAttribute("aria-invalid", msg ? "true" : "false");
    }
    function validate() {
      var bad = [], v = {};
      ["name", "phone", "category", "issue", "desc", "hood", "address", "date", "note"].forEach(function (n) { v[n] = clean(field(n) ? field(n).value : "", n === "desc" || n === "note" || n === "address" ? 600 : 120); });
      function need(n, ok, m) { setErr(n, ok ? "" : m); if (!ok) bad.push(n); }
      need("name", v.name.length >= 2, S.err_required);
      var dg = digits(v.phone); need("phone", dg.length >= 10 && dg.length <= 15 && /^[+\d\s().-]+$/.test(v.phone), S.err_phone);
      need("category", !!v.category, S.err_required);
      need("issue", !!v.issue, S.err_required);
      need("desc", v.desc.length >= 5, v.desc.length ? S.err_short : S.err_required);
      need("hood", !!v.hood, S.err_required);
      need("address", v.address.length >= 5, S.err_required);
      need("consent", field("consent").checked, S.err_consent);
      return { bad: bad, v: v };
    }
    $$("input,select,textarea", form).forEach(function (el) {
      el.addEventListener("input", function () { var b = el.closest(".field"); if (b && b.classList.contains("bad")) validate(); });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      status.className = "form-status"; status.textContent = "";
      var r = validate();
      if (r.bad.length) {
        status.className = "form-status bad"; status.textContent = S.err_summary;
        var f = field(r.bad[0]); if (f) f.focus();
        return;
      }
      if (field("website").value || Date.now() - t0 < 2500) { status.className = "form-status bad"; status.textContent = S.err_summary; return; }
      var v = r.v, corp = field("corp") && field("corp").value === "1";
      var catTxt = field("category").options[field("category").selectedIndex].text;
      var issueTxt = field("issue").options[field("issue").selectedIndex].text;
      var hoodTxt = field("hood").options[field("hood").selectedIndex].text;
      var L = [M.intro];
      if (corp) L.push(M.corp);
      L.push("");
      L.push(M.name + ": " + v.name);
      L.push(M.phone + ": " + v.phone);
      L.push(M.category + ": " + catTxt);
      L.push(M.issue + ": " + issueTxt);
      L.push(M.desc + ": " + v.desc);
      L.push(M.hood + ": " + hoodTxt);
      L.push(M.address + ": " + v.address);
      if (v.date) L.push(M.date + ": " + v.date);
      if (v.note) L.push(M.note + ": " + v.note);
      L.push("");
      L.push(M.outro);
      var url = "https://wa.me/" + K.wa + "?text=" + encodeURIComponent(L.join("\n"));
      status.className = "form-status ok";
      status.innerHTML = "";
      status.appendChild(d.createTextNode(S.opened + " "));
      var a = d.createElement("a"); a.href = url; a.target = "_blank"; a.rel = "noopener"; a.textContent = S.popup_blocked + " WhatsApp";
      status.appendChild(d.createElement("br")); status.appendChild(a);
      if (isTouch()) { w.location.href = url; } else { w.open(url, "_blank", "noopener"); }
    });
    return {
      preset: function (cat, hood, corp) {
        if (cat && field("category")) field("category").value = cat;
        if (hood && field("hood")) field("hood").value = hood;
        if (field("corp")) field("corp").value = corp ? "1" : "0";
        var c = $(".corp-badge", form); if (c) c.hidden = !corp;
        t0 = Date.now();
      }
    };
  }

  var forms = {};
  $$("form[data-kform]").forEach(function (f) { forms[f.getAttribute("data-kform")] = initForm(f); });

  function closeDlg() { if (dlg && dlg.open) dlg.close(); }
  if (dlg) {
    dlg.addEventListener("close", function () { d.body.classList.remove("lock"); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) closeDlg(); });
    $$("[data-close]", dlg).forEach(function (b) { b.addEventListener("click", closeDlg); });
  }
  $$("[data-wa-open]").forEach(function (el) {
    el.addEventListener("click", function (e) {
      var inline = $("form[data-kform=inline]");
      var cat = el.getAttribute("data-cat") || "", hood = el.getAttribute("data-hood") || "", corp = el.getAttribute("data-corp") === "1";
      if (inline) { /* iletişim sayfası: formu öne çıkar */
        e.preventDefault(); forms.inline.preset(cat, hood, corp);
        inline.scrollIntoView({ behavior: "smooth", block: "start" }); var f1 = inline.elements.name; if (f1) setTimeout(function () { f1.focus({ preventScroll: true }); }, 500);
        return;
      }
      if (!dlg || typeof dlg.showModal !== "function") return; /* bağlantı doğrudan wa.me'ye gider */
      e.preventDefault(); setMenu(false);
      forms.dialog.preset(cat, hood, corp);
      dlg.showModal(); d.body.classList.add("lock");
      var f2 = dlg.querySelector("[name=name]"); if (f2) f2.focus();
    });
  });

  /* ---- çerez bildirimi ---- */
  var cc = $("#cc");
  function loadGA() {
    if (!K.ga || w.__kkGA) return; w.__kkGA = 1;
    var s = d.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(K.ga); d.head.appendChild(s);
    w.dataLayer = w.dataLayer || []; w.gtag = function () { w.dataLayer.push(arguments); };
    w.gtag("js", new Date()); w.gtag("config", K.ga, { anonymize_ip: true });
  }
  if (cc && K.ga && K.cc && !cc.querySelector("[data-cc=yes]")) {
    var lk = cc.querySelector("a"), lkh = lk ? lk.outerHTML : "";
    var pp = cc.querySelector("p"), bb = cc.querySelector(".btns");
    if (pp) pp.innerHTML = K.cc.t.replace(/[<>&]/g, "") + " " + lkh;
    if (bb) bb.innerHTML = '<button class="btn btn-primary btn-sm" data-cc="yes"></button><button class="btn btn-outline btn-sm" data-cc="no"></button>';
    if (bb) { bb.children[0].textContent = K.cc.y; bb.children[1].textContent = K.cc.n; }
  }
  if (cc) {
    var c = store.get("kk-consent");
    if (c === "yes") loadGA(); else if (!c) cc.classList.add("show");
    $$("[data-cc]", cc).forEach(function (b) {
      b.addEventListener("click", function () {
        var v = b.getAttribute("data-cc"); store.set("kk-consent", v); cc.classList.remove("show"); if (v === "yes") loadGA();
      });
    });
    $$("[data-cc-open]").forEach(function (b) { b.addEventListener("click", function () { store.del("kk-consent"); cc.classList.add("show"); var f = $("button", cc); if (f) f.focus(); }); });
  }
})();

/* ---- yeni yıl: üst şerit + kar (10 Ocak 2027'ye kadar) ---- */
(function () {
  var now = new Date(); if (now > new Date(2027, 0, 10, 23, 59)) return;
  try { if (sessionStorage.getItem("kk-ny") === "0") return; } catch (e) {}
  var L = (document.documentElement.lang || "tr").slice(0, 2);
  var T = {
    tr: "🎆 <b>Mutlu Yıllar!</b> Kemer Klima ailesi olarak sağlıklı ve huzurlu bir 2027 dileriz 🎄",
    en: "🎆 <b>Happy New Year!</b> Kemer Klima wishes you a healthy and peaceful 2027 🎄",
    ru: "🎆 <b>С Новым годом!</b> Kemer Klima желает вам здоровья и мира в 2027 году 🎄",
    de: "🎆 <b>Frohes neues Jahr!</b> Kemer Klima wünscht Ihnen ein gesundes und friedliches 2027 🎄"
  };
  var bar = document.createElement("div"); bar.className = "ny-bar"; bar.setAttribute("role", "note");
  bar.innerHTML = '<span class="t">' + (T[L] || T.tr) + '</span><button type="button" aria-label="×">×</button>';
  document.body.insertBefore(bar, document.body.firstChild);
  var cv = null, raf = 0;
  bar.querySelector("button").addEventListener("click", function () {
    bar.remove(); if (cv) cv.remove(); cancelAnimationFrame(raf);
    try { sessionStorage.setItem("kk-ny", "0"); } catch (e) {}
  });
  if (window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches) return;
  cv = document.createElement("canvas"); cv.className = "ny-snow"; cv.setAttribute("aria-hidden", "true");
  document.body.appendChild(cv);
  var x = cv.getContext("2d"), W, H, dpr = Math.min(window.devicePixelRatio || 1, 2), P = [];
  function size() { W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; x.setTransform(dpr, 0, 0, dpr, 0, 0); }
  size(); addEventListener("resize", size);
  var n = W < 700 ? 28 : 55;
  for (var i = 0; i < n; i++) P.push({ x: Math.random() * W, y: Math.random() * H, r: 1.2 + Math.random() * 2.6, v: .4 + Math.random() * 1, p: Math.random() * 6.28 });
  function tick() {
    x.clearRect(0, 0, W, H); x.fillStyle = "rgba(255,255,255,.92)"; x.shadowColor = "rgba(10,31,68,.35)"; x.shadowBlur = 3;
    for (var i = 0; i < P.length; i++) {
      var s = P[i]; s.y += s.v; s.p += .015; s.x += Math.sin(s.p) * .5;
      if (s.y > H + 5) { s.y = -5; s.x = Math.random() * W; }
      x.beginPath(); x.arc(s.x, s.y, s.r, 0, 6.283); x.fill();
    }
    raf = requestAnimationFrame(tick);
  }
  document.addEventListener("visibilitychange", function () { if (document.hidden) cancelAnimationFrame(raf); else if (cv.isConnected) raf = requestAnimationFrame(tick); });
  raf = requestAnimationFrame(tick);
})();
