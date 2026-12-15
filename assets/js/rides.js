document.querySelectorAll(".copy-address").forEach((button) => {
  const address = button.closest(".ride").querySelector("small");
  button.hidden = false;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(address.textContent);
      button.textContent = "Indirizzo copiato";
    } catch {
      const selection = window.getSelection();
      selection.selectAllChildren(address);
      button.textContent = "Indirizzo selezionato · usa Copia";
    }
    setTimeout(() => {
      button.textContent = "Copia indirizzo";
    }, 3500);
  });
});
