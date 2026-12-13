/* Home plans (.qaechi-pricing): pick a stack.
   - A click on a card, or on a stack's head in the comparison table, selects that stack: the card gets the ring,
     the check and the yellow button, and its table column is shaded. Lite is selected first.
   - The cards are one radio group: arrow keys move the selection, Space or Enter selects.
   - The comparison table folds and unfolds; its head stays under the site header while it scrolls by.
   Pages without the block are left alone. */
(() => {
  const root = document.querySelector(".qaechi-pricing");
  if (!root) return;
  const cards = [...root.querySelectorAll(".qp-card")];
  const cols = [...root.querySelectorAll("[data-col]")];
  let pick = -1;

  const select = (i, focus) => {
    const changed = i !== pick;
    pick = i;
    cards.forEach((el, n) => {
      const on = n === i;
      el.classList.toggle("is-pick", on);
      el.setAttribute("aria-checked", on);
      el.tabIndex = on ? 0 : -1;
      if (on && changed && el.dataset.ready) { el.classList.remove("is-pop"); void el.offsetWidth; el.classList.add("is-pop"); }
      if (on && focus) el.focus();
    });
    cols.forEach((el) => el.classList.toggle("is-col", +el.dataset.col === i));
  };

  cards.forEach((el, i) => {
    el.addEventListener("click", (e) => { if (!e.target.closest("a")) select(i); });
    el.addEventListener("keydown", (e) => {
      if (e.target !== el) return;
      const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (step) { e.preventDefault(); select((pick + step + cards.length) % cards.length, true); }
      else if (e.key === " " || e.key === "Enter") { e.preventDefault(); select(i); }
    });
  });
  root.querySelectorAll("thead th[data-col]").forEach((th) =>
    th.addEventListener("click", (e) => { if (!e.target.closest("a")) select(+th.dataset.col); }));

  const initial = cards.findIndex((el) => el.hasAttribute("data-default"));
  select(initial < 0 ? 0 : initial);
  cards.forEach((el) => { el.dataset.ready = "1"; });

  // fold and unfold the comparison table
  const toggle = root.querySelector(".qp-toggle");
  const wrap = root.querySelector(".qp-tablewrap");
  if (toggle && wrap) toggle.addEventListener("click", () => {
    const open = toggle.getAttribute("aria-expanded") !== "true";
    toggle.setAttribute("aria-expanded", open);
    wrap.hidden = !open;
  });

  // the table head sticks just below the site header (and the tabs bar, when it shows)
  const setTop = () => {
    const bars = [document.querySelector(".md-header"), document.querySelector(".md-tabs")]
      .filter((el) => el && getComputedStyle(el).position === "sticky" && el.offsetHeight);
    const bottom = bars.reduce((m, el) => Math.max(m, el.getBoundingClientRect().bottom), 0);
    root.style.setProperty("--qp-top", Math.max(0, Math.round(bottom)) + "px");
  };
  setTop();
  addEventListener("resize", setTop, { passive: true });
  addEventListener("scroll", setTop, { passive: true });
})();
