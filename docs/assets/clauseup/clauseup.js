/* "Send the link to my PC": the phone's share sheet, else the clipboard, else the address to copy by hand. */
document.querySelectorAll(".cu-share").forEach(function (button) {
  var said = document.getElementById(button.dataset.said);
  button.addEventListener("click", async function () {
    var url = location.href.split("#")[0];
    try {
      if (navigator.share) { await navigator.share({ title: "ClauseUp", url: url }); said.textContent = button.dataset.shared; }
      else { await navigator.clipboard.writeText(url); said.textContent = button.dataset.copied; }
    } catch (e) {
      if (e.name !== "AbortError") said.textContent = button.dataset.failed + " " + url;
    }
  });
});

/* The pictures of the app become tabs; arrow keys move between them. */
document.querySelectorAll(".cu-tabs").forEach(function (box) {
  var views = [].slice.call(box.querySelectorAll(".cu-view")), list = document.createElement("div");
  list.className = "cu-tablist"; list.setAttribute("role", "tablist"); list.setAttribute("aria-label", box.dataset.label);
  var tabs = views.map(function (view, i) {
    var tab = document.createElement("button");
    tab.type = "button"; tab.id = "cu-tab-" + i; tab.textContent = view.dataset.tab; view.id = "cu-view-" + i;
    tab.setAttribute("role", "tab"); tab.setAttribute("aria-controls", view.id);
    view.setAttribute("role", "tabpanel"); view.setAttribute("aria-labelledby", tab.id);
    tab.addEventListener("click", function () { show(i); });
    list.append(tab); return tab;
  });
  function show(n) {
    views.forEach(function (view, i) { view.hidden = i !== n; tabs[i].setAttribute("aria-selected", i === n); tabs[i].tabIndex = i === n ? 0 : -1; });
  }
  list.addEventListener("keydown", function (e) {
    var step = { ArrowRight: 1, ArrowLeft: -1 }[e.key], n = tabs.indexOf(document.activeElement);
    if (!step || n < 0) return;
    n = (n + step + tabs.length) % tabs.length; show(n); tabs[n].focus(); e.preventDefault();
  });
  box.prepend(list); box.classList.add("cu-tabs--on"); show(0);
});
