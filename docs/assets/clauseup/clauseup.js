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
