/* Home (.qaechi-vhero): the demo video and its seven parts.
   - The bar under the video fills as each part plays; a click on a part jumps there.
   - Each card under it loops one part of the same clip, and only while the card is on screen.
   - Every video stops when it leaves the screen. With reduced motion nothing plays by itself:
     the posters stay, and a click on a part shows that part.
   Part boundaries match the clip (feed_images/reels_tool/home_demo.html). Pages without the block are left alone. */
(() => {
  const hero = document.querySelector(".qaechi-vhero");
  if (!hero) return;
  const CH = [0, 2.6, 6.6, 10, 14, 17, 21, 30.4];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const root = document.documentElement;

  // full-bleed width without the scrollbar (100vw includes it on Windows)
  const setVw = () => root.style.setProperty("--qaechi-vw", root.clientWidth + "px");
  setVw();
  addEventListener("resize", setVw, { passive: true });

  const play = (v) => { if (!reduce) v.play().catch(() => {}); };

  // ---- the main clip and its parts
  const main = hero.querySelector(".qaechi-vhero__video");
  const parts = [...hero.querySelectorAll(".qaechi-chapters button")];
  let raf = 0;
  const paint = () => {
    const t = main.currentTime;
    parts.forEach((b, k) => {
      const a = CH[k], z = CH[k + 1], p = Math.min(1, Math.max(0, (t - a) / (z - a)));
      b.querySelector("b").style.width = p * 100 + "%";
      b.classList.toggle("is-current", t >= a && t < z);
      if (t >= a && t < z) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current");
    });
  };
  const loop = () => { paint(); raf = main.paused ? 0 : requestAnimationFrame(loop); };
  main.addEventListener("play", () => { if (!raf) raf = requestAnimationFrame(loop); });
  main.addEventListener("seeked", paint);
  parts.forEach((b, k) => b.addEventListener("click", () => {
    main.currentTime = CH[k] + 0.01;
    if (reduce) paint(); else main.play().catch(() => {});
  }));
  paint();

  // ---- the cards: loop one part each
  const ranged = (v) => {
    const from = +v.dataset.from, to = +v.dataset.to;
    v.addEventListener("timeupdate", () => { if (v.currentTime >= to - 0.05 || v.currentTime < from - 0.3) v.currentTime = from; });
    return () => { if (v.currentTime < from || v.currentTime >= to) v.currentTime = from; play(v); };
  };

  // ---- play on screen, stop off screen
  const start = new Map([[main, () => play(main)]]);
  document.querySelectorAll(".qaechi-feat video, .qaechi-both video").forEach((v) => start.set(v, v.dataset.from ? ranged(v) : () => play(v)));
  const io = new IntersectionObserver((entries) => entries.forEach((e) => {
    const v = e.target.querySelector("video") || e.target;
    if (e.isIntersecting) start.get(v)(); else v.pause();
  }), { threshold: 0.35 });
  io.observe(main);
  document.querySelectorAll(".qaechi-feat__clip, .qaechi-both video").forEach((el) => io.observe(el));   // a card's video is mostly cropped: watch its box
})();
