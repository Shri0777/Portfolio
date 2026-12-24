/* Shri Menakshi Sundaram V — portfolio interactions.
   Plain JavaScript, no libraries. Everything degrades to a normal static page. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement, body = doc.body;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };

  /* ---------- split headings into words ---------- */
  function splitWords(el) {
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var parts = child.textContent.split(/(\s+)/);
          var frag = doc.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(doc.createTextNode(" ")); return; }
            var w = doc.createElement("span"); w.className = "w";
            var inner = doc.createElement("span"); inner.textContent = p; inner.style.setProperty("--i", i++);
            w.appendChild(inner); frag.appendChild(w);
          });
          child.parentNode.replaceChild(frag, child);
        } else if (child.nodeType === 1 && child.tagName !== "BR") {
          walk(child);
        }
      });
    })(el);
    el.setAttribute("aria-label", el.textContent.replace(/\s+/g, " ").trim());
  }
  $$(".split").forEach(splitWords);

  /* footer name: one span per character */
  $$(".fname").forEach(function (el) {
    var text = el.textContent; el.textContent = ""; el.setAttribute("aria-label", text);
    text.split("").forEach(function (c, i) {
      var s = doc.createElement("span"); s.className = "ch"; s.setAttribute("aria-hidden", "true");
      s.textContent = c === " " ? " " : c; s.style.setProperty("--i", i); el.appendChild(s);
    });
  });

  /* ---------- page transition / preloader ---------- */
  var pt = $(".pt");
  var firstVisit = !sessionStorage.getItem("seen");
  try { sessionStorage.setItem("seen", "1"); } catch (e) {}
  function ready() {
    body.classList.add("is-ready");
    if (!pt) return;
    pt.classList.remove("is-loading", "is-entering");
    pt.classList.add("is-leaving");
    setTimeout(function () { pt.classList.remove("is-leaving"); }, 1000);
    revealAboveFold();
  }
  if (reduce || !pt) { ready(); }
  else {
    var minWait = firstVisit ? 950 : 380, start = Date.now();
    var fontsReady = doc.fonts && doc.fonts.ready ? doc.fonts.ready : Promise.resolve();
    Promise.race([fontsReady, new Promise(function (r) { setTimeout(r, 1500); })]).then(function () {
      setTimeout(ready, Math.max(0, minWait - (Date.now() - start)));
    });
  }
  window.addEventListener("pageshow", function (e) { if (e.persisted && pt) { pt.classList.remove("is-entering", "is-loading"); } });

  doc.addEventListener("click", function (e) {
    var a = e.target.closest("a");
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    var href = a.getAttribute("href");
    if (!href || href.charAt(0) === "#" || a.target === "_blank" || a.hasAttribute("download") || /^(mailto|tel):/.test(href)) return;
    var url = new URL(a.href, location.href);
    if (url.origin !== location.origin) return;
    if (url.pathname === location.pathname && url.hash) return;
    if (reduce || !pt) return;
    e.preventDefault();
    closeMenu();
    pt.classList.remove("is-leaving"); pt.classList.add("is-entering");
    setTimeout(function () { location.href = url.href; }, 620);
  });

  /* ---------- header state ---------- */
  var isHome = body.classList.contains("is-home");
  function onScrollHeader() { if (isHome) body.classList.toggle("at-top", window.scrollY < 40); }
  onScrollHeader();

  /* ---------- mobile menu ---------- */
  var menu = $(".mmenu"), menuBtn = $(".menu-btn");
  function openMenu() { if (!menu) return; menu.classList.add("is-open"); menuBtn.setAttribute("aria-expanded", "true"); body.style.overflow = "hidden"; var f = $("a", menu); if (f) setTimeout(function () { f.focus(); }, 300); }
  function closeMenu() { if (!menu || !menu.classList.contains("is-open")) return; menu.classList.remove("is-open"); menuBtn.setAttribute("aria-expanded", "false"); body.style.overflow = ""; }
  if (menuBtn) menuBtn.addEventListener("click", openMenu);
  $$(".mmenu__close").forEach(function (b) { b.addEventListener("click", function () { closeMenu(); menuBtn.focus(); }); });
  doc.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });

  /* ---------- custom cursor ---------- */
  var cursor = $(".cursor");
  if (cursor && finePointer && !reduce) {
    var label = $(".cursor__label", cursor);
    var mx = -100, my = -100, cx = -100, cy = -100, shown = false;
    window.addEventListener("mousemove", function (e) {
      mx = e.clientX; my = e.clientY;
      if (!shown) { cx = mx; cy = my; shown = true; cursor.classList.remove("is-hidden"); }
      var t = e.target.closest ? e.target.closest("[data-cursor]") : null;
      if (t) { label.textContent = t.getAttribute("data-cursor"); cursor.classList.add("has-label"); }
      else cursor.classList.remove("has-label");
      cursor.classList.toggle("on-dark", !!(e.target.closest && e.target.closest("[data-dark]")));
    }, { passive: true });
    doc.addEventListener("mouseleave", function () { cursor.classList.add("is-hidden"); shown = false; });
    window.addEventListener("mousedown", function () { cursor.classList.add("is-down"); });
    window.addEventListener("mouseup", function () { cursor.classList.remove("is-down"); });
    (function loop() {
      cx += (mx - cx) * 0.2; cy += (my - cy) * 0.2;
      cursor.style.transform = "translate3d(" + cx.toFixed(1) + "px," + cy.toFixed(1) + "px,0)";
      requestAnimationFrame(loop);
    })();
  } else if (cursor) { cursor.remove(); }

  /* ---------- count up ---------- */
  function countUp(el) {
    if (el.dataset.done) return; el.dataset.done = "1";
    var to = parseFloat(el.getAttribute("data-count"));
    var dec = parseInt(el.getAttribute("data-dec") || "0", 10);
    var fmt = function (v) { return dec ? v.toFixed(dec) : Math.round(v).toLocaleString("en-IN"); };
    if (reduce) { el.textContent = fmt(to); return; }
    var from = parseFloat(el.getAttribute("data-from") || "0"), dur = 1600, t0 = performance.now();
    (function step(now) {
      var p = clamp((now - t0) / dur, 0, 1), e = 1 - Math.pow(1 - p, 4);
      el.textContent = fmt(from + (to - from) * e);
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }

  /* ---------- reveal on scroll ---------- */
  var revealSel = "[data-reveal], .split, .hl:not(.hl--hover), .contact, .fname, .frule, [data-count]";
  if (!reduce) $$("[data-count]").forEach(function (el) { var d = parseInt(el.getAttribute("data-dec") || "0", 10); el.textContent = (0).toFixed(d); });
  function show(el) {
    if (el.hasAttribute("data-count")) countUp(el);
    else if (el.classList.contains("hl")) setTimeout(function () { el.classList.add("is-on"); }, 250);
    else el.classList.add("is-in");
  }
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting && body.classList.contains("is-ready")) { show(en.target); io.unobserve(en.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 }) : null;
  $$(revealSel).forEach(function (el) { if (io) io.observe(el); else show(el); });
  function revealAboveFold() {
    $$(revealSel).forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.95 && r.bottom > 0) { show(el); if (io) io.unobserve(el); }
    });
  }

  /* hero journey rows: the highlighter stays where you pointed */
  $$(".jrow").forEach(function (row) {
    row.addEventListener("mouseenter", function () { var h = $(".hl", row); if (h) h.classList.add("is-on"); });
  });

  /* ---------- accordions ---------- */
  function setupAccordion(selector, single, hover) {
    var items = $$(selector);
    items.forEach(function (item) {
      var btn = $("button[aria-controls]", item);
      if (!btn) return;
      var panel = doc.getElementById(btn.getAttribute("aria-controls"));
      function open(state) {
        if (single && state) items.forEach(function (o) { if (o !== item) toggle(o, false); });
        toggle(item, state);
      }
      btn.addEventListener("click", function () { open(!item.classList.contains("is-open")); });
      if (hover && finePointer) {
        var t;
        item.addEventListener("mouseenter", function () { t = setTimeout(function () { open(true); }, 180); });
        item.addEventListener("mouseleave", function () { clearTimeout(t); });
      }
      if (panel) panel.setAttribute("aria-hidden", item.classList.contains("is-open") ? "false" : "true");
    });
    function toggle(item, state) {
      item.classList.toggle("is-open", state);
      var b = $("button[aria-controls]", item);
      if (b) { b.setAttribute("aria-expanded", state ? "true" : "false"); var p = doc.getElementById(b.getAttribute("aria-controls")); if (p) p.setAttribute("aria-hidden", state ? "false" : "true"); }
    }
  }
  setupAccordion(".wrow", true, true);
  setupAccordion(".entry", false, false);

  /* ---------- scroll-driven motion ---------- */
  var heroImg = $(".hero__media img");
  var introFrame = $(".intro__frame");
  var stackItems = $$(".stack__item");
  var ticking = false;
  function onScroll() {
    onScrollHeader();
    if (reduce) return;
    var vh = window.innerHeight, y = window.scrollY;
    if (heroImg && y < vh * 1.2) heroImg.style.transform = "translate3d(0," + (y * 0.18).toFixed(1) + "px,0)";
    if (introFrame) {
      var r = introFrame.getBoundingClientRect();
      var p = clamp(1 - (r.top + r.height / 2) / (vh + r.height / 2), 0, 1);
      introFrame.style.setProperty("--z", (1.14 - p * 0.14).toFixed(3));
    }
    if (stackItems.length && window.innerWidth > 980) {
      stackItems.forEach(function (item, i) {
        var card = item.firstElementChild, rect = item.getBoundingClientRect();
        var stickTop = parseFloat(getComputedStyle(item).top) || 100;
        var sign = i % 2 ? 1 : -1;
        // entering: tilted while it travels up, flat once it sticks
        var enter = clamp((vh - rect.top) / (vh - stickTop), 0, 1);
        card.style.setProperty("--rt", (sign * (1 - enter) * 5 + sign * 0.6).toFixed(2) + "deg");
        card.style.setProperty("--rm", (-sign * (1 - enter) * 4 - sign * 0.5).toFixed(2) + "deg");
        // covered by the next card: sink back a little
        var next = stackItems[i + 1], cover = 0;
        if (next) { var nr = next.getBoundingClientRect(); cover = clamp((rect.bottom - nr.top) / rect.height, 0, 1); }
        card.style.transform = "scale(" + (1 - cover * 0.06).toFixed(4) + ") rotate(" + (sign * cover * 1.4).toFixed(2) + "deg)";
        card.style.filter = cover > 0 ? "brightness(" + (1 - cover * 0.06).toFixed(3) + ")" : "";
      });
    }
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(function () { onScroll(); ticking = false; }); }
  }, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------- table of contents ---------- */
  var tocLinks = $$(".toc a[href^='#']");
  if (tocLinks.length && io) {
    var tio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) tocLinks.forEach(function (l) { l.classList.toggle("is-active", l.getAttribute("href") === "#" + en.target.id); });
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    tocLinks.forEach(function (l) { var s = doc.getElementById(l.getAttribute("href").slice(1)); if (s) tio.observe(s); });
  }

  /* ---------- live IST clocks ---------- */
  var clocks = $$("[data-clock]");
  function tick() {
    var t = new Intl.DateTimeFormat("en-GB", { timeZone: "Asia/Kolkata", hour: "2-digit", minute: "2-digit", hour12: false }).format(new Date());
    clocks.forEach(function (c) { c.textContent = t; });
  }
  if (clocks.length) { tick(); setInterval(tick, 10000); }

  /* ---------- small actions ---------- */
  $$("[data-top]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }); }); });
  $$("[data-print]").forEach(function (b) { b.addEventListener("click", function () { window.print(); }); });
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
