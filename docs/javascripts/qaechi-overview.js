/* Home overview (.qaechi-overview): the stack cards as a coverflow. The page ships one <img> per
   stack (written by tools/make_overview.py, with data-name and data-tag); without JS only the
   default one (.is-default, Lite) shows. Here they become a deck the reader flips through with
   the stack rail above it, the arrows, a drag, a tap on a side card or the arrow keys; a tap on
   the front card opens it full size. The deck moves on a critically damped spring, so the speed
   never jumps, even when the target changes mid-move; the rail's thumb and meter follow the same
   fractional position. Reduced motion: no tilt in between, the card just changes. */
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const pad = (i) => String(i + 1).padStart(2, "0");

  document.querySelectorAll(".qaechi-overview").forEach((box) => {
    const imgs = [...box.querySelectorAll(":scope > img[data-name]")];
    if (imgs.length < 2) return;
    const n = imgs.length;
    const items = imgs.map((img) => ({
      src: img.getAttribute("src"), alt: img.alt, name: img.dataset.name, tag: img.dataset.tag,
    }));
    const start = Math.max(0, imgs.findIndex((img) => img.classList.contains("is-default")));
    const d = box.dataset;

    // markup
    const rail = el("div", "qcf-rail", { role: "tablist", "aria-label": d.label || "" });
    const thumb = el("span", "qcf-thumb", { "aria-hidden": "true" });
    rail.append(thumb);
    const meter = el("div", "qcf-meter", { "aria-hidden": "true" });
    const fill = el("i");
    meter.append(fill);
    const stage = el("div", "qcf-stage", { tabindex: "0", "aria-roledescription": "carousel", "aria-label": d.label || "" });
    const deck = el("div", "qcf-deck");
    stage.append(deck);
    const now = el("div", "qcf-now", { "aria-live": "polite" });
    const prev = el("button", "qcf-arrow", { type: "button", "aria-label": d.prev || "" });
    const next = el("button", "qcf-arrow", { type: "button", "aria-label": d.next || "" });
    prev.textContent = "‹";
    next.textContent = "›";
    const label = el("span", "qcf-label");
    now.append(prev, label, next);

    const btns = [], dots = [], cards = [];
    items.forEach((it, i) => {
      const b = el("button", "", { type: "button", role: "tab", "aria-selected": "false", tabindex: "-1" });
      b.innerHTML = `<span class="qcf-idx">${pad(i)}</span><span class="qcf-nm"></span>`;
      b.lastChild.textContent = it.name;
      b.addEventListener("click", () => go(i));
      rail.append(b);
      btns.push(b);
      dots.push(meter.appendChild(el("b")));
      const f = el("figure", "qcf-card");
      const img = el("img", "", { src: it.src, alt: it.alt, width: "1090", height: "680", draggable: "false" });
      if (Math.abs(i - start) > 1) img.loading = "lazy";
      f.style.setProperty("--src", `url("${img.src}")`);
      f.append(img, el("span", "qcf-shade"));
      f.dataset.i = i;
      deck.append(f);
      cards.push(f);
    });
    const head = el("div", "qcf-head");
    head.append(rail, meter);
    box.replaceChildren(head, stage, now);
    box.classList.add("is-flow");

    let geo = [];
    function measure() {
      geo = btns.map((b) => ({ x: b.offsetLeft, w: b.offsetWidth }));
      meter.style.width = rail.offsetWidth - 10 + "px";
      dots.forEach((dot, i) => { dot.style.left = geo[i].x - 5 + geo[i].w / 2 + "px"; });
    }

    // pos: fractional index on screen; target: the card to settle on.
    let pos = start, vel = 0, target = start, last = 0, raf = 0, shown = -1;
    const K = 70, C = 2 * Math.sqrt(K) * 0.98;

    function place() {
      cards.forEach((c, i) => {
        const dd = i - pos, a = Math.abs(dd), s = Math.sign(dd);
        const near = Math.min(a, 1), far = Math.max(a - 1, 0);
        const x = s * (near * 52 + far * 20);
        const z = -(near * 260 + far * 160);
        const ry = -s * near * 48 - s * Math.min(far, 1) * 8;
        c.style.transform = `translate(-50%, -50%) translateX(${x}%) translateZ(${z}px) rotateY(${ry}deg) scale(${1 - near * 0.06})`;
        c.style.setProperty("--shade", String(near * 0.5 + Math.min(far, 1) * 0.15));
        c.style.opacity = a > 2.6 ? "0" : String(Math.min(1, 2.6 - a));
        c.style.zIndex = String(100 - Math.round(a * 10));
        c.style.visibility = a > 2.6 ? "hidden" : "";
      });
      const p = Math.max(0, Math.min(n - 1, pos)), i0 = Math.floor(p), i1 = Math.min(i0 + 1, n - 1), f = p - i0;
      if (geo.length) {
        const x = geo[i0].x + (geo[i1].x - geo[i0].x) * f, w = geo[i0].w + (geo[i1].w - geo[i0].w) * f;
        thumb.style.transform = `translateX(${x}px)`;
        thumb.style.width = w + "px";
        fill.style.width = Math.max(0, x - 5 + w / 2) + "px";
      }
      btns.forEach((b, i) => {
        b.style.setProperty("--near", String(1 - Math.min(1, Math.abs(i - p))));
        dots[i].className = i <= p + 0.001 ? (i < n - 1 ? "on y" : "on") : "";
      });
      const k = Math.round(p);
      if (k !== shown) {
        shown = k;
        btns.forEach((b, i) => {
          b.setAttribute("aria-selected", String(i === k));
          b.tabIndex = i === k ? 0 : -1;
          b.classList.toggle("is-on", i === k);
          b.classList.toggle("is-last", i === k && i === n - 1);
        });
        cards.forEach((c, i) => c.setAttribute("aria-hidden", String(i !== k)));
        label.innerHTML = `<b>${pad(k)}</b><span class="qcf-nm"></span><span class="qcf-tg"></span>`;
        label.children[1].textContent = items[k].name;
        label.children[2].textContent = items[k].tag;
        prev.disabled = k === 0;
        next.disabled = k === n - 1;
      }
    }
    function tick(t) {
      const dt = Math.min(0.032, (t - last) / 1000 || 0.016);
      last = t;
      if (!dragging) {
        vel += (-K * (pos - target) - C * vel) * dt;
        pos += vel * dt;
        if (Math.abs(pos - target) < 0.0005 && Math.abs(vel) < 0.0005) {
          pos = target; vel = 0; place(); raf = 0; return;
        }
      }
      place();
      raf = requestAnimationFrame(tick);
    }
    function kick() {
      if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); }
    }
    function go(i) {
      target = Math.max(0, Math.min(n - 1, i));
      if (reduce) { pos = target; vel = 0; place(); return; }
      kick();
    }

    // drag: the deck follows the pointer; on release the throw speed picks the card
    let dragging = false, dragged = false, hit = -1, x0 = 0, p0 = 0, lastX = 0, lastT = 0, v = 0, pid = null;
    stage.addEventListener("pointerdown", (e) => {
      if (e.button !== 0) return;
      const c = e.target.closest(".qcf-card");
      hit = c ? +c.dataset.i : -1;
      dragging = true; dragged = false; pid = e.pointerId;
      x0 = lastX = e.clientX; lastT = performance.now(); p0 = pos; v = 0;
    });
    stage.addEventListener("pointermove", (e) => {
      if (!dragging || e.pointerId !== pid) return;
      if (!dragged && Math.abs(e.clientX - x0) > 6) {
        dragged = true;
        stage.setPointerCapture(pid);
        stage.classList.add("is-dragging");
        kick();
      }
      if (!dragged) return;
      const w = cards[0].clientWidth * 0.55, t = performance.now();
      pos = Math.max(-0.35, Math.min(n - 0.65, p0 - (e.clientX - x0) / w));
      v = -(e.clientX - lastX) / w / Math.max(0.001, (t - lastT) / 1000);
      lastX = e.clientX; lastT = t;
    });
    const release = (e) => {
      if (!dragging || e.pointerId !== pid) return;
      dragging = false;
      stage.classList.remove("is-dragging");
      if (!dragged) {
        if (e.type === "pointercancel" || hit < 0) return;
        if (hit === target) window.open(items[hit].src, "_blank", "noopener"); // the front card: full size
        else go(hit); // a side card comes forward
        return;
      }
      vel = reduce ? 0 : v;
      go(Math.round(pos + v * 0.18));
    };
    stage.addEventListener("pointerup", release);
    stage.addEventListener("pointercancel", release);

    prev.addEventListener("click", () => go(target - 1));
    next.addEventListener("click", () => go(target + 1));
    const keys = (e) => {
      const to = { ArrowLeft: target - 1, ArrowRight: target + 1, Home: 0, End: n - 1 }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      go(to);
      if (rail.contains(document.activeElement)) btns[target].focus();
    };
    rail.addEventListener("keydown", keys);
    stage.addEventListener("keydown", (e) => {
      if (e.key === "Enter") window.open(items[target].src, "_blank", "noopener");
      else keys(e);
    });

    measure();
    place();
    addEventListener("resize", () => { measure(); place(); });
    if (document.fonts) document.fonts.ready.then(() => { measure(); place(); });
  });

  function el(tag, cls, attrs) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (attrs) Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v));
    return e;
  }
})();
