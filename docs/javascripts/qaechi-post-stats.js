/* Blog posts: the stats in the meta line under the title, and the giscus comments.
   - Views: GoatCounter's public counter, /counter/<path>.json (on when mkdocs.yml sets
     extra.goatcounter and the GoatCounter site allows visitor counts). Ad blockers may block it;
     then the item stays hidden.
   - Reactions and comments: the giscus iframe sends them (data-emit-metadata) once it has loaded,
     which is when the reader scrolls near the comments. Until then the items stay hidden.
   - giscus theme: light or dark with the site's palette, also after the toggle.
   Does nothing on pages without .qaechi-post-meta / #qaechi-giscus. */
(function () {
  "use strict";
  var GISCUS = "https://giscus.app";
  var number = new Intl.NumberFormat("en");

  function show(name, text) {
    var item = document.querySelector('[data-qaechi-stat="' + name + '"]');
    if (!item) return;
    item.querySelector("span").textContent = text;
    item.hidden = false;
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
  function theme() {
    return document.body.getAttribute("data-md-color-scheme") === "slate" ? "transparent_dark" : "light";
  }
  var box = document.getElementById("qaechi-giscus");
  if (box) {
    var script = document.createElement("script");
    Array.prototype.forEach.call(box.attributes, function (a) {
      if (a.name.indexOf("data-") === 0) script.setAttribute(a.name, a.value);
    });
    script.setAttribute("data-theme", theme());
    script.src = GISCUS + "/client.js";
    script.crossOrigin = "anonymous";
    script.async = true;
    box.appendChild(script);

    new MutationObserver(function () {
      var frame = document.querySelector("iframe.giscus-frame");
      if (frame) frame.contentWindow.postMessage({ giscus: { setConfig: { theme: theme() } } }, GISCUS);
    }).observe(document.body, { attributes: true, attributeFilter: ["data-md-color-scheme"] });
  }

  window.addEventListener("message", function (event) {
    if (event.origin !== GISCUS || !event.data || typeof event.data !== "object" || !event.data.giscus) return;
    var d = event.data.giscus.discussion;
    if (!d) return;
    show("reactions", number.format(d.reactionCount || 0));
    show("comments", number.format(d.totalCommentCount || 0));
  });
})();
