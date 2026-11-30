/* Home overview diagram (.qaechi-overview). The page ships a plain <img> of
   assets/concept/qaechi-overview-<lang>.svg, so it works without JS. Here the SVG is inlined
   so stylesheets/extra.css can animate its parts (classes made by tools/make_overview.py),
   and the animation starts the first time the diagram scrolls into view. Reduced motion:
   inlined but shown still. Pages without the diagram are left alone. */
(() => {
  const boxes = document.querySelectorAll(".qaechi-overview");
  if (!boxes.length) return;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  boxes.forEach(async (box) => {
    const img = box.querySelector("img");
    if (!img) return;
    let svg;
    try {
      const res = await fetch(img.currentSrc || img.src);
      if (!res.ok) return;
      const doc = new DOMParser().parseFromString(await res.text(), "image/svg+xml");
      svg = doc.documentElement;
      if (svg.nodeName.toLowerCase() !== "svg") return;
    } catch {
      return; // keep the <img>
    }
    svg.removeAttribute("width");
    svg.removeAttribute("height");
    img.replaceWith(document.importNode(svg, true));
    box.classList.add("is-live");

    if (reduce || !("IntersectionObserver" in window)) {
      box.classList.add("is-in");
      return;
    }
    const io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) {
        box.classList.add("is-in");
        io.disconnect();
      }
    }, { threshold: 0.35 });
    io.observe(box);
  });
})();
