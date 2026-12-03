/* Blog posts: the stats in the meta line under the title, and the giscus comments.
   - Views: GoatCounter's public counter, /counter/<path>.json (on when mkdocs.yml sets
     extra.goatcounter and the GoatCounter site allows visitor counts). Ad blockers may block it;
     then the item stays hidden.
   - Reactions and comments: the giscus iframe sends them (data-emit-metadata) once it has loaded,
     which is when the reader scrolls near the comments. Until then the items stay hidden.
   - giscus theme: ours (assets/giscus/light.css, dark.css), following the palette toggle.
   Does nothing on pages without .qaechi-post-meta / #qaechi-giscus. */
(function () {
  "use strict";
  var GISCUS = "https://giscus.app";
  var number = new Intl.NumberFormat("en");

  // The build already put the daily numbers in (hooks/blog_stats.py); these calls replace them
  // with live ones. hide: keep the item hidden (reactions and comments while they are 0).
  function show(name, text, hide) {
    var item = document.querySelector('[data-qaechi-stat="' + name + '"]');
    if (!item) return;
    item.querySelector("span").textContent = text;
    item.hidden = !!hide;
  }

  // Views
  var meta = document.querySelector(".qaechi-post-meta[data-goatcounter]");
  if (meta && window.fetch) {
    fetch(meta.dataset.goatcounter + "/counter/" + encodeURIComponent(location.pathname) + ".json")
      .then(function (r) { return r.ok ? r.json() : null; })   // 404: no views yet
      .then(function (data) { if (data && data.count) show("views", data.count); })
      .catch(function () {});
  }

  // giscus
  // Our own giscus themes (docs/assets/giscus/): giscus colors, reactions inside the comment box. Always the
  // published copy (data-theme-base = site_url), since the https iframe cannot load http://localhost.
  var box = document.getElementById("qaechi-giscus");
  var created = null; // the theme giscus was started with
  function theme() {
    var base = box.getAttribute("data-theme-base");
    var dark = document.body.getAttribute("data-md-color-scheme") === "slate";
    return base + (dark ? "dark.css" : "light.css");
  }
  if (box) {
    var script = document.createElement("script");
    Array.prototype.forEach.call(box.attributes, function (a) {
      if (a.name.indexOf("data-") === 0 && a.name !== "data-theme-base") script.setAttribute(a.name, a.value);
    });
    created = theme();
    script.setAttribute("data-theme", created);
    script.src = GISCUS + "/client.js";
    script.crossOrigin = "anonymous";
    script.async = true;
    box.appendChild(script);

    new MutationObserver(sendTheme).observe(document.body, { attributes: true, attributeFilter: ["data-md-color-scheme"] });
  }
  function sendTheme() {
    var frame = document.querySelector("iframe.giscus-frame");
    if (frame) frame.contentWindow.postMessage({ giscus: { setConfig: { theme: theme() } } }, GISCUS);
  }
  // A toggle while giscus is still loading posts to a frame that is not listening yet and is lost;
  // so once giscus speaks for the first time (it is ready), send the theme again if it has changed.
  var ready = false;

  window.addEventListener("message", function (event) {
    if (event.origin !== GISCUS || !event.data || typeof event.data !== "object" || !event.data.giscus) return;
    if (!ready) { ready = true; if (theme() !== created) sendTheme(); }
    var d = event.data.giscus.discussion;
    if (!d) return;
    show("reactions", number.format(d.reactionCount || 0), !d.reactionCount);
    show("comments", number.format(d.totalCommentCount || 0), !d.totalCommentCount);
  });
})();
