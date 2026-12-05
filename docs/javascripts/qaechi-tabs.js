/* A link to an anchor inside a content tab or a collapsed block (for example stacks/#scale or
   stacks/#batch-placement) opens that tab or block first, then scrolls to it. */
(function () {
  function reveal() {
    var id = decodeURIComponent(location.hash.slice(1));
    var el = id && document.getElementById(id);
    if (!el) return;
    var changed = false;
    for (var node = el; node; node = node.parentElement) {
      if (node.classList && node.classList.contains("tabbed-block")) {
        var set = node.parentElement.parentElement;
        var i = Array.prototype.indexOf.call(node.parentElement.children, node);
        var inputs = Array.prototype.filter.call(set.children, function (n) { return n.tagName === "INPUT"; });
        if (inputs[i] && !inputs[i].checked) { inputs[i].checked = true; changed = true; }
      }
      if (node.tagName === "DETAILS" && !node.open) { node.open = true; changed = true; }
    }
    if (changed) setTimeout(function () { el.scrollIntoView(); }, 0);
  }
  if (window.document$) document$.subscribe(function () { setTimeout(reveal, 50); });
  else document.addEventListener("DOMContentLoaded", reveal);
  window.addEventListener("hashchange", reveal);
})();
