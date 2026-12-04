// Brand page color chips: a click copies the hex (data-copy) and shows data-done for a moment.
// Does nothing on pages without .qb-chip.
document.addEventListener("click", function (event) {
  var chip = event.target.closest && event.target.closest(".qb-chip[data-copy]");
  if (!chip || !navigator.clipboard) return;
  var hex = chip.querySelector(".qb-chip__hex");
  navigator.clipboard.writeText(chip.getAttribute("data-copy")).then(function () {
    if (!hex) return;
    if (!hex.dataset.text) hex.dataset.text = hex.textContent;
    hex.textContent = chip.getAttribute("data-done") || "Copied";
    clearTimeout(chip._qbTimer);
    chip._qbTimer = setTimeout(function () { hex.textContent = hex.dataset.text; }, 1200);
  }).catch(function () { /* clipboard blocked: the hex is still on screen to copy by hand */ });
});
