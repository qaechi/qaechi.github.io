/* Insights (blog) pages: the newest-posts slider on /blog/, cards that rise into place as they
   scroll into view, and the reading progress bar on a post. Does nothing on other pages.

   Without JavaScript every card is visible and the slider shows its first post. With
   prefers-reduced-motion the cards do not move and the slider does not advance by itself. */
(function () {
  "use strict";
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function slider(root) {
    var slides = root.querySelectorAll(".qaechi-hero__slide");
    var bars = root.querySelectorAll("[data-qaechi-go]");
    if (slides.length < 2) return;
    var current = 0, timer = null, DWELL = 7000;

    function show(i) {
      current = (i + slides.length) % slides.length;
      slides.forEach(function (s, n) { s.hidden = n !== current; });
      bars.forEach(function (b, n) {
        if (n === current) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
      });
      // Restart the fill on the current bar.
      root.classList.remove("qaechi-hero--run");
      void root.offsetWidth;
      if (timer) root.classList.add("qaechi-hero--run");
    }
    function stop() { clearInterval(timer); timer = null; root.classList.remove("qaechi-hero--run"); }
    function start() {
      if (still || timer) return;
      timer = setInterval(function () { show(current + 1); }, DWELL);
      root.style.setProperty("--qaechi-dwell", DWELL + "ms");
      show(current);
    }

    root.querySelector("[data-qaechi-prev]").addEventListener("click", function () { show(current - 1); });
    root.querySelector("[data-qaechi-next]").addEventListener("click", function () { show(current + 1); });
    bars.forEach(function (b) {
      b.addEventListener("click", function () { show(Number(b.getAttribute("data-qaechi-go"))); });
    });
    // Pause while the reader points at it, works in it, or the tab is hidden.
    root.addEventListener("mouseenter", stop);
    root.addEventListener("mouseleave", start);
    root.addEventListener("focusin", stop);
    root.addEventListener("focusout", function (e) { if (!root.contains(e.relatedTarget)) start(); });
    document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else start(); });
    root.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { show(current - 1); e.preventDefault(); }
      if (e.key === "ArrowRight") { show(current + 1); e.preventDefault(); }
    });
    start();
  }

  function reveal() {
    var items = document.querySelectorAll("[data-qaechi-reveal]");
    if (!items.length || still || !("IntersectionObserver" in window)) return;
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add("qaechi-in");
        seen.unobserve(e.target);
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el, i) {
      // Only what is still below the fold waits; what is on screen at load stays put.
      if (el.getBoundingClientRect().top < window.innerHeight) return;
      el.style.setProperty("--qaechi-delay", (i % 3) * 80 + "ms");
      el.classList.add("qaechi-wait");
      seen.observe(el);
    });
  }

  function progress(bar) {
    var fill = bar.firstElementChild;
    var article = document.querySelector(".md-content__inner");
    var queued = false;
    function update() {
      queued = false;
      var box = article.getBoundingClientRect();
      var total = box.height - window.innerHeight;
      var done = total > 0 ? Math.min(1, Math.max(0, -box.top / total)) : 1;
      fill.style.transform = "scaleX(" + done + ")";
    }
    function queue() { if (!queued) { queued = true; requestAnimationFrame(update); } }
    window.addEventListener("scroll", queue, { passive: true });
    window.addEventListener("resize", queue);
    update();
  }

  function init() {
    var hero = document.querySelector("[data-qaechi-hero]");
    if (hero) slider(hero);
    var bar = document.querySelector("[data-qaechi-progress]");
    if (bar) progress(bar);
    reveal();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
