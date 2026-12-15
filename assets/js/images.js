document.querySelectorAll("figure.photo img").forEach((im) => {
  function fail() {
    im.closest("figure").classList.add("failed");
  }
  im.addEventListener("error", fail);
  if (im.complete && !im.naturalWidth) fail();
});
document
  .querySelectorAll(".option-thumb")
  .forEach((im) =>
    im.addEventListener("error", () => (im.style.display = "none")),
  );
